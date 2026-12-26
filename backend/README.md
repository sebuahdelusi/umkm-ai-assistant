# Backend

FastAPI on Python 3.12. So far it has `/`, `/health`, `/documents`
(what is loaded), `/search?q=...` (keyword search over the sample
documents), and `POST /chat` with `{"message": "..."}`. Chat is
still mock mode, it quotes the best matching section and lists its
sources, or hands off to the admin when nothing matches.

Run it from this folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8000
```

Then open `http://localhost:8000/docs` for the API docs, or
`http://localhost:8000/health` to check the server is up.

It runs without a `.env` file too, the LLM is in mock mode. To change
settings, copy `.env.example` from the project root to `.env`.

Tests:

```powershell
pytest
```

Layout is pretty simple:

```text
app/
  main.py      creates the FastAPI app
  config.py    reads settings from .env
  documents.py loads the .md files, splits and searches them
  chat.py      builds the answer from the search results
  api/
    health.py    the / and /health endpoints
    documents.py the /documents and /search endpoints
    chat.py      the /chat endpoint
tests/
```
