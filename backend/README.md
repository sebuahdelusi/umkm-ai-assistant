# Backend

FastAPI, Python 3.12. Sekarang baru ada endpoint `/` dan `/health`,
sisanya menyusul.

Jalanin dari folder ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8000
```

Terus buka `http://localhost:8000/docs` buat lihat API-nya, atau
`http://localhost:8000/health` buat cek server hidup.

Tanpa file `.env` juga jalan, LLM-nya mode mock. Kalau mau ganti
pengaturan, salin `.env.example` di root proyek jadi `.env`.

Tes:

```powershell
pytest
```

Strukturnya simpel aja:

```text
app/
  main.py      bikin aplikasi FastAPI-nya
  config.py    baca pengaturan dari .env
  api/
    health.py  endpoint / dan /health
tests/
```
