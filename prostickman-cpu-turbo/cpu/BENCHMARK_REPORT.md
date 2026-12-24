> Arsip hingga V1.3. Lihat [Laporan penyelesaian V1.3.1](LAPORAN-PENYELESAIAN.md) untuk status final, cakupan uji dan batasannya.

> Hasil terkini untuk waktu total dan cakupan pengujian ada di [laporan V1.3](HASIL-V1.3.md). Bukti mentah di reports/v13. Bagian di bawah mencatat versi terdahulu.

> [Pembaruan V1.2](HASIL-V1.2.md) mencakup pengukuran baru dan batas bukti. Data terdahulu berikut dipertahankan sebagai acuan.

# Benchmark CPU V1.1

Pada demo delapan detik, jalur Turbo menghemat **45,3 menit di Full HD**. Kedua resolusi mencapai target awal 1,5× pada pengukuran ini. Belum ada bukti konsisten untuk target 2× atau 3×. Keuntungan bergantung pada isi adegan, biaya kompilasi, durasi, runtime dan beban mesin.

## Render pertama, tanpa cache frame

|Adegan dan jumlah frame|Asli, detik|Turbo, detik|Rasio waktu asli terhadap Turbo|Piksel identik|
|---|---:|---:|---:|---:|
|Stasiun 1080×1920, 480|5.769,44|3.054,08|1,89×|480/480|
|Stasiun 540×960, 480|1.305,08|851,04|1,53×|480/480|
|Stasiun 1080×1920, 12 berurutan|130,87|94,00|1,39×|12/12|
|crowd|12,31|22,98|0,54×|2/2|
|studio|94,44|103,26|0,91×|2/2|
|nave|14,14|31,36|0,45×|2/2|
|night|24,82|48,41|0,51×|2/2|

Semua baris memakai 60 fps native, seed 8371, PNG screenshot, input dan resolusi yang cocok pada setiap pasangan. Empat baris akhir menguji masing-masing dua frame 540×960. Crowd memuat 13 karakter, sebagian berada di luar bingkai atau tertutup. Studio memakai kendaraan GLB bergerak, HDRI, PBR 2K, shadow map 4096, rumput, pohon dengan angin, material kaca dan percikan. Nave adalah interior, night set malam. Ini uji teknis terbatas. Hasil dua frame mencakup startup dan kompilasi yang mahal. Pada studio, tangkapan pertama melampaui timeout 30 detik di mesin asli. Pengukuran sukses memakai timeout 240 detik pada kedua sisi. Frame kedua acuan tercatat setelah selang 37,28 detik, Turbo 25,43 detik untuk draw dan capture. Jangan mengekstrapolasikan satu selang ke film penuh.

### Cara membaca perbandingan

Pengukuran eksternal mengikutsertakan startup proses, render dan encoding. Proyek acuan panjang sudah memiliki plan sebelum pengukuran. Turbo juga menjalankan verifikasi dan menulis checkpoint. Semua preview memakai satu worker. A memakai Chromium 131, SwiftShader Subzero asli. B memakai salinan terpisah Chromium 131, SwiftShader LLVM 10.0.1. Dua preview panjang B memakai --shm. Uji adegan pendek tidak mengaktifkannya. Setiap pengukuran dilakukan sekali.

Untuk sebagian baseline Full HD, kompilasi driver serta bake sempat memakai CPU secara bersamaan. Baseline 540 berasal dari tahap awal pada VM ini. **Rasio preview adalah perbandingan dua run aktual** dan belum mengisolasi dampak driver. Sebagai kontrol, 12 frame Full HD diuji bergantian tanpa proses kompilasi atau render lain yang sengaja dijalankan. Hasil kontrol mencakup waktu inisialisasi JIT yang relatif besar pada klip pendek. Skenario 480 frame tidak diulang untuk menghitung interval kepercayaan. Detail kondisi dan CPU ada di CPU_PROFILING_REPORT.md.

Waktu kontrol 12 frame mencakup seluruh proses, termasuk frame pertama dan encoding. Jika hanya mengukur 11 interval sejak berkas frame pertama tiba hingga frame ke-12, selang rata-rata adalah 9,91 detik pada acuan dan 6,25 detik pada Turbo. Rasio fase itu 1,59×. Perekam baseline memeriksa berkas setiap sekitar 0,2 detik, sementara sisi Turbo mencatat event per frame. Rasio fase ini tidak dipakai sebagai rasio keseluruhan. MP4 kontrol juga identik.

## Cache, worker, pemulihan

|Resolusi|Hit terverifikasi|Waktu CLI dari luar, detik|Resume sesudah unpack, detik internal|
|---|---:|---:|---:|
|1080×1920|480/480|12,01|7,36|
|540×960|480/480|5,35|5,47|

Cache hit membuka nol browser dan tidak melakukan encode. Waktu verifikasi ini terpisah dari percepatan render baru. Pengujian worker pada demo 540, enam frame, satu worker 23,00 detik dan dua 30,55 detik. Pilihan dari pengujian itu adalah 1 worker. Kuota empat CPU serta pemakaian internal SwiftShader membatasi pengujian nyata ke dua worker. Skenario penjadwalan hingga empat diuji lewat unit test.

SIGINT setelah dua dari enam frame meninggalkan dua checksum. Resume memakai 2 hit. Sesudah PNG indeks 3 sengaja dirusak pada salinan sementara, perbaikan memakai 5 hit. Pemaksaan indeks 3 menghasilkan 5 hit. Seluruh percobaan cocok dengan referensi asli kontinu. Bukti di reports/v11/recovery.json. Uji material wood_grain_846c58 2048×2048 memakai Cycles CPU satu thread, total dingin 257,91 detik saat beban lain aktif, pembacaan ulang 5,51 detik. Peta warna dan normal lolos pemeriksaan SHA. Angka bake tidak termasuk di rasio render.

## Eksperimen tambahan

|Uji 540×960, enam frame|Waktu proses, detik|Hasil|
|---|---:|---|
|Cache traversal mask|27,42|6/6|
|Matriks mesh statis|31,05|6/6|
|CDP PNG lossless seluruh permukaan|30,74|6/6|
|Lintasan optimasi LLVM tambahan|31,23|6/6|
|Screenshot dan --shm|25,07|6/6|

Urutan beban VM dan kompilasi berbeda. Tidak ada bukti cukup untuk mengaktifkan perubahan scene graph, CDP atau lintasan kompilator tambahan secara otomatis. Driver yang disertakan mempertahankan optimasi standar LLVM. Uji screenshot dan --shm empat frame Full HD mencatat 7,0 MiB tulis dibanding 136,9 MiB tanpa --shm pada sampel lain. Eksperimen canvas bawaan, lazy SVG, pipe FFmpeg dan pengaturan thread ada pada reports/v10/BENCHMARK_REPORT.md. Laporan terdahulu merujuk ke kondisi versi lama. Ringkasan angka saat ini ada di reports/v11/summary.json.
