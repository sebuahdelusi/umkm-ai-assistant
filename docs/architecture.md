# Arsitektur

Dokumen ini mencatat keputusan teknis awal. Isinya diperbarui seiring
pengerjaan, bukan ditulis sekali lalu ditinggalkan.

## Alur data

1. Admin mengunggah dokumen usaha dari dashboard.
2. Backend memotong dokumen menjadi potongan teks, membuat embedding,
   dan menyimpannya di PostgreSQL dengan pgvector.
3. Pelanggan bertanya lewat chat web.
4. Backend mencari potongan dokumen yang paling relevan, lalu meminta
   LLM menyusun jawaban hanya dari potongan tersebut.
5. Jawaban dikirim beserta sitasi potongan sumbernya.
6. Bila pelanggan ingin booking, asisten mengumpulkan data secara
   terstruktur dan meminta konfirmasi sebelum menyimpan.
7. Booking baru muncul di dashboard admin dan memicu webhook n8n untuk
   notifikasi.
8. Pertanyaan di luar dokumen dan permintaan berbicara dengan manusia
   masuk daftar handoff admin.

## Keputusan awal

- Satu database PostgreSQL untuk data aplikasi dan vektor, supaya
  instalasi untuk usaha kecil tetap sederhana.
- Penyedia LLM dan embedding diabstraksi, dengan mode mock untuk tes
  dan demo tanpa biaya API.
- n8n berada di lapisan otomasi, bukan inti aplikasi. Aplikasi tetap
  berjalan bila n8n mati, hanya notifikasi yang tertunda.
- WhatsApp hanya lewat WhatsApp Business Platform resmi, pada fase
  setelah MVP web terbukti.
- Data pelanggan tidak pernah masuk repo. Dokumen contoh di repo
  adalah data fiktif yang dinyatakan fiktif.

## Batas keamanan

- Instruksi sistem memisahkan dokumen usaha dari perintah pelanggan.
  Teks pelanggan tidak dapat mengubah tugas asisten.
- Harga, jam, dan garansi hanya boleh berasal dari dokumen.
- Dashboard admin terlindungi login dan menjadi satu-satunya tempat
  data pelanggan tampil.
- Demo publik memakai batas token dan batas laju per pengunjung.
