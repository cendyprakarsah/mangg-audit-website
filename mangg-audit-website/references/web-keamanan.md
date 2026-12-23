# Keamanan, performa, dan website publik

Hanya untuk aplikasi milik user atau yang izinnya jelas. Uji aktif dilakukan di lokal/staging. Di produksi hanya
membaca dan membuka halaman biasa: tanpa payload, tanpa uji beban, tanpa tebak password, tanpa mengirim form.

## 1. Keamanan
- [ ] Setiap route dan aksi dicek izinnya di server; daftar route tanpa middleware auth ditinjau satu per satu.
- [ ] Ganti id di URL/request/API dengan milik user atau cabang lain → ditolak. Berlaku juga untuk file unduhan dan cetakan.
- [ ] User biasa tidak bisa menaikkan perannya sendiri lewat field tambahan.
- [ ] Query mentah memakai binding; nama kolom urut/filter dari user dibatasi daftar yang diizinkan.
- [ ] Output tanpa escape (`{!! !!}`, `v-html`, `innerHTML`) hanya untuk isi yang sudah dibersihkan.
- [ ] CSRF aktif; pengecualiannya hanya webhook yang memverifikasi tanda tangan. Aksi pengubah data bukan GET.
- [ ] Login, OTP, dan lupa password dibatasi percobaannya; pesannya tidak membocorkan email terdaftar atau tidak.
- [ ] Upload: tipe dicek dari isi file, nama diacak, tidak bisa dieksekusi; file pribadi tidak di folder publik.
- [ ] URL yang diambil server dari input user tidak bisa menuju jaringan internal; redirect hanya ke alamat yang diizinkan.
- [ ] Produksi: `APP_DEBUG=false`, `.env`/`.git`/backup/log tidak bisa dibuka, panel debug mati.
- [ ] Rahasia tidak ada di repo, JavaScript, atau log. Kalau ditemukan: sebut lokasi dan jenisnya, **jangan salin nilainya**,
      sarankan diganti.
- [ ] Cookie sesi `HttpOnly`, `Secure`, `SameSite`; HTTPS dipaksa; paket tanpa celah yang dikenal (`composer audit`, `npm audit`).

## 2. Performa
- [ ] Hitung query per halaman dengan 10 lalu 100 baris: jumlahnya harus tetap.
- [ ] Halaman, laporan, dan export terberat diuji dengan jumlah data setara produksi; catat waktu sebelum dan sesudah.
- [ ] Gambar dikompres dan berukuran wajar, aset di-cache, halaman tidak bergeser saat dimuat.

## 3. Website publik
`python3 scripts/cek-halaman.py <url>` memeriksa tautan putus, aset hilang, judul/deskripsi, dan alt gambar (GET saja).
- [ ] Judul dan deskripsi unik per halaman, satu `h1`, canonical, sitemap, robots tidak memblokir halaman penting, gambar bagikan.
- [ ] Halaman 404 benar berstatus 404; `www`/tanpa `www` dan http → https berujung ke satu alamat.
- [ ] Kontak, WhatsApp, peta, harga, jam buka, dan tahun benar; tidak ada teks contoh atau tautan `#`.
- [ ] Analitik/pixel terpasang sekali.

## 4. Tampilan & akses
- [ ] Lebar 360, 768, 1280 px: tidak ada geser samping, teks terpotong, atau tombol tertutup. Tabel lebar bisa digeser.
- [ ] Teks panjang, angka miliaran, dan data kosong tidak merusak tampilan.
- [ ] Bisa dipakai dengan keyboard, fokus terlihat, isian punya label, kontras cukup, error tidak hanya ditandai warna.
- [ ] Chrome dan Safari/iPhone (tanggal, unggah foto, keyboard menutupi tombol).

Selera desain bukan bug. Kalau diminta menilai desain, pakai skill khusus desain.
