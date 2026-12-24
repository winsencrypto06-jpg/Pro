# Menguji CPU Turbo V1.3

Gunakan hanya untuk proyek pribadi yang tepercaya. Semua perintah di bawah berhenti pada preview atau verifikasi. Perintah produksi memerlukan penilaian dan persetujuan terpisah. Lihat [hasil](HASIL-V1.3.md), [status 20 poin](STATUS.md) dan [operasi dasar](OPERASI.md).

## Mulai dari hasil yang sudah ada

Buka `previews/Tinjau-Render-V13.html` secara lokal di browser yang mendukung H.264. Pilih klip dan gunakan penggeser saat video dijeda. Angka di panel berasal dari perbandingan PNG sebelum encoding. Untuk meninjau perubahan kamera yang diusulkan, buka `previews/Tinjau-Kamera-V13.html`. Keduanya bekerja tanpa jaringan.

Dari direktori yang memuat turbo.py, verifikasi checksum dan jalankan pemeriksa bukti. Gunakan Python 3.12, dependensi requirements.txt dan FFmpeg dengan ffprobe. Pemeriksa membaca hash setiap PNG di dua manifest, urutan timeline, hasil perbandingan tersimpan, checksum MP4, PTS dan laporan QC. Ia tidak menggambar frame atau memerlukan instalasi kit. Untuk menghitung ulang selisih piksel, gunakan PNG dari kedua render.

```bash
sha256sum --check --quiet SHA256SUMS
python -B verify13.py
python -B turbo.py selftest
```

## Browser terpisah

Ikuti [pemasangan](INSTALLATION_GUIDE.md) hingga penyiapan salinan dev dan npm ci. Tentukan lokasi browser asli saat memasang Chromium. Contoh ini dijalankan dari direktori add-on pada Linux x86-64. Kit asli dan salinan browser awal harus tetap utuh. Biarkan direktori CPU baru belum ada.

```bash
ROOT=$(realpath ../private-lab/dev)
FILM="$ROOT/templates/film_example/film.json"
STOCK=$(realpath -m ../browser)
BARU=$(realpath -m ../cpu-v13)
(cd "$ROOT/templates/threejs_film" && PLAYWRIGHT_BROWSERS_PATH="$STOCK" npx --no-install playwright install chromium --only-shell)
python -B driver/install.py "$STOCK" "$BARU" --preview13
```

Gunakan Chromium 131.0.6778.33 build 1148 dan Playwright 1.49.1 yang dipatok di kit. Setelah pemasangan, jalankan hanya konten lokal dan tepercaya di lingkungan terisolasi. Jangan gunakan browser ini untuk akses web, akun atau aset eksternal. Pemasang menolak sumber yang tidak cocok dan tujuan yang sudah ada. Tanda `--preview13` memilih driver baru secara eksplisit. Tanpa tanda tersebut pemasang tetap memilih LLVM versi terdahulu.

## Waktu dari proses baru sampai MP4 selesai

Setiap jalur memakai proses, direktori input sementara dan keluaran sendiri. Acuan menjalankan render_gpu.mjs asli dengan SwiftShader Subzero. Kandidat memakai satu worker dan driver LLVM V1.3. Untuk opsi `--shm`, sediakan minimal 2 GiB ruang bebas di /dev/shm per worker. Jika tidak cukup, hilangkan opsi ini sebelum memulai seluruh rangkaian dan ukur ulang. Jangan menggunakan ulang direktori kerja dari percobaan lain.

```bash
PAIR=(--root "$ROOT" --film "$FILM" --stock "$STOCK" --turbo "$BARU" --shm)
python -B coldbench.py "${PAIR[@]}" --work ../uji13-12 --frames 12 --width 1080
python -B coldbench.py "${PAIR[@]}" --work ../uji13-60 --frames 60 --width 1080 --reverse
python -B coldbench.py "${PAIR[@]}" --work ../uji13-540 --frames 60 --width 540 --reverse
```

Periksa summary.json, pair-1/proof.json, diff/comparison.json, stock dan turbo. Ulangi dengan `--pairs 3` di direktori baru untuk memperoleh median tiga pasangan dengan urutan bergantian. Opsi `--reverse` memulai dari Turbo. Tanpa opsi tersebut acuan dijalankan dahulu. Tool memerlukan POSIX dan hard link. Jumlah frame genap 2–480, selalu lebih pendek dari episode, seed 8371, 60 fps. Jangan jalankan beban lain saat mengukur.

Waktu tidak mencakup instalasi, pembangunan driver, pemeriksaan pasangan dan QA editorial. Script mengambil informasi /proc dan cgroup bila tersedia di host ini. host.json hanya untuk konteks kondisi VM, tanpa penyesuaian waktu. Pengukuran terdahulu sebelum penambahan pencatat ini tidak memiliki file host.json.

## Preview 8 detik dan QC

Jalankan setelah sampel cocok, dengan proyek sumber lebih panjang dari delapan detik. Menjalankan kembali perintah ini membutuhkan dua render preview. Nilai kode keluar 1 dari quality-check harus ditelusuri dalam results.json dan log setiap pemeriksa. Pada demo asli ada kegagalan editorial yang diketahui. Jangan mengubah batas pemeriksaan.

```bash
BASE=(--root "$ROOT" --film "$FILM" --width 540 --frames 480 --seed 8371)
PLAYWRIGHT_BROWSERS_PATH="$STOCK" python -B baseline.py "${BASE[@]}" --work ../acuan13
export PLAYWRIGHT_BROWSERS_PATH="$BARU"
TURBO=("${BASE[@]}" --work ../preview13 --shm)
python -B turbo.py render-preview "${TURBO[@]}" --single
python -B turbo.py quality-check "${TURBO[@]}" --reference ../acuan13/baseline
```

Lihat `../preview13/runs/*/qa-*/results.json`. Periksa automatic, visual_equivalence, voice_present, rick dan hasil checker bawaan. Film demo tidak memiliki VO asli. Sinkronisasi suara dan bibir belum bisa dinilai. Jangan menganggap kecocokan gambar sebagai izin produksi.

## Melanjutkan preview

```bash
python -B turbo.py resume "${TURBO[@]}"
python -B turbo.py pack "${TURBO[@]}" --archive ../simpan13.zip
sha256sum ../simpan13.zip
```

Cocokkan SHA-256 dengan sumber tepercaya. Masukkan hash hasil pemeriksaan ke variabel HASH_TERVERIFIKASI. Untuk ZIP checkpoint yang disediakan terpisah, gunakan jalur file tersebut dan pasangan parameter yang sesuai. Preview 540 memakai 480 frame. Full HD memakai 60 frame. Keduanya memakai `--shm`. Folder pemulihan harus baru.

```bash
python -B turbo.py unpack "${BASE[@]}" --work ../pulih13 --shm --archive ../simpan13.zip --sha256 "$HASH_TERVERIFIKASI"
python -B turbo.py resume "${BASE[@]}" --work ../pulih13 --shm
```

Sumber proyek, perangkat lunak dan font harus cocok. Pada CPU, font, driver atau OS yang berbeda, pisahkan folder dan buat pembanding baru. Checkpoint tidak membawa hak persetujuan. Ulangi QC setelah transfer. Untuk kembali ke jalur bawaan, pilih `PLAYWRIGHT_BROWSERS_PATH="$STOCK"` dan direktori kerja terpisah. Jalur GPU kit asli tetap tersedia melalui dokumentasi kit.

## Usulan kamera terpisah

```bash
python -B composition13.py --root "$ROOT" --output ../usulan13
PLAYWRIGHT_BROWSERS_PATH="$BARU" node "$ROOT/tools/frame_checks/check.mjs" "$(realpath ../usulan13/film.json)" --software --frames 0-239
```

Skrip hanya menerima demo yang diverifikasi. Laporan rencana pertama milik usulan sebelumnya. Rencana kedua diperiksa ulang dan hanya diterbitkan bila 42 pemeriksaan lulus. Rentang checker memakai angka pada rencana 30 Hz, sedangkan video menggunakan 60 fps. Hasil resmi mencatat jumlah titik yang benar-benar dipindai. Tinjau posisi teks dan karakter sebelum menyetujui perubahan kamera mana pun.

## Uji filter mandiri

```bash
SRC=driver/preview13/test_quad.cpp
TMP=$(mktemp -d)
g++ -std=c++17 -O2 -ffp-contract=off "$SRC" -o "$TMP/quad"
"$TMP/quad"
g++ -std=c++17 -Os -ffp-contract=off -fsanitize=address,undefined -fno-omit-frame-pointer "$SRC" -o "$TMP/guard"
ASAN_OPTIONS=detect_leaks=0 "$TMP/guard"
```

Kode keluar 77 menandai fitur CPU yang tidak tersedia. Uji mandiri ini membandingkan bilangan hingga dengan perhitungan skalar. Hasil konformitas terpisah terhadap kode LLVM tercatat di reports/v13/checks. Untuk membangun kembali driver, baca [catatan driver](driver/README.md).
