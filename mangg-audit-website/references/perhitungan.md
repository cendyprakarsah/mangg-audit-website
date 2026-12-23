# Audit perhitungan

Hitung angka harapan sendiri **sebelum** menjalankan aplikasi, dari aturan bisnis, bukan dari rumus di kode.
Kalau aturannya tidak tertulis (urutan diskon, cara membulatkan), tanyakan sebagai K-xx.

## 1. Peta rumus
Untuk tiap angka di layar, cari semua tempat yang menghitungnya. Lebih dari satu rumus = calon selisih.

| Angka | Rumus menurut bisnis | Dihitung di (JS / server / query / cetakan) | Disimpan di | Pembulatan |
|---|---|---|---|---|

## 2. Yang diuji
- [ ] Qty x harga: qty desimal, konversi satuan (dus → pcs dan sebaliknya), harga per satuan yang tepat.
- [ ] Diskon: persen, nominal, bertingkat (10% + 5% = 14,5%, bukan 15%), per baris dan per nota, diskon > harga.
- [ ] Urutan: diskon sebelum/sesudah pajak, ongkir/biaya kena pajak atau tidak.
- [ ] Pajak eksklusif, inklusif, dan bebas pajak dalam satu nota. Tarif diambil sesuai aturan pada tanggal transaksi;
      ubah tarif di pengaturan tidak mengubah nota lama.
- [ ] Pembulatan per baris vs per total, dan ke mana selisihnya dicatat.
- [ ] Bagi rata (diskon nota/ongkir ke baris): jumlah bagian harus tepat sama dengan nilai asal.
- [ ] Pembayaran: sebagian, lebih bayar, kembalian, beberapa metode, uang muka, biaya admin, denda.
- [ ] Retur sebagian: nilai proporsional termasuk diskon dan pajak; beberapa retur berturut-turut tidak melebihi nota.
- [ ] HPP average/FIFO, termasuk retur, batal, dan transaksi bertanggal mundur.
- [ ] Persentase, rata-rata, margin, pertumbuhan: pembagi 0, rata-rata tertimbang vs rata-rata dari rata-rata,
      margin (laba/jual) vs markup (laba/modal).
- [ ] Total laporan = jumlah seluruh data, bukan hanya halaman yang tampil. Join tidak menggandakan baris saat `SUM`.
- [ ] Uang disimpan sebagai desimal/integer, bukan float.

## 3. Contoh angka yang mudah menangkap bug
Angka bulat seperti 100.000 menyembunyikan bug pembulatan. Pakai:

| Kasus | Hitungan | Harapan |
|---|---|---|
| Diskon + pajak eksklusif 11% | 3 x 33.333 = 99.999; diskon 10% → 89.999,10; pajak 9.899,901 | 99.899,001 sebelum dibulatkan |
| Pajak inklusif 11% dari 100.000 | 100.000 / 1,11 | DPP 90.090,09 dan pajak 9.909,91 (bukan 11.000) |
| Bulat per baris vs total | 3 baris @ 10.005, pajak 11% | per baris 1.101 x 3 = 3.303; dari total 3.302 |
| Bagi rata 10.000 ke 3 baris sama | 3.333 x 3 = 9.999 | sisa 1 wajib masuk ke satu baris |
| HPP: beli 10 @1.000 lalu 10 @1.200, jual 15 | FIFO 10.000 + 6.000; average 15 x 1.100 | FIFO 16.000; average 16.500 |

## 4. Cara membuktikan
1. Satu skenario kecil yang bisa dihitung tangan, dicatat langkah demi langkah di rencana.
2. Bandingkan hasil di: form saat mengetik → tersimpan di database → detail → cetakan/PDF/Excel → laporan → jurnal.
3. Ubah lalu simpan tanpa perubahan apa pun: semua angka harus tetap.
4. Balikkan (batal/retur penuh): semua saldo kembali persis seperti awal.
5. Uji acak: puluhan kombinasi qty/harga/diskon/pajak dibandingkan dengan rumus pembanding yang ditulis terpisah di test.
   Catat seed-nya supaya bisa diulang.
6. Hitung ulang data yang sudah ada (salinan database, `SELECT` saja): berapa dokumen yang total tersimpannya berbeda
   dari jumlah rinciannya, sejak tanggal berapa, dan berapa total selisihnya.
