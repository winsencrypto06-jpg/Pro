# Mengubah durasi preview dan menguji revisi ekspresi

V1.1.1 menambahkan `prefix.py` untuk memulai preview baru dari frame awal yang sudah diverifikasi. Cara ini berguna saat ingin memperpanjang uji singkat atau mengambil potongan pendek dari checkpoint tanpa membuka ulang semua adegan. Proses ini tidak mengubah kit, file film, driver, alur produksi, video lama, atau persetujuan.

## Hasil pengujian CPU

Seluruh pengujian berikut memakai demo stasiun 60 fps, seed 8371, screenshot dan Chromium 131 pada Linux x86-64. Indeks dimulai dari 0. Angka verifikasi cache dipisahkan dari benchmark render pertama.

|Uji|Frame dari cache|Pekerjaan berikutnya|Perbandingan dengan mesin asli|
|---|---:|---|---|
|Pulih di sesi lanjutan, 540×960|480/480|5,39 detik, tanpa browser atau encode|MP4 sama|
|Pulih di sesi lanjutan, 1080×1920|480/480|14,00 detik, tanpa browser atau encode|MP4 sama|
|Perpendek 480 ke 56 pada 540×960|56/56|Encode ulang, tanpa event render|56/56 sama|
|Perpanjang 56 ke 58 pada 540×960|56/58|Hanya indeks 56 dan 57 dirender dan ditangkap|58/58 sama, tanpa duplikasi|
|Perpendek 480 ke 12 pada 1080×1920|12/12|Encode ulang, tanpa event render|12/12 sama|
|Revisi ekspresi pada 540×960|46/56|Putar kembali state 0–45 dan tangkap 46–55|56/56 sama dengan acuan revisi, MP4 sama|

Untuk pemendekan dan perpanjangan, pembandingnya adalah PNG dengan indeks yang sama dari acuan kontinu asli. Durasi dan susunan kompresi MP4 berubah jika panjang potongan berubah. Pengukuran waktu pemulihan memakai timer internal CLI untuk checkpoint yang sudah diimpor, tanpa pengunduhan atau ekstraksi. Waktu verifikasi dipengaruhi cache OS.

## Pemakaian

Siapkan lingkungan dan variabel Bash menggunakan OPERASI.md. Mulai dari demo asli pada direktori kerja yang memiliki checkpoint 480 frame sesuai resolusi dan runtime, misalnya hasil unpack. Gunakan --shm hanya bila checkpoint awal memakainya. Pastikan belum ada hasil 56 dan 58 frame di direktori tersebut.

```bash
export PLAYWRIGHT_BROWSERS_PATH="$FAST"
OPTS=(--root "$ROOT" --film "$FILM" --work ../pulih540 --width 540 --shm)
python prefix.py "${OPTS[@]}" --from-frames 480 --to-frames 56
python turbo.py resume "${OPTS[@]}" --frames 56
python prefix.py "${OPTS[@]}" --from-frames 56 --to-frames 58
python turbo.py resume "${OPTS[@]}" --frames 58
```

Program hanya menerima demo awal yang cocok dengan inventaris, tanpa perubahan. Batas panjang 1–480 frame, wajib lebih pendek dari episode dan berbeda dari panjang sebelumnya. Hash input, bake, kode mesin, runtime, ukuran dan mode render harus cocok. Program memverifikasi semua PNG yang diperlukan, alpha, checksum dan posisi serta waktu caption. Tiap berkas memakai salinan privat, dengan reflink jika tersedia. Manifest ditulis di direktori sementara kemudian diterbitkan di bawah kunci penulis. Tidak ada pemindahan MP4, hasil QA atau persetujuan sebelumnya. Gunakan resume jika tujuan sudah ada. Simpan checkpoint sumber meskipun hasil baru berhasil.

Perpanjangan tanpa memutar kembali state hanya diaktifkan untuk demo 540 yang memenuhi batasan jalur independen. Pada resolusi lain atau bila ada simulasi, biaya mengulang state masih dapat mendekati biaya render ulang. Pergantian CPU, browser, font atau driver memerlukan pemisahan hasil.

## Pemeriksaan revisi

Pengujian dilakukan di salinan terpisah. Ekspresi karakter master pada aksi kedua di `acts[1].face` diubah dari `troll` menjadi `cool`. Keluaran asli untuk revisi berbeda dari demo di indeks 48–55. Sistem menemukan perubahan pada tick rencana 24 dan mundur satu tick untuk menjaga transisi. Sepuluh gambar ditangkap ulang. Sebanyak 46 gambar dipertahankan dan state sebelumnya tetap diputar kembali. Perbandingan terhadap acuan baru menunjukkan nol piksel berbeda, nol duplikasi berurutan, caption tepat pada 56 indeks dan SHA-256 MP4 yang identik. Waktu revisi meliputi biaya replay. Pengujian ini tidak mengukur percepatan murni karena cache revisi.

Untuk reproduksi, gunakan salinan demo yang hanya diubah pada ekspresi tersebut. Jalankan baseline.py dengan browser bawaan pada salinan revisi untuk 56 frame. Gunakan `turbo.py rerender` untuk hasil revisi 56 frame dengan lokasi kerja yang sama seperti potongan demo pertama. Jalankan pemeriksa di bawah pada hasil revisi pertama yang bersih, tanpa retry atau interupsi. Isi BEFORE dan AFTER dari lokasi run yang dicetak CLI. STOCK_RUN adalah folder baseline hasil revisi yang memuat baseline.json. EPISODE adalah direktori salinan revisi.

```bash
python tests/check_revision.py --before "$BEFORE" --after "$AFTER" --stock "$STOCK_RUN" --episode "$EPISODE" --out ../beda-revisi-baru
```

Lihat `reports/prefix/` untuk log, hasil per indeks, uji penolakan, dan statistik. Ada 33 tes otomatis yang lulus. Perbandingan ini tidak mengesahkan proyek lain, mengatasi kegagalan editorial pada preview delapan detik, atau memberi izin produksi.
