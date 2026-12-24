# Operasi V1.3

Lihat [panduan V1.3](PANDUAN-V1.3.md) untuk coldbench.py, verify13.py, kedua checkpoint, penggunaan driver pengujian dan usulan kamera. Catatan berikut tetap berlaku untuk versi sebelumnya.

# Pengujian dan pemulihan V1.1

Jalankan dari folder add-on. Simpan ZIP berlisensi dan semua hasil secara privat. Siapkan dependensi seperti di INSTALLATION_GUIDE.md. Contoh memakai Bash. Di Linux x86-64, jalankan `npm ci` dan instalasi browser dari direktori kit sesuai panduan dengan PLAYWRIGHT_BROWSERS_PATH yang eksplisit. Pastikan `$STOCK` menunjuk ke direktori yang memuat chromium_headless_shell-1148. Biarkan `$FAST` kosong dari instalasi sebelumnya dengan memilih nama direktori baru.

```bash
ROOT=$(realpath ../private-lab/dev)
FILM="$ROOT/templates/film_example/film.json"
STOCK=$(realpath ../browser)
FAST=$(realpath -m ../cpu-browser)
python driver/install.py "$STOCK" "$FAST"
python turbo.py selftest
python tests/preview_pair.py --stock "$STOCK" --turbo "$FAST" --root "$ROOT" --film "$FILM" --work ../uji-pendek --width 1080 --frames 4 --shm
```

Periksa waktu, pixel, footage dan peringatan. Uji singkat sensitif terhadap waktu kompilasi shader. Untuk pasangan delapan detik pakai direktori kerja baru dan `--frames 480` setelah sampel lulus. Skrip A/B memerlukan POSIX, hard link, FFmpeg di PATH dan instalasi kit yang cocok. A menjalankan entry point asli tanpa modifikasi dan mengamati PNG sewaktu FFmpeg mulai bekerja. B memakai adapter. Keduanya dibatasi ke preview. Pada 480 frame, hasil keluar 1 bila QA menolak. Periksa `B/runs/*/qa-*/results.json`. Jika ada selisih visual gunakan browser bawaan dan uji ulang tanpa kombinasi yang gagal.

## Menjalankan per tahap

```bash
BASE=(--root "$ROOT" --film "$FILM" --width 1080 --frames 480 --seed 8371)
PLAYWRIGHT_BROWSERS_PATH="$STOCK" python baseline.py "${BASE[@]}" --work ../acuan
export PLAYWRIGHT_BROWSERS_PATH="$FAST"
TURBO=("${BASE[@]}" --work ../uji --shm)
python turbo.py render-preview "${TURBO[@]}"
python turbo.py quality-check "${TURBO[@]}" --reference ../acuan/baseline
```

`--shm` hanya untuk Linux dengan ruang tmpfs memadai. Setiap worker membutuhkan ruang bebas /dev/shm minimal 2 GiB untuk memakai opsi ini. Simpan status dan PNG di disk. Jika ruang tidak mencukupi, pilih mode bawaan sebelum memulai, lalu uji ulang. Browser bawaan tetap dapat digunakan untuk semua operasi CLI. Sistem lain memakai browser dan cache terpisah. Perubahan runtime memerlukan pengukuran dan pembanding baru.

## Transfer privat

```bash
python turbo.py pack "${TURBO[@]}" --archive ../cadangan.zip
# Catat SHA-256 yang dicetak. Cocokkan juga lewat saluran pribadi tepercaya.
python turbo.py unpack "${BASE[@]}" --work ../pulih --shm --archive ../cadangan.zip --sha256 "$HASH_TERVERIFIKASI"
python turbo.py resume "${BASE[@]}" --work ../pulih --shm
```

Arsip mendukung checkpoint parsial, memuat manifest, catatan caption, PNG terverifikasi serta MP4 jika lengkap. Salin sumber pribadi dan versi add-on yang cocok secara terpisah. Hak akses dan persetujuan tidak berpindah melalui ZIP. Pemeriksaan mencakup daftar entri, ukuran, checksum, dekode, dimensi dan runtime. Ulangi quality-check setelah pemulihan. Jika pindah OS, CPU, font atau runtime, pisahkan hasil dan buat acuan baru. Jangan mengedit manifest untuk memaksa kecocokan. Lihat RECOVERY_GUIDE.md untuk detail interupsi.

## Bake dan uji teknis

```bash
printf '%s\n' '["wood_grain_846c58"]' > ../material.json
python turbo.py bake-materials --root "$ROOT" --work ../bake --want ../material.json --px 2048 --tile 2 --threads 1
python tests/audio_probe.py
python tests/studio.py "$ROOT" ../uji-kendaraan studio
python tests/studio.py "$ROOT" ../uji-ramai crowd
```

Blender memakai Cycles CPU dan tools/bake_materials.py asli. Cache terpisah memeriksa Blender, runtime, kit, daftar bahan, ukuran tekstur, ubin dan thread. Peta warna dan normal tetap perlu persetujuan visual sebelum dipasang ke episode. Uji audio memakai data sintetis sementara. Skrip studio membangun proyek tes lokal dengan aset milik pengguna. Untuk baseline berat gunakan `NODE_OPTIONS="--require=$PWD/tests/timeout.cjs"` hanya pada proses baseline. Opsi itu memperpanjang batas waktu Playwright hingga 240 detik. Gunakan `--timeout 240` pada sisi Turbo. Selalu cek log, aset dan keterlihatan objek.

## Verifikasi rilis

Pakai `sha256sum -c SHA256SUMS` dari direktori add-on hasil ekstraksi. Uji interupsi berikut mengharuskan folder work baru, Linux dengan --shm dan enam frame asli beserta MP4 dari baseline.py. Skrip merusak satu PNG sementara buatan pengujian di dalam work miliknya sendiri. Tidak ada penulisan pada acuan. Diagnostik film_motion memerlukan input Full HD delapan detik.

```bash
PLAYWRIGHT_BROWSERS_PATH="$STOCK" python baseline.py --root "$ROOT" --film "$FILM" --work ../uji-acuan6 --width 540 --frames 6
PLAYWRIGHT_BROWSERS_PATH="$FAST" python tests/interrupt.py "$ROOT" ../uji-putus ../uji-acuan6/baseline
python tests/motion_clock.py "$ROOT" previews/Original-1080.mp4
```

Untuk uji bake, bandingkan dua pemanggilan yang sama. Pilih file tag yang didukung perpustakaan asli. Tidak ada konversi aset atau pemasangan material otomatis ke film. Mode cache material hanya berlaku untuk perintah --want. Kode bake_hero.py dan jalur GPU tetap tersedia dalam paket asli.

## V1.1.1

Lihat [PREVIEW_PREFIX.md](PREVIEW_PREFIX.md) untuk mengubah panjang preview demo tanpa menimpa hasil lama, serta memverifikasi revisi ekspresi pada salinan terpisah.

## Pembaruan V1.2

Lihat [panduan V1.2](PANDUAN-V1.2.md) serta [hasil dan batas verifikasi](HASIL-V1.2.md). Gunakan repair.py hanya untuk checkpoint demo yang sebelumnya lengkap. revise.py dan shot_pair.py menyediakan uji preview terpisah. Hasil eksperimen atau usulan kamera tidak memberikan persetujuan produksi.
