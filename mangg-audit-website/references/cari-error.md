# Mencari error yang sudah ada

Kerjakan di langkah 0-1 dan 7. Error yang sudah tercatat adalah temuan termurah: ambil dulu sebelum menulis test.

## 1. Log dan jejak
- [ ] Log aplikasi (`storage/logs`, log web server, log PHP/Node). Kelompokkan per pesan, urutkan dari yang paling sering,
      lalu telusuri ke `file:baris` dan cari langkah untuk memunculkannya lagi.
- [ ] Job gagal (`failed_jobs`, `php artisan queue:failed`), job yang tidak pernah jalan, jadwal/cron yang berhenti.
- [ ] `catch` yang menelan error: user melihat "berhasil" padahal data tidak tersimpan.
- [ ] Data yang sudah terlanjur rusak: baris yatim (detail tanpa induk), status tidak dikenal, total != jumlah rincian,
      nomor dobel, tanggal kosong/aneh. Cek dengan `SELECT` saja.

Log dan data produksi bisa berisi data pribadi: kutip seperlunya, samarkan nama/nomor/token di dokumen temuan.

## 2. Pemeriksaan statis
- `scripts/cek-statis.sh <folder project>` menampilkan lokasi yang patut dicurigai (lihat `pola-bug.md`).
- Pakai alat yang **sudah dipasang** project (PHPStan/Larastan, ESLint, `tsc --noEmit`, `composer audit`, `npm audit`).
  Jangan menambah paket ke project tanpa izin.
- Route tanpa controller/method, view yang tidak ada, terjemahan/konfigurasi/env yang dipakai tapi tidak didefinisikan.

## 3. Semua halaman (smoke)
Ambil daftar dari sumbernya (`php artisan route:list`, menu, sitemap), jangan dari ingatan. Tiap halaman dibuka dengan:
data kosong, data normal, data tidak lengkap (relasi terhapus/null), dan id yang tidak ada (harus 404, bukan 500).

Yang dicek di browser:
- [ ] Console: error JavaScript. Network: respons 4xx/5xx, aset 404, request berulang tanpa henti.
- [ ] Setiap tombol, tab, modal, filter, urut kolom, dan halaman berikutnya benar-benar bekerja.
- [ ] Setelah aksi AJAX/Livewire, plugin (select2, datepicker, format angka) masih hidup dan nilainya terkirim.
- [ ] Tombol kembali, muat ulang, dan dua tab terbuka tidak merusak data.
- [ ] Error validasi tampil di isian yang benar dan isian lain tidak hilang.
- [ ] Error 500 tidak menampilkan stack trace, query, atau isi env ke user.

## 4. Dari gejala ke sebab
1. Persempit sampai langkah terpendek yang selalu memunculkannya.
2. Cari sebab di kode, bukan hanya tempat error muncul. Buktikan: ubah satu faktor, hasil ikut berubah.
3. Cari pola yang sama di tempat lain (`grep`). Satu sebab di 5 tempat = 1 temuan dengan 5 lokasi.
4. Tidak bisa dimunculkan lagi → tulis **Belum terbukti** beserta yang sudah dicoba, bukan sebagai bug.
