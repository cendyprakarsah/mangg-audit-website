---
name: mangg-audit-website
description: Audit mendalam website & aplikasi web (error, bug, perhitungan, alur, hak akses, keamanan, performa, tampilan, laporan) per grup menu atau seluruh situs, dengan bukti dan dokumen temuan. Pakai saat user minta "audit website", "testing grup X", "audit menu X", "uji modul X putaran N", "cari bug/error di X", "cek perhitungan X", "cek alur X", atau "mangg-audit-website". Use for structured QA/audit rounds of a web app, module or public website, not for quick checks of a small change.
---

# Mangg Audit Website — audit & testing website

Cara kerja audit bertahap untuk aplikasi bisnis (ERP, kasir, koperasi, inventori, dsb.) dan aplikasi web lain.
Tujuannya menemukan bug dengan bukti test, melaporkannya rapi, lalu memperbaiki hanya yang diputuskan user.

## 0. Mulai dari sini

Tentukan cakupan dari permintaan user. Kalau tidak jelas, pilih yang paling sempit yang menjawabnya dan sebutkan.

| Permintaan | Yang dikerjakan |
|---|---|
| Audit grup/menu/modul | Alur penuh bagian 2 |
| Audit seluruh aplikasi | Pemetaan dulu: daftar menu, risiko, `cari-error.md`, `cek-statis.sh`. Usulkan urutan grup (uang/stok/data pribadi dulu), lalu satu grup per giliran |
| Fokus: error / perhitungan / alur / keamanan / performa | Langkah 0-1, berkas fokus itu saja, lalu 9-10. Sebutkan yang tidak diperiksa |
| Website publik (company profile, landing page) | `web-keamanan.md` bagian 3-4, `cek-halaman.py`, alur form/kontak. Tanpa jurnal/stok, tanpa template project; temuan cukup di laporan kecuali user minta dokumen |

Untuk audit aplikasi:

1. Cari template khusus project: `docs/TEMPLATE_TESTING.md` (atau nama serupa yang disebut `CLAUDE.md`/`AGENTS.md`).
   - **Ada** → baca seluruhnya dan ikuti. Template project **mengalahkan** skill ini bila berbeda
     (database test, perintah test, invarian, peta grup menu, prefix temuan, helper test).
   - **Belum ada** → kenali project dulu (framework, database produksi, cara menjalankan test, daftar menu/route,
     modul yang menyentuh uang/stok/data sensitif, helper test yang sudah ada), lalu buat
     `docs/TEMPLATE_TESTING.md` dari `references/template-project.md`. **Tunjukkan ke user dan tunggu persetujuan**
     sebelum mulai menguji.
2. Baca dokumen audit sebelumnya untuk grup itu (mis. `docs/audit-bug-<grup>.md`) dan backlog kalau ada.
   Putaran baru melanjutkan nomor temuan (S12, bukan mulai dari S1).
3. Ikuti bahasa user dan pakai istilah menu sesuai yang tampil di aplikasi.

## 1. Aturan kerja

1. **Langkah 0–10 = uji, catat, lapor, lalu BERHENTI.** Jangan mengubah kode aplikasi selama pengujian.
   Perbaikan (langkah 11+) hanya setelah user memerintahkan atau memilih opsi.
2. **Aturan bisnis diputuskan user.** Tulis sebagai keputusan `K-<prefix><n>` dengan opsi (a)/(b)/(c), dampak
   tiap opsi, dan rekomendasi. Jangan memilih sendiri.
3. **Setiap bug punya bukti test** yang bisa dijalankan ulang. Setiap bug yang diperbaiki punya test regresi yang
   namanya memuat ID temuan, mis. `test_s12_mutasi_fifo_tidak_mengubah_nilai_stok`.
4. **Uji di database yang sama jenisnya dengan produksi** (mis. PostgreSQL/MySQL), bukan cukup SQLite in-memory.
   Hasil yang berbeda antara keduanya hampir selalu berarti bug khusus database.
5. **Database test harus unik dan bukan database aplikasi.** Test yang me-refresh database menghapus isinya.
   Bisa ada sesi lain yang berjalan bersamaan.
6. **Repo bisa dipakai beberapa sesi/agen sekaligus.** Jangan ikut meng-commit perubahan orang lain. Kalau perlu,
   uji di git worktree terpisah yang hanya berisi perubahan sendiri. Commit/push hanya kalau user meminta.
7. **Kesalahan yang menyangkut uang, stok, jurnal, atau kebocoran data wajib dilaporkan** walau kecil
   (selisih pembulatan, akun salah, tanggal salah, data cabang lain terlihat).
8. **Produksi hanya dibaca.** Uji yang menulis data, mengirim payload, atau membebani server hanya di lokal/staging.
   Email, pembayaran, dan API pihak luar dipalsukan (fake/sandbox). Jangan menyalin rahasia atau data pribadi ke dokumen.
9. **Dugaan bukan bug.** Hasil grep, skrip, dan baca kode berstatus dugaan sampai terbukti. Yang tidak bisa dibuktikan
   ditulis "Belum terbukti"; yang tidak sempat diperiksa ditulis "Belum diperiksa", bukan dianggap aman.
10. Ikuti aturan coding project (mis. `.agents/rules/`, `CONTRIBUTING.md`) saat memperbaiki.
11. **Uji bertingkat sesuai besar perubahan, jangan selalu full suite.** Full suite bisa makan puluhan menit dan
   user ingin hasil cepat.
   - Perbaikan kecil/lokal (satu form, satu laporan, satu fungsi, urutan kolom, teks): cukup test grup itu + test
     baru + test modul lain yang memanggil kode yang diubah. Setelah lulus boleh langsung commit/push kalau diminta.
   - Full suite hanya kalau: perbaikan lintas banyak modul atau app-wide (helper global, middleware, provider,
     konfigurasi, upgrade paket), sebelum deploy ke produksi, atau user memintanya. Jalankan di latar belakang dan
     laporkan hasil uji terarah lebih dulu.

## 2. Alur satu putaran (per grup menu)

| Langkah | Isi | Hasil |
|---|---|---|
| 0. Persiapan | Baca template project, audit grup sebelumnya, backlog, `git log` grup itu. Siapkan database test unik. Jalankan test grup yang ada sebagai **baseline**. Kalau ada salinan data asli, jalankan pemeriksaan baseline (`references/metode-lanjutan.md` bagian 6). Ambil error yang sudah ada dari log dan job gagal (`references/cari-error.md`). | Baseline lulus/gagal |
| 1. Baca kode | Controller/komponen, form, service/repository, model, job, dan semua pemanggilnya. Jalankan `scripts/cek-statis.sh` dan cocokkan dengan `references/pola-bug.md`. Buat tabel perpindahan status (`references/alur.md`) dan peta rumus (`references/perhitungan.md`). Tulis **dugaan** D1, D2, ... (dengan `file:baris`) yang wajib dibuktikan. | Daftar dugaan |
| 2. Rencana uji | Tulis `docs/rencana-uji-<grup>-putaran-<n>.md` dari `references/template-dokumen.md`. Tunjukkan ke user kalau cakupannya besar atau ada yang perlu ditanyakan. | Rencana |
| 3. Hitung manual | Hitung angka harapan **sebelum** menjalankan aplikasi (total, diskon, pajak, HPP, saldo, sisa piutang). Pakai angka yang tidak bulat (`references/perhitungan.md`). | Angka harapan |
| 4. Test alur | Jalankan alur lewat kode asli aplikasi (form/komponen/service), **bukan** insert langsung ke tabel. Setelah **setiap langkah** jalankan pemeriksa invarian. Uji juga jalur mundur, sebagian, terputus, dan bersamaan (`references/alur.md`). | Test alur |
| 5. Kasus tepi | Validasi, batal di tiap status, tanggal mundur/periode tertutup, dobel submit, batas angka, data kosong (`references/checklist.md`), lalu **semua** `references/bug-berulang.md` yang relevan. Untuk uang/stok pakai `references/metode-lanjutan.md` (uji acak, layar vs server, urutan acak, kiriman diubah, bersamaan). | Test kasus tepi |
| 6. Hak akses & keamanan | Tiap peran: menu sesuai izin, URL langsung ditolak (bukan error 500), aksi tanpa izin ditolak, data cabang/pemilik lain tidak bocor. Coba semua di `references/bug-berulang.md` bagian 1, lalu `references/web-keamanan.md` bagian 1. | Test akses |
| 7. Halaman & cetakan | Semua halaman grup terbuka tanpa error; cetak/PDF/Excel jalan dan **angkanya sama dengan layar**. Cek console, network, dan lebar HP (`references/cari-error.md` bagian 3, `references/web-keamanan.md` bagian 4). | Smoke test |
| 8. Laporan silang | Angka yang sama muncul identik di semua laporan terkait. | Test konsistensi |
| 9. Catat temuan | Tulis di `docs/audit-bug-<grup>.md`: bug + bukti test, keputusan K-xx, yang sudah terbukti benar, sisa uji manual. Test pembukti bug diberi grup `temuan` supaya suite tidak merah. | Dokumen temuan |
| 10. Lapor | Ringkas: jumlah bug per tingkat, ada/tidak bug uang/stok/jurnal, daftar keputusan beserta opsinya. **Berhenti, tunggu perintah.** | |
| 11. Perbaiki | Sesuai keputusan. Pindahkan test pembukti dari grup `temuan` ke test biasa yang mengunci perilaku baru. | |
| 12. Regresi | Test grup + test grup lain yang memakai kode yang diubah, di database produksi. Full suite hanya sesuai aturan kerja 11 (perubahan besar/app-wide, sebelum deploy, atau diminta). Bandingkan dengan kegagalan bawaan lama supaya tidak dikira regresi. | Angka lulus/gagal |
| 13. Putaran lanjutan | Kalau perbaikan menyentuh banyak tempat, ulangi langkah 4–8 untuk bug turunan. | |
| 14. Tutup | Perbarui dokumen temuan, backlog, dan tabel status/log putaran di template project. Commit kalau diminta. | |

**Tingkat bug:** **Kritis** (uang/stok/jurnal salah tanpa disadari, data bocor, celah keamanan) ·
**Tinggi** (alur penting salah atau bisa dilewati, mis. persetujuan dilompati) ·
**Sedang** (salah di kasus tertentu, ada jalan keluar) · **Rendah** (tampilan, pesan, kenyamanan).

## 3. Lapisan pengujian

1. **Alur ujung ke ujung** lewat menu sebenarnya (mis. stok masuk lewat Penerimaan Barang, bukan insert tabel stok).
   Pakai ulang helper/fixture test yang sudah ada.
2. **Skenario hitungan manual** — angka harapan ditulis sendiri, bukan disalin dari output aplikasi.
3. **Pemeriksa invarian setelah setiap langkah.** Kumpulkan temuan ke array lalu assert sekali di akhir, supaya
   satu test menghasilkan daftar selisih yang lengkap.
4. **Variasi konfigurasi penting** lewat data provider (mis. metode stok average/FIFO, pajak inklusif/eksklusif).
5. **Kasus tepi & validasi** (`references/checklist.md`).
6. **Hak akses per peran.**
7. **Khusus database produksi** (`references/checklist.md` bagian database).
8. **Smoke semua halaman + cetak/export.**
9. **Konsistensi antar laporan.** Kalau ada fitur "hitung/jurnal ulang", hasilnya harus identik dengan semula.
10. **Data besar & performa** — ribuan baris; datatable, laporan, export tidak timeout dan tidak N+1 (hitung query).
11. **Uji manual oleh user** untuk yang tidak bisa diotomatisasi (printer fisik, scanner/kamera, tablet/HP, tampilan).
    Tulis sebagai checklist "Sisa uji manual".

## 4. Bentuk laporan ke user (langkah 10)

- Satu kalimat hasil utama dulu (mis. "Grup Stok: 3 bug, 0 bug jurnal, 1 keputusan.").
- Tabel bug: ID · tingkat · apa yang salah · dampak · status.
- Keputusan K-xx: pertanyaan, opsi (a)/(b) beserta dampaknya, rekomendasi.
- Angka test: baseline, test baru (berapa merah sebelum perbaikan), test terkait; full suite (kalau dijalankan) dibanding kegagalan bawaan.
- Cakupan: yang sudah diperiksa, yang belum, dan dugaan yang belum terbukti.
- Sisa uji manual.
- Lalu berhenti.

## 5. Contoh perintah user

- "Testing grup Stok putaran 2" → langkah 0–10, lalu berhenti dan lapor.
- "Audit website ini" → tentukan cakupan (bagian 0); aplikasi dimulai dari pemetaan, website publik langsung diperiksa.
- "Cek perhitungan diskon di Penjualan" → fokus `references/perhitungan.md`, lalu lapor.
- "Perbaiki S12–S14, K-S1 pilih a" → langkah 11–12, lalu perbarui dokumen.
- "Testing semua grup" → satu grup per giliran sesuai urutan di template project; lapor per grup.
- "Buatkan template testing untuk project ini" → langkah 0.1 (buat `docs/TEMPLATE_TESTING.md`), lalu tunggu persetujuan.

## Berkas pendukung

Baca hanya yang dibutuhkan langkah itu. Path relatif terhadap folder skill ini.

- `references/cari-error.md` — log, job gagal, smoke semua halaman, console/network, menelusuri sebab.
- `references/pola-bug.md` — pola bug yang dicari saat membaca kode.
- `references/bug-berulang.md` — bug yang terbukti berulang di banyak aplikasi; dicoba di setiap grup.
- `references/metode-lanjutan.md` — uji acak, layar vs server, urutan aksi acak, kiriman diubah, bersamaan, data asli, urutan putaran.
- `references/perhitungan.md` — peta rumus, diskon/pajak/pembulatan/HPP, angka uji, cara membuktikan.
- `references/alur.md` — perpindahan status, jalur mundur/sebagian/terputus/bersamaan, alur toko dan akun.
- `references/web-keamanan.md` — keamanan, performa, website publik, tampilan HP, aksesibilitas.
- `scripts/cek-statis.sh <folder project>` — daftar lokasi mencurigakan (hanya membaca).
- `scripts/cek-halaman.py <url>` — tautan putus, aset hilang, judul/deskripsi (GET saja, tanpa login).
- `references/template-project.md` — kerangka `docs/TEMPLATE_TESTING.md` untuk project baru.
- `references/template-dokumen.md` — template rencana uji & dokumen temuan.
- `references/checklist.md` — contoh invarian per domain, kasus tepi umum, jebakan PostgreSQL/MySQL, laporan silang.
- `references/template-test.md` — kerangka test alur & test pembukti bug (contoh PHPUnit/Laravel, mudah diadaptasi).
