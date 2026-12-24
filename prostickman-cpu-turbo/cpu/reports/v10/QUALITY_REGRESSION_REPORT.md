# Regresi kualitas

**Kesetaraan teknis lulus untuk klip yang diuji. QA film gagal. Produksi terkunci.** Cuplikan disertakan sebagai bukti pengujian pribadi. Bukan film final atau persetujuan visual.

## Metode dan hasil

Acuan adalah templates/film_example bawaan, 0–8 detik pertama dari 460 tick plan 30 fps. Kamera, framing, ekspresi, bentuk tubuh, subtitle, waktu, pakaian, lingkungan, layer, set platform, gerak jarum jam, debu, efek, render target dan shader tetap sama. Seed 8371 pada kedua jalur. Semua 480 panggilan render menghasilkan gambar sendiri pada waktu g/60 detik. Tidak ada filtrasi interpolasi pada video, penggandaan frame atau pergantian template. Penilaian menggunakan PNG sebelum kompresi video.

|Pengujian|Hasil|
|---|---|
|540×960, 60 fps|480/480 RGBA tepat, 0 piksel berubah, 0 frame berurutan identik, 0 frame hilang|
|Perubahan antargambar|MAE selisih temporal 0 untuk seluruh 479 pasangan|
|Metrik|MAE 0, PSNR tak terhingga, SSIM 1 untuk semua frame. Nilai eksak diterapkan saat semua byte RGBA sama. Jalur nonidentik diuji pada perbedaan satu piksel.|
|MP4|H.264 yuv420p, 480 PTS mulai dari 0, langkah 1/60 detik, 8 s. SHA-256 keduanya 06e47d2084b16d202c987913cba11dc94e1bbd4f637ae588ea08bc506166404f|
|1080×1920, 60 fps|4/4 frame pertama tepat dan SHA-256 video sampel sama. Tidak ada preview panjang Full HD.|
|Antargangguan|6/6 tepat setelah SIGINT. 6/6 tepat setelah kerusakan PNG. 0 perbedaan pada sampel dengan 1 dan 2 worker.|

Peta reports/full-preview-check-pixels/max_delta.png adalah maksimum per piksel segala kanal pada seluruh klip. Hitam murni berarti seluruh delta nol. comparison.json memuat hasil per frame. Kesetaraan seluruh piksel turut mencakup karakter, wajah, transparansi yang sudah dikomposisi, garis tepi, bayangan, DoF, debu, bloom dan subtitle yang benar-benar terlihat. Tidak ada uji alpha film transparan terpisah atau penilaian anatomi otomatis. Tinjauan visual mencakup cuplikan per detik dan detail frame 324. Kepala stasiun mengangkat jam, ekspresi berubah, kamera melewati rel dan dua figur lain. Bagian karakter terpotong di tepi saat kamera bergerak sekitar detik 4 dan 6. Pada 5,4 detik sanggul perempuan menyentuh dan melewati batas atas di gambar asli.

## Hasil checker asli

Kedua video identik hingga bitstream. Checker produksi dijalankan pada salinan Turbo yang memiliki hash video itu. Pemeriksaan kamera dan geometri menggunakan plan asli. Lihat reports/qa/ dan log per checker. Angka tertentu mengacu pada keseluruhan plan sebagai konteks untuk potongan delapan detik. Angka tersebut tidak mengesahkan film lengkap.

* film_plan.py check memberi 41 PASS, 1 WARN, 0 FAIL. Tubuh utuh pada frame wajah 57% dibanding target ≥65%.
* frame_checks/check.mjs memberi 37 PASS, 1 FAIL. head_cut pada lady untuk 10 dari 12 tick plan 151–162, terburuk tick 162. Checker geometri internal memakai seed 7 dan skala diagnostik sendiri. Konfirmasi visual pada frame output 324.
* check_film.py memberi 20 PASS, 1 FAIL. Kamera benar-benar diam pada 30,48% frame (batas ≤21%). Nol freeze panjang, flicker A-B-A, flash tidak terencana atau lompatan yang tidak dijelaskan. Pusat kepala di area caption 2,2% dengan ambang ≤3%. Pemeriksaan ini tidak menyatakan semua subtitle terbaca atau sinkron dengan narasi.
* check_loop.py gagal dengan MAE sambungan 56,4 dibanding batas 12. Demo dirancang kembali ke awal setelah keseluruhan film. Potongan ini berakhir sebelum itu. Film lengkap tidak diuji.
* Rick's Clips ink-blender berjalan sampai selesai. 13 dari 18 kriteria aktif dalam rentang, 4 dikecualikan. Lima di luar rentang adalah kecepatan kamera, kekayaan warna, ketajaman, detail tepi dan variasi terang. 6 dari 8 pola aktif cocok, P027 dan P142 tidak cocok pada akhir potongan. Pengukuran P076 lulus pada 56,9 perubahan visual terdeteksi per detik. Ini ukuran ambang gerak visual pada checker. Jumlah frame aktual diverifikasi terpisah melalui PTS dan PNG. Penilaian manual penuh 104 pola belum dilakukan.
* Tidak ada berkas VO pada proyek. Kedua klip hening. Analisis pace dari words.json tidak membuktikan tempo maupun sinkronisasi audio. Tidak ada perubahan, pemotongan atau penggantian VO. Tidak ada klaim lulus aturan audio.

## Keputusan

Tidak mengubah film acuan untuk mengejar skor. Jangan promosikan preview ini ke produksi. Untuk proyek yang akan dirilis, perlukan persetujuan storyboard dan karakter serta preview Full HD sendiri dengan QA bersih. Atasi framing dan tempo pada proyek tersebut secara terpisah, periksa akhir film dan audio saat tersedia, kemudian ukur ulang. Percobaan yang belum dibuktikan setara tidak menjadi default.
