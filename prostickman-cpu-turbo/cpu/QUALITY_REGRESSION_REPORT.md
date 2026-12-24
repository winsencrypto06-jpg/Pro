> Arsip hingga V1.3. Lihat [Laporan penyelesaian V1.3.1](LAPORAN-PENYELESAIAN.md) untuk status final, cakupan uji dan batasannya.

> Hasil terkini untuk kesetaraan piksel dan kegagalan editorial ada di [laporan V1.3](HASIL-V1.3.md). Bukti mentah di reports/v13. Bagian di bawah mencatat versi terdahulu.

> [Pembaruan V1.2](HASIL-V1.2.md) mencakup pengukuran baru dan batas bukti. Data terdahulu berikut dipertahankan sebagai acuan.

# Regresi dan kelayakan produksi V1.1

**Kesetaraan gambar dan bitstream lulus. Persetujuan produksi belum ada. Gerbang otomatis produksi gagal pada kedua preview.** Keduanya memakai contoh stasiun asli. Keluaran mempertahankan caption Inggris bawaan dan tidak mempunyai track VO. Klip berisi bagian awal episode 15,33 detik.

|Pemeriksaan|1080×1920|540×960|
|---|---|---|
|Frame PNG dan perbandingan RGBA|480/480 tepat|480/480 tepat|
|Piksel berubah, MAE, selisih temporal|0, 0, 0|0, 0, 0|
|SSIM dan PSNR|1 dan tak hingga|1 dan tak hingga|
|Duplikasi berurutan dan frame hilang|0 dan 0|0 dan 0|
|Durasi, PTS dan FPS|8,000 s, i/60, 60|8,000 s, i/60, 60|
|MP4 dan format|SHA sama, H.264 yuv420p|SHA sama, H.264 yuv420p|
|Caption Rubik terlukis tepat|480/480|480/480|
|Rencana, 42 gerbang|41 PASS, 1 WARN|41 PASS, 1 WARN|
|Frame checker|37 PASS, 1 FAIL|37 PASS, 1 FAIL|
|Native film|20 PASS, 1 FAIL|20 PASS, 1 FAIL|
|Kamera diam versi checker asli|31,32%|30,48%|
|Loop potongan|FAIL|FAIL|
|Rick ink-blender|13/18 metrik, 6/8 pola|13/18 metrik, 6/8 pola|
|P076, gambar baru per detik|57.1|56.9|

Kriteria regresi adalah nol perubahan piksel, tanpa toleransi SSIM pengganti. Saat RGBA sama, SSIM 1 dan PSNR tak hingga diperoleh langsung. Nilai P076 merupakan perkiraan gerak perseptual, terpisah dari pemeriksaan setiap PTS dan kemiripan array. Peta delta maksimum hitam karena semua nilai nol. Tidak ada perbedaan baru pada wajah, mata, pakaian, proporsi, pose, warna, lighting, bayangan, dust, overlay, DoF, bloom dan kamera yang muncul di gambar tersebut. Kecocokan tidak mengesahkan mutu artistik video acuan maupun semua episode lain.

## Tinjauan visual dan checker

* Lembar 12 sampel di reports/v11/views/Original-HD.png berasal dari MP4 acuan yang identik. Terlihat pergantian ekspresi petugas, jam saku, perpindahan kamera ke ibu dan anak serta jam peron. Bagian atas sanggul terpotong saat kamera mendekat. Frame checker mendeteksi kepala lady terpotong pada 10 dari 12 tick rencana 151–162, sekitar detik 5,03–5,43. Pemeriksaan proyeksi dilakukan dengan logika bawaan pada titik yang dipilih alat. Perbandingan RGBA mencakup seluruh 480 frame.
* Nilai ambang kamera diam pemeriksa asli 21%. Kode tools/measure/film_motion.py memakai patokan 30 Hz dengan k minimal satu. Pada masukan 60 fps, judul laporan native menulis 16,0 detik. Durasi sebenarnya 8 detik. Diagnostik tambahan di tests/motion_clock.py mengukur pasangan berjarak 1/30 detik pada dua fase, memakai semua 480 gambar asli tanpa menghasilkan atau mengubah video. Kamera diam terukur 15,48% dan 14,64%. Kedua angka diagnostik berada di bawah 21%. Kegagalan asli tetap tercatat dan tidak dihapus. Gunakan angka diagnostik untuk menafsirkan hasil sebelum memutuskan revisi kamera.
* Ujung potongan pertama tidak bertemu awal. Selisih 56,4 melampaui batas 12. Kesimpulan hanya untuk cuplikan ini. Loop episode penuh belum diuji. Rick mencatat selisih kecepatan kamera, warna, detail, ketajaman dan perubahan cahaya. P027 dan P142 tidak lolos. Keputusan membaca nilai severity dan holds, termasuk jika proses compare.py keluar 0. Pemeriksaan subjektif di to_judge.md tetap membutuhkan review.
* Data kata bawaan dipertahankan. Pemeriksaan teks memakai waktu g/60, penggabungan kata pendek, lead 0,1 s, posisi dan waktu operasi gambar. Audio mono dan stereo sementara pada 48 kHz melewati uji mux terisolasi dengan offset maksimum nol sampel pada sinyal aktif. Data AAC berdurasi 2,986 s untuk video uji 3 s dengan masukan 2,95 s. Tidak ada VO pengguna yang diubah, dibuat atau ditambahkan. Sinkronisasi narasi serta lip-sync nyata belum dapat dipastikan.
* Uji awal LLVM ditolak karena konfigurasi presisi. Pada frame pertama, kandidat 2 mengubah 50.721 piksel, kandidat 4 masih mengubah 12.202 piksel di karakter. Setelah penyaringan presisi tinggi Chromium dan pengaturan terkait dipulihkan, kandidat 6 dan 7 cocok. Kandidat 7 digunakan pada preview. Set uji bergerak dan PBR terpisah juga tepat pada dua frame. Ini belum membuktikan konsistensi sepanjang simulasi kompleks.
* Gerbang persetujuan mencocokkan preview, kualitas, key input, file dan konfirmasi eksplisit. Tidak ada persetujuan buatan atau render produksi. Untuk menyelesaikan materi episode, siapkan proyek, VO dan revisi kamera yang disetujui. Tetapkan baseline baru jika isi diubah. Jangan gunakan hasil di atas untuk mengesahkan episode lain.

## Bukti

SHA-256 MP4 HD kedua jalur `8f19272dcb348fee57c440691ad156f154e6e4773a4eeec8ebb24d4a52a3d937`. SHA-256 MP4 540 kedua jalur `06e47d2084b16d202c987913cba11dc94e1bbd4f637ae588ea08bc506166404f`. Lihat reports/v11/cold1080 dan cold540 untuk manifest, diff/comparison.json, diff/max_delta.png, events.jsonl serta qa/results.json dan log. Hasil mentah dan berkas ukur versi terdahulu tetap tersedia secara terpisah.

## Uji tambahan V1.1.1

Uji 56 frame revisi ekspresi lulus dengan acuan baru yang terpisah. Seluruh 56 frame, caption, dan bitstream sesuai. Perbandingan 58 frame setelah perpanjangan dan 12 frame Full HD setelah pemendekan juga tepat. Lihat PREVIEW_PREFIX.md. Hasil ini tidak mengubah kegagalan editorial di atas.
