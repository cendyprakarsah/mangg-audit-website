# Pola bug saat membaca kode

Contoh memakai Laravel/Livewire; polanya berlaku di stack lain. Yang cocok ditulis sebagai dugaan (D1, D2, ...)
dan baru menjadi bug setelah terbukti. Yang diuji dari sisi pemakaian ada di `bug-berulang.md`.

## Data & penyimpanan
- [ ] Beberapa tulisan terkait tanpa `DB::transaction` → gagal di tengah, data separuh tersimpan.
- [ ] Email/job/API dikirim di dalam transaksi → tetap terkirim walau transaksi dibatalkan.
- [ ] Baca-hitung-tulis tanpa lock (`$x->stok -= $qty; save()`) → dua user bersamaan, satu perubahan hilang.
- [ ] Cek unik hanya di aplikasi, tanpa unique index di database.
- [ ] `update()`/`delete()` massal melewati event model/observer (riwayat, cache, jurnal tidak ikut).
- [ ] Ubah dokumen dengan hapus-lalu-buat-ulang rincian → id berubah, relasi/retur/riwayat putus.
- [ ] `return`/tolak di tengah transaksi tanpa `rollBack`; `catch (Exception)` tidak menangkap `TypeError` (pakai `\Throwable`).
- [ ] Pesan ke user memuat `$e->getMessage()`: bocor SQL dan lokasi file.
- [ ] Soft delete: data terhapus masih ikut di join/query mentah, atau relasinya null lalu error.
- [ ] `$guarded = []` atau `$request->all()` → kolom terlarang (status, harga, cabang) bisa diisi user.

## Logika
- [ ] `if ($nilai)` / `empty()` / `?:` pada angka: 0 dianggap kosong (diskon 0, harga 0, stok 0).
- [ ] `==` antar tipe berbeda; `in_array` tanpa strict; membandingkan uang/desimal dengan float.
- [ ] `orWhere` tanpa kurung → filter cabang/pemilik/status lolos.
- [ ] Batas tanggal: `<= '2026-12-31'` pada kolom datetime membuang transaksi hari terakhir. Zona waktu app vs database.
- [ ] Akhir bulan: 31 Januari + 1 bulan, tahun kabisat, pergantian tahun pada nomor dokumen.
- [ ] Status baru ditambahkan tetapi `switch`/filter/laporan lama belum mengenalnya.
- [ ] Logika yang sama disalin di beberapa tempat, lalu hanya satu yang diperbarui (form baru vs ubah, web vs API vs impor).
- [ ] `first()`/`find()` langsung dipakai tanpa cek null; `first()` tanpa urutan padahal hasilnya bisa lebih dari satu.

## Tampilan & input
- [ ] Angka dari client (total, harga, diskon) dipercaya server tanpa dihitung ulang.
- [ ] Delimiter ribuan/desimal: `1.500` terbaca 1,5; `1.500,50` terpotong; tempel dari Excel.
- [ ] Properti publik Livewire (id, harga, peran) bisa diubah dari browser: perlu `#[Locked]` atau cek ulang di server.
- [ ] Daftar Livewire tanpa `wire:key` → nilai tertukar antar baris setelah hapus/urut.
- [ ] Tombol disembunyikan di tampilan tetapi aksinya tidak dicek izinnya di server.

## Performa
- [ ] Query di dalam loop atau relasi tanpa eager load (N+1); `->get()` seluruh tabel lalu disaring di PHP.
- [ ] `DATE(kolom) BETWEEN ...` atau `CAST(id ...)` di join tidak bisa memakai index.
- [ ] Kolom filter/join tabel besar tanpa index; pencarian `%kata%` di tabel besar.
- [ ] Cache tidak dibersihkan setelah data berubah, atau key-nya tidak memuat cabang/user (data bocor antar user).

## Integrasi & proses latar
- [ ] Job diulang otomatis → hasilnya dobel (tidak idempoten).
- [ ] API pihak luar timeout/gagal: status lokal harus jelas, bisa dicoba lagi, tidak menggantung.
- [ ] Webhook: tanda tangan diverifikasi, kiriman dobel dan urutan terbalik tertangani, nominal dicocokkan dengan pesanan.
- [ ] `env()` dipanggil di luar file config → null setelah `config:cache`.
