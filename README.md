# ResearchPilot AI — learning snapshot (Days 1–6)

A learning project for a research analyst assistant. This snapshot includes the FastAPI foundation, Gemini connection, structured research planner, and a basic document RAG pipeline (loading PDF files, chunking, local embeddings, in-memory vector index, retrieval, generation, and candidate preparation).

## Requirements
- Python 3.12 recommended
- `uv`
- Google Gemini API key
- A small PDF placed in `data/sample_documents/`

## Setup

```powershell
uv init
uv add fastapi uvicorn pydantic-settings langchain langchain-core langchain-google-genai llama-index-core llama-index-readers-file llama-index-embeddings-huggingface sentence-transformers pypdf
```

Copy `.env.example` to `.env` and enter your API key privately. Do not commit `.env`.

Download the NLTK data used for sentence splitting (one time, into `~/nltk_data`):

```powershell
uv run python -m scripts.setup_nltk
```

Run the API:

```powershell
uv run uvicorn app.main:app --reload
```

Try `http://127.0.0.1:8000/` and `http://127.0.0.1:8000/docs`.

## Test scripts

```powershell
uv run python scripts/test_gemini.py
uv run python scripts/test_planner.py
uv run python scripts/test_ingestion.py
uv run python scripts/test_retrieval.py
uv run python scripts/test_rag_pipeline.py
```

Place a PDF in `data/sample_documents/` before running the ingestion, retrieval, and full RAG scripts. First run of the local embedding model downloads its weights. With an 8 GB RAM machine, close heavy applications if needed.

## Current limitations
- Vector index is in-memory and is rebuilt each run; persistence/Qdrant is not yet implemented.
- Retrieval is basic semantic search, not hybrid search.
- `reranking.py` only prepares candidates; it is not an actual reranker.
- Returned sources are retrieved chunks, not verified claim-level citations.
- Tool handling from the Day 3 lesson was instructional code and is not included as a finished agent module in this snapshot.
- LangGraph multi-agent orchestration, web research tools, evaluation, database, and deployment are not yet implemented.
