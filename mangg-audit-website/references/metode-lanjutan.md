# Metode lanjutan

Test yang ditulis orang biasanya memakai skenario wajar dan angka bulat. Metode di sini mencari kombinasi yang tidak
terpikirkan, dan pernah menemukan bug uang di menu yang sudah lima putaran tidak menghasilkan temuan baru.

| Metode | Pakai untuk |
|---|---|
| 1. Uji acak dengan pembanding | Semua yang menghitung uang/stok |
| 2. Layar vs server | Form yang menghitung di browser (kasir, penawaran, checkout) |
| 3. Urutan aksi acak | Dokumen dengan banyak aksi lanjutan (bayar, retur, batal, setujui) |
| 4. Kiriman browser diubah | Setiap form yang menyimpan data |
| 5. Bersamaan | Bayar, setujui, ambil stok/kuota, nomor dokumen |
| 6. Data asli | Aplikasi yang sudah berjalan atau hasil migrasi |

## 1. Uji acak dengan pembanding (oracle)
- Bangkitkan puluhan sampai ratusan kasus dengan seed tetap. Pilih dari nilai "jahat": 3.333, 1, 499, 999.999; diskon 7,5% dan
  33,3333%; qty 1,5 dan 2,25; satuan besar; pajak + ongkir + pembulatan sekaligus.
- Pembanding ditulis dari aturan bisnis di dalam test dan **tidak memanggil kode aplikasi**.
- Teruskan tiap kasus sampai akhir: bayar sebesar angka yang tampil di layar, retur acak sampai habis, batal.
- Sifat yang harus selalu benar: total = pembanding; bayar pas → Lunas; jumlah refund ≤ yang dibayar; setelah batal, stok
  dan nilai persediaan kembali ke awal.
- Pesan gagal memuat seed, nomor kasus, dan input. Kasus yang gagal dijadikan test tetap dengan ID temuan.
- Default sekitar 40 kasus supaya suite tetap cepat; perbesar dan ganti seed (minimal 3) sebelum menutup putaran.

## 2. Layar vs server
Bandingkan angka yang dilihat/ditagih user dengan yang tersimpan dari aksi yang sama, lewat aksi UI sungguhan: tambah
barang, ubah qty, ganti pelanggan, pilih promo, pembulatan, dalam urutan acak. Cek juga status akhirnya. Total harga
yang berubah di antara halaman dibuka dan tombol ditekan harus diberitahukan, tidak diam-diam dipakai.

## 3. Urutan aksi acak
Satu dokumen menjalani 8-14 aksi acak dari daftar aksi sah. Aksi boleh ditolak aplikasi. Setelah **setiap** aksi, cocokkan
dengan model sederhana di test, mis. qty di tangan pelanggan dan uang bersih di toko: dibayar ≤ total, uang bersih ≥ 0,
stok = awal − qty di pelanggan, kartu stok = saldo.

## 4. Kiriman browser diubah
Semua nilai form dan properti Livewire bisa diubah dari browser. Untuk tiap isian yang sampai ke server, coba minus, 0, sangat
besar, desimal, teks, id milik cabang/pelanggan/dokumen lain, id nonaktif/terhapus, dan field tambahan (`status`,
`role_id`, `branch_id`). Panggil juga aksinya langsung tanpa izin. Harus ditolak **server**, bukan sekadar disembunyikan.

## 5. Bersamaan
- Pakai dua proses dengan koneksi database sendiri dan data yang sudah di-commit. Test di dalam satu transaksi
  (`RefreshDatabase`/`DatabaseTransactions`) tidak bisa membuktikan lock.
- Jalankan di jenis database produksi; perilaku lock MySQL dan PostgreSQL berbeda, SQLite tidak mewakili keduanya.
- Pasangan yang sering bocor: setujui + batal, bayar + bayar, ambil stok/kuota terakhir, dua nomor dokumen, cron + user.
- Lock diambil sebelum membaca nilai yang dicek, dengan urutan tetap supaya tidak saling mengunci (deadlock).

## 6. Data asli
Salinan database atau akses baca saja. Jalankan sebelum mengubah apa pun dan catat angkanya sebagai **baseline**:
- total dokumen ≠ jumlah rincian; terbayar ≠ jumlah pembayaran sah; jurnal debit ≠ kredit; saldo ≠ kartu;
- rincian/jurnal yang induknya hilang atau terhapus; relasi wajib yang kosong; kode dobel; tanggal 1970 atau masa depan.

Selisih di data lama belum tentu bug yang masih ada: cari sebabnya dulu. Temuan data dipisahkan dari temuan kode, dan
perbaikan data selalu menunggu keputusan user.

## Urutan putaran
1. Putaran 1: alur, kasus tepi, dan `bug-berulang.md`.
2. Putaran 2: metode 1-5 untuk grup yang menyentuh uang/stok, plus bug turunan dari perbaikan putaran 1.
3. Setelah semua grup: **lintas sistem** (impor/export, cron, email, izin, pengaturan) dan **alur harian**, yaitu satu bulan
   transaksi semua peran dari awal sampai laporan, minimal dua cabang.
4. Berhenti kalau satu putaran dengan metode dan seed baru tidak lagi menemukan bug Kritis/Tinggi. Sebutkan sisanya.
