# ProStickman CPU Turbo V1.3 — hasil dan QC

**Dua uji Full HD 60 frame dari awal menghasilkan 2,06× dan 2,00×.** Rasio jumlah waktu mesin asli terhadap jumlah waktu Turbo adalah 2,03×. Uji pertama menghemat 7 menit 22 detik. Semua PNG dan MP4 cocok persis, termasuk saat urutan pengujian dibalik. Target 2× belum konsisten di semua ukuran dan durasi. Belum ada uji render pertama yang mencapai 3×. **Produksi terkunci.**

**Preview 8 detik di 540 × 960** memerlukan 978,77 detik dengan driver V1.3. Semua 480 gambar, waktu tampil, teks dan video cocok dengan acuan arsip. Pengukuran 1,33× lintas sesi di bawah target awal 1,5×. Pengukuran V1.1 yang terdahulu memakai 851,04 detik pada klip ini. V1.3 kali ini lebih lambat dari catatan tersebut. Karena kondisi VM tidak disamakan antar-sesi, driver lama tetap menjadi pilihan default.

Gunakan [tinjauan video](previews/Tinjau-Render-V13.html), [usulan kamera](previews/Tinjau-Kamera-V13.html) atau [panduan menjalankan uji](PANDUAN-V1.3.md). Semua data V1.3 ada di reports/v13. Seluruh angka mengacu pada preview dan tidak memprediksi waktu episode lengkap.

## Pengukuran CPU dari awal

|Ukuran · frame|Asli, dtk|Turbo, dtk|Percepatan|Hemat waktu|ms/frame termasuk persiapan, A → B|PNG sama|
|---|---:|---:|---:|---:|---:|---:|
|1.080 × 1.920 · 60 (1)|858,37|416,24|**2,06×**|51,5%|14.306 → 6.937|60/60|
|1.080 × 1.920 · 60 (2)|872,39|435,57|**2,00×**|50,1%|14.540 → 7.259|60/60|
|1.080 × 1.920 · 12|180,65|100,67|**1,79×**|44,3%|15.054 → 8.389|12/12|
|540 × 960 · 60|237,54|137,57|**1,73×**|42,1%|3.959 → 2.293|60/60|
|540 × 960 · 480¹|1.305,08|978,77|**1,33×**|25,0%|2.719 → 2.039|480/480|

Empat pasangan pertama mulai dari proses dan direktori kerja baru di VM yang sama. Pada Full HD 60 frame, Turbo berjalan lebih dahulu di uji (1) dan mesin asli lebih dahulu di uji (2). Pada dua sampel lain hanya satu pengukuran per jalur. Turbo lebih dahulu di 540 dan acuan lebih dahulu pada 12 frame. Setiap pasangan menggunakan film stasiun, kamera asli, aset yang sama, seed 8371, 60 fps, screenshot PNG, H.264 CRF 20 yuv420p. Alur A menggunakan Chromium 131 dengan SwiftShader Subzero asli. Alur B memakai salinan privat Chromium yang sama, SwiftShader LLVM V1.3 dan memori bersama untuk buffer browser. Keduanya menjalankan WebGL 2.0 di CPU. Tidak ada cache frame, interpolasi, penggandaan atau pemotongan timeline di dalam masing-masing sampel.

Timer eksternal meliputi persiapan input dan rencana, startup, render, penyimpanan, encoding dan verifikasi dalam proses. Instalasi, pembangunan biner, QA editorial dan perbandingan lintas jalur di luar timer. Cache OS tidak dikosongkan. Data /proc/stat pada Full HD 60 uji pertama menunjukkan waktu CPU yang diambil host virtualisasi sebesar 58,64% untuk A dan 41,23% untuk B. Batas CPU cgroup tercapai pada 78,17% dan 3,03% periode. Dalam uji kedua, bagian waktu yang diambil host sebesar 58,44% dan 41,05%. Persentase periode dengan pembatasan CPU tercatat 77,37% dan 1,79%. Angka tersebut berlaku untuk sistem dan grup proses. Keduanya dipengaruhi kebutuhan CPU dan kondisi VM. Rasio memakai waktu riil tanpa koreksi. Dua pasangan ini belum cukup untuk menjamin 2× di mesin lain.

¹ Baris delapan detik memakai acuan Subzero lama di reports/v11/golden yang sudah memiliki rencana dan pengukuran Turbo V1.3 baru dengan proses dari nol. Adapter render sama dengan V1.2. Ketika pengujian dimulai, opsi driver dipilih melalui lokasi browser. Hash driver baru ada dalam proof.json. Perbandingan piksel sah untuk input yang diverifikasi. Waktu lintas sesi tidak setara dengan pasangan uji baru. Full HD delapan detik versi terdahulu tidak dihitung sebagai hasil V1.3.

## Sumber daya

|Ukuran · frame|Detik CPU, A → B|Puncak RSS, MiB|Tulis, MiB|Baca, MiB|
|---|---:|---:|---:|---:|
|1.080 × 1.920 · 60 (1)|2.986,1 → 1.028,2 (−65,6%)|1.946,1 → 1.435,6 (−26,2%)|1.326,8 → 55,6 (−95,8%)|51,35 → 1,10|
|1.080 × 1.920 · 60 (2)|3.005,5 → 1.079,5 (−64,1%)|1.944,4 → 1.422,1 (−26,9%)|1.327,1 → 55,7 (−95,8%)|5,46 → 173,39|
|1.080 × 1.920 · 12|603,2 → 224,1 (−62,9%)|1.339,9 → 1.191,2 (−11,1%)|308,5 → 13,9 (−95,5%)|0,00 → 0,00|
|540 × 960 · 60|786,6 → 300,0 (−61,9%)|981,6 → 863,8 (−12,0%)|186,5 → 24,9 (−86,7%)|0,00 → 0,00|
|540 × 960 · 480¹|4.335,1 → 2.322,0 (−46,4%)|1.266,4 → 1.198,5 (−5,4%)|1.214,9 → 198,2 (−83,7%)|0,06 → 0,29|

Debian 13, Intel Xeon Platinum 8573C, lima CPU logis terlihat, kuota efektif empat CPU dan RAM cgroup 32 GiB. CPU diakumulasikan untuk pohon proses, bukan durasi pengguna. RSS dapat menghitung memori bersama berulang. I/O dari penghitung proses dipengaruhi cache dan tmpfs, dengan sampel sekitar setiap 0,2 detik. Nilai nol bukan jaminan tanpa pembacaan. Uji Full HD 60 pertama menghemat 65,6% detik CPU dan sekitar 26,2% RSS puncak. Hanya rasio waktu nyata dipakai untuk menilai target.

## Profil

|Ukuran · frame|Browser B, dtk|Siap B, dtk|Frame pertama B, dtk|Median draw / capture / tulis B, ms|Encode + verifikasi B, dtk|Selang rata-rata setelah frame pertama A → B, ms|
|---|---:|---:|---:|---:|---:|---:|
|1.080 × 1.920 · 60 (1)|1,38|3,46|24,69|44,3 / 6.059,3 / 3,4|11,27|13.790 → 6.342|
|1.080 × 1.920 · 60 (2)|2,00|4,24|24,66|41,7 / 6.511,2 / 1,6|11,19|13.987 → 6.606|
|1.080 × 1.920 · 12|1,56|3,55|22,07|50,9 / 6.359,8 / 0,4|2,88|13.743 → 6.348|
|540 × 960 · 60|1,37|3,09|18,11|35,4 / 1.807,2 / 0,7|3,43|3.685 → 1.872|
|540 × 960 · 480¹|2,06|3,29|17,88|35,3 / 1.863,0 / 0,7|28,07|2.676 → 1.931|

Waktu browser, siap dan frame pertama dihitung kumulatif dari awal tahap render Turbo. Median mengabaikan frame pertama. Pengambilan screenshot menunggu pekerjaan WebGL dan pemrosesan PNG. Timer tersebut tidak memisahkan komputasi shader dari kompresi PNG. Selang A dihitung dari pengamatan file pada interval sekitar 200 ms dan B dari event frame. Perbandingan selang ini hanya untuk diagnosis. Log asli memuat peringatan lama tentang pola patch bloom yang tidak ditemukan. Tidak ada perubahan shader untuk menghilangkan peringatan.

## Perubahan yang diuji

Versi ini mempertahankan Three.js, karakter, animasi, geometri, material, pencahayaan, bayangan, kamera, efek, jumlah sampel dan codec. Di driver uji, pembacaan tetangga tekstur diatur berpasangan dan dihitung paralel pada CPU AVX2 dan F16C. Filter bilinear tetap memperhitungkan empat tetangga, empat kanal dan nilai batas yang sama. Lingkup penerapan dan fallback LLVM di [catatan driver](driver/README.md). Batas tiga thread internal berbeda dari jumlah worker. Satu browser dipakai di semua uji waktu V1.3 di atas.

|Pilot 16 frame 540 × 960|Waktu, dtk|CPU, dtk|Pertama, dtk|Selang berikutnya, ms|
|---|---:|---:|---:|---:|
|LLVM lama|58,87|142,72|16,98|2.325|
|SIMD, pool bawaan|54,99|123,02|16,72|1.970|
|Konfigurasi INI diabaikan|51,91|118,74|16,63|1.912|
|Batas satu thread|56,47|59,79|14,96|2.284|
|Batas dua thread|55,38|82,73|18,63|2.005|
|Batas tiga thread, dipilih|49,59|92,40|14,97|1.860|
|Kompilasi cepat|50,44|97,92|14,41|1.977|
|Kompilasi cepat + inline|51,25|96,19|15,29|1.944|

Acuan awal sebelum perubahan driver memakai 74,22 detik pada timer internal renderer. Waktu pilot Turbo memakai timer CLI, jadi rasio pilot terhadap acuan tidak dijadikan pengukuran utama. Seluruh pilot cocok untuk 16 gambar dan MP4. Opsi INI tidak membatasi pool pada pengujian tersebut. Batas kemudian diterapkan di kode SwiftShader. Pemilihan tiga thread mengikuti hasil pilot. Eksperimen kompilasi cepat dan inline tidak dipasang. Beban mesin dapat memengaruhi urutan hasil.

Uji awal menemukan 28.696 perbedaan representasi NaN dari 8.388.608 keluaran kanal FP16. Versi ini mempertahankan urutan operan asli. Uji ulang terhadap fungsi LLVM menghasilkan nol perbedaan pada 16.777.216 keluaran kanal dua format. Uji skalar bilangan hingga dan pengulangan memakai AddressSanitizer serta UBSan masing-masing lulus 8.388.608 keluaran, tanpa pemeriksaan kebocoran memori. Pengujian tambahan AVX-512 hanya mengukur fungsi secara terisolasi. Tidak disertakan sebagai jalur render atau bukti percepatan film.

## Kesetaraan gambar dan keputusan editorial

* Setiap pasangan lulus perbandingan piksel. MAE dan selisih temporal nol, SSIM 1, PSNR tak hingga. Lima perbandingan mencakup sebagian indeks yang sama. Tidak ada frame yang hilang atau duplikat berurutan. Setiap MP4 asli dan Turbo identik per pasangan. Caption 480/480 sesuai di preview delapan detik. Peta perbedaan dan hasil per frame ada di subfolder diff untuk tiap pengukuran.
* QC demo asli masih menolak produksi. Pemeriksaan komposisi lulus 37/38. Sanggul terpotong pada 10 dari 12 titik di f151–162. Pemeriksa film lulus 20/21. Kamera tercatat diam 30,48% terhadap batas 21%. Skor Rick 13/18 metrik dan 6/8 pola. P027 dan P142 gagal. Perhatikan kecepatan kamera, intensitas warna, detail, ketajaman dan variasi cahaya. Selisih loop klip sebesar 56,4 melampaui batas 12. Klip hanya memuat awal film, jadi hasil ini tidak menentukan sambungan dua ujung film lengkap.
* Pemeriksa gerak bawaan membaca 16 detik untuk video delapan detik. Pengukuran tambahan memakai 479 interval dan waktu presentasi sebenarnya, menghasilkan 16,70% kamera diam. Ini diagnosis terpisah. Hasil resmi dan batas mutu tetap berlaku. Tidak ada VO asli untuk memeriksa sinkronisasi narasi atau bibir.
* Salinan usulan kamera menggeser posisi kamera pada kata “stopped” sejauh 48 cm ke belakang dan menurunkan titik bidik 18 cm, mempertahankan lensa 24 mm. Pada “own” titik bidik naik 9 cm. Rencana lulus 42/42. Proporsi bingkai wajah dengan tubuh utuh naik dari 57% ke 68%, target minimal 65%. Komposisi lulus 39/39 pada 155 dari 460 titik rencana. Lima PNG usulan sama di kedua renderer. Pemeriksaan visual menunjukkan kaki petugas dan sanggul terlihat pada sampel pilihan. Nilai ini tidak menggantikan QC demo asli atau menjamin kelulusan seluruh video usulan.
* Tidak ada render produksi, standar baru atau persetujuan yang dibuat. Pemeriksaan manual artistik dan persetujuan pengguna atas preview serta QC masih dibutuhkan setelah kendala terselesaikan.

## Integritas dan pemulihan

Semua 1.206 file skill dan BACA_DULU.md terverifikasi. SHA-256 ZIP sumber tetap `dc0b188727049c570d3fdf255f2f12f48894d34aa130dc7713266c64abab70d9`. Paket add-on terpisah. Checkpoint 480 frame di 540 dan 60 frame Full HD berhasil dipulihkan dari ZIP di folder baru, masing-masing tanpa worker render atau encoding ulang. Pemulihan ini dilakukan pada VM yang sama. Jangan memasukkan waktu pemulihan ke waktu render pertama.

Seluruh 61 tes otomatis lulus di Debian 13 dan kontainer Ubuntu 24.04 di VM yang sama. Pada Ubuntu empat frame 540 × 960, subtitle dan MP4 identik. Waktu sampel pendek ini 31,46 detik pada acuan dan 49,67 detik pada Turbo. Uji lingkungan tersebut berbagi sumber daya dengan pemeriksaan lain, memakai cakupan timer berbeda dan tidak dipakai untuk perbandingan kecepatan utama. Uji pemutar mencakup lima pengukuran dengan empat pasangan klip unik. Bukti tersimpan di reports/v13/checks. Lihat [cakupan 20 poin](STATUS.md) untuk bagian yang belum tervalidasi dan [daftar perubahan](FILES.md) untuk daftar file.
