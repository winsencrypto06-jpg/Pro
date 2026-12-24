# Menguji preview V1.2

Baca OPERASI.md untuk menentukan `ROOT`, `FILM`, `STOCK`, dan `FAST`. Jalankan dari folder add-on di Linux x86-64. Pakai salinan kit privat, berkas tepercaya, Python 3.12, Chromium 131 dan browser terpisah. Semua perintah di sini untuk preview dengan seed 8371 dan screenshot native. `--shm` harus sama dengan saat pembuatan checkpoint. Pilih direktori hasil yang belum ada, di luar sumber. Jangan mengubah folder yang sedang digunakan.

## Pulihkan PNG yang pernah selesai

Gunakan `repair.py` jika sebagian file PNG hilang atau rusak tetapi manifest yang dipercaya masih mencatat hash semua frame, video dan caption. Hanya demo stasiun asli didukung. Jangan mengedit manifest, memakai checkpoint proyek lain atau mencampur sistem operasi. Contoh berikut memakai folder kerja hasil unpack yang berisi checkpoint Full HD 480 frame. Jalankan hanya pada salinan yang memang rusak.

```bash
export PLAYWRIGHT_BROWSERS_PATH="$FAST"
python repair.py --root "$ROOT" --film "$FILM" --width 1080 --frames 480 --shm \
  --work ../salinan-rusak --output ../hasil-pulih
python turbo.py resume --root "$ROOT" --film "$FILM" --width 1080 --frames 480 --shm \
  --work ../hasil-pulih
```

Program menyalin PNG sehat, menggambar indeks yang hilang lalu memeriksa kembali hash seluruh gambar dan caption. MP4 yang cocok disalin dan waktu tampilan diperiksa. Jika MP4 rusak, program mencoba encode ulang dan mensyaratkan SHA-256 lama. Cabang kedua lulus pada salinan 12 frame yang kehilangan PNG terakhir dan berisi MP4 rusak. Folder tujuan baru tampak setelah pemeriksaan lulus. Hasil tanpa izin produksi. Jika proses belum pernah selesai, input berubah, atau verifikasi gagal, pertahankan cadangan lalu ikuti RECOVERY_GUIDE.md dan gunakan `turbo.py resume` pada salinan cadangan yang cocok. Untuk revisi input gunakan `rerender` pada salinan kerja.

## Revisi ekspresi

Uji ini memakai checkpoint 56 frame demo sebelum revisi. Buat dari checkpoint 480 dengan prefix.py sesuai PREVIEW_PREFIX.md atau gunakan render-preview untuk 56 frame. Siapkan salinan baru dari folder demo, kecuali out, di ../edit. Ubah hanya `acts[1].face` dari `troll` menjadi `cool`. Periksa kembali kesetaraan dengan render kontinu asli untuk revisi yang sama.

```bash
EDIT=../edit/film.json
PLAYWRIGHT_BROWSERS_PATH="$STOCK" python baseline.py --root "$ROOT" --film "$EDIT" \
  --work ../referensi-edit --width 540 --frames 56
PLAYWRIGHT_BROWSERS_PATH="$FAST" python revise.py --root "$ROOT" --work ../pulih540 \
  --original "$FILM" --edit "$EDIT" --frames 56 --source-frames 56 --shm \
  --reference ../referensi-edit/baseline
```

Hanya berlaku untuk resolusi 540 × 960, demo yang cocok dan ekspresi yang sudah ada dalam demo. Hasil eksperimen disimpan di `edits/` dengan `revision.json`. Tanpa `--reference`, hasil ditandai belum diverifikasi. Untuk proyek lain, perubahan kamera, tata cahaya, efek, narasi, animasi berstate atau frame penjaga yang berbeda, jalankan `turbo.py rerender` dan bandingkan kembali dengan acuan baru. Jangan memasukkan hasil eksperimen ke runs secara manual.

## Tinjau sudut kamera terpisah

Buka `previews/Tinjau-Kamera.html` secara lokal. Tersedia tiga pasangan PNG Full HD dan cuplikan berulang 0,4 detik. Kedua sisi pada halaman sengaja membandingkan komposisi lama dan baru. Uji kesetaraan mesin selalu memakai komposisi yang sama pada kedua mesin.

```bash
python camera_option.py --root "$ROOT" --output ../usulan
PLAYWRIGHT_BROWSERS_PATH="$FAST" node "$ROOT/tools/frame_checks/check.mjs" \
  ../usulan/film.json --software --frames 0-239
python shot_pair.py --root "$ROOT" --stock "$STOCK" --turbo "$FAST" \
  --film ../usulan/film.json --work ../uji-potongan --width 540 --start-frame 302 --frames 24
python motion60.py "$ROOT" previews/Turbo-1080.mp4 --width 1080
```

Nilai awal dan panjang `shot_pair.py` memakai indeks keluaran 60 fps dari nol, selaras dengan tick rencana. Klip maksimal 480 frame dan selalu lebih pendek daripada film. Pengujian rentang memakai dua browser dengan entry point asli. State sebelum potongan tidak diputar ulang. Kesetaraan pada segmen terpisah tidak menjamin kontinuitas simulasi jika disambung. Alat gerak memeriksa video delapan detik dengan jam presentasi aslinya dan tidak memutakhirkan hasil pemeriksa resmi. Ulangi semua pengujian jika rencana berubah.

## Reproduksi kontainer Ubuntu

Uji ini memerlukan Docker di host Linux x86-64, shell Node 24 di direktori tersendiri `$NODEDIR/bin/node`, dan dua folder Chromium dari OPERASI.md. Salin dahulu Dockerfile, requirements.txt dan wheels.sha256 dari `reports/v12/ubuntu` ke folder kosong khusus bernama ../ubuntu-preview. Jangan menempatkan kit privat dalam konteks build. Gunakan Python 3.12 pada host.

```bash
python -m pip download --only-binary=:all: -r ../ubuntu-preview/requirements.txt -d ../ubuntu-preview/wheels
(cd ../ubuntu-preview && sha256sum -c wheels.sha256) && docker build -t prostickman-test-noble:v12 ../ubuntu-preview
mkdir ../hasil-ubuntu
docker run --rm --network none --cap-drop ALL --security-opt=no-new-privileges \
  --user "$(id -u):$(id -g)" --cpus 4 --shm-size 3g --read-only --tmpfs /tmp:rw,size=2g \
  -e HOME=/results -v "$NODEDIR:/node:ro" -v "$PWD:/addon:ro" -v "$ROOT:/kit:ro" \
  -v "$STOCK:/stock:ro" -v "$FAST:/turbo:ro" -v "$(realpath ../hasil-ubuntu):/results:rw" \
  -v /usr/share/fonts:/usr/share/fonts:ro -v /etc/fonts:/etc/fonts:ro \
  -v /usr/share/fontconfig:/usr/share/fontconfig:ro \
  prostickman-test-noble:v12 bash /addon/reports/v12/ubuntu/validate.sh
```

Gunakan hanya wheel yang cocok dengan daftar hash, di direktori bersih. Dalam pengujian, akses langsung PyPI dari build gagal memvalidasi sertifikat sehingga wheel publik diunduh dari host dan dipasang secara lokal. Tidak ada penonaktifan verifikasi TLS. Tiga mount font paling akhir digunakan untuk percobaan kedua. Untuk membandingkan dengan konfigurasi bawaan Ubuntu, hilangkan ketiganya dan pilih folder hasil baru. Periksa kapasitas yang tampak di dalam kontainer. Jaga semua data tetap privat.
