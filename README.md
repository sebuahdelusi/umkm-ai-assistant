# UMKM AI Assistant

Asisten AI untuk usaha kecil yang menjawab pertanyaan pelanggan hanya
dari dokumen usaha itu sendiri, lengkap dengan sitasi sumber, lalu
mencatat booking ke dashboard admin. Kalau pertanyaan di luar dokumen,
asisten mengaku tidak tahu dan menyerahkan percakapan ke manusia,
bukan mengarang jawaban.

Demo memakai bisnis contoh fiktif, **Bengkel Berkah Motor di
Yogyakarta**. Nama, alamat, harga, dan nomor kontak di folder
`data/contoh-bengkel/` adalah contoh untuk pengembangan, bukan data
usaha sungguhan.

## Masalah yang diselesaikan

Usaha kecil menerima pertanyaan berulang lewat chat: harga layanan,
jam buka, garansi, dan cara booking. Admin menjawab hal yang sama
setiap hari, dan pelanggan menunggu di luar jam kerja. Asisten ini
menjawab pertanyaan rutin dari dokumen resmi usaha, mencatat booking
secara terstruktur, dan hanya meneruskan ke admin hal yang memang
butuh manusia.

## Rencana arsitektur

```text
Dokumen usaha (Markdown, PDF, daftar harga)
        |
        v
Ingest: potong teks -> embedding -> PostgreSQL + pgvector
        |
Pelanggan -> Chat web (Next.js) -> API (FastAPI)
                                      |  cari potongan relevan
                                      |  susun jawaban + sitasi (LLM)
                                      |  deteksi niat booking
                                      v
                              Dashboard admin (Next.js)
                              booking, lead, handoff, biaya
                                      |
                                      v
                              n8n webhook -> notifikasi admin
```

- **Frontend:** Next.js dan TypeScript untuk chat pelanggan dan
  dashboard admin.
- **Backend:** FastAPI untuk API chat, booking, dokumen, dan admin.
- **Database:** PostgreSQL dengan pgvector untuk data dan embedding.
- **LLM:** penyedia diabstraksi di satu modul, dengan mode mock untuk
  tes tanpa API berbayar.
- **Otomasi:** n8n menerima webhook booking baru dan meneruskannya ke
  notifikasi admin.
- **Menjalankan:** Docker Compose, satu perintah untuk seluruh sistem.

## Status

Tahap fondasi backend. Repo, dokumen contoh, dan backend FastAPI dasar
sudah disiapkan. Mesin jawaban RAG adalah tahap berikutnya. Urutan
pengerjaan:

1. Fondasi repo dan dokumen contoh bisnis. Selesai.
2. Fondasi backend FastAPI: konfigurasi, endpoint kesehatan, dan tes.
   Selesai, lihat `backend/README.md`.
3. Ingest dokumen, embedding, dan endpoint chat bersitasi.
4. Chat web, alur booking, handoff, dan dashboard admin.
5. Evaluasi 30 pertanyaan uji, workflow n8n, dan video demo.

## Prinsip

- Jawaban faktual selalu bersitasi dari dokumen usaha.
- Harga, jam, dan garansi tidak pernah dikarang model.
- Manusia selalu bisa mengambil alih percakapan.
- Data pelanggan hanya tampil di dashboard admin, tidak masuk repo.
- Integrasi WhatsApp hanya lewat WhatsApp Business Platform resmi.

## Lisensi

MIT. Lihat `LICENSE`.
