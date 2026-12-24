# Hasil pengujian ProStickman CPU Turbo V1.2

**Target 2×–3× untuk render pertama belum terbukti.** Peningkatan terukur terbesar terjadi saat memperbaiki atau merevisi hasil yang sebelumnya sudah dirender. Produksi tetap terkunci. Semua pengujian dibatasi ke preview atau sampel. Tidak ada perubahan pada driver rilis, shader, jumlah sampel, Three.js, aset, efek atau standar kualitas. Tidak ada VO yang ditambahkan.

## Kecepatan yang dapat dibuktikan

|Pekerjaan CPU|Pembanding|V1.2 atau jalur yang dipertahankan|Percepatan|Bukti|
|---|---:|---:|---:|---|
|Revisi ekspresi, 56 frame 540 × 960|100,57 dtk|42,79 dtk|**2,35×**|56/56 dengan acuan revisi yang baru|
|Perbaikan satu PNG, 12 frame 1080 × 1920|115,88 dtk|30,64 dtk|**3,78×**|12/12 dengan checkpoint sebelum kerusakan|
|Perbaikan indeks 324, 480 frame Full HD|Tidak diulang dengan jalur lama|61,22 dtk|Tidak dihitung|480/480, satu pemanggilan gambar|
|Klip kamera usulan, 24 frame 540 × 960 tanpa cache|69,75 dtk|51,50 dtk|1,35×|24/24|
|Preview asli 8 dtk Full HD, pengukuran V1.1|5.769,44 dtk|3.054,08 dtk|1,89×|480/480|
|Preview asli 8 dtk 540 × 960, pengukuran V1.1|1.305,08 dtk|851,04 dtk|1,53×|480/480|

**Pembanding berbeda untuk tiap jenis pekerjaan.** Dua baris pertama membandingkan alur sebelumnya di Turbo dengan pemulihan atau revisi baru, dari salinan cache yang setara. Klip kamera membandingkan driver Subzero dan LLVM melalui entry point asli. Dua baris akhir memakai data dari preview delapan detik V1.1 karena jalur gambar produksi dan video tidak berubah. Pada sebagian acuan Full HD, proses kompilasi dan bake berjalan bersamaan. Kontrol 12 frame Full HD tanpa kompilasi bersamaan sebelumnya menghasilkan 1,39×. Kecepatan pemutaran 60 fps tidak berarti CPU menghasilkan 60 gambar per detik secara langsung.

Pengukuran satu pasangan per kondisi utama. Timer eksternal mencakup inisialisasi proses, rendering dan aktivitas encode bila diperlukan. Penyalinan awal data uji ke direktori masing-masing berada di luar timer. Hasil dipengaruhi pembagian CPU VM dan cache sistem. Klip kamera pertama saat instalasi dependensi mencatat 71,98 dan 69,62 detik, rasio 1,03×. Pengukuran ulang setelah instalasi menghasilkan MP4 dengan SHA-256 yang sama. Uji revisi awal memberi 2,49× dan 2,62× terhadap satu pembanding saat aktivitas instalasi berlangsung. Tabel memakai pasangan ulang tanpa beban instalasi. Lihat `reports/v12/clean*`, `replayClean` dan `selectClean`.

## Apa yang menghemat waktu

* **Revisi ekspresi.** Hanya pada demo stasiun 540 dengan seed 8371, ekspresi aksi kedua berubah dari troll ke cool. Frame 0–45 dipertahankan. Jalur sebelumnya tetap menjalankan 46 langkah simulasi. Jalur baru langsung menggambar 46–55. Dua frame penjaga 46 dan 47 harus cocok dengan hasil lama. Hanya 48–55 berbeda dari demo sebelum revisi. Seluruh frame dan teks dibandingkan dengan keluaran asli sesudah revisi. MP4 identik. Pemeriksaan terhadap acuan termasuk dalam timer baru dan terpisah dari timer lama. CPU turun dari 298,91 menjadi 84,05 detik CPU, RSS puncak dari 859,1 ke 843,3 MiB.
* **Pemulihan Full HD.** Untuk PNG ke-12 yang hilang, jalur lama menjalankan 11 langkah simulasi kemudian menggambar satu frame dan mengode ulang. Jalur baru menggambar satu frame, memeriksa seluruh hash dan menyalin MP4 yang lolos verifikasi. CPU turun dari 365,79 ke 52,83 detik CPU. RSS puncak 1.166,6 ke 1.127,3 MiB. Jalur lama mencatat 341 MB baca disk sedangkan jalur baru 0 byte baca fisik menurut sampel proses, sehingga cache OS dapat memengaruhi selisih. Pada uji 480 frame, pembentukan salinan pemulihan memerlukan sekitar 239 MB tulis. Sebagian waktu uji tersebut berimpit dengan tes utilitas. Angka 61,22 detik tidak dipakai untuk menghitung rasio. Lihat `replayHD`, `recoverHD` dan `recover480`.
* **Render dari awal.** Pengamatan enam frame 540 dengan sinkronisasi WebGL setelah setiap tahap menunjukkan kompilasi dan kerja tahap warna awal sekitar 11,21 detik. Untuk lima frame berikutnya, median komposit 1.016 ms, warna 285 ms, blur 107 ms dan mask kedalaman 73 ms. Sinkronisasi ikut menambah waktu, sehingga hasil ini mengidentifikasi bagian mahal dan tidak dipakai menghitung rasio aplikasi. Waktu screenshot biasa juga mencakup menunggu kerja WebGL.

|Percobaan driver pada demo 540|Frame|Waktu total|Rata-rata draw + capture setelah frame pertama|Piksel sama|
|---|---:|---:|---:|---:|
|LLVM rilis, kontrol|12|34,60 dtk|1.590 ms|12/12|
|A. Konversi half dengan F16C|12|40,00 dtk|1.904 ms|12/12|
|B. Interpolasi bilinear RGBA dalam satu paket|12|39,14 dtk|1.811 ms|12/12|
|C. F16C pada interpolasi saja|16|45,90 dtk|1.740 ms|16/16|
|D. Maksimum empat thread dan waktu tunggu aktif lebih singkat|12|40,81 dtk|1.652 ms|12/12|

Semua percobaan mempertahankan piksel pada sampelnya. Tidak ada bukti yang cukup untuk mengganti driver. C memiliki panjang berbeda. D berimpit dengan instalasi dependensi. MP4 dengan panjang berbeda tidak dibandingkan. Lihat `reports/v12/trials/summary.json`. Empat kandidat ini tidak diaktifkan. Pengujian kategori adegan, 1–2 worker, RAM, I/O dan alternatif capture serta encoding terdahulu tercatat di BENCHMARK_REPORT.md dan CPU_PROFILING_REPORT.md.

## Mutu dan keputusan produksi

**Kesetaraan teknis lulus pada dua preview 8 detik.** Seluruh 960 pasangan frame identik secara RGBA. MAE, beda temporal dan jumlah piksel berubah nol, SSIM 1, PSNR tak hingga. PTS berurutan, tanpa frame hilang atau duplikasi berurutan. Kedua pasangan MP4 identik per resolusi. Acuan visual adalah demo asli. Tidak ada penyesuaian resolusi, interpolasi, percepatan video atau perubahan codec. Lihat QUALITY_REGRESSION_REPORT.md untuk rincian.

**Pemeriksaan produksi belum lulus.** Demo asli mendapat 41/42 pada rencana dengan satu peringatan, 37/38 pada komposisi, 20/21 pada pemeriksa film, 13/18 metrik dan 6/8 pola Rick. Potongan delapan detik gagal loop. Pemeriksa asli melaporkan 16 detik untuk video 8 detik pada 60 fps. Diagnosis tambahan menggunakan seluruh 479 interval dengan waktu presentasi yang benar. Persentase kamera diam Full HD 16,49% dibanding nilai bawaan 31,32%. Pada 540 hasilnya 16,70% dibanding 30,48%. Ini belum mengubah keputusan pemeriksa resmi. Belum ada file VO demo untuk memvalidasi sinkronisasi suara dan bibir.

**Opsi komposisi terpisah.** Di satu titik bidik pada kata own, koordinat vertikal 0,63 menjadi 0,72 m. Posisi kamera tetap. Pemeriksa komposisi mengambil 155 sampel dari 460 tick rencana. Semua 38 pemeriksaan lulus. Kepala pada f151–162 masuk utuh di 12 dari 12 titik. Peringatan rencana masih ada karena tubuh terlihat utuh pada 57% dari target setidaknya 65%. Lima PNG sampel Full HD dan 24 frame video 540 pada detik 5,033–5,433 cocok antara kedua mesin untuk usulan yang sama. Selisih absolut rata-rata dua sampel ujung film adalah 0,765 pada 270 × 480. Ini hanya pemeriksaan dua gambar mentah. Loop video episode utuh belum dievaluasi. Tidak ada render ulang produksi atau penggantian demo dengan usulan ini.

Buka `previews/Tinjau-Kamera.html` secara lokal untuk meninjau perbedaan komposisi. Halaman diuji pada lebar 360 dan 1.152 piksel. Untuk mereproduksi pengujian, baca PANDUAN-V1.2.md. Lihat STATUS.md untuk cakupan 20 poin.

## Pemulihan tambahan dan pengujian Linux

* Pada salinan 12 frame yang juga memiliki MP4 rusak, satu PNG dipulihkan dan video dikode ulang. Seluruh checksum cocok dengan hasil semula. Waktu 69,38 detik berimpit dengan pengujian Ubuntu dan tidak digunakan untuk rasio. Lihat `reports/v12/recoverVideo`.
* Seluruh 46 tes otomatis lulus di Debian 13 dan di kontainer Ubuntu 24.04.5 LTS pada VM yang sama. Kontainer memakai Node 24.22.3, Python 3.12.3 dan FFmpeg 6.1.1, tanpa GPU atau jaringan ketika menguji. Docker melaporkan driver cgroup none dan tidak menerapkan batas RAM 10 GiB. Yang terdeteksi adalah batas VM 32 GiB dan 4 CPU. Tempat sementara 1 GiB memicu penghentian aman pada tes unpack karena tidak menyisakan cadangan. Uji ulang dengan 2 GiB lulus.
* Di Ubuntu, pengujian awal empat frame 540 menghasilkan kesamaan internal 4/4, caption dan bitstream identik, serta empat hit saat resume. Durasi jalur asli 17,01 detik dan Turbo 20,87 detik. Setelah menyamakan direktori font, pengujian ulang menghasilkan 4/4, bitstream dan caption identik, serta empat hit. Durasi 34,12 dan 49,45 detik berimpit dengan uji pemulihan lain. Startup mendominasi potongan sesingkat ini.
* Perbandingan langsung lintas OS menemukan 486–487 piksel berbeda per frame pada area subtitle. Selisih maksimal 52 tingkat kanal. Setelah direktori font sistem dan Fontconfig Debian dipasang hanya-baca ke kontainer, keempat PNG identik dengan acuan Debian. Ini belum mengisolasi pengaruh masing-masing file font dan konfigurasi. Sidik jari runtime kedua lingkungan masih berbeda. Jangan memakai cache silang. Lihat `reports/v12/cross-os.json`, `cross-os-fonts.json` dan `ubuntu/`.
* Berkas asli dipastikan tetap sama lewat 1.206 checksum skill, satu BACA_DULU.md, dan SHA-256 ZIP `dc0b188727049c570d3fdf255f2f12f48894d34aa130dc7713266c64abab70d9`. Bukti tersimpan di `reports/v12/integrity.json`.

Pengujian ini belum mencakup Windows, mesin fisik lain, VPS independen, validasi VO asli, simulasi panjang atau tiga hingga empat worker nyata. Kuota VM membatasi eksperimen ke satu dan dua worker. Mode konservatif tetap berlaku untuk proyek yang belum terbukti aman. Tidak ada persetujuan yang dibuat atau diwariskan.
