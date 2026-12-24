# ProStickman CPU Turbo V1.3.1 Final

[Laporan penyelesaian V1.3.1](LAPORAN-PENYELESAIAN.md) · [Instalasi](INSTALLATION_GUIDE.md) · [Pemulihan](RECOVERY_GUIDE.md) · [Bukti uji](reports/final/)

Paket ini memuat skill pendamping dan driver V1.3. Mesin, proyek dan aset asli tetap berada di kit privat pemilik. Mulai dari direktori baru. Produksi terkunci. Gunakan hasil QC di reports/final untuk perbaikan audit. Semua angka kecepatan dan video di bawah berasal dari V1.3.

## Bukti awal V1.3

**Preview pribadi. Produksi terkunci.** Mulai dengan [hasil dan QC](HASIL-V1.3.md), [cakupan 20 poin](STATUS.md) dan [langkah pengujian](PANDUAN-V1.3.md). Periksa SHA256SUMS. Jalankan `python -B verify13.py` untuk menguji kembali bukti dalam paket tanpa render ulang.

* [Bandingkan render](previews/Tinjau-Render-V13.html) pada empat pasangan klip. Video memakai kamera asli. File baru memakai penanda V13.
* [Tinjau kamera](previews/Tinjau-Kamera-V13.html) untuk melihat lima pilihan waktu. Perubahan hanya ada di salinan terpisah.
* Pilihan pemasang `--preview13` memilih driver percobaan Linux. Pemasangan tanpa flag tersebut tetap memakai driver V1.1 yang digunakan V1.2.

Add-on privat untuk dibikingerak.pro v2 yang diverifikasi. Membutuhkan prostickman.zip milik pengguna. Tidak ada mesin pengganti atau salinan aset dalam distribusi. Status versi ini adalah **uji preview CPU**, belum ada persetujuan produksi. Baca BENCHMARK_REPORT.md dan QUALITY_REGRESSION_REPORT.md sebelum menilai kecepatan atau hasil gambar.

## Jalur yang sudah diukur

Lihat [status setiap poin](STATUS.md), [hasil benchmark](BENCHMARK_REPORT.md), [regresi visual](QUALITY_REGRESSION_REPORT.md) dan [perintah Linux](OPERASI.md). Biner Linux privat dalam driver/ mengaktifkan SwiftShader LLVM pada salinan browser. Periksa checksum sebelum instalasi. Pakai browser bawaan untuk acuan. Dua video acuan lama 1080×1920 dan 540×960 masing-masing memakai 480 frame unik pada 60 fps. Pengukuran V1.3 memakai 12 dan 60 frame di Full HD serta 60 dan 480 frame di 540×960. Hasil adalah demo delapan detik tanpa VO, produksi terkunci. Jangan memakai HTML atau episode yang tidak tepercaya.

## Mulai

Ikuti INSTALLATION_GUIDE.md dan DEPENDENCIES.md. Gunakan terminal di direktori turbo.py. Contoh berikut memakai demo asli dari salinan pengembangan dan Bash.

```bash
ROOT=../private-lab/dev
FILM="$ROOT/templates/film_example/film.json"
WORK=../private-lab/work
OPTS=(--root "$ROOT" --film "$FILM" --work "$WORK" --width 540)
python turbo.py inspect /path/to/prostickman.zip
python turbo.py doctor --chromium /usr/bin/chromium
python turbo.py selftest
python turbo.py profile "${OPTS[@]}" --frames 6
python turbo.py benchmark "${OPTS[@]}" --frames 6
python turbo.py render-preview "${OPTS[@]}" --frames 480
python turbo.py resume "${OPTS[@]}" --frames 480
python turbo.py rerender "${OPTS[@]}" --frames 480 --range 30-35
```

Ganti --width ke 1080 untuk sampel 1080×1920. --width selalu wajib. --frames mengacu pada frame output 60 fps. --seed 8371 adalah default. --timeout menentukan batas tanpa event dalam detik. Setiap run mencetak lokasinya. profile menulis events.jsonl berisi timing per fase dan frame. Jika cache sudah ada, gunakan --work baru untuk uji dingin. benchmark mencoba kandidat worker pada demo 540, paling banyak 60 frame. Untuk proyek lain, ukur secara berurutan dengan profile. --capture canvas dan --lazy adalah eksperimen. Pertahankan screenshot dan opsi default untuk pengujian utama.

```bash
python turbo.py compare /golden /run-turbo /output-diff-baru --width 540 --frames 480
python turbo.py quality-check "${OPTS[@]}" --frames 480 --reference /golden
```

Kedua folder berisi f_00000.png dan seterusnya. quality-check juga membutuhkan video.mp4, log dan baseline.json yang berasal dari baseline.py di /golden. compare menulis comparison.json, max_delta.png dan delta setiap frame yang berbeda. Periksa exit code dan log, termasuk checkers dengan nilai editorial yang tidak langsung memengaruhi exit code. Preview maksimal delapan detik dan harus lebih pendek dari sumber. Preview demo mengacu pada range hening asli, subtitle bahasa Inggris dan lingkungan toon yang dibundel. Jangan pakai sebagai acuan estetika final V2.

## Produksi terkunci

Perintah render memakai --width 1080 serta --approval /path/ke/persetujuan.json. Jangan jalankan sebelum pengguna menyetujui preview 1080, kualitas, storyboard, karakter dan audio. Pengguna harus menyatakan persetujuan secara nyata. Gerbang hanya menerima catatan privat eksplisit dengan user_approved, visual, rick, voice dan storyboard semuanya true, preview_sha256 dari manifest.video, quality_sha256 dari manifest.quality.sha256 serta input_sha256 dari integrity.identity(manifest["key"]). Tidak ada file persetujuan dalam paket. Catatan lokal merupakan kontrol prosedural dan tidak mengautentikasi identitas. Gerbang juga memeriksa kelulusan otomatis dan kesesuaian hash. CLI render.mjs dan render_gpu.mjs asli tetap tersedia di kit tanpa modifikasi. Jangan gunakan CLI tersebut untuk melewati aturan persetujuan. Produksi, VO asli, seluruh variasi bake dan hardware GPU belum divalidasi. Satu jenis material Cycles CPU diuji dengan Blender.

## Percobaan terdahulu dengan Playwright bawaan

Bagian ini menyimpan petunjuk V1.0. Ikuti OPERASI.md untuk mereproduksi V1.1.

Untuk mengulang pengukuran di lab kosong, buat salinan dev dengan npm ci dan playwright install sesuai panduan. Buat original sebagai salinan kedua dengan dependensi identik. Salin original/templates/film_example ke demo. Sediakan runs/ dan meter/ di folder lab. Pertahankan add-on di Turbo/. Jalankan dari lab. Shim menggunakan hard link untuk mempertahankan PNG sebelum temp asli dibersihkan oleh renderer. Jalur temp dan runs berada pada volume yang sama.

```sh
mkdir -p runs meter
cp Turbo/tests/ffmpeg_shim.py meter/ffmpeg
chmod +x meter/ffmpeg
python original/tools/film_plan.py check demo/film.json
python Turbo/tests/measure.py base540 .5 0 2 screenshot
python Turbo/tests/measure.py base1080 1 0 1 screenshot
python Turbo/tests/measure.py canvas .5 0 2 canvas
python Turbo/tests/integration.py tests
python Turbo/tests/measure.py golden .5 0 239 screenshot
python Turbo/tests/integration.py preview
python Turbo/tests/encode_bench.py runs/base540
python Turbo/tests/scenes.py original .
python Turbo/tests/measure.py indoor .5 0 0 screenshot church
python Turbo/tests/measure.py night .5 0 0 screenshot night
```

Utilitas tests/measure.py khusus laboratorium memakai indeks plan 30 fps inklusif. Batasi rentang ke sampel yang diizinkan. integration.py tests dengan sengaja menginterupsi lalu merusak satu PNG uji di lab tersendiri. Jangan arahkan ke data kerja. Periksa QA secara langsung, sebab runner menerima kode FAIL checker untuk menyimpan bukti. Gunakan RECOVERY_GUIDE.md untuk alur pemulihan sesungguhnya.

Untuk pengujian interior yang dikoreksi setelah tests/scenes.py, jalankan dari lab berikut.

```sh
python Turbo/tests/nave.py
python original/tools/film_plan.py check nave/film.json
DEBUG=pw:api python Turbo/tests/measure.py nave .5 0 0 screenshot nave
python Turbo/turbo.py profile --root dev --film nave/film.json --work extra --width 540 --frames 2
python Turbo/turbo.py profile --root dev --film night/film.json --work extra --width 540 --frames 2
```

Bandingkan direktori run yang dicetak dengan runs/nave dan runs/night melalui compare --frames 2 --width 540. Petunjuk pemakaian checkpoint terpisah ada di RECOVERY_GUIDE.md.
