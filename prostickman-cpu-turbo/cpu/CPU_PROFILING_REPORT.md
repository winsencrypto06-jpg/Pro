> Hasil terkini untuk profil CPU, memori dan tulis disk ada di [laporan V1.3](HASIL-V1.3.md). Bukti mentah di reports/v13. Bagian di bawah mencatat versi terdahulu.

> [Pembaruan V1.2](HASIL-V1.2.md) mencakup pengukuran baru dan batas bukti. Data terdahulu berikut dipertahankan sebagai acuan.

# Profil CPU V1.1

## Lingkungan

Cloud Codex Debian 13 x86-64, Xeon Platinum 8573C, 5 vCPU terlihat, kuota 4 CPU (400000/100000), batas memori cgroup 32 GiB. Node 24.22.3, Python 3.12.14, Playwright 1.49.1, Chromium headless shell 131.0.6778.33 build 1148. Blender 4.3.2 Cycles CPU dan FFmpeg 7.1.5. WebGL 2.0 terverifikasi di log worker ANGLE Vulkan SwiftShader Device (LLVM 10.0.1). A memakai Subzero. Tidak ada kebutuhan GPU fisik untuk jalur pengujian ini. Lihat reports/DOCTOR.json untuk inventaris awal dan reports/v11/cold1080/events.jsonl untuk konteks render aktual.

|Uji|Total dtk|ms/frame|CPU dtk|Core rata-rata|Puncak RSS MiB|Baca MiB|Tulis MiB|
|---|---:|---:|---:|---:|---:|---:|---:|
|Asli HD 480|5.769,44|12.019,7|17.368,11|3,01|3.113,0|56,7|9.912,6|
|Turbo HD 480|3.054,08|6.362,7|10.152,00|3,32|2.605,8|70,5|475,4|
|Asli 540 480|1.305,08|2.718,9|4.335,05|3,32|1.266,4|0,1|1.214,9|
|Turbo 540 480|851,04|1.773,0|2.653,80|3,12|1.171,4|0,0|196,0|
|Asli HD 12 kontrol|130,87|10.906,1|431,33|3,30|1.305,6|0,1|274,8|
|Turbo HD 12 kontrol|94,00|7.833,4|272,93|2,90|1.170,7|0,2|13,0|

Pada dua pengukuran panjang Full HD, waktu turun 47,1%, detik CPU 41,5%, RSS puncak 16,3%, tulis 95,2%. Rata-rata core aktif meningkat. Pada 540, waktu turun 34,8%, detik CPU 38,8%, RSS puncak 7,5%, tulis 83,9%. Cache sistem berkas dan proses temporer memengaruhi I/O. Tulis mengacu ke penghitung OS untuk pohon proses. Data bukan penghitung fisik SSD. RSS gabungan dapat menghitung memori bersama lebih dari sekali. Psutil mengambil sampel setiap sekitar 200 ms. Proses sangat singkat bisa terlewat. Nilai CPU adalah jumlah detik CPU teramati per proses. Tidak mencakup beban kompilasi eksternal.

## Fase per worker Turbo, milidetik

|Uji|Siap sejak hook|Browser|Scene setup|Draw rata-rata|Capture rata-rata|Tulis PNG rata-rata|Draw + capture sesudah frame pertama|
|---|---:|---:|---:|---:|---:|---:|---:|
|Full HD|2.520,1|647,6|978,8|71,9|6.145,7|2,5|6.193,2|
|540×960|2.294,4|627,8|802,0|39,4|1.681,8|1,3|1.702,9|
|Kontrol HD|2.820,2|499,0|904,5|249,3|6.797,3|1,9|6.245,9|

Kolom siap mencakup browser dan scene, tidak dijumlahkan lagi. Draw adalah waktu panggilan renderFrame, capture juga menunggu pekerjaan WebGL tertunda. Durasi internal kompresi PNG tidak dapat dipisahkan sempurna dari readback dan sinkronisasi browser lewat antarmuka screenshot. Waktu tulis adalah tahap keluaran buffer, validasi dan fsync koordinator terpisah. Hasil pengukuran dekode dan pemrosesan PNG awal ada di reports/png.json.

Asli diluncurkan sampai log renderer dalam 3,08 dtk di HD dan 2,03 dtk di 540. Akhir FFmpeg hingga penutupan pada acuan masing-masing 53,95 dan 16,28 dtk. Waktu encode termasuk verifikasi di Turbo 59,49 dan 17,80 dtk. Titik awal pencatatan kedua jalur berbeda. Burn-in caption, shader, AA dan format PNG tidak diubah. Inti penghematan terukur berasal dari jalur total yang diuji. Pengukuran ini tidak menetapkan kontribusi kausal tiap optimasi.

## Batas interpretasi

Klip CPU menghasilkan berkas yang diputar 60 fps. Kecepatan menghasilkan frame HD termasuk setup dan encode adalah 0,157 fps. Rendering masih offline. Ada biaya kompilasi awal yang besar. Semua sampel pendek harus dibaca berdampingan dengan durasi penuh preview. Rincian kondisi simultan ada di BENCHMARK_REPORT.md.
