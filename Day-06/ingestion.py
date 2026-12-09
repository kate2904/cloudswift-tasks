from pathlib import Path
import pymupdf
from langchain_text_splitters import RecursiveCharacterTextSplitter


def process_pdfs(
    pdf_folder: Path,
    chunk_size: int = 500,
    chunk_overlap: int = 100,
) -> list[dict]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    all_chunks: list[dict] = []
    pdf_files = sorted(pdf_folder.glob("*.pdf"))

    for pdf_path in pdf_files:
        doc = pymupdf.open(pdf_path)
        total_pages = len(doc)
        chunks_for_this_file: list[dict] = []

        for page_index in range(total_pages):
            page_text = doc[page_index].get_text("text").strip()
            if not page_text:
                continue

            pieces = splitter.split_text(page_text)
            for piece in pieces:
                clean_piece = piece.strip()
                if clean_piece:
                    chunks_for_this_file.append(
                        {
                            "text": clean_piece,
                            "metadata": {
                                "filename": pdf_path.name,
                                "page_number": page_index + 1,
                            },
                        }
                    )

        doc.close()

        avg_length = (
            sum(len(item["text"]) for item in chunks_for_this_file)
            / len(chunks_for_this_file)
            if chunks_for_this_file
            else 0.0
        )

        print(f"File: {pdf_path.name}")
        print(f"  Total pages: {total_pages}")
        print(f"  Total chunks: {len(chunks_for_this_file)}")
        print(f"  Average chunk length: {avg_length:.1f} characters")
        print("-" * 45)

        all_chunks.extend(chunks_for_this_file)

    return all_chunks


def main() -> None:
    pdf_folder = Path(__file__).resolve().parent / "sample_pdfs"
    chunks = process_pdfs(pdf_folder, chunk_size=500, chunk_overlap=100)

    print(f"\nTotal chunks in all PDFs: {len(chunks)}")
    print("\nSample Chunks:")
    for number, item in enumerate(chunks[:3], start=1):
        print(f"\nSample {number}")
        print(f"  Metadata: {item['metadata']}")
        print(f"  Length: {len(item['text'])} characters")
        print(f"  Text: {item['text']}")


if __name__ == "__main__":
    main()