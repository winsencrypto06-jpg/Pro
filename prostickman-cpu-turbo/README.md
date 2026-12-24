# ProStickman CPU Turbo · V1.3.1

**Skill privat untuk animasi vertikal 60 fps.** Mulai dari [SKILL.md](SKILL.md). Ikuti [pemasangan](INSTALL.md) sekali, lalu gunakan `prostickman.py` untuk menjalankan alur CPU. Berkas mesin, aset dan dependensi proyek sudah ditata untuk bekerja dari satu lokasi.

| Komponen | Lokasi |
|---|---|
| Alur kreatif, rencana gambar dan aturan | [Panduan awal](START_HERE.md), [WORKFLOW.md](WORKFLOW.md), [aturan](DIBIKINGERAK_RULES.md) |
| Karakter, dunia, material dan pencahayaan | [Templat](templates/), [pustaka](library/), [acuan visual](references/visual_benchmark_v2/) |
| Mesin gambar dan pemeriksa | [Three.js](templates/threejs_film/), [Blender](BLENDER_RENDER.md), [Rick Checker](tools/ricks_checker/) |
| Mesin CPU, driver dan pemulihan | [CPU](cpu/), [driver](cpu/driver/), [pemulihan](cpu/RECOVERY_GUIDE.md) |
| Riwayat uji dan batasan | [Laporan CPU V1.3.1](cpu/LAPORAN-PENYELESAIAN.md), [bukti](cpu/reports/final/) |

## Contoh singkat

Dari folder skill, gunakan direktori proyek baru. Contoh berikut memeriksa rencana dan menghasilkan tiga frame preview dari episode demo tanpa VO. Nama direktori tujuan harus belum terpakai.

```sh
python -c "import shutil; shutil.copytree('templates/film_example', '../contoh-episode')"
python -B prostickman.py plan --film ../contoh-episode/film.json
python -B prostickman.py render-preview --film ../contoh-episode/film.json --work ../hasil-contoh --width 540 --frames 3 --single
```

Untuk proyek sebenarnya, gunakan folder privat di luar direktori yang dipindai agen sebagai skill. Parameter `--work` selalu berada di luar episode dan instalasi. Gunakan jalur absolut saat memanggil skrip dari lokasi lain. Program mencetak direktori hasil di bawah `runs/`. Di dalamnya terdapat `video.mp4`, PNG bernomor, rincian kinerja dan manifest checkpoint.

## Operasi

- `verify` memeriksa daftar SHA-256 serta kecocokan 1.206 berkas kit dan catatan pemilik dengan inventaris asal. File panduan asli tetap utuh di PANDUAN-ASLI.md. Tabel pemetaan berkas ada di cpu/kit-paths.json. Hanya SKILL.md di akar yang menjadi entri aktif.
- `setup` menyiapkan runtime. `doctor` menguji browser yang dipilih. `selftest` menjalankan unit test. Gunakan `--help` untuk rincian perintah.
- `plan` memeriksa susunan episode. `render-preview` dibatasi 480 frame dan harus lebih pendek dari film. `baseline` memakai browser standar pada direktori kerja terpisah. `quality-check` memeriksa hasil dengan `--reference` yang sesuai. Lihat contoh 8 detik di SKILL.md.
- Gunakan `resume` dengan opsi preview yang sama untuk melanjutkan. `pack` dan `unpack` memindahkan checkpoint tervalidasi tanpa persetujuan. Jangan memakai ulang direktori kerja paket terdahulu karena sidik jari mesin telah berubah.
- `compare` membandingkan urutan penuh. `--window` hanya memeriksa awalan yang diminta. `repair` dan `prefix` khusus skenario demo terverifikasi. Jangan menggunakannya untuk melompati keadaan adegan.
- Produksi tetap membutuhkan persetujuan pengguna untuk karakter, storyboard, preview dan QC yang cocok. Jangan membuat persetujuan sendiri. Contoh awal dan sampel uji tidak memberikan persetujuan.

Hasil historis 2,03× hanya berlaku pada pengujian klip Full HD satu detik. Target 2×–3× untuk film penuh belum terbukti. Preview delapan detik terdahulu masih gagal QC editorial dan belum memiliki VO. Instalasi ini mempertahankan pengaturan render dan berkas driver V1.3 tanpa menjalankan ulang benchmark.

## Privasi

Simpan seluruh folder dan ZIP ini secara privat sesuai [lisensi](LICENSE.txt). Bagikan video hasil karya yang diizinkan. Jangan membagikan kode, aset, pustaka, referensi, checkpoint atau arsip skill. Dokumen dan skrip arsip di dalam paket menyimpan riwayat pengembangan. Gunakan instruksi aktif di SKILL.md dan INSTALL.md.
