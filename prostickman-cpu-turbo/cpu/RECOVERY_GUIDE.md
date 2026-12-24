# Pemulihan V1.3.1

Versi ini mengubah sidik jari adaptor dan skema bukti. Simpan V1.3 beserta checkpoint lama di lokasi terpisah. Gunakan direktori kerja baru untuk V1.3.1. Untuk kembali ke versi sebelumnya, pilih kembali folder add-on, folder browser dan folder kerja yang sesuai dengan versi tersebut.

Gunakan `resume` dengan opsi asli untuk pekerjaan terputus. Perintah `pack` dan `unpack` membawa catatan subframe bersama frame valid. Keduanya tidak memindahkan persetujuan atau kelulusan QC. Verifikasi checksum arsip transfer dan pulihkan ke lokasi baru. Ulangi QC atas hasil pemulihan.

Pada adegan yang bergantung pada keadaan sebelumnya, pemulihan frame 479 dapat memerlukan 479 pemanasan lalu satu tangkapan. Catatan `work` memisahkan evaluasi, pemanasan, tangkapan, penulisan PNG ke checkpoint dan waktu masing-masing tahap. Mode canvas bawaan kit menggabungkan I/O sementara dalam waktu tangkap. Jangan menghapus atau menggandakan frame untuk mempercepat pemulihan. Mekanisme ini tetap menjaga kontinuitas keadaan adegan.

## Checkpoint V1.3

Gunakan [prosedur transfer V1.3](PANDUAN-V1.3.md) bersama direktori browser yang tepat. SHA-256 driver baru mengubah identitas runtime. Simpan backup terpisah dan jangan menyalin PNG lama ke folder kerja baru untuk memaksa cache. Ulangi QC pada hasil pulih. Checkpoint V1.3 berisi frame, catatan subtitle, identitas konfigurasi dan video bila lengkap. Periksa checksum ZIP sebelum pemulihan. Persetujuan tidak ikut dipindahkan.

# Checkpoint dan revisi

1. Gunakan direktori --work tetap pada disk lokal dengan ruang bebas cukup. CLI membuat inputs/<hash>/episode untuk snapshot dan runs/<hash> untuk PNG, manifest.json, events.jsonl, log, staging puppet dan video.mp4. Simpan semuanya secara privat. File .writer menampung lock proses, keberadaannya sendiri tidak menandakan sesi masih aktif.
2. Untuk berhenti normal, gunakan Ctrl+C sekali dan tunggu worker keluar. Setelah gangguan mendadak, pastikan semua proses terkait telah berhenti sebelum menyalin workspace. File kerja sementara tanpa catatan manifest tidak dianggap selesai. Jangan mengedit manifest atau salinan sumber.
3. Jalankan resume dengan --root, --film, --work, --width, --frames, --seed dan mode capture yang sama. Untuk produksi berizin jalankan kembali render dengan persetujuan yang masih cocok. Setiap PNG yang tercatat diperiksa terhadap hash. File hilang/rusak dijadwalkan lagi. Hasil lengkap yang masih cocok cukup diverifikasi. Bila dipaksa satu worker gunakan --single.
4. Untuk memindahkan sesi, salin folder add-on, seluruh work, episode sumber dan paket asli beserta checksum melalui penyimpanan pribadi. Periksa SHA256SUMS setelah transfer. Pasang lagi dependency pada dev. Reproduksi versi runtime, browser, font dan OS. Pindah path dapat diterima. Perubahan fingerprint membuat resume ditolak. Jika mesin berbeda, pertahankan checkpoint lama untuk pembanding dan buat render-preview baru. Jangan menggabungkan output lintas platform tanpa pembuktian.
5. Perbaiki frame spesifik dengan rerender --range 17-20 (indeks output inklusif). Untuk revisi input ubah episode kerja milik sendiri, lalu rerender tanpa --range. Periksa log reuse dan ulangi regresi dari acuan asli yang sesuai revisi. Simpan QA lama sebagai arsip. Jangan mengubah referensi supaya tes lolos.

Bila sumber korup, cache puppet rusak, kapasitas terlalu rendah, plan FAIL, WebGL2 tidak terverifikasi atau output kamera berbeda, hentikan dan diagnosis terlebih dahulu. Gunakan direktori baru untuk snapshot yang rusak. Informasi di checkpoint menyangkut aset privat. Paket distribusi add-on sengaja tidak menyertakan episode atau checkpoint penuh pengguna.

## Pemindahan V1.1

Gunakan pack dan unpack sesuai OPERASI.md. Kedua ZIP Checkpoint-1080.zip dan Checkpoint-540.zip dilengkapi checksum eksternal. Ukuran, FPS, versi browser, CPU, mode shared memory, source dan kamera harus cocok. Sediakan paket asli dan add-on terverifikasi, gunakan driver yang terpasang di salinan terpisah, lalu jalankan unpack pada work baru. Transfer tidak memasukkan persetujuan produksi atau folder QA. Wajib ulangi pemeriksaan untuk proyek tujuan. Dalam V1.1, rig yang dipakai ulang disimpan di work/rig, stok aset di work/blobs. Proyek, aset dan staging dapat direkonstruksi dari sumber yang cocok. Jangan jalankan perintah ekstraksi V1.0 untuk checkpoint V1.1.

## Arsip pengukuran V1.0 dengan format lama

ProStickman-checkpoint-540.zip hanya berisi runs/<hash>/ untuk klip uji. Isinya 480 PNG, MP4, manifest, event dan hasil gate. Sumber, aset, cache puppet dan snapshot input dapat dibuat kembali menggunakan ZIP asli yang cocok. Periksa checksum arsip, ekstrak ke folder kosong, lalu gunakan folder tersebut sebagai --work.

```sh
python turbo.py resume --root ../private-lab/dev --film ../private-lab/dev/templates/film_example/film.json --work ../restored --width 540 --frames 480 --seed 8371
```

Uji pertama memindahkan work dan episode ke jalur lain pada mesin yang sama, 480 hit dalam 4,89 detik. Uji kedua mengekstrak ZIP ringkas ke folder kosong, merekonstruksi snapshot dari dev, memverifikasi dan menggunakan kembali 480 frame dalam 4,50 detik. Bukti ada di reports/move.log dan reports/restore.log. Hasil ini tidak menjamin fingerprint yang sama di komputer lain. MP4 dan PNG tetap dapat diperiksa langsung bila fingerprint berbeda. Tidak ada persetujuan produksi dalam arsip ini.

## Mengubah panjang preview V1.1.1

Jika jumlah frame berubah, gunakan [petunjuk prefix.py](PREVIEW_PREFIX.md) untuk demo yang didukung. Pertahankan checkpoint semula. Untuk proyek lain, buat run baru dan periksa ulang terhadap acuan yang sesuai.

## Pembaruan V1.2

Lihat [panduan V1.2](PANDUAN-V1.2.md) serta [hasil dan batas verifikasi](HASIL-V1.2.md). Gunakan repair.py hanya untuk checkpoint demo yang sebelumnya lengkap. revise.py dan shot_pair.py menyediakan uji preview terpisah. Hasil eksperimen atau usulan kamera tidak memberikan persetujuan produksi.
