# Audit alur

## 1. Gambar alurnya dulu
Dari kode, bukan dari asumsi. Untuk tiap dokumen/proses, isi tabel perpindahan status:

| Dari | Aksi | Ke | Siapa boleh | Syarat | Efek (stok/uang/notifikasi) | Kebalikannya |
|---|---|---|---|---|---|---|

Lalu cari:
- [ ] Status buntu (tidak ada jalan keluar) dan status yang tidak pernah tercapai.
- [ ] Perpindahan yang tidak ada di tabel tetapi bisa dilakukan lewat URL, API, impor, aksi massal, atau tab lama.
- [ ] Efek tanpa kebalikan: batal tidak mengembalikan stok, saldo, kuota, voucher, atau poin.
- [ ] Efek dobel saat aksi yang sama diulang (setujui dua kali, bayar dua kali).

## 2. Jalur yang diuji
- [ ] Jalur normal sampai selesai, dari peran pertama sampai terakhir, dengan login peran yang sebenarnya.
- [ ] Mundur: batal/tolak/revisi di setiap status, lalu lanjut lagi sampai selesai.
- [ ] Sebagian: terima sebagian, bayar sebagian, retur sebagian, lalu sisanya.
- [ ] Urutan tidak biasa: retur sebelum lunas, batal pembayaran setelah retur, ubah master di tengah transaksi berjalan.
- [ ] Terputus: tutup browser di tengah, sesi habis, job gagal, API luar mati. Data tetap utuh dan bisa dilanjutkan.
- [ ] Bersamaan: dua user mengubah dokumen yang sama, mengambil stok terakhir, atau menyetujui dan membatalkan di saat
      yang sama. Uji dengan dua proses/koneksi sungguhan; satu proses berurutan tidak membuktikan apa-apa.
- [ ] Dokumen turunan: ubah/hapus induk setelah punya turunan (PO → penerimaan → tagihan → pembayaran).

## 3. Alur website umum
- [ ] Daftar, verifikasi, masuk, lupa password (tautan kedaluwarsa dan sekali pakai), ganti email, keluar dari semua perangkat.
- [ ] Toko: keranjang tamu → login (keranjang tergabung), stok habis saat checkout, harga berubah saat di keranjang,
      voucher habis/kedaluwarsa/dipakai dua kali, ongkir gagal dimuat.
- [ ] Pembayaran: sukses, gagal, kedaluwarsa, notifikasi datang terlambat/dobel, user menutup halaman sebelum kembali ke toko.
- [ ] Form kontak: benar-benar sampai ke tujuan, ada pesan berhasil/gagal, terlindung dari spam.

## 4. Kejelasan bagi user
- [ ] Setiap aksi memberi hasil yang jelas; pesan gagal menyebut sebab dan langkah berikutnya.
- [ ] Aksi yang tidak bisa dibatalkan meminta konfirmasi dan menyebut datanya.
- [ ] Keadaan kosong, sedang memuat, dan gagal memuat punya tampilan sendiri.
