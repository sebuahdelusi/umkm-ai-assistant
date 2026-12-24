# Backend UMKM AI Assistant

Backend FastAPI untuk UMKM AI Assistant. Tahap ini berisi fondasi
aplikasi: konfigurasi dari environment, endpoint kesehatan, dan tes.
Mesin jawaban RAG, booking, dan dashboard admin menyusul pada tahap
berikutnya.

## Menjalankan di Windows

Gunakan Python 3.12. Dari folder `backend`:

```powershell
& "C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe" -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Salin `.env.example` di root proyek menjadi `.env` bila ingin mengubah
pengaturan. Tanpa file itu pun backend berjalan dalam mode mock, tanpa
API berbayar.

Jalankan server:

```powershell
uvicorn app.main:app --reload --port 8000
```

Lalu buka:

- `http://localhost:8000/` untuk info layanan.
- `http://localhost:8000/health` untuk status backend.
- `http://localhost:8000/docs` untuk dokumentasi API.

## Tes

```powershell
python -m pytest
```

Tes memastikan endpoint dasar menjawab dan respons kesehatan tidak
membocorkan API key atau kata sandi admin.

## Struktur

```text
backend/
  app/
    main.py       titik masuk dan pabrik aplikasi
    config.py     pengaturan dari environment
    api/
      health.py   endpoint info layanan dan kesehatan
  tests/
    test_health.py
    test_config.py
  pyproject.toml
```
