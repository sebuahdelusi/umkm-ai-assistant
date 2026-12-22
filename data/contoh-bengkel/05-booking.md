# Tata Cara Booking

Dokumen contoh fiktif untuk pengembangan demo.

Pelanggan dapat booking servis melalui chat asisten atau admin.
Data yang dibutuhkan untuk booking:

1. Nama pelanggan.
2. Nomor WhatsApp yang aktif.
3. Tipe motor dan tahun pembuatan.
4. Layanan yang diinginkan.
5. Hari dan jam kedatangan yang diinginkan.

Asisten mengumpulkan data tersebut, membacakan ringkasannya, dan hanya
menyimpan booking setelah pelanggan mengonfirmasi. Booking yang sudah
tersimpan diteruskan ke dashboard admin dan admin mengirim konfirmasi
akhir melalui WhatsApp.

Ketentuan booking:

- Booking dapat dibuat paling cepat untuk hari yang sama dan paling
  jauh 14 hari ke depan.
- Pelanggan diminta datang 10 menit sebelum jam booking.
- Keterlambatan lebih dari 30 menit membuat slot booking hangus dan
  pelanggan dilayani sesuai urutan kedatangan.
- Pembatalan dan perubahan jadwal dilakukan melalui admin, paling
  lambat 2 jam sebelum jam booking.
- Booking tidak memerlukan uang muka untuk layanan di bawah Rp200.000.
  Untuk pekerjaan di atas nilai tersebut, admin dapat meminta uang
  muka suku cadang dan mengonfirmasikannya langsung ke pelanggan.
