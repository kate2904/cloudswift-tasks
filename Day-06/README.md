# Day-06 — PDF Parsing & Smart Chunking

## Overview
This module implements document ingestion and overlapping text chunking for CloudSwift Standard Operating Procedure (SOP) and runbook PDFs as part of a Retrieval-Augmented Generation (RAG) pipeline.

It extracts text page by page using **PyMuPDF (`pymupdf`)**, splits text into overlapping chunks using **`RecursiveCharacterTextSplitter`** (`chunk_size=500`, `chunk_overlap=100`), attaches `filename` and `page_number` metadata to every chunk, and prints chunk statistics along with sample chunk previews.

## Folder Contents
- `ingestion.py`: Main ingestion and chunking script.
- `requirements.txt`: Python packages required to run `ingestion.py`.
- `sample_pdfs/`: Dummy multi-page CloudSwift runbook PDFs:
  - `server_restart_sop.pdf` (2 pages)
  - `vpn_access_setup.pdf` (2 pages)
  - `incident_escalation_runbook.pdf` (2 pages)

## Setup & Usage
From the repository root (`cloudswift-tasks`) in PowerShell with your virtual environment active:

```powershell
uv pip install -r Day-06\requirements.txt
python Day-06\ingestion.py
```

Ensure `.env` remains listed in `.gitignore` so local environment variables or keys are never committed to the repository.

## Chunking Configuration & Metadata
- **Splitter:** `RecursiveCharacterTextSplitter` with separator priority `["\n\n", "\n", ". ", " ", ""]` so paragraphs and sentences stay intact where possible instead of cutting mid-thought.
- **Chunk Size:** `500` characters (keeps chunks focused on a single step or section without losing surrounding context).
- **Chunk Overlap:** `100` characters (carries boundary context across adjacent chunks so instructions split near a limit stay understandable).
- **Metadata per Chunk:**
  - `filename` (e.g., `incident_escalation_runbook.pdf`)
  - `page_number` (1-indexed page number from the source PDF)

## Output Summary
- Processes all `.pdf` files in `Day-06/sample_pdfs/`.
- Prints per-file **total pages**, **total chunks**, and **average chunk length** (in characters).
- Prints **total chunks across all PDFs** and previews **3 sample chunks** with their `filename` and `page_number` metadata and character length.