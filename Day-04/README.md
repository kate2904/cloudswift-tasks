# Day 04 — Structured Resume Extraction

## What This Is
Extracts structured candidate profiles (`main.py`) from clean and messy resumes into schema-validated JSON using Pydantic (`BaseModel`, `Enum`) and `gemini-3.5-flash-lite` with `response_mime_type="application/json"`.

## How to Run
```powershell
uv pip install -r Day-04\requirements.txt
python Day-04\main.py