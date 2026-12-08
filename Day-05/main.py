import os
from dotenv import load_dotenv
from google import genai
import numpy as np

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

FAQS = [
    "How do I reset my forgotten CloudSwift login password?",
    "How do I turn on two-step login verification (MFA) for my account?",
    "Why can't I connect to the office VPN from home?",
    "How do I get access to a cloud storage bucket?",
    "What should I do if a cloud server stops responding?",
    "Where can I check if CloudSwift services are up or down?",
    "Why is my monthly cloud bill higher than usual?",
    "How do I download old bills or update our billing email?",
    "How do I get access to a GitHub repo or team?",
    "Why can't I pull private Docker images on my laptop?",
    "How do I replace an expired API key or token?",
    "How do I open a firewall port for my app?",
    "How do I restore a deleted file or database from backup?",
    "Why does my SSH login to a test server time out?",
    "How do I set up tools for a new team member or intern?",
    "How do I report a suspicious email or security issue?",
    "How should we tag cloud resources for projects and budgets?",
    "How do I ask for more CPU or memory for a server?",
    "Why is my deployment pipeline failing after updating packages?",
    "Who do I contact when there is a major production issue?",
]


def get_embedding(text: str) -> np.ndarray:
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text,
    )
    values = response.embeddings[0].values
    return np.array(values, dtype=np.float32)


def cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    denom = np.linalg.norm(vec_a) * np.linalg.norm(vec_b)
    if denom == 0.0:
        return 0.0
    return float(np.dot(vec_a, vec_b) / denom)


def search_faqs(question: str, faq_embeddings: list[np.ndarray], top_k: int = 3):
    query_vec = get_embedding(question)
    scored = []
    for idx, doc_vec in enumerate(faq_embeddings):
        score = cosine_similarity(query_vec, doc_vec)
        scored.append((score, idx + 1, FAQS[idx]))
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored[:top_k]


def main():
    print("Generating embeddings for 20 CloudSwift FAQs...")
    faq_embeddings = [get_embedding(faq) for faq in FAQS]

    sample_questions = [
        "I forgot how to sign in and can't get into my account.",
        "My work-from-home connection won't reach internal servers.",
        "Why did we pay more for cloud usage this month?",
        "Can we bring back a database table we deleted by mistake?",
        "Our app build broke right after we updated libraries.",
    ]

    for q in sample_questions:
        print("\n" + "=" * 65)
        print(f"Question: {q}")
        print("-" * 65)
        results = search_faqs(q, faq_embeddings, top_k=3)
        for rank, (score, faq_num, faq_text) in enumerate(results, start=1):
            print(f"  {rank}. [Score: {score:.4f}] (FAQ #{faq_num}) {faq_text}")


if __name__ == "__main__":
    main()