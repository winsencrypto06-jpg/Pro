## Verifikasi V1.3.1

Kelima versi Python dalam requirements.txt cocok dengan lingkungan uji. Kamera memakai NumPy dan pengukur kit asli. Verifikasi VO memakai SciPy, FFmpeg dengan AAC, loudnorm dan ffprobe. Pemeriksaan gambar tetap memerlukan libx264. Tidak ada paket Python atau Node baru. Gunakan npm ci di salinan dev dengan lockfile bawaan. Driver percobaan dipasang terpisah sesuai PANDUAN-V1.3.md. Lihat reports/final/integrity.json untuk sidik jari.

# Dependensi dan pin

|Komponen|Diuji di cloud|Kegunaan|
|---|---|---|
|Debian GNU/Linux 13 x86-64|5 vCPU, kuota 4, batas 32 GiB|cgroup v2, sistem berkas lokal|
|Python|3.12.14 (minimal 3.11)|hashlib.file_digest, orkestrasi, checker|
|Node.js|24.22.3|module.registerHooks. Gunakan Node 24.|
|Playwright Node kit|1.49.1 dari package-lock.json|renderer sebenarnya|
|Chromium headless shell|131.0.6778.33 build 1148|WebGL2 SwiftShader milik Playwright 1.49.1|
|Three.js|r165 vendored|sumber asli, jangan perbarui terpisah|
|FFmpeg + ffprobe|7.1.5|libx264, AAC, yuv420p, pemeriksaan timestamp. libx264rgb hanya probe warna.|
|NumPy, Pillow, psutil|2.3.5, 13.0.0, 7.2.2|QA, inspeksi dan telemetry|
|SciPy, pandas|1.17.0, 2.2.3|SSIM dan checker|
|Fontconfig|fc-list|sidik jari font di Linux|
|Blender|4.3.2 terdeteksi|5.x dianjurkan oleh INSTALL.md. Tidak dipakai pada demo.|

Probe lingkungan terpisah memakai Chromium sistem 156.0.8078.79 dan Playwright Node 1.62.1. Python Playwright 1.62.0 hanya terdeteksi. Gunakan log render saat mengidentifikasi browser yang bertanggung jawab atas piksel. Semua program dijalankan lokal. Mesin membutuhkan akses registry NPM, PyPI dan distribusi Playwright sewaktu pemasangan. Browser pin lama hanya layak untuk aset lokal tepercaya. Whisper, layanan TTS, library musik privat dan GPU tidak diperlukan oleh pengujian demo hening. Script pengukuran process tree dan interupsi SIGINT di tests/ menargetkan Linux. Belum ada pengujian Windows, VPS atau mesin ChatGPT kedua.

## Tambahan V1.1

* Blender 4.3.2 dan Cycles CPU dipakai untuk menguji bake-materials. Plugin, material khusus dan versi Blender lain perlu diverifikasi ulang. Render Blender penuh tidak dijalankan.
* Driver Linux x86-64 opsional berada dalam folder driver. Build ini memakai LLVM 10.0.1 dari conda-forge, SwiftShader yang dipatok Chromium 131, Vulkan XCB dan pengaturan presisi Chromium. Lihat driver/README.md, driver/licenses dan driver/build. Pustaka ini mencari dependensi di direktori sendiri lewat $ORIGIN. libc, libstdc++, libgcc, libm, libz, libdl, librt, libpthread dan pustaka XCB berasal dari sistem. Jalankan ldd untuk memeriksa lingkungan tepercaya lainnya.
* Opsi --shm memerlukan Linux dan tmpfs yang memadai. Komponen baseline.py dan tests/preview_pair.py menggunakan hard link POSIX pada sistem berkas yang sama.
* Uji langsung dilakukan pada Debian 13 x86-64 di Cloud Codex. Windows, PC fisik, VPS independen, lingkungan ChatGPT terpisah dan GPU fisik belum diuji. Cakupan uji tidak menjamin kompatibilitas seluruh platform.

## Ubuntu V1.2

Ubuntu 24.04.5 di Docker yang berjalan pada VM Debian diuji dengan Python 3.12.3, FFmpeg 6.1.1, Node 24.22.3 dan Playwright 1.49.1. Lihat PANDUAN-V1.2.md untuk uji dengan font yang disamakan. Gunakan direktori terpisah per runtime dan per konfigurasi font.

## Tambahan V1.3

Pemasangan biner memakai dependensi V1.1. AVX2 dan F16C diperlukan untuk fungsi SIMD baru. C++17, GCC 14, libasan dan libubsan hanya untuk uji mandiri atau build. coldbench.py memerlukan hard link POSIX, psutil, dua salinan browser yang diverifikasi dan direktori kerja baru. verify13.py menggunakan dependensi Python add-on dan ffprobe. Kedua HTML dibuka secara lokal. Pemutar memerlukan dekoder H.264. Lihat [panduan](PANDUAN-V1.3.md).
