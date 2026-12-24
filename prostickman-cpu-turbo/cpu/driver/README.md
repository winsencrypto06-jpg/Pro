# Driver CPU Linux untuk pengujian pribadi

Komponen tambahan ProStickman CPU Turbo V1.1. Hanya untuk Linux x86-64. Gunakan secara lokal dengan berkas tepercaya di lingkungan terisolasi. Chromium 131 dan LLVM 10 adalah versi lama. Jangan gunakan browser ini untuk berselancar, membuka aset jaringan, login atau memproses kode dari sumber tak dikenal. Folder ini tidak berisi Chromium, sumber ProStickman, proyek pengguna atau akses Drive.

## Pasang tanpa mengubah browser semula

Pasang dahulu Playwright 1.49.1 melalui npm ci sesuai INSTALLATION_GUIDE.md. Tetapkan PLAYWRIGHT_BROWSERS_PATH ke direktori browser bawaan sebelum instalasi Chromium. Contoh berikut dijalankan dari folder driver.

```bash
python install.py "$PLAYWRIGHT_BROWSERS_PATH" ../cpu-browser
```

Pemasang memeriksa platform dan SHA-256 shell serta driver awal. Ia membuat salinan baru dan menempatkan dua pustaka yang diverifikasi di samping headless_shell. Driver dimuat lewat $ORIGIN. Jangan memasang secara global atau mengubah LD_LIBRARY_PATH. Gunakan variabel PLAYWRIGHT_BROWSERS_PATH hanya pada perintah yang memang menguji salinan CPU. Untuk kembali ke semula pakai lokasi browser bawaan dan direktori kerja yang sesuai. Jangan campur cache. Periksa event ready untuk SwiftShader Device (LLVM 10.0.1), WebGL 2.0 dan Chromium 131.0.6778.33.

## Provenans dan perubahan

* SwiftShader dari Google di revisi 7a9a492a38b7c701f7c96a15a76046aed8f8c0c3 yang dipatok Chromium 131.0.6778.33. Salinan uji memakai LLVM sebagai backend Reactor. Browser bawaan memakai Subzero. Implementasi MulAdd biasa mempertahankan urutan kali lalu tambah. Operasi FMA eksplisit tetap memakai FMA. Fungsi reciprocal dan reciprocal square root memakai jalur presisi acuan. Bendera presisi raster, penyaringan tekstur dan inisialisasi memori mengikuti BUILD.gn Chromium. Tidak ada modifikasi shader aplikasi, sampel, efek, parameter adegan atau kode kit.
* LLVM 10.0.1 dari conda-forge linux-64, paket libllvm10 dan llvmdev hf817b99_2. Hanya pustaka runtime dimasukkan. Lihat licenses untuk pemberitahuan pihak ketiga. Skrip build mencatat lokasi asal, verifikasi SHA-256 dan perubahan CMake maupun Reactor. Perubahan dibuat khusus untuk uji CPU ini.
* Jalankan bash build.sh dari salinan kosong direktori build dengan Python 3.12, CMake 3.31.6, GCC, Ninja, curl dan tar. Pekerjaan kompilasi memerlukan akses jaringan dan dapat berlangsung lama. Gunakan JOBS untuk membatasi CPU. opt.py adalah eksperimen terpisah dan tidak aktif dalam biner ini. Identitas biner hasil rebuild bergantung pada toolchain. Lakukan kembali verifikasi visual terhadap driver bawaan. Pemasang biner hanya menerima hash rilis ini.

## Kandidat V1.3

Dari direktori induk yang memuat turbo.py, jalankan `python -B driver/install.py "$STOCK" "$BARU" --preview13` dengan dua lokasi berbeda. Hanya flag ini yang memilih `preview13/libvk_swiftshader.so`. SHA-256 biner tersebut adalah `66321b99621288b068dd7f90fa8fe176f467a8ef20a99f3e01439e58255bd7d3`. Ini adalah build percobaan dari revisi SwiftShader yang sama. Pemberitahuan upstream tetap berlaku.

* `preview13/apply.py` memasang fungsi dalam `quad.hpp` untuk tekstur 2D satu level R8G8B8A8_UNORM atau R16G16B16A16_SFLOAT dengan koordinat ternormalisasi, filter linear presisi tinggi dan clamp, tanpa offset, pembanding atau pengubahan urutan kanal. Kondisi lain tetap menggunakan fungsi LLVM umum. Pemeriksaan AVX2 dan F16C berlangsung saat pemilihan fungsi. Jalur CPU tanpa kedua fitur belum divalidasi di perangkat fisik. Pilih browser bawaan untuk acuan.
* `preview13/pool.py` menetapkan maksimum tiga thread internal marl per driver, terpisah dari jumlah browser. Konfigurasi ini diukur pada satu VM dengan kuota empat CPU. Jangan menganggapnya optimum pada mesin lain.
* Untuk membangun ulang, salin direktori driver lengkap ke lokasi privat baru. Masuk ke direktori build pada salinan tersebut. Buat penanda kosong dengan `touch use_preview13` dan jalankan `bash build.sh`. Skrip mengunduh upstream terpin dan memeriksa checksum. Jangan menjalankan skrip modifikasi pada instalasi asli. Gunakan GCC 14 dengan intrinsik x86 dan sintaks assembler AT&T. Pemasang rilis menolak hasil build dengan hash lain. Gunakan panduan uji konformitas di [PANDUAN-V1.3.md](../PANDUAN-V1.3.md).

Penggunaan terbatas untuk evaluasi privat. Hasil konformitas pada sampel belum menjamin kesetaraan semua proyek WebGL.
