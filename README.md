# mangg-audit-website

Skill [Claude Code](https://claude.com/claude-code) untuk **audit & testing website dan aplikasi web**: mencari error,
bug, salah hitung, alur yang bocor, celah hak akses, dan laporan yang tidak cocok, dengan bukti test dan dokumen temuan.
Dulu bernama `dit-tolongin-dit`.

Cocok untuk aplikasi bisnis (ERP, kasir/POS, koperasi, inventori, toko online, booking) dan website publik.
Contoh kode memakai Laravel/PHPUnit, polanya berlaku di stack lain. Bahasa kerja: Indonesia.

## Cara kerja singkat

1. Tentukan cakupan: satu grup menu, seluruh aplikasi, satu fokus (mis. perhitungan), atau website publik.
2. Untuk aplikasi, Claude mencari `docs/TEMPLATE_TESTING.md` di project.
   - Ada → diikuti (aturan khusus project mengalahkan skill).
   - Belum ada → Claude mengenali project lalu membuatkannya, dan menunggu persetujuan Anda.
3. Per grup menu: baca kode → rencana uji → hitung manual → test alur → kasus tepi & bug berulang → hak akses →
   halaman & cetakan → laporan silang → catat temuan → **lapor lalu berhenti**.
4. Perbaikan hanya dikerjakan setelah Anda memerintahkan atau memilih opsi keputusan (`K-xx`).

Produksi hanya dibaca. Uji yang menulis data atau mengirim payload hanya di lokal/staging, dan hanya untuk aplikasi milik
sendiri atau yang ada izinnya.

## Pasang

```bash
git clone https://github.com/cendyprakarsah/mangg-audit-website.git
mkdir -p ~/.claude/skills
ln -s "$PWD/mangg-audit-website/mangg-audit-website" ~/.claude/skills/mangg-audit-website
```

Hanya untuk satu project: salin folder `mangg-audit-website/` ke `.claude/skills/` di project itu.

**Sudah memasang versi lama?** Folder skill berganti nama. Setelah `git pull`, hapus symlink
`~/.claude/skills/dit-tolongin-dit` lalu jalankan `ln -s` di atas.

## Pakai

- `/mangg-audit-website testing grup Penjualan putaran 1`
- "Audit website ini"
- "Cek perhitungan diskon dan pajak di Penjualan"
- "Buatkan template testing untuk project ini"
- "Perbaiki S12–S14, K-S1 pilih a"

## Isi `mangg-audit-website/`

| File | Isi |
|---|---|
| `SKILL.md` | Cakupan, aturan kerja, alur satu putaran, bentuk laporan |
| `references/bug-berulang.md` | Bug yang terbukti berulang di banyak aplikasi, dicoba di setiap grup |
| `references/cari-error.md` | Log, job gagal, semua halaman, console/network, menelusuri sebab |
| `references/pola-bug.md` | Pola bug saat membaca kode |
| `references/perhitungan.md` | Peta rumus, diskon, pajak, pembulatan, HPP, angka uji |
| `references/alur.md` | Perpindahan status, jalur mundur/sebagian/terputus/bersamaan |
| `references/metode-lanjutan.md` | Uji acak, layar vs server, urutan aksi acak, kiriman diubah, data asli |
| `references/web-keamanan.md` | Keamanan, performa, website publik, tampilan HP |
| `references/checklist.md` | Invarian per domain, kasus tepi, jebakan PostgreSQL/MySQL, laporan silang |
| `references/template-*.md` | Kerangka template project, rencana uji, dokumen temuan, dan test |
| `scripts/cek-statis.sh` | Daftar lokasi mencurigakan di kode (hanya membaca) |
| `scripts/cek-halaman.py` | Tautan putus, aset hilang, judul/deskripsi (GET saja, tanpa login) |

## Lisensi

MIT, lihat `LICENSE`.
