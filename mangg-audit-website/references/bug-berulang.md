# Bug yang berulang di banyak aplikasi

Disarikan dari puluhan putaran audit di ERP, kasir, koperasi, gym, klinik, toko online, dan paket backup. Jenis bug
yang sama muncul lagi di aplikasi berbeda, jadi **coba semuanya di setiap grup** (langkah 5-7), jangan menunggu ada
dugaan dari kode. Yang tidak relevan dicoret beserta alasannya. Satu temuan di sini → cari pola yang sama di menu lain.

## 1. Akun & hak akses (paling sering Kritis)
- [ ] **Profil**: ganti `id` di browser lalu simpan → mengubah akun orang lain. Kirim `role_id` → menaikkan jabatan sendiri.
- [ ] Pengelola Admin/Jabatan bisa mengubah akun Super Admin, memberi izin yang tidak ia miliki, atau menambah izin ke
      jabatannya sendiri. Super Admin yang dikenali dari **nama/username** bisa ditiru dengan mengganti username.
- [ ] "Login Sebagai" bisa dipakai siapa saja, atau sisanya terbawa ke pengguna berikutnya.
- [ ] Akun dinonaktifkan/dihapus, sandi direset, atau jadwal login habis → tab yang masih terbuka tetap bisa menyimpan.
      Di Livewire, middleware halaman tidak otomatis berlaku untuk aksi (`addPersistentMiddleware`).
- [ ] Izin **Lihat** saja sudah bisa menyimpan, mengimpor, mengekspor, menghapus lampiran, atau menjalankan tombol sinkron.
- [ ] Route pendukung hanya butuh login atau malah terbuka: pilihan dropdown/select2, data tabel, cetak, export, rute uji.
- [ ] Data cabang/gudang/pemilik lain bocor lewat: id di URL, dropdown, isi modal konfirmasi, Beranda, kolom per gudang,
      pilihan "salin dari dokumen", file unduhan, dan `branch_id` kiriman browser saat membuat data.
- [ ] Harga modal, laba, atau pendapatan tampil ke peran yang tidak berhak (tabel, detail, Beranda, export).
- [ ] Login dan PIN bisa dicoba tanpa batas, atau batasnya dilewati dengan format lain (`08..` / `+628..`, huruf besar).
- [ ] Admin menghapus/menonaktifkan akunnya sendiri; tidak ada lagi yang bisa masuk.
- [ ] Pengecekan izin mati diam-diam kalau satu variabel `.env` tidak ada.

## 2. Form
- [ ] **Ubah → tutup → Tambah Data → simpan**: data lama tertimpa. Buka Ubah A lalu Ubah B: rincian A terbawa ke B.
- [ ] **Buka Ubah lalu simpan tanpa mengubah apa pun**: tanggal menjadi 1970/hari ini, tarif/harga ikut master terbaru,
      slug/tautan berganti, rincian dobel, pembuat tertimpa.
- [ ] **Klik simpan kedua selagi yang pertama masih berjalan** (jeda sekitar 80 ms) → dokumen/pembayaran dobel.
- [ ] **Form basi**: A dan B membuka data yang sama, yang menyimpan belakangan menimpa tanpa peringatan; stok kembali ke
      nilai saat form dibuka; dokumen yang sudah disetujui masih bisa diubah atau barisnya dihapus.
- [ ] Hapus baris rincian langsung ke database sebelum Simpan; atau sebaliknya, baris yang dihapus tetap ditagih/dihitung.
- [ ] Id baris milik dokumen lain diterima (baris orang lain berubah atau terhapus).
- [ ] Nominal di isian yang belum di-"Tambah"-kan hilang, padahal layar menampilkan Lunas.
- [ ] Simpan gagal tanpa pesan apa pun; pesan gagal memuat SQL/stack trace; penolakan meninggalkan transaksi database terbuka.
- [ ] Id rusak, kosong, atau data terhapus di URL → harus 404, bukan 500. Relasi yang sudah terhapus membuat halaman 500.
- [ ] Nama dobel lolos dengan spasi di ujung/ganda atau beda huruf besar; nama milik data terhapus memberi error database.
- [ ] Master yang masih dipakai bisa dihapus (cek **semua** tabel pemakainya, termasuk modul baru). Master nonaktif masih
      muncul di pilihan atau diterima server. Induk melingkar (A di bawah B, B di bawah A).
- [ ] Pilih data dari transaksi ikut mengubah Master tanpa izin Master.

## 3. Angka
- [ ] `7,5` terbaca 75, `1.5` menjadi 15, `1.200` tersimpan 1. Coba titik, koma, tempel dari Excel, angka lebar.
- [ ] Minus, 0, teks, > 100%, dan angka sangat besar di harga, qty, diskon, ongkir, biaya, kuota, durasi, limit kredit.
      Qty minus di penjualan menambah stok; ongkir minus menurunkan total tanpa persetujuan.
- [ ] Total/fee/harga dari browser dipercaya server. Persentase bagi hasil tidak berjumlah 100.
- [ ] Layar 2 desimal tetapi tersimpan 3 desimal → bayar pas tetap "Sebagian". Toleransi lunas harus sama di semua tempat.
- [ ] Qty/harga berubah tetapi diskon % atau komisi tidak dihitung ulang.
- [ ] Qty dijumlah antar satuan berbeda; retur dengan satuan lain tidak dikonversi; stok pecahan tampil 0.
- [ ] Dua baris barang yang sama: masing-masing lolos cek stok, jumlahnya melebihi stok.

## 4. Status, batal, dan pembayaran
- [ ] Yang batal/ditolak/selesai masih bisa disetujui, dibayar, atau dibatalkan lagi dari tab lama atau tombol di daftar.
- [ ] Batal tidak mengembalikan semuanya: stok, sisa tagihan, kuota voucher, giro/deposit, kasbon, sesi, jurnal, turunan.
- [ ] Batal setelah retur mengembalikan uang/stok **dua kali**, atau barang pengganti tidak kembali.
- [ ] Pembayaran **menunggu persetujuan** dianggap sudah masuk: status lunas, refund, kas shift, laporan.
- [ ] Dua pembayaran untuk satu tagihan membuat hasil (paket, faktur, jurnal) terbentuk dua kali.
- [ ] Persetujuan dilewati lewat jalan pintas ("sudah diambil", draft, ubah, impor, tombol cepat di daftar).
- [ ] Dokumen sumber diubah/dibatalkan setelah turunannya dibuat; turunan masih memakai angka lama.
- [ ] Shift/periode yang sudah ditutup berubah angkanya, atau justru perlu dikoreksi tetapi tidak ada jalannya.
- [ ] Barang keluar/masuk dari gudang yang salah; batal mengembalikan ke lapis HPP yang salah.
- [ ] Mengubah master (tarif, harga, nama, opsi kirim) mengubah dokumen lama yang seharusnya tersalin.
- [ ] Voucher "batas per pelanggan" tanpa batas untuk pelanggan umum; kuota lolos saat dipakai bersamaan.

## 5. Laporan & Beranda
- [ ] **Transaksi draft, batal, ditolak, atau terhapus ikut dijumlah** (kartu ringkasan, total cetakan, grafik, badge).
- [ ] Retur dan barang pengganti tidak dihitung; pajak ikut masuk omset; deposit dihitung sebagai kas masuk.
- [ ] Laporan periode lalu memakai sisa/status **hari ini**, bukan per akhir periode.
- [ ] Filter memakai tanggal input sedangkan kolom menampilkan tanggal transaksi (atau sebaliknya).
- [ ] Layar, cetak, PDF, dan Excel memakai query berbeda. Export mengabaikan filter. Izin cetak hanya menyembunyikan tombol.
- [ ] Jurnal/data tanpa cabang hilang dari laporan. Rasio dihitung dari data yang sedang disaring.
- [ ] Data besar: PDF/Excel kehabisan memori. Uji ribuan baris; batasi atau tulis bertahap, dengan pesan yang jelas.

## 6. Teks, file, dan pencarian
- [ ] `<script>` dan `"><img src=x onerror=...>` di nama, catatan, nama file: periksa tabel (kolom closure), detail,
      **pesan konfirmasi**, tooltip/grafik, dropdown, cetakan, email, isi editor, dan data dari API/aplikasi mobile.
- [ ] Unggah `.html`, `.php`, SVG berscript, atau gambar yang diganti ekstensinya → tidak boleh tersimpan di folder publik.
- [ ] Teks berawalan `=`, `+`, `-`, `@` di export menjadi rumus Excel.
- [ ] Cari `%` dan `_` menampilkan semua data; pencarian peka huruf besar di PostgreSQL; `ilike` error di MySQL.
- [ ] Teks terpanjang yang diterima form gagal disimpan atau melebarkan halaman HP.

## 7. Waktu
- [ ] "Sampai 23:59" berakhir di 23:59:00. Batas akhir tanggal tidak ikut.
- [ ] "3 bulan terakhir" salah pada tanggal 29-31. Jam server, database, PHP, dan aplikasi lama berbeda zona.
- [ ] Jam/tanggal selesai sebelum mulai diterima. Tanggal masa depan diterima.
- [ ] Nama hari/bulan kembali ke bahasa Inggris setelah aksi AJAX/Livewire.

## 8. Impor, cron, dan server
- [ ] Impor melewati izin, batas cabang, atau validasi yang ada di form. Impor ulang membuat data dobel.
      Export lalu impor tanpa perubahan harus tidak mengubah apa pun. Nol di depan hilang (`00134` → `134`).
- [ ] Baris yang salah terlewat diam-diam, atau satu baris rusak menghentikan seluruh tarikan.
- [ ] Cron/queue tidak berjalan di server. Kalau terlewat sehari, apakah disusulkan atau hilang?
- [ ] Email/API gagal sebentar → hilang, atau layar bilang gagal padahal status sudah berubah.
- [ ] Kunci "sedang berjalan" yang gagal dibuka karena izin file dilaporkan sebagai proses lain.
- [ ] `migrate` di database kosong gagal; skema produksi berbeda dari migrasi; seeder diulang menimpa data asli.
- [ ] Data pribadi, kunci API, atau dump database ikut di repository (termasuk riwayat git).
- [ ] Nomor urut dihitung dari kode terakhir: rusak kalau kode terakhir kosong/berpola lain, dobel saat bersamaan.
