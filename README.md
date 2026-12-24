# UMKM AI Assistant

Chatbot untuk usaha kecil yang jawabannya diambil dari dokumen usaha
itu sendiri. Misalnya pelanggan tanya harga servis atau jam buka,
bot jawab dari daftar harga dan info yang sudah dimasukkan admin,
sekalian dikasih sumbernya. Kalau pertanyaannya tidak ada di dokumen,
bot tidak ngarang, tapi diteruskan ke admin.

Buat contoh saya pakai bengkel fiktif, Bengkel Berkah Motor di
Yogyakarta. Dokumennya ada di `data/contoh-bengkel/`, isinya profil,
daftar layanan dan harga, jam operasional, garansi, cara booking,
dan FAQ. Nama, alamat, sama harganya contoh semua.

Rencananya nanti pelanggan juga bisa booking lewat chat, terus
bookingnya masuk ke dashboard admin. Bagian itu belum dibuat.

## Stack

- Next.js buat frontend dan dashboard
- FastAPI buat backend
- PostgreSQL + pgvector buat simpan dokumen dan embedding
- n8n buat notifikasi booking ke admin

LLM-nya nanti bisa diganti-ganti (DeepSeek, Qwen, dll). Buat
sekarang masih mode mock biar bisa dites tanpa API berbayar.

## Status

- [x] dokumen contoh bengkel
- [x] backend FastAPI dasar, baru ada endpoint `/` dan `/health`
- [ ] ingest dokumen dan pencarian RAG
- [ ] endpoint chat
- [ ] booking dan dashboard admin
- [ ] evaluasi pakai pertanyaan uji di `data/evaluasi/`

Cara jalanin backend ada di `backend/README.md`.

## Catatan

- Harga, jam buka, dan garansi harus dari dokumen. Bot tidak boleh
  bikin angka sendiri.
- Data pelanggan tidak masuk repo.
- WhatsApp nanti pakai API resmi, bukan bot tidak resmi.
