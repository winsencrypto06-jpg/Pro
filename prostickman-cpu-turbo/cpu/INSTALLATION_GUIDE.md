# Instalasi V1.3.1 Final

Verifikasi checksum eksternal di folder ZIP, lalu ekstrak ke folder kosong. Di Linux gunakan perintah berikut dari direktori unduhan.

```sh
sha256sum -c ProStickman-CPU-Turbo-V1.3.1-Final.zip.sha256
unzip ProStickman-CPU-Turbo-V1.3.1-Final.zip -d cpu-final
cd cpu-final
sha256sum --quiet -c SHA256SUMS
```

Lanjutkan petunjuk pemasangan pribadi di bawah. install.py memverifikasi arsip dan salinan, lalu memindahkan hasil dari direktori sementara setelah verifikasi berhasil. Jika proses gagal, mulai lagi dengan tujuan kosong yang belum ada. Folder lama dipertahankan.

Sesudah memasang dependensi, jalankan `python -B turbo.py selftest` dan `python -B verify13.py` dari folder add-on. Keduanya tidak menjalankan render produksi. Untuk driver LLVM, ikuti bagian **Browser terpisah** dalam [panduan V1.3](PANDUAN-V1.3.md). Gunakan flag `--preview13` dan arahkan `PLAYWRIGHT_BROWSERS_PATH` ke salinan browser itu. Pertahankan salinan browser bawaan untuk acuan. Gunakan direktori `--work` baru. Tidak perlu menjalankan benchmark untuk memasang paket.

# Pemasangan pribadi

Sediakan paket prostickman.zip asli. Jangan menerbitkan folder hasil ekstraksi, cache, arsip atau proyek. Baca lisensi dalam kit asli dan AUDIT_REPORT.md. Siapkan Python 3.12, Node 24, FFmpeg dengan libx264 dan ffprobe di PATH. Linux membutuhkan fontconfig dan dependensi Chromium. Buka terminal di direktori yang memuat turbo.py.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python turbo.py inspect /path/to/prostickman.zip --out inventory-local.json
python install.py /path/to/prostickman.zip ../private-lab
cd ../private-lab/dev/templates/threejs_film
npm ci
npx --no-install playwright install chromium --only-shell
```

Kembali ke direktori turbo.py. Pemasang menolak destinasi lama serta hash, ukuran, CRC, path dan jumlah yang keliru. Ia membuat backup dan reference untuk verifikasi, serta dev untuk eksekusi. Hanya dev memerlukan node_modules. Jika menggunakan PLAYWRIGHT_BROWSERS_PATH, tetapkan lokasi yang sama untuk instalasi dan setiap eksekusi.

```sh
python turbo.py selftest
python turbo.py profile --root ../private-lab/dev --film ../private-lab/dev/templates/film_example/film.json --width 540 --frames 2 --work ../private-lab/work
```

Perintah profil menguji browser pin sebenarnya. Untuk probe tambahan, gunakan Node Playwright yang dapat di-resolve dari direktori add-on (misalnya NODE_PATH ke node_modules kit) dan Chromium sistem lengkap.
```sh
NODE_PATH="$(cd ../private-lab/dev/templates/threejs_film/node_modules && pwd)" python turbo.py doctor --chromium /usr/bin/chromium --out local-doctor.json
```

Doctor memakai halaman lokal kosong dengan izin software WebGL untuk warna sintetis. Jangan gunakan flag probe untuk browsing umum. Probe ini tidak mengubah argumen browser renderer.

Di Windows gunakan .venv\\Scripts\\Activate.ps1, jalur asli setempat dan npm.cmd/npx.cmd jika dibutuhkan. Hormati kode keluar. Uji kesetaraan ulang pada setiap platform. Jika package manager, driver, atau browser gagal, jangan mematikan TLS maupun mengganti pin di dalam kit. Gunakan hanya komputer dan proyek yang tepercaya. Add-on memverifikasi paket dan membatasi permintaan halaman render ke lokal, tetapi tidak memberikan sandbox untuk kode asing.

## Pembaruan V1.1

Untuk memasang driver CPU pilihan dan melakukan perbandingan dengan acuan, lihat [OPERASI.md](OPERASI.md). Pemasang driver membuat salinan browser terpisah, memeriksa hash dan menolak destinasi yang sudah ada. Linux x86-64 saja untuk biner ini. Platform lain tetap memakai Playwright bawaan. Gunakan lingkungan lokal khusus untuk kode dan aset tepercaya. Matikan akses jaringan saat menjalankan proyek. Ketergantungan lama disediakan untuk reproduksi acuan. Jangan mengaktifkannya sebagai browser sistem.

## Pembaruan V1.2

Lihat [panduan V1.2](PANDUAN-V1.2.md) serta [hasil dan batas verifikasi](HASIL-V1.2.md). Gunakan repair.py hanya untuk checkpoint demo yang sebelumnya lengkap. revise.py dan shot_pair.py menyediakan uji preview terpisah. Hasil eksperimen atau usulan kamera tidak memberikan persetujuan produksi.

## Pembaruan V1.3

Setelah menyiapkan add-on dan salinan dev, ikuti [panduan V1.3](PANDUAN-V1.3.md). Pasang browser lewat direktori Playwright yang eksplisit. Opsi pemasangan tambahan `--preview13` memilih driver pengujian di direktori terpisah. Tanpa opsi itu pemasang tetap menggunakan versi lama.
