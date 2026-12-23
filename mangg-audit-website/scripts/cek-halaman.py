#!/usr/bin/env python3
"""Periksa website publik: tautan putus, aset hilang, judul, deskripsi, h1, alt.

Hanya GET, tanpa login, tanpa mengirim form, berjeda, satu host. Hanya untuk website milik user/berizin.
Pakai: cek-halaman.py <url> [--maks 50] [--jeda 0.3]
Tautan ke website lain hanya didaftar, tidak dibuka. Isi yang dibuat JavaScript tidak terlihat: cek di browser.
"""
import argparse, re, sys, time, urllib.error, urllib.request
from collections import defaultdict, deque
from html.parser import HTMLParser
from urllib.parse import quote, urldefrag, urljoin, urlsplit

# GET yang mungkin mengubah data atau sesi tidak dibuka.
HINDARI = re.compile(r"logout|keluar|delete|hapus|destroy|remove|unsubscribe|cancel|batal|approve|add-to-cart", re.I)


class Halaman(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tautan, self.aset, self.masalah = [], [], []
        self.judul, self.desk, self.h1, self.lang, self.viewport = "", "", 0, "", False
        self._judul = False
        self._svg = 0

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "svg":
            self._svg += 1
        elif tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "title" and not self._svg:
            self._judul = True
        elif tag == "h1":
            self.h1 += 1
        elif tag == "meta" and a.get("name", "").lower() == "description":
            self.desk = a.get("content", "").strip()
        elif tag == "meta" and a.get("name", "").lower() == "viewport":
            self.viewport = True
        elif tag == "a":
            href = a.get("href", "").strip()
            if href in ("", "#"):
                self.masalah.append('tautan kosong/"#"')
            else:
                self.tautan.append(href)
        elif tag == "img" and "alt" not in a:
            self.masalah.append("gambar tanpa alt: " + a.get("src", "")[:80])
        if tag in ("img", "script", "source", "iframe") and a.get("src"):
            self.aset.append(a["src"])
        if tag == "link" and re.search(r"stylesheet|icon", a.get("rel", ""), re.I) and a.get("href"):
            self.aset.append(a["href"])

    def handle_endtag(self, tag):
        if tag == "svg":
            self._svg = max(0, self._svg - 1)
        elif tag == "title":
            self._judul = False

    def handle_data(self, data):
        if self._judul:
            self.judul += data


def ambil(url):
    """(status, url akhir, tipe isi, isi HTML)"""
    aman = quote(url, safe=":/?#[]@!$&'()*+,;=%~")
    req = urllib.request.Request(aman, headers={"User-Agent": "Mozilla/5.0 (cek-halaman)"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            tipe = r.headers.get("Content-Type", "")
            isi = r.read(3_000_000).decode("utf-8", "replace") if "html" in tipe else ""
            return r.status, r.geturl(), tipe, isi
    except urllib.error.HTTPError as e:
        return e.code, url, "", ""
    except Exception as e:
        return "GAGAL: %s" % e, url, "", ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--maks", type=int, default=50, help="maksimal halaman")
    ap.add_argument("--jeda", type=float, default=0.3, help="detik antar request")
    o = ap.parse_args()
    if urlsplit(o.url).scheme not in ("http", "https"):
        sys.exit("URL harus diawali http:// atau https://")

    status, awal, _, _ = ambil(o.url)
    if status != 200:
        sys.exit("Halaman awal tidak bisa dibuka: %s" % status)
    host = urlsplit(awal).netloc
    antre, dilihat, asal = deque([awal]), {awal}, defaultdict(set)
    aset, luar, dilewati, masalah, rusak = set(), set(), set(), [], []
    judul, desk, n = defaultdict(list), defaultdict(list), 0

    while antre and n < o.maks:
        url = antre.popleft()
        n += 1
        time.sleep(o.jeda)
        status, akhir, tipe, isi = ambil(url)
        if status != 200:
            rusak.append((status, url))
            continue
        if "html" not in tipe or urlsplit(akhir).netloc != host:
            continue
        h = Halaman()
        h.feed(isi)
        t = " ".join(h.judul.split())
        judul[t].append(url)
        desk[h.desk].append(url)
        cek = [(not t, "tanpa judul"), (not h.desk, "tanpa deskripsi"), (h.h1 != 1, "jumlah h1 = %d" % h.h1),
               (not h.lang, "html tanpa lang"), (not h.viewport, "tanpa viewport (tampilan HP)")]
        masalah += [(url, m) for salah, m in cek if salah] + [(url, m) for m in sorted(set(h.masalah))]
        for daftar, jenis in ((h.tautan, "a"), (h.aset, "aset")):
            for x in daftar:
                try:
                    u = urldefrag(urljoin(akhir, x.strip()))[0]
                    p = urlsplit(u)
                except ValueError:
                    masalah.append((url, "alamat tidak valid: " + x[:80]))
                    continue
                if p.scheme not in ("http", "https"):
                    continue
                if akhir.startswith("https:") and p.scheme == "http" and jenis == "aset":
                    masalah.append((url, "aset http di halaman https: " + u))
                if p.netloc != host:
                    luar.add(u)
                    continue
                asal[u].add(url)
                if HINDARI.search(p.path + "?" + p.query):
                    dilewati.add(u)
                elif jenis == "aset":
                    aset.add(u)
                elif u not in dilihat:
                    dilihat.add(u)
                    antre.append(u)

    for u in sorted(aset - dilihat):
        time.sleep(o.jeda)
        status = ambil(u)[0]
        if status != 200:
            rusak.append((status, u))

    print("# %s: %d halaman, %d aset diperiksa" % (awal, n, len(aset)))
    if antre:
        print("BELUM LENGKAP: %d halaman belum dibuka (naikkan --maks)" % len(antre))
    print("\n## Rusak (%d)" % len(rusak))
    for s, u in rusak:
        print("- %s %s <- %s" % (s, u, ", ".join(sorted(asal[u])[:3])))
    print("\n## Masalah halaman (%d)" % len(masalah))
    for u, m in masalah:
        print("- %s: %s" % (u, m))
    for nama, d in (("Judul", judul), ("Deskripsi", desk)):
        for isi, us in d.items():
            if isi and len(us) > 1:
                print("- %s sama di %d halaman: %s" % (nama, len(us), isi[:80]))
    for nama, d in (("Dilewati demi aman", dilewati), ("Tautan/aset luar, tidak dibuka", luar)):
        if d:
            print("\n## %s (%d)" % (nama, len(d)))
            print("\n".join("- " + u for u in sorted(d)[:30]))


if __name__ == "__main__":
    main()
