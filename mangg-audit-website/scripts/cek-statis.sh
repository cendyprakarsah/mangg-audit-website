#!/usr/bin/env bash
# Mencari lokasi yang patut dicurigai di project PHP/Laravel/JS. Hanya membaca.
# Hasilnya DUGAAN untuk dibaca, bukan daftar bug.
# Pakai: [KECUALI="folder1 folder2"] cek-statis.sh <folder project> [maks baris per pola, default 15]
# KECUALI: nama folder tambahan yang dilewati, mis. kode lama.
set -u
P="${1:?Pakai: cek-statis.sh <folder project> [maks]}"; MAX="${2:-15}"
cd "$P" || exit 1
LEWATI=(); for d in vendor node_modules .git storage dist build tests cache config .stversions ${KECUALI:-}; do LEWATI+=(--exclude-dir="$d"); done

cari() { # judul, regex, glob...
  local judul="$1" re="$2" out n; shift 2
  local inc=(); for g in "$@"; do inc+=(--include="$g"); done
  out=$(grep -rnE "${inc[@]}" --exclude='*.min.js' \
    "${LEWATI[@]}" -e "$re" . 2>/dev/null | grep -vE '^[^:]+:[0-9]+: *(//|\*|/\*|\{\{--)')
  [ -z "$out" ] && return
  n=$(printf '%s\n' "$out" | wc -l | tr -d ' ')
  printf '\n## %s (%s)\n' "$judul" "$n"
  printf '%s\n' "$out" | head -n "$MAX" | cut -c1-200
  [ "$n" -gt "$MAX" ] && echo "... $((n - MAX)) lagi"
}

echo "# Dugaan statis: $(pwd)"
cari "Sisa debug" '(^|[^A-Za-z_>:$])(dd|dump|var_dump|ray)\(|console\.log\(|(^|[^A-Za-z_])debugger;' '*.php' '*.js' '*.ts' '*.vue'
cari "Catch kosong (error tertelan)" 'catch *(\([^)]*\))? *\{ *\}' '*.php' '*.js' '*.ts' '*.vue'
cari "Query mentah berisi variabel" '(Raw|DB::(select|statement|update|delete|insert|unprepared))\( *("[^"]*\$|[^,]*\. *\$)' '*.php'
cari "Output tanpa escape" '\{!!|v-html|innerHTML *=' '*.php' '*.vue' '*.js'
cari "Semua kolom bisa diisi" 'guarded *= *\[ *\]|(create|update|fill)\( *(\$request|request\(\))->all\(' '*.php'
cari "Pesan teknis ke user (bocor SQL)" 'getMessage\(\)' '*.php'
cari "ilike (error di MySQL)" "['\" ]ilike['\" ]" '*.php'
cari "Tanggal tanpa index" 'DATE\([a-z_.]+\) *(BETWEEN|>=|<=|=)' '*.php'
cari "Properti id publik Livewire (perlu #[Locked]?)" 'public [?a-z|]* *\$([a-z_]+_)?id( |;|=)' '*.php'
cari "exec/shell/unserialize" '(^|[^A-Za-z_>:])(exec|shell_exec|system|passthru|unserialize|eval)\(' '*.php'
cari "Uang/qty sebagai float" '(->(float|double)\(|\((float|double)\) *\$)' '*.php'
cari "env() di kode aplikasi (null setelah config:cache)" '(^|[^A-Za-z_>:])env\(' '*.php'
cari "orWhere (cek kurungnya)" '(->|::)orWhere' '*.php'
cari "Ubah saldo/stok di PHP (cek lock)" '->[a-z_]*(stock|stok|qty|quantity|balance|saldo)[a-z_]* *(\+=|-=)' '*.php'
cari "input type=number (aturan: teks dengan delimiter)" 'type="number"' '*.php' '*.vue' '*.html'
cari "Catatan pekerjaan tertunda" '(TODO|FIXME|HACK)([^A-Za-z]|$)' '*.php' '*.js' '*.ts' '*.vue'
exit 0
