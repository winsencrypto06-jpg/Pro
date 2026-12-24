# Memasang ProStickman CPU Turbo

Ekstrak ZIP privat ke lokasi skill agen. Pertahankan satu folder bernama `prostickman-cpu-turbo` yang langsung berisi `SKILL.md` dan `prostickman.py`. Untuk Codex lokal gunakan `.agents/skills/prostickman-cpu-turbo` dalam proyek privat. Jika lokasi sudah ada, simpan instalasi lama secara terpisah. Jangan masukkan paket ke repositori publik.

Paket berisi mesin, pustaka vektor dan 3D, acuan, contoh, pemeriksa, driver serta alat CPU. Python, Node.js, FFmpeg dan browser merupakan dependensi sistem atau runtime. Tidak diperlukan arsip sumber lain.

## Persiapan

- Konfigurasi yang diuji memakai Linux x86-64, Python 3.12, Node.js 24 dan npm, FFmpeg dan ffprobe dengan H.264, AAC, loudnorm dan libx264rgb, fontconfig serta pustaka sistem Chromium. Blender dibutuhkan untuk bake yang memakainya dan jalur Blender.
- Jalankan perintah di bawah dari dalam folder skill dengan hak pengguna biasa. Instalasi pertama dapat mengunduh paket Python, Playwright dari lockfile npm dan Chromium headless shell. Gunakan filesystem lokal yang dapat ditulis.
- Browser 1148 digunakan khusus proyek lokal tepercaya. Jangan gunakan browser ini untuk berselancar.

```sh
python -B prostickman.py verify
python -B prostickman.py setup
python -B prostickman.py doctor
python -B prostickman.py selftest
```

Setup memakai Python aktif bila lima dependensi cocok dengan `cpu/requirements.txt`. Jika belum cocok, setup menyiapkan virtual environment privat di `.runtime/venv`. Modul Node ditempatkan di folder templat Three.js sesuai package-lock.json. Jalankan ulang setup bila dependensi belum lengkap. Jalankan perintah dari Python 3.12 yang sama.

Pada Linux x86-64 dengan AVX2 dan F16C, setup menyiapkan SwiftShader LLVM V1.3 di salinan browser terpisah. Browser acuan tetap utuh. Perangkat lain menggunakan SwiftShader standar. Jalur acuan otomatis membutuhkan POSIX. Dukungan di luar Linux belum diuji dalam paket ini.

Untuk memakai cache resmi Playwright yang sudah tersedia, jalankan `python -B prostickman.py setup --browser-source /lokasi/cache-playwright`. Direktori tersebut harus memuat `chromium_headless_shell-1148` asli. Perintah ini menyalinnya ke runtime lokal. Untuk memakai driver standar secara eksplisit jalankan `python -B prostickman.py setup --stock`. Perubahan driver memerlukan folder kerja baru.

## Uji dan pemulihan

Perintah verify tidak memerlukan akses internet. Jika checksum gagal, pertahankan episode serta direktori kerja dan ekstrak kembali ZIP tepercaya ke direktori baru. Jangan mengedit daftar hash agar lolos pemeriksaan. Saat pindah mesin, pasang dari ZIP, jalankan setup lagi dan periksa kesesuaian lingkungan sebelum melanjutkan checkpoint. Hindari menyalin virtual environment.

Setelah instalasi, buka kembali proyek privat dengan agen yang mendukung skill lokal. Contoh permintaan untuk Codex adalah “Gunakan $prostickman-cpu-turbo untuk memeriksa kesiapan mesin dan menyiapkan storyboard.” Pemasangan lokal tidak mengubah daftar skill pada akun cloud.
