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

Probe lingkungan terpisah memakai Chromium sistem 156.0.8078.79 dan Playwright Node 1.62.1. Python Playwright 1.62.0 hanya terdeteksi. Gunakan log render saat mengidentifikasi browser yang bertanggung jawab atas piksel. Semua program dijalankan lokal. Mesin membutuhkan akses registry NPM, PyPI dan distribusi Playwright sewaktu pemasangan. Browser pin lama hanya layak untuk aset lokal tepercaya. Whisper, layanan TTS, library musik privat dan GPU tidak diperlukan oleh pengujian demo hening. Script pengukuran process tree dan interupsi SIGINT di tests/ menargetkan Linux. Belum ada pengujian Windows, Ubuntu, VPS atau mesin ChatGPT kedua.
