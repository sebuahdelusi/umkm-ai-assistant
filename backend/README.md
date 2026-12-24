# Backend

FastAPI on Python 3.12. Right now it only has `/` and `/health`, the
rest comes later.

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
  api/
    health.py  the / and /health endpoints
tests/
```
