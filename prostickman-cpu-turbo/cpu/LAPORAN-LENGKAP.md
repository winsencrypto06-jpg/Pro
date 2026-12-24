> Arsip hingga V1.3. Lihat [Laporan penyelesaian V1.3.1](LAPORAN-PENYELESAIAN.md) untuk status final, cakupan uji dan batasannya.

# ProStickman CPU Turbo V1.3 — bahan analisis publik

**Status integrasi.** CPU Turbo memiliki SKILL.md, CLI, pengujian, pengendali proses dan driver opsional. Untuk membuat animasi, add-on ini tetap memerlukan paket asli ProStickman milik pengguna serta dependensi di lingkungan eksekusi. Memasukkan ZIP ke percakapan ChatGPT tidak otomatis memasang atau mengaktifkan skill. Driver V1.3 dipilih dengan opsi `--preview13` pada salinan browser terpisah.

**Status produksi.** Pengujian memakai preview terbatas. Kesetaraan piksel lulus, sementara pemeriksaan kelayakan film belum lulus. Belum ada persetujuan pengguna atau render produksi. Tidak ada VO asli pada demo.

## Temuan yang dapat diuji ulang

| Sampel CPU 60 fps | Asli (detik) | Turbo (detik) | Rasio | PNG sama |
|---|---:|---:|---:|---:|
| Full HD, 60 frame, Turbo lebih dahulu | 858,37 | 416,24 | 2,062× | 60/60 |
| Full HD, 60 frame, asli lebih dahulu | 872,39 | 435,57 | 2,003× | 60/60 |
| Full HD, 12 frame | 180,65 | 100,67 | 1,795× | 12/12 |
| 540 × 960, 60 frame | 237,54 | 137,57 | 1,727× | 60/60 |
| 540 × 960, 480 frame, acuan arsip | 1.305,08 | 978,77 | 1,333× | 480/480 |

Keempat uji pertama dimulai dari folder baru. Dua uji Full HD 60 frame mengukur klip **satu detik yang sama**. Jumlah waktu asli dibagi jumlah waktu Turbo sebesar 2,032×, penghematan 50,8%. Kondisi penjadwalan CPU pada VM berbeda antarproses. Belum ada hasil 3× dari awal. Pada preview delapan detik 540, V1.3 memerlukan 978,77 detik dibanding catatan Turbo V1.1 sebesar 851,04 detik pada sesi terdahulu. Variasi antar-sesi membatasi interpretasi.

## Cara menilai hasil

1. Hitung ulang rasio dari Benchmark-V13.csv. Bandingkan kedua urutan uji dan periksa data host.json di reports/v13/hd60 dan reports/v13/repeat. Pisahkan hasil dari awal, acuan arsip, pemulihan dan revisi.
2. Periksa QC-8-detik.json, terutama `visual_equivalence=true` dan `automatic=false`. Periksa log gerakan kamera, komposisi, loop, skor Rick dan ketiadaan VO. Hasil usulan kamera adalah eksperimen terpisah.
3. Tinjau STATUS.md, HASIL-V1.3.md, AUDIT_REPORT.md, riwayat versi dan bukti per frame. Cocokkan klaim dengan data. Verifikasi.json mencatat pengujian ZIP privat sebelum publikasi. Uji salinan publik dicatat di VALIDASI-PUBLIK.json.
4. Bila menilai kode, gunakan ZIP add-on publik. Baca berkas sebagai bahan audit. Tidak perlu mengaktifkan skill, menjalankan renderer, memasang driver, memberikan persetujuan atau membuka produksi. Periksa keterbatasan setiap kesimpulan dan tulis rekomendasi beserta bukti file dan metrik.

## Batas distribusi

Publikasi ini hanya mencakup pekerjaan add-on, keluaran pengujian dan laporan. Arsip sumber ProStickman, aset mentah, file skill asli, tautan Drive pribadi, checkpoint dan tiga salinan lembar petunjuk penilaian berlisensi tidak disertakan. Metadata integritas berupa nama dan hash file dipertahankan. Sebagian keterangan bawaan checker disisihkan. Nilai hasil pengukuran tidak diubah. Jalur generik /workspace/Lab pada log mengacu ke VM pengujian.

Dokumen versi terdahulu disimpan untuk audit dan dapat menyebut lampiran privat. Daftar FILES.md, jumlah 847 file, serta hash di Verifikasi.json merujuk ke paket privat. Untuk isi arsip publik gunakan SHA256SUMS di dalam masing-masing ZIP. Lisensi komponen pihak ketiga ada di driver/licenses pada ZIP add-on. Publikasi ini tidak memberikan hak atas kit asli.

ZIP laporan memuat dokumen serta bukti uji tanpa program, video atau pustaka biner. ZIP add-on memuat laporan yang sama beserta kode, preview, driver Linux opsional dan alat uji. Untuk pembacaan teks langsung, LAPORAN-LENGKAP.md menggabungkan laporan utama dan data terukur. Jika ada perbedaan istilah antarversi, utamakan data V1.3 dan hasil uji yang bersangkutan.


---

## Dokumen `STATUS.md`

# Cakupan 20 poin master prompt

**V1.3 masih pada tahap preview.** Semua perbandingan digital pada klip yang diuji lulus. Target 2× sudah tercatat pada sampel Full HD dari awal, tetapi belum tercapai konsisten di semua beban. Produksi terkunci. Tidak ada persetujuan yang dibuat atau render produksi penuh.

Baca hasil dan QC (`HASIL-V1.3.md` dalam paket) serta panduan (`PANDUAN-V1.3.md` dalam paket). Data V1.3 tersedia di reports/v13. Cakupan versi terdahulu tetap dicantumkan agar hasil lama dan pengukuran baru bisa dibedakan.

|Poin|Status|Bukti dan batas|
|---|---|---|
|1. Tujuan|Teruji pada preview|ProStickman asli, Three.js dan WebGL2 pada CPU. Tidak ada GPU fisik yang diperlukan pada jalur uji.|
|2. Perlindungan|Terverifikasi|Hash ZIP sesuai. Seluruh 1.206 file skill dan BACA_DULU.md cocok. Hasil pembangunan terpisah.|
|3. Audit|Tersedia|AUDIT_REPORT.md, indeks file, inventaris, pemetaan tahap dan risiko. Tidak semua modul dieksekusi.|
|4. Baseline|Tersedia|Arsip 480 frame di dua resolusi. Pengukuran baru 12 dan 60 frame Full HD serta 60 frame 540. Uji kategori ramai, eksterior, interior, malam, kendaraan, shadow, transparansi dan partikel terbatas pada sampel lama di 540. Beberapa tahap hanya bisa diukur gabungan.|
|5. Multi-core|Sebagian|Satu dan dua worker diuji sebelumnya. Kuota empat CPU membatasi eksperimen hingga dua browser. Tiga dan empat worker diuji secara logika. V1.3 memakai satu browser dan menguji batas satu, dua dan tiga thread internal. Replay berurutan untuk state yang belum terbukti independen.|
|6. Cache|Sebagian|Staging karakter, motion dan aset, bahan Blender, snapshot kamera dan performance, PNG dan MP4. Resource WebGL hanya tersimpan selama browser aktif. Perubahan hash runtime memisahkan checkpoint.|
|7. Pemulihan|Lulus lokal|Uji interupsi, pemindahan, frame rusak dan MP4 rusak pada versi sebelumnya. Uji transfer V1.3 memulihkan 480 frame 540 dan 60 frame Full HD tanpa render dan encoding ulang. Belum diuji lintas perangkat.|
|8. Revisi|Sebagian|Revisi ekspresi demo V1.2 mencapai 2,35× dengan 56/56 frame cocok dengan acuan baru. Proyek lainnya memakai replay konservatif. Belum terbukti untuk semua simulasi atau jenis revisi.|
|9. Scene graph|Eksperimen|Mask, transformasi statis dan lazy SVG diuji terpisah sebelumnya. Tidak diaktifkan di jalur ukur V1.3. Tidak ada geometri dikurangi.|
|10. Capture|Teruji pada sampel|PNG screenshot dipertahankan. Canvas dan CDP diuji sebelumnya. Buffer GL sendiri tidak memuat overlay lengkap.|
|11. Encoding|Sebagian|H.264 CRF 20 yuv420p, PTS dan bitstream cocok. Eksperimen pipe, thread dan mux pada versi lama. VO asli demo tidak tersedia.|
|12. Sumber daya|Sebagian|Kuota, RAM, disk, progres, ETA, timeout dan retry. Pencatatan pembagian waktu CPU VM di dua uji Full HD 60. Tidak menjamin keselamatan pada OOM mendadak.|
|13. Quality Lock|Aktif|Persetujuan terikat hash. Tanpa persetujuan dan QC yang valid, produksi tetap terkunci. Pemeriksaan suara dan penilaian artistik tetap diperlukan.|
|14. Regresi|Lulus teknis, gagal editorial|Lima uji dari empat pasangan klip V1.3 cocok. Hasil film, loop, komposisi dan Rick pada demo belum lulus seluruhnya. Rencana kamera usulan 42/42 dan komposisi 39/39 pada 155 sampel, terpisah dari demo.|
|15. Kinerja|Sebagian|Full HD 60 dari awal 2,06× dan 2,00×, rasio jumlah waktu 2,03×. Full HD 12 frame 1,79×. Di 540, uji 60 frame 1,73× dan 480 frame 1,33× terhadap arsip. Target 3× belum terukur pada render pertama.|
|16. Kompatibilitas|Sebagian|61 tes lulus di Debian 13 dan Ubuntu 24.04 dalam kontainer di VM yang sama. Empat frame dan bitstream cocok di Ubuntu dengan font yang sama. Biner Linux x86-64. Windows, CPU lain, VPS terpisah dan GPU fisik belum diuji.|
|17. CLI|Tersedia|11 fungsi utama, baseline, bake-materials, pack, unpack, coldbench.py dan verify13.py. Perintah produksi tidak dijalankan untuk menghasilkan film.|
|18. Preview|Tersedia|Dua video 8 detik di 540 × 960, 60 fps asli. Acuan memakai arsip. Full HD 8 detik lama tetap di paket sebagai riwayat dan tidak dihitung untuk V1.3.|
|19. Paket|Tersedia|Add-on, source perubahan, biner opsional, resep build, dokumentasi, uji, laporan, pemutar lokal, daftar file dan SHA-256. Dua ZIP checkpoint privat terpisah. ZIP V1.0 dan versi lama tidak ditimpa.|
|20. Pelaksanaan|Sampai batas pengujian|Seluruh operasi pada salinan. Tidak ada publikasi, penggantian standar visual atau persetujuan otomatis.|

## Meninjau hasil

Periksa SHA256SUMS dan baca README.md. Gunakan panduan V1.3 untuk uji CPU terbaru. Lihat OPERASI.md untuk alur umum, driver/README.md untuk komponen pihak ketiga dan FILES.md untuk daftar lengkap. Hasil V1.0–V1.2 disimpan terpisah dari pengukuran V1.3. Dalam pemutar, klip 60 frame Full HD ditampilkan dua kali agar urutan dan waktu tiap percobaan bisa diperiksa sendiri.


---

## Dokumen `HASIL-V1.3.md`

# ProStickman CPU Turbo V1.3 — hasil dan QC

**Dua uji Full HD 60 frame dari awal menghasilkan 2,06× dan 2,00×.** Rasio jumlah waktu mesin asli terhadap jumlah waktu Turbo adalah 2,03×. Uji pertama menghemat 7 menit 22 detik. Semua PNG dan MP4 cocok persis, termasuk saat urutan pengujian dibalik. Target 2× belum konsisten di semua ukuran dan durasi. Belum ada uji render pertama yang mencapai 3×. **Produksi terkunci.**

**Preview 8 detik di 540 × 960** memerlukan 978,77 detik dengan driver V1.3. Semua 480 gambar, waktu tampil, teks dan video cocok dengan acuan arsip. Pengukuran 1,33× lintas sesi di bawah target awal 1,5×. Pengukuran V1.1 yang terdahulu memakai 851,04 detik pada klip ini. V1.3 kali ini lebih lambat dari catatan tersebut. Karena kondisi VM tidak disamakan antar-sesi, driver lama tetap menjadi pilihan default.

Gunakan tinjauan video (`previews/Tinjau-Render-V13.html` dalam paket), usulan kamera (`previews/Tinjau-Kamera-V13.html` dalam paket) atau panduan menjalankan uji (`PANDUAN-V1.3.md` dalam paket). Semua data V1.3 ada di reports/v13. Seluruh angka mengacu pada preview dan tidak memprediksi waktu episode lengkap.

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

Versi ini mempertahankan Three.js, karakter, animasi, geometri, material, pencahayaan, bayangan, kamera, efek, jumlah sampel dan codec. Di driver uji, pembacaan tetangga tekstur diatur berpasangan dan dihitung paralel pada CPU AVX2 dan F16C. Filter bilinear tetap memperhitungkan empat tetangga, empat kanal dan nilai batas yang sama. Lingkup penerapan dan fallback LLVM di catatan driver (`driver/README.md` dalam paket). Batas tiga thread internal berbeda dari jumlah worker. Satu browser dipakai di semua uji waktu V1.3 di atas.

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

Seluruh 61 tes otomatis lulus di Debian 13 dan kontainer Ubuntu 24.04 di VM yang sama. Pada Ubuntu empat frame 540 × 960, subtitle dan MP4 identik. Waktu sampel pendek ini 31,46 detik pada acuan dan 49,67 detik pada Turbo. Uji lingkungan tersebut berbagi sumber daya dengan pemeriksaan lain, memakai cakupan timer berbeda dan tidak dipakai untuk perbandingan kecepatan utama. Uji pemutar mencakup lima pengukuran dengan empat pasangan klip unik. Bukti tersimpan di reports/v13/checks. Lihat cakupan 20 poin (`STATUS.md` dalam paket) untuk bagian yang belum tervalidasi dan daftar perubahan (`FILES.md` dalam paket) untuk daftar file.


---

## Dokumen `AUDIT_REPORT.md`

> Pembaruan V1.2 (`HASIL-V1.2.md` dalam paket) mencakup pengukuran baru dan batas bukti. Data terdahulu berikut dipertahankan sebagai acuan.

# Audit ProStickman v2 untuk CPU Turbo

## Cakupan dan bukti asal

Unduhan Drive semula diblokir proxy HTTP 403. Sesudah kebijakan jaringan yang berlaku berubah, endpoint unduhan Google memberi HTTP 200. Arsip pribadi berukuran **304.110.535 byte** dengan SHA-256 `dc0b188727049c570d3fdf255f2f12f48894d34aa130dc7713266c64abab70d9`. Ada 1.206 file dalam dibikingerak-pro/ dan satu BACA_DULU.md di atasnya. Ini menjelaskan hitungan awal 1.207 dalam ZIP. Tidak ada file dibuang. Checksum per file, CRC, ukuran, ekstensi dan daftar lokasi kunci ada di reports/original.json. reports/index.csv memuat hasil pembacaan otomatis seluruh 1.207 file, dimensi raster, header GLB, nomor baris kandidat state, I/O, path, GPU, operasi gambar dan proses. Pola bisa mengenai komentar. Analisis manual difokuskan pada jalur yang dijalankan dan aturan prioritasnya. Pemindaian penuh tersebut tidak berarti setiap fungsi, gambar atau shader telah diperiksa manual atau dieksekusi.

Seluruh sumber dipertahankan terpisah dan read-only. original dan dev adalah dua salinan terpisah. Instalasi lokal menambahkan node_modules hanya ke salinan kerja. Add-on didistribusikan tanpa sumber asli sesuai LICENSE.txt. Tautan privat tidak disertakan.

## Alur asli dan batas pengujian

1. START_HERE.md, SKILL.md, WORKFLOW.md, DIBIKINGERAK_RULES.md §11a–d dan templates/PICTURE_PLAN.md mengatur cerita, fakta, naskah, VO bertanda, desain, properti, rencana gambar dan persetujuan storyboard/hook. §11t–w memperbarui ketentuan lama. Paket contoh lightning-spear memuat dokumen, set, edit dan mixer, tanpa proyek film.json lengkap, frame final, musik atau VO.
2. templates/vector2d_characters/code, cast, sheets, mc, bodies, ekspresi dan templates/motion_styles dipakai melalui puppets.mjs dan poses.mjs. Set di episode menang atas set kit. Alur CPU memakai kode karakter yang sama.
3. tools/film_plan.py:139,256,471,679 membentuk kamera, state aktor, peristiwa suara dan laporan. Bake ini memakai Python CPU. tools/bake_materials.py:42 dan bake_hero.py:42,94 memakai Cycles CPU untuk aset dan cahaya statis. Tidak ada material baru yang perlu di-bake pada demo. Pengujian GLB, HDR, tekstur starter dan referensi visual dilakukan pada tingkat inventaris. Lima gambar acuan §11u juga diperiksa secara visual. Belum ada verifikasi bake Blender 5.x.
4. Rencana A (§11t, §11u) menggunakan Three.js r165 yang dibundel, film_page.html:2–4, WebGL2, dua canvas dan Rubik. render_gpu.mjs memiliki pilihan GPU D3D11 dan mode software. render.mjs juga memakai Chromium. Hasil pengukuran memakai render_gpu.mjs --software karena tersedia seed, probe perangkat dan dua metode capture. SwiftShader mengerjakan shader, raster, shadow, mask dan post di CPU. GPU fisik tidak diperlukan untuk jalur ini.
5. Rencana B (BLENDER_RENDER.md) memakai export-lock, tools/blender_render.py dan blender_comp.py. Export memakai jam plan. Dokumentasi §11t memperingatkan lock 30 fps. Blender_render.py:49 meminta Cycles GPU pada cabang itu. Tidak ada klaim dukungan final B 60 fps. Jalur asli tetap utuh.
6. render_gpu.mjs:140–149 menyusun PNG dan FFmpeg. Range preview memang hening, film lengkap mencari voice/voice.wav atau .mp3 dan memakai AAC, apad, shortest. Demo hanya menyediakan voice/words.json. Pemeriksaan gambar memakai tools/frame_checks, tools/check_film.py, tools/check_loop.py dan tools/ricks_checker/scripts. QA manual tetap perlu untuk VO, ekspresi, batas framing, hook, sambungan dan konteks cerita.

## Temuan inspeksi kode

|Lokasi relatif terhadap templates/threejs_film kecuali dinyatakan|Risiko|Bukti dan penyebab|Keputusan|
|---|---|---|---|
|render.mjs:19–30, render_gpu.mjs:26–35|Tinggi|rmSync dan salin rig serta moves tiap proses. --cache bersama dapat dihapus worker lain.|Gunakan folder privat, snapshot rig per run, verifikasi hash sebelum reuse.|
|render_gpu.mjs:52–76, film.js:314–364|Sedang|Server no-store, launch browser dan impor per proses, pembangunan semua tempat dan lampu, HDR/PMREM per context.|Pertahankan browser per kelompok, port otomatis loopback. Hindari launch per frame. Jangan bagikan objek GL antarkonteks.|
|render_gpu.mjs:43–55, film.js:947–948|Sedang|Log asli melaporkan substring patch bright pass tidak ditemukan. Shader sekarang sudah memeriksa c == c dan membatasi nilai sebelum dot.|Pertahankan perilaku identik. Verifikasi terpisah untuk GPU fisik.|
|film.js:41–50, 298–311, 466–481, 522–529|Tinggi|Tween, hand target, pop, perubahan tempat, cut dan gerak subframe bergantung pada state. Mode --frames tidak mengisi fps_out seperti --animatic.|Gunakan setup animatic 60. Hitung ulang renderFrame untuk tiap g. Tidak ada duplikasi, blending dua gambar atau filter pembuat frame.|
|film.js:470|Tinggi|Clamp di ujung plan dapat memberi waktu scene sama untuk setengah tick terakhir. Ini perilaku asli pada film berplan 30.|Jangan hapus atau ganti frame. Periksa adjacent duplicates. Klip 8 detik berhenti sebelum akhir plan.|
|film.js:417–422,500,586–639|Sedang|svgFor dipanggil sebelum pemeriksaan hit texture. LRU ada, sejumlah tint/shade menulis ke map juga. Biaya aktual per ekspresi belum diisolasi.|Eksperimen --lazy terbatas demo. Tetap gunakan texture asli dan disposisi LRU. Tidak mengurangi ukuran kartu.|
|film.js:550–565,1036–1042|Sedang|Pencarian nama/regex dan bounding box pada highlight. Material transparan ditelusuri untuk mask mengikuti visibility dinamis.|Tidak mengunci daftar statis yang berpotensi usang. Belum terbukti sebagai penyebab dominan.|
|film.js:941–999,1003–1055|Tinggi|Target HalfFloat, MSAA 4, depth, mask, bloom blur, DoF, tone mapping dan uniform debu. Partikel memakai Math.random saat dibuat. Waktu antrean GL dapat jatuh pada tahap capture.|Pertahankan seluruh pass dan seed. Batasi worker dan lakukan replay untuk state tidak diketahui.|
|look3d.mjs, hdr_env.mjs, world_realism_kit.mjs, lighting_presets.mjs|Tinggi|PBR, HDR, cermin dan percikan tidak aktif seragam pada setiap proyek. Refleksi dan point light memperbesar beban.|Tidak menonaktifkan fitur. Demo bawaan platform.js:1 adalah animatic toon. Kesetaraan demo tidak membuktikan standar film V2 penuh.|
|render_gpu.mjs:84–93|Sedang|Canvas menyusun lapisan lagi, PNG blob, Base64 dan transfer. Screenshot memaksa sinkronisasi kompositor.|Bandingkan RGBA tepat. Jalur buffer WebGL tunggal tidak menyertakan caption/overlay kedua, sehingga tidak dipakai.|
|render_gpu.mjs:140–149|Tinggi|Seluruh PNG di temp sampai FFmpeg selesai, nama MP4 tetap, penghapusan temp sesudah spawnSync termasuk kegagalan, status hanya dicetak.|Pisahkan direktori. File tetap dengan checksum, encode urut sekali sesudah render, validasi ffprobe, publikasi atomik.|
|render.mjs:124–155 dan film.js:821–918|Sedang|Ekspor lock membersihkan target, repack lossless dan beberapa traversal untuk GLB dan transformasi.|Jangan paralelkan ekspor atau menyamakan lock dengan cache frame.|
|GPU_RENDER.md, INSTALL.md, render_gpu.mjs:25,62–68|Tinggi|D3D11, contoh Windows, fallback /mnt dan /opt tidak selalu ada. Versi global Playwright berbeda.|Pakai npm ci, browser pin lokal, jalur pathlib, mode software eksplisit.|
|tools/frame_checks/check.mjs:47, tools/check_film.py:1–17 dan ricks_checker/CHECKER_GUIDE.md|Tinggi|Checker geometri menggunakan seed 7 tanpa caption. Checker film dan gaya mengukur gambar, bukan kecocokan per piksel. Banyak aturan butuh film lengkap dan suara.|Simpan keluaran terpisah. QA geometri, pixel, editorial dan teknis tidak saling menggantikan.|

## Pemisahan bukti

Waktu, memori dan I/O yang benar-benar diukur ada di CPU_PROFILING_REPORT.md serta BENCHMARK_REPORT.md. Dugaan biaya traversal, cache material, alokasi GC, upload tekstur atau kompleksitas shader tertentu memerlukan profiling lebih rinci. Tidak ada klaim memory leak atau keuntungan optimasi dari pembacaan kode saja. Paket ini belum menjadi sertifikasi kualitas sinematik untuk semua proyek.

## Tambahan audit V1.1

|Sumber|Temuan dan penyebab|Bukti|Risiko dan tindakan|
|---|---|---|---|
|tools/measure/film_motion.py 11, 32–41, 52 dan 75|Patokan 30 Hz dan penjepitan k minimal 1 membuat 480 frame 60 fps dibaca sepanjang sekitar 16 detik.|Inspeksi dan durasi keluaran pemeriksa. FFprobe memverifikasi 8,000 detik.|Tinggi untuk interpretasi gerak. Simpan gerbang asli, tambahkan diagnostik fase genap dan ganjil.|
|tools/ricks_checker/scripts/compare.py 298–302|Proses sukses dapat berisi metrik di luar rentang.|Kode keluar 0 pada V1.0 walau 13 dari 18 metrik aktif dalam rentang.|Tinggi bagi persetujuan. Baca severity dan holds pada report.json. Laporkan yang tak terukur.|
|templates/threejs_film/film.js 764–773|Pengelompokan kata dan lead 0,1 detik dapat terlihat berbeda dari timestamp VO.|Observasi teks di jalur Rubik dan pemeriksaan tiap g terhadap words.json.|Sedang. Bukti terpisah dari validasi suara dan posisi mulut.|
|templates/threejs_film/render_gpu.mjs 86 dan 145|Timeout screenshot bawaan Playwright 30 detik terlalu pendek untuk set PBR berat.|Log studio-timeout dan pengulangan dengan 240 detik.|Tinggi. Perpanjang waktu tunggu otomasi. Tidak ada penurunan kualitas.|
|SwiftShader src/Vulkan/BUILD.gn 61–69, src/Pipeline/BUILD.gn 69, src/Reactor/LLVMReactor.cpp|Build CMake standar berbeda dari Chromium pada presisi raster dan penyaringan tekstur.|Hasil uji bertahap di reports/v11/trials.json dan peta biner rejected-4.png.|Kritis. Hanya izinkan kandidat yang cocok di seluruh sampel. Gunakan ulang acuan bagi setiap proyek.|
|worker.cjs dan engine.py|Chromium dapat menulis buffer ke file sementara ketika /dev/shm dinonaktifkan.|Perbandingan empat frame HD dan preview. Penghitung tulis juga mencakup berkas temporer.|Sedang. Opsi --shm memeriksa kapasitas lebih dahulu dan tetap menerbitkan checkpoint persisten.|


---

## Dokumen `ARCHITECTURE.md`

# Jalur pengujian V1.3

Pemasang menyalin Chromium build 1148 ke folder baru yang belum ada. Chromium memakai WebGL2 melalui ANGLE dan Vulkan perangkat lunak. Driver opsional memuat LLVM dari folder yang sama. Kode engine, worker dan aturan persetujuan tidak berubah dari V1.2. Hash runtime mencakup isi direktori shell, versi Playwright, adaptor, font dan FFmpeg. Perubahan driver membuat kunci checkpoint berbeda.

Di lapisan SwiftShader, CPU yang mendukung AVX2 dan F16C bisa menghitung empat posisi tekstur sekaligus saat format dan parameter sampler cocok. Filter memakai empat tetangga per posisi. Pembacaan ganda horizontal hanya dilakukan bila keduanya berada dalam baris yang sama. Saat posisi melewati tepi, nilai batas direplikasi sesuai aturan clamp. Operasi kali dan tambah tetap terpisah. Urutan penjumlahan dipertahankan hingga detail representasi NaN. Lihat kode (`driver/preview13/quad.hpp` dalam paket) dan batas penggunaan (`driver/README.md` dalam paket).

coldbench.py memulai proses independen untuk dua jalur, mengamati wall time dari luar CLI, lalu memeriksa bukti visual. Ia menolak tujuan lama dan memisahkan snapshot, browser, tmp serta output. hostmeter.py bersifat baca-saja. verify13.py memeriksa bukti rilis tanpa membuat proses render. Galeri kamera membaca hasil dari proyek terpisah. Tidak satu pun alat ini dapat membuat persetujuan produksi.

## Riwayat desain

# Arsitektur CPU Turbo V1.0

## Batas integrasi

* preflight.py dan install.py memeriksa arsip lalu menyalin sumber pribadi. reports/original.json menjadi inventaris acuan. audit.py hanya memindai. doctor.py dan probe.cjs terpisah dari jalur gambar.
* integrity.py menolak penyimpangan atas file kit. Snapshot berisi salinan proyek (kecuali out dan .git), hasil tools/film_plan.py check dan checksum. Jalur relatif memungkinkan pemindahan. Proyek harus mandiri, memakai font, tekstur dan data lokal. Kode arbitrer yang membaca waktu sistem, entropi lain atau layanan luar tidak dijamin deterministik.
* turbo.py mengatur batas preview, pemilihan worker dan gerbang. worker.cjs memeriksa SHA-256 entry point di memori memakai module.registerHooks Node 24. Ia mempertahankan bootstrap asli sampai sesudah setup animatic, lalu menyerahkan daftar indeks ke loop capture tanpa menjalankan encoder lama per kelompok. Tidak ada penulisan ke kode film. Cache puppet hasil kit disalin privat saat dilanjutkan. Eksperimen lazy hanya menunda pembuatan SVG pada hit LRU dan tidak aktif secara bawaan.
* engine.py menjalankan proses terpisah. Satu proses berarti satu browser, port loopback dinamis, direktori temporer, cache dan log. Koordinator memeriksa urutan event, ukuran PNG, alpha, dekode, checksum dan menulis manifest atomik. Output bernomor global. Pengawas memantau progres per event, anggaran disk, RAM dan waktu macet. Retry sekali dengan satu worker. Tekanan yang tersisa menghentikan pekerjaan. Worker dapat menulis beberapa frame ke temp sebelum publikasi. Biaya dan estimasi bergantung beban saat itu.
* regression.py menjalankan pengecekan teknis dan golden. Checker asli berjalan pada salinan episode QA. Hasilnya disimpan terpisah dari snapshot input.

## Waktu dan kontinuitas

Di output 60 fps, waktu frame g ialah g/60. Plan 30 memakai pemanggilan asli renderFrame(g/2). Set, kamera, partikel dan aktor digambar kembali untuk setiap g. Interpolasi parameter internal mengikuti film.js asli. Tidak ada sintesis gambar perantara. Seed bawaan pengujian 8371. Set demo menggerakkan jarum berdasarkan waktu absolut. Pembagian independen dibatasi ke fingerprint proyek demo, seed uji dan lebar 540. Proyek lain dan produksi memakai urutan kontinu satu worker. Saat resume, mode kontinu memutar ulang state dari nol hingga frame terakhir yang hilang tanpa menyimpan ulang prefix. Kesenjangan valid di dalam rentang diperiksa lagi. Beban replay bisa besar.

## Anggaran dan cache

Kandidat adalah 1 sampai min(4, kuota efektif dibagi 2, RAM tersisa dikurangi 1 GiB dibagi 3 GiB), dibulatkan turun dengan fallback satu jika RAM aman. Ini heuristik, bukan batas keras RSS. SwiftShader multithread. Benchmark memilih waktu terbaik dari kandidat yang lulus tes pendek. Dua worker bisa tetap menimbulkan kontensi. Disk diperiksa berkala dengan cadangan 1 GiB dan beberapa buffer frame. Jaga ruang ekstra untuk MP4, snapshot dan QA. Tidak ada jaminan terhadap OOM mendadak, filesystem jaringan atau salah pelaporan cgroup.

Hash SHA-256 mengikat file engine, aset, material, kode, font, runtime, Playwright, direktori shell, FFmpeg, input episode, seed, resolusi, metode capture dan bake. Snapshot bake memuat kamera dan performance. Karakter dan motion memakai staging asli. Aset, shader, material, scene, tekstur dan gambar karakter menggunakan cache in-memory yang sudah ada sepanjang browser aktif. Hasil final memakai PNG per indeks dan MP4 terverifikasi. Tidak ada serialisasi memori WebGL atau reuse mandiri material bake lintas proyek. Perubahan dependency umumnya menginvalidasi seluruh kelompok sehingga aman tetapi bisa mahal. Manifest lokal membutuhkan workspace tepercaya, tidak memiliki tanda tangan kriptografis independen.

Revisi ekspresi hanya menggunakan prefix yang aman untuk perubahan face pada acts demo yang dikenali. Proyek, kamera, rig, data selain wajah, seed dan input lain harus sama. Mulai ulang satu tick plan sebelum perbedaan pertama sampai akhir, termasuk efek lanjutan. Contoh synthetic 20–25 detik menginvalidasi mulai g=1198. Untuk karya arbitrer atau perubahan kamera, VO, subtitle, transisi, properti atau lighting, gunakan snapshot dan frame baru. Perintah rerender --range pada key yang sama meminta perbaikan indeks tertentu. Tidak ada override untuk mengambil frame dari key lain tanpa pengecekan.

## Encoding dan gerbang

FFmpeg membaca urutan PNG di disk sesudah render agar anggaran CPU tidak tumpang tindih. Profil produksi mengikuti kit. Preview range hening mengikuti kit. File VO tidak diubah. Audio lebih panjang dari film menghentikan encode produksi. Validasi metadata, PTS tiap frame dan durasi video memakai ffprobe. Produksi membutuhkan preview 480 frame 1080x1920, laporan otomatis cocok, persetujuan manual terikat hash dan semua pemeriksaan editorial. Hanya proses manusia yang boleh memasok persetujuan. Integrasi CLI lokal tidak bisa melarang orang menjalankan perintah legacy secara terpisah.

## Perubahan V1.1

Bagian ini memperbarui rincian cache versi awal. Kunci sekarang mencakup model dan fitur CPU bila tersedia, modul gerbang, mode shared memory dan eksperimen graph. Hash seluruh direktori browser membedakan driver. Depot blobs menyalin byte aset, tekstur, berkas scene dan input episode yang masih sama lewat reflink bila didukung atau salinan biasa. Setiap snapshot diuji sebelum dipakai. Cache rig dan motion dibagi lintas run di work/rig, divalidasi dan disalin ke ruang privat tiap worker. Kamera dan performance memakai output film_plan per snapshot. Blender membuat cache terpisah untuk peta material prosedural. Objek WebGL, program, material hidup, tekstur terdekode dan scene graph hanya tinggal selama browser hidup. Tidak ada cache lintas konteks WebGL yang mengabaikan dependency.

Perubahan file audio saja dapat mewarisi PNG dari range demo stok yang memang senyap jika kata, bake, skrip dan semua input visual tetap sama. Untuk episode kustom, perubahan VO maupun subtitle membatalkan snapshot visual. Perubahan wajah tetap memakai batas konservatif dan replay. Produksi selalu memiliki gerbang dan key tersendiri. Rangkaian audio memeriksa hash sumber, jumlah kanal, durasi sebelum encode, durasi serta laju sampel sesudah encode dan korelasi per kanal dalam jendela aktif. Toleransi internal setengah frame serta korelasi 0,90 berfungsi sebagai alarm awal. Penilaian VO dan artikulasi tetap manual. Tidak ada perubahan file VO.

Opsi graph mask memakai ulang daftar node menurut urutan traversal sambil memeriksa ulang material dan mendengarkan perubahan anak. Opsi graph static menghentikan penyusunan ulang matriks lokal hanya pada mesh platform statis yang teridentifikasi. Jam tetap berjalan. Kedua eksperimen dibatasi pada demo dan dinonaktifkan pada produksi. CDP mengambil permukaan tampilan lengkap termasuk overlay melalui PNG lossless. Screenshot bawaan tetap dipakai pada preview utama. Uji lazy SVG terdokumentasi dalam laporan V1.0.

Gerbang memeriksa provenance input visual, pembanding terpisah, piksel, MP4, timeline Rubik, plan dan isi laporan Rick. Ini kebijakan konservatif add-on. Pengecekan subjektif, termasuk pola Rick yang tidak dapat diukur otomatis, tetap memerlukan penilaian manusia. Tidak ada klaim sistem ini dapat mengautentikasi persetujuan atau melindungi workspace yang dimodifikasi dengan sengaja.

## Perubahan V1.1.1

prefix.py hanya membuat checkpoint preview lokal dari salinan frame yang divalidasi. Semua kunci render V1.1 dipertahankan. Program ini tidak memanggil browser dan tidak menerbitkan MP4. Proses resume mengisi kekurangan sesuai aturan kontinuitas, lalu melakukan encode serta verifikasi. Lihat PREVIEW_PREFIX.md untuk batasan dan bukti uji.

## Perubahan V1.2

* baseline.py menghitung batas dalam tick rencana dan menyimpan indeks awal. shot_pair.py membandingkan dua rentang identik. Gerbang hanya mengakui acuan mulai dari nol.
* revise.py memvalidasi karakter, kamera, hasil bake dan dua frame penjaga sebelum menerbitkan preview ke edits. Hasil tidak menjadi sumber otomatis untuk produksi.
* repair.py memeriksa manifest yang sudah lengkap dan hanya menggambar frame bermasalah. Program menulis ke folder sementara, menolak setiap hash yang berbeda dan memindahkan folder hasil dalam satu operasi pada sistem berkas yang sama. Kegagalan tidak menimpa checkpoint sebelumnya.
* camera_option.py menyiapkan salinan khusus demo di luar kit. motion60.py hanya mengukur gerak. Tidak ada perubahan pada codec, cara gambar, adapter runtime, aturan konfirmasi atau script render milik pengguna.


---

## Dokumen `CPU_PROFILING_REPORT.md`

> Hasil terkini untuk profil CPU, memori dan tulis disk ada di laporan V1.3 (`HASIL-V1.3.md` dalam paket). Bukti mentah di reports/v13. Bagian di bawah mencatat versi terdahulu.

> Pembaruan V1.2 (`HASIL-V1.2.md` dalam paket) mencakup pengukuran baru dan batas bukti. Data terdahulu berikut dipertahankan sebagai acuan.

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


---

## Dokumen `BENCHMARK_REPORT.md`

> Hasil terkini untuk waktu total dan cakupan pengujian ada di laporan V1.3 (`HASIL-V1.3.md` dalam paket). Bukti mentah di reports/v13. Bagian di bawah mencatat versi terdahulu.

> Pembaruan V1.2 (`HASIL-V1.2.md` dalam paket) mencakup pengukuran baru dan batas bukti. Data terdahulu berikut dipertahankan sebagai acuan.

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


---

## Dokumen `QUALITY_REGRESSION_REPORT.md`

> Hasil terkini untuk kesetaraan piksel dan kegagalan editorial ada di laporan V1.3 (`HASIL-V1.3.md` dalam paket). Bukti mentah di reports/v13. Bagian di bawah mencatat versi terdahulu.

> Pembaruan V1.2 (`HASIL-V1.2.md` dalam paket) mencakup pengukuran baru dan batas bukti. Data terdahulu berikut dipertahankan sebagai acuan.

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


---

## Dokumen `HASIL-V1.2.md`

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


---

## Dokumen `PREVIEW_PREFIX.md`

# Mengubah durasi preview dan menguji revisi ekspresi

V1.1.1 menambahkan `prefix.py` untuk memulai preview baru dari frame awal yang sudah diverifikasi. Cara ini berguna saat ingin memperpanjang uji singkat atau mengambil potongan pendek dari checkpoint tanpa membuka ulang semua adegan. Proses ini tidak mengubah kit, file film, driver, alur produksi, video lama, atau persetujuan.

## Hasil pengujian CPU

Seluruh pengujian berikut memakai demo stasiun 60 fps, seed 8371, screenshot dan Chromium 131 pada Linux x86-64. Indeks dimulai dari 0. Angka verifikasi cache dipisahkan dari benchmark render pertama.

|Uji|Frame dari cache|Pekerjaan berikutnya|Perbandingan dengan mesin asli|
|---|---:|---|---|
|Pulih di sesi lanjutan, 540×960|480/480|5,39 detik, tanpa browser atau encode|MP4 sama|
|Pulih di sesi lanjutan, 1080×1920|480/480|14,00 detik, tanpa browser atau encode|MP4 sama|
|Perpendek 480 ke 56 pada 540×960|56/56|Encode ulang, tanpa event render|56/56 sama|
|Perpanjang 56 ke 58 pada 540×960|56/58|Hanya indeks 56 dan 57 dirender dan ditangkap|58/58 sama, tanpa duplikasi|
|Perpendek 480 ke 12 pada 1080×1920|12/12|Encode ulang, tanpa event render|12/12 sama|
|Revisi ekspresi pada 540×960|46/56|Putar kembali state 0–45 dan tangkap 46–55|56/56 sama dengan acuan revisi, MP4 sama|

Untuk pemendekan dan perpanjangan, pembandingnya adalah PNG dengan indeks yang sama dari acuan kontinu asli. Durasi dan susunan kompresi MP4 berubah jika panjang potongan berubah. Pengukuran waktu pemulihan memakai timer internal CLI untuk checkpoint yang sudah diimpor, tanpa pengunduhan atau ekstraksi. Waktu verifikasi dipengaruhi cache OS.

## Pemakaian

Siapkan lingkungan dan variabel Bash menggunakan OPERASI.md. Mulai dari demo asli pada direktori kerja yang memiliki checkpoint 480 frame sesuai resolusi dan runtime, misalnya hasil unpack. Gunakan --shm hanya bila checkpoint awal memakainya. Pastikan belum ada hasil 56 dan 58 frame di direktori tersebut.

```bash
export PLAYWRIGHT_BROWSERS_PATH="$FAST"
OPTS=(--root "$ROOT" --film "$FILM" --work ../pulih540 --width 540 --shm)
python prefix.py "${OPTS[@]}" --from-frames 480 --to-frames 56
python turbo.py resume "${OPTS[@]}" --frames 56
python prefix.py "${OPTS[@]}" --from-frames 56 --to-frames 58
python turbo.py resume "${OPTS[@]}" --frames 58
```

Program hanya menerima demo awal yang cocok dengan inventaris, tanpa perubahan. Batas panjang 1–480 frame, wajib lebih pendek dari episode dan berbeda dari panjang sebelumnya. Hash input, bake, kode mesin, runtime, ukuran dan mode render harus cocok. Program memverifikasi semua PNG yang diperlukan, alpha, checksum dan posisi serta waktu caption. Tiap berkas memakai salinan privat, dengan reflink jika tersedia. Manifest ditulis di direktori sementara kemudian diterbitkan di bawah kunci penulis. Tidak ada pemindahan MP4, hasil QA atau persetujuan sebelumnya. Gunakan resume jika tujuan sudah ada. Simpan checkpoint sumber meskipun hasil baru berhasil.

Perpanjangan tanpa memutar kembali state hanya diaktifkan untuk demo 540 yang memenuhi batasan jalur independen. Pada resolusi lain atau bila ada simulasi, biaya mengulang state masih dapat mendekati biaya render ulang. Pergantian CPU, browser, font atau driver memerlukan pemisahan hasil.

## Pemeriksaan revisi

Pengujian dilakukan di salinan terpisah. Ekspresi karakter master pada aksi kedua di `acts[1].face` diubah dari `troll` menjadi `cool`. Keluaran asli untuk revisi berbeda dari demo di indeks 48–55. Sistem menemukan perubahan pada tick rencana 24 dan mundur satu tick untuk menjaga transisi. Sepuluh gambar ditangkap ulang. Sebanyak 46 gambar dipertahankan dan state sebelumnya tetap diputar kembali. Perbandingan terhadap acuan baru menunjukkan nol piksel berbeda, nol duplikasi berurutan, caption tepat pada 56 indeks dan SHA-256 MP4 yang identik. Waktu revisi meliputi biaya replay. Pengujian ini tidak mengukur percepatan murni karena cache revisi.

Untuk reproduksi, gunakan salinan demo yang hanya diubah pada ekspresi tersebut. Jalankan baseline.py dengan browser bawaan pada salinan revisi untuk 56 frame. Gunakan `turbo.py rerender` untuk hasil revisi 56 frame dengan lokasi kerja yang sama seperti potongan demo pertama. Jalankan pemeriksa di bawah pada hasil revisi pertama yang bersih, tanpa retry atau interupsi. Isi BEFORE dan AFTER dari lokasi run yang dicetak CLI. STOCK_RUN adalah folder baseline hasil revisi yang memuat baseline.json. EPISODE adalah direktori salinan revisi.

```bash
python tests/check_revision.py --before "$BEFORE" --after "$AFTER" --stock "$STOCK_RUN" --episode "$EPISODE" --out ../beda-revisi-baru
```

Lihat `reports/prefix/` untuk log, hasil per indeks, uji penolakan, dan statistik. Ada 33 tes otomatis yang lulus. Perbandingan ini tidak mengesahkan proyek lain, mengatasi kegagalan editorial pada preview delapan detik, atau memberi izin produksi.


---

## Dokumen `CHANGELOG.md`

# V1.3

* Driver uji Linux x86-64 terpisah. Filter SIMD AVX2 dan F16C untuk dua format yang memenuhi syarat. Pool SwiftShader dibatasi hingga tiga thread. Browser bawaan dan pemasang default tetap tersedia.
* coldbench.py menjalankan pasangan render dari direktori kosong, mengukur dua proses lengkap dan memeriksa urutan frame, overlay, PNG, PTS serta MP4 sebelum menghitung percepatan. hostmeter.py menambahkan konteks pembagian waktu CPU untuk pengukuran selanjutnya.
* verify13.py memeriksa hasil paket tanpa render. Tes tambahan mencakup hash driver, penolakan data rusak, batas preview dan usulan kamera. Uji C++ mandiri tersedia di driver/preview13.
* composition13.py menyiapkan usulan kamera terpisah untuk demo stasiun. Perbandingan visual HTML, log, laporan QC dan perintah pemulihan disertakan. Standar visual, karya asli serta persyaratan persetujuan tidak berubah.

# V1.2

* Perintah khusus preview untuk memperbaiki frame yang pernah selesai, mempercepat revisi ekspresi demo, membandingkan rentang gambar, menyiapkan usulan kamera terpisah dan mengukur gerak pada 60 Hz.
* Tiga belas tes tambahan. Uji Debian dan Ubuntu, pengukuran per tahap, empat eksperimen driver, pengecekan font lintas OS dan pengujian ulang dengan checkpoint nyata.
* Laporan hasil, petunjuk reproduksi dan perbandingan kamera lokal. Driver, adapter gambar dan persetujuan tetap sama. Tidak ada eksperimen driver yang dipasang ke rilis.

# V1.1.1

* Perintah prefix.py membuat checkpoint privat dengan panjang preview yang berbeda. Perlindungan gambar, caption, runtime dan kunci proses tetap aktif. File video dan persetujuan tidak ikut dipindahkan.
* Enam tes otomatis tambahan serta pemeriksa hasil revisi nyata. Uji ulang cache 540 dan 1080, perubahan panjang klip dan revisi ekspresi melewati batas peralihan. Bukti tersedia di reports/prefix.
* Mesin asli, jalur gambar, backend, hasil delapan detik, persyaratan produksi dan kunci cache V1.1 dipertahankan.

# V1.1

* Kandidat SwiftShader LLVM offline untuk Linux x86-64 dengan pengaturan presisi Chromium. Instalasi terpisah dan sumber perubahan build.
* Pemeriksaan A/B 480 frame per resolusi. Mode --shm untuk mengurangi tulis disk. CLI baseline.py, tests/preview_pair.py, pack, unpack serta bake-materials.
* Penguatan fingerprint CPU dan modul, cache konten aset, staging karakter dan motion lintas run, cache Blender, reuse terbatas revisi audio dan pemeriksaan caption per frame.
* Validasi provenance, isi report Rick, kesamaan bitstream, pemeriksaan audio, uji kendaraan dan kerumunan serta diagnostik jam native.
* Berkas V1.0 tetap tersedia. Laporan lama di reports/v10 menjelaskan pengukuran dan keterbatasan rilis terdahulu. Bukti V1.1 ada di reports/v11. Sumber, shader dan aset upstream tidak ditimpa.

# V1.0 — versi uji CPU

* Pengecekan ZIP dan inventaris, pemasang tanpa overwrite, deteksi runtime serta probe WebGL2.
* Adapter module.registerHooks untuk entry point asli, antrian kelompok frame, opsi worker tunggal, pembatasan sumber daya, log dan retry.
* Snapshot input, reuse bake dan PNG, checkpoint atomik, perbaikan indeks serta reuse prefix konservatif.
* Pemeriksaan per piksel, metrik, PTS, checker bawaan dan gerbang produksi.
* CLI lama, file sumber, shader, model, kamera, codec dan lockfile upstream tidak diubah. FILES.md mencatat file tambahan. Lihat laporan hasil untuk keterbatasan aktual.


---

## Dokumen `INSTALLATION_GUIDE.md`

# Pemasangan pribadi

Sediakan paket prostickman.zip asli. Jangan menerbitkan folder hasil ekstraksi, cache, arsip atau proyek. Lihat LICENSE.txt dan AUDIT_REPORT.md. Siapkan Python 3.12, Node 24, FFmpeg dengan libx264 dan ffprobe di PATH. Linux membutuhkan fontconfig dan dependensi Chromium. Buka terminal di direktori yang memuat turbo.py.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python turbo.py inspect /path/to/prostickman.zip --out inventory-local.json
python install.py /path/to/prostickman.zip ../private-lab
cd ../private-lab/dev/templates/threejs_film
npm ci
npx --no-install playwright install chromium --only-shell
```

Kembali ke direktori turbo.py. Pemasang menolak destinasi lama serta hash, ukuran, CRC, path dan jumlah yang keliru. Ia membuat backup dan reference untuk verifikasi, serta dev untuk eksekusi. Hanya dev memerlukan node_modules. Jika menggunakan PLAYWRIGHT_BROWSERS_PATH, tetapkan lokasi yang sama untuk instalasi dan setiap eksekusi.

```sh
python turbo.py selftest
python turbo.py profile --root ../private-lab/dev --film ../private-lab/dev/templates/film_example/film.json --width 540 --frames 2 --work ../private-lab/work
```

Perintah profil menguji browser pin sebenarnya. Untuk probe tambahan, gunakan Node Playwright yang dapat di-resolve dari direktori add-on (misalnya NODE_PATH ke node_modules kit) dan Chromium sistem lengkap.
```sh
NODE_PATH="$(cd ../private-lab/dev/templates/threejs_film/node_modules && pwd)" python turbo.py doctor --chromium /usr/bin/chromium --out local-doctor.json
```

Doctor memakai halaman lokal kosong dengan izin software WebGL untuk warna sintetis. Jangan gunakan flag probe untuk browsing umum. Probe ini tidak mengubah argumen browser renderer.

Di Windows gunakan .venv\\Scripts\\Activate.ps1, jalur asli setempat dan npm.cmd/npx.cmd jika dibutuhkan. Hormati kode keluar. Uji kesetaraan ulang pada setiap platform. Jika package manager, driver, atau browser gagal, jangan mematikan TLS maupun mengganti pin di dalam kit. Gunakan hanya komputer dan proyek yang tepercaya. Add-on memverifikasi paket dan membatasi permintaan halaman render ke lokal, tetapi tidak memberikan sandbox untuk kode asing.

## Pembaruan V1.1

Untuk memasang driver CPU pilihan dan melakukan perbandingan dengan acuan, lihat OPERASI.md (`OPERASI.md` dalam paket). Pemasang driver membuat salinan browser terpisah, memeriksa hash dan menolak destinasi yang sudah ada. Linux x86-64 saja untuk biner ini. Platform lain tetap memakai Playwright bawaan. Gunakan lingkungan lokal khusus untuk kode dan aset tepercaya. Matikan akses jaringan saat menjalankan proyek. Ketergantungan lama disediakan untuk reproduksi acuan. Jangan mengaktifkannya sebagai browser sistem.

## Pembaruan V1.2

Lihat panduan V1.2 (`PANDUAN-V1.2.md` dalam paket) serta hasil dan batas verifikasi (`HASIL-V1.2.md` dalam paket). Gunakan repair.py hanya untuk checkpoint demo yang sebelumnya lengkap. revise.py dan shot_pair.py menyediakan uji preview terpisah. Hasil eksperimen atau usulan kamera tidak memberikan persetujuan produksi.

## Pembaruan V1.3

Setelah menyiapkan add-on dan salinan dev, ikuti panduan V1.3 (`PANDUAN-V1.3.md` dalam paket). Pasang browser lewat direktori Playwright yang eksplisit. Opsi pemasangan tambahan `--preview13` memilih driver pengujian di direktori terpisah. Tanpa opsi itu pemasang tetap menggunakan versi lama.


---

## Dokumen `DEPENDENCIES.md`

# Dependensi dan pin

|Komponen|Diuji di cloud|Kegunaan|
|---|---|---|
|Debian GNU/Linux 13 x86-64|5 vCPU, kuota 4, batas 32 GiB|cgroup v2, sistem berkas lokal|
|Python|3.12.14 (minimal 3.11)|hashlib.file_digest, orkestrasi, checker|
|Node.js|24.22.3|module.registerHooks. Gunakan Node 24.|
|Playwright Node kit|1.49.1 dari package-lock.json|renderer sebenarnya|
|Chromium headless shell|131.0.6778.33 build 1148|WebGL2 SwiftShader milik Playwright 1.49.1|
|Three.js|r165 vendored|sumber asli, jangan perbarui terpisah|
|FFmpeg + ffprobe|7.1.5|libx264, AAC, yuv420p, pemeriksaan timestamp. libx264rgb hanya probe warna.|
|NumPy, Pillow, psutil|2.3.5, 13.0.0, 7.2.2|QA, inspeksi dan telemetry|
|SciPy, pandas|1.17.0, 2.2.3|SSIM dan checker|
|Fontconfig|fc-list|sidik jari font di Linux|
|Blender|4.3.2 terdeteksi|5.x dianjurkan oleh INSTALL.md. Tidak dipakai pada demo.|

Probe lingkungan terpisah memakai Chromium sistem 156.0.8078.79 dan Playwright Node 1.62.1. Python Playwright 1.62.0 hanya terdeteksi. Gunakan log render saat mengidentifikasi browser yang bertanggung jawab atas piksel. Semua program dijalankan lokal. Mesin membutuhkan akses registry NPM, PyPI dan distribusi Playwright sewaktu pemasangan. Browser pin lama hanya layak untuk aset lokal tepercaya. Whisper, layanan TTS, library musik privat dan GPU tidak diperlukan oleh pengujian demo hening. Script pengukuran process tree dan interupsi SIGINT di tests/ menargetkan Linux. Belum ada pengujian Windows, VPS atau mesin ChatGPT kedua.

## Tambahan V1.1

* Blender 4.3.2 dan Cycles CPU dipakai untuk menguji bake-materials. Plugin, material khusus dan versi Blender lain perlu diverifikasi ulang. Render Blender penuh tidak dijalankan.
* Driver Linux x86-64 opsional berada dalam folder driver. Build ini memakai LLVM 10.0.1 dari conda-forge, SwiftShader yang dipatok Chromium 131, Vulkan XCB dan pengaturan presisi Chromium. Lihat driver/README.md, driver/licenses dan driver/build. Pustaka ini mencari dependensi di direktori sendiri lewat $ORIGIN. libc, libstdc++, libgcc, libm, libz, libdl, librt, libpthread dan pustaka XCB berasal dari sistem. Jalankan ldd untuk memeriksa lingkungan tepercaya lainnya.
* Opsi --shm memerlukan Linux dan tmpfs yang memadai. Komponen baseline.py dan tests/preview_pair.py menggunakan hard link POSIX pada sistem berkas yang sama.
* Uji langsung dilakukan pada Debian 13 x86-64 di Cloud Codex. Windows, PC fisik, VPS independen, lingkungan ChatGPT terpisah dan GPU fisik belum diuji. Cakupan uji tidak menjamin kompatibilitas seluruh platform.

## Ubuntu V1.2

Ubuntu 24.04.5 di Docker yang berjalan pada VM Debian diuji dengan Python 3.12.3, FFmpeg 6.1.1, Node 24.22.3 dan Playwright 1.49.1. Lihat PANDUAN-V1.2.md untuk uji dengan font yang disamakan. Gunakan direktori terpisah per runtime dan per konfigurasi font.

## Tambahan V1.3

Pemasangan biner memakai dependensi V1.1. AVX2 dan F16C diperlukan untuk fungsi SIMD baru. C++17, GCC 14, libasan dan libubsan hanya untuk uji mandiri atau build. coldbench.py memerlukan hard link POSIX, psutil, dua salinan browser yang diverifikasi dan direktori kerja baru. verify13.py menggunakan dependensi Python add-on dan ffprobe. Kedua HTML dibuka secara lokal. Pemutar memerlukan dekoder H.264. Lihat panduan (`PANDUAN-V1.3.md` dalam paket).


---

## Dokumen `RECOVERY_GUIDE.md`

## Checkpoint V1.3

Gunakan prosedur transfer V1.3 (`PANDUAN-V1.3.md` dalam paket) bersama direktori browser yang tepat. SHA-256 driver baru mengubah identitas runtime. Simpan backup terpisah dan jangan menyalin PNG lama ke folder kerja baru untuk memaksa cache. Ulangi QC pada hasil pulih. Checkpoint V1.3 berisi frame, catatan subtitle, identitas konfigurasi dan video bila lengkap. Periksa checksum ZIP sebelum pemulihan. Persetujuan tidak ikut dipindahkan.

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

Jika jumlah frame berubah, gunakan petunjuk prefix.py (`PREVIEW_PREFIX.md` dalam paket) untuk demo yang didukung. Pertahankan checkpoint semula. Untuk proyek lain, buat run baru dan periksa ulang terhadap acuan yang sesuai.

## Pembaruan V1.2

Lihat panduan V1.2 (`PANDUAN-V1.2.md` dalam paket) serta hasil dan batas verifikasi (`HASIL-V1.2.md` dalam paket). Gunakan repair.py hanya untuk checkpoint demo yang sebelumnya lengkap. revise.py dan shot_pair.py menyediakan uji preview terpisah. Hasil eksperimen atau usulan kamera tidak memberikan persetujuan produksi.


---

## Dokumen `PANDUAN-V1.3.md`

# Menguji CPU Turbo V1.3

Gunakan hanya untuk proyek pribadi yang tepercaya. Semua perintah di bawah berhenti pada preview atau verifikasi. Perintah produksi memerlukan penilaian dan persetujuan terpisah. Lihat hasil (`HASIL-V1.3.md` dalam paket), status 20 poin (`STATUS.md` dalam paket) dan operasi dasar (`OPERASI.md` dalam paket).

## Mulai dari hasil yang sudah ada

Buka `previews/Tinjau-Render-V13.html` secara lokal di browser yang mendukung H.264. Pilih klip dan gunakan penggeser saat video dijeda. Angka di panel berasal dari perbandingan PNG sebelum encoding. Untuk meninjau perubahan kamera yang diusulkan, buka `previews/Tinjau-Kamera-V13.html`. Keduanya bekerja tanpa jaringan.

Dari direktori yang memuat turbo.py, verifikasi checksum dan jalankan pemeriksa bukti. Gunakan Python 3.12, dependensi requirements.txt dan FFmpeg dengan ffprobe. Pemeriksa membaca hash setiap PNG di dua manifest, urutan timeline, hasil perbandingan tersimpan, checksum MP4, PTS dan laporan QC. Ia tidak menggambar frame atau memerlukan instalasi kit. Untuk menghitung ulang selisih piksel, gunakan PNG dari kedua render.

```bash
sha256sum --check --quiet SHA256SUMS
python -B verify13.py
python -B turbo.py selftest
```

## Browser terpisah

Ikuti pemasangan (`INSTALLATION_GUIDE.md` dalam paket) hingga penyiapan salinan dev dan npm ci. Tentukan lokasi browser asli saat memasang Chromium. Contoh ini dijalankan dari direktori add-on pada Linux x86-64. Kit asli dan salinan browser awal harus tetap utuh. Biarkan direktori CPU baru belum ada.

```bash
ROOT=$(realpath ../private-lab/dev)
FILM="$ROOT/templates/film_example/film.json"
STOCK=$(realpath -m ../browser)
BARU=$(realpath -m ../cpu-v13)
(cd "$ROOT/templates/threejs_film" && PLAYWRIGHT_BROWSERS_PATH="$STOCK" npx --no-install playwright install chromium --only-shell)
python -B driver/install.py "$STOCK" "$BARU" --preview13
```

Gunakan Chromium 131.0.6778.33 build 1148 dan Playwright 1.49.1 yang dipatok di kit. Setelah pemasangan, jalankan hanya konten lokal dan tepercaya di lingkungan terisolasi. Jangan gunakan browser ini untuk akses web, akun atau aset eksternal. Pemasang menolak sumber yang tidak cocok dan tujuan yang sudah ada. Tanda `--preview13` memilih driver baru secara eksplisit. Tanpa tanda tersebut pemasang tetap memilih LLVM versi terdahulu.

## Waktu dari proses baru sampai MP4 selesai

Setiap jalur memakai proses, direktori input sementara dan keluaran sendiri. Acuan menjalankan render_gpu.mjs asli dengan SwiftShader Subzero. Kandidat memakai satu worker dan driver LLVM V1.3. Untuk opsi `--shm`, sediakan minimal 2 GiB ruang bebas di /dev/shm per worker. Jika tidak cukup, hilangkan opsi ini sebelum memulai seluruh rangkaian dan ukur ulang. Jangan menggunakan ulang direktori kerja dari percobaan lain.

```bash
PAIR=(--root "$ROOT" --film "$FILM" --stock "$STOCK" --turbo "$BARU" --shm)
python -B coldbench.py "${PAIR[@]}" --work ../uji13-12 --frames 12 --width 1080
python -B coldbench.py "${PAIR[@]}" --work ../uji13-60 --frames 60 --width 1080 --reverse
python -B coldbench.py "${PAIR[@]}" --work ../uji13-540 --frames 60 --width 540 --reverse
```

Periksa summary.json, pair-1/proof.json, diff/comparison.json, stock dan turbo. Ulangi dengan `--pairs 3` di direktori baru untuk memperoleh median tiga pasangan dengan urutan bergantian. Opsi `--reverse` memulai dari Turbo. Tanpa opsi tersebut acuan dijalankan dahulu. Tool memerlukan POSIX dan hard link. Jumlah frame genap 2–480, selalu lebih pendek dari episode, seed 8371, 60 fps. Jangan jalankan beban lain saat mengukur.

Waktu tidak mencakup instalasi, pembangunan driver, pemeriksaan pasangan dan QA editorial. Script mengambil informasi /proc dan cgroup bila tersedia di host ini. host.json hanya untuk konteks kondisi VM, tanpa penyesuaian waktu. Pengukuran terdahulu sebelum penambahan pencatat ini tidak memiliki file host.json.

## Preview 8 detik dan QC

Jalankan setelah sampel cocok, dengan proyek sumber lebih panjang dari delapan detik. Menjalankan kembali perintah ini membutuhkan dua render preview. Nilai kode keluar 1 dari quality-check harus ditelusuri dalam results.json dan log setiap pemeriksa. Pada demo asli ada kegagalan editorial yang diketahui. Jangan mengubah batas pemeriksaan.

```bash
BASE=(--root "$ROOT" --film "$FILM" --width 540 --frames 480 --seed 8371)
PLAYWRIGHT_BROWSERS_PATH="$STOCK" python -B baseline.py "${BASE[@]}" --work ../acuan13
export PLAYWRIGHT_BROWSERS_PATH="$BARU"
TURBO=("${BASE[@]}" --work ../preview13 --shm)
python -B turbo.py render-preview "${TURBO[@]}" --single
python -B turbo.py quality-check "${TURBO[@]}" --reference ../acuan13/baseline
```

Lihat `../preview13/runs/*/qa-*/results.json`. Periksa automatic, visual_equivalence, voice_present, rick dan hasil checker bawaan. Film demo tidak memiliki VO asli. Sinkronisasi suara dan bibir belum bisa dinilai. Jangan menganggap kecocokan gambar sebagai izin produksi.

## Melanjutkan preview

```bash
python -B turbo.py resume "${TURBO[@]}"
python -B turbo.py pack "${TURBO[@]}" --archive ../simpan13.zip
sha256sum ../simpan13.zip
```

Cocokkan SHA-256 dengan sumber tepercaya. Masukkan hash hasil pemeriksaan ke variabel HASH_TERVERIFIKASI. Untuk ZIP checkpoint yang disediakan terpisah, gunakan jalur file tersebut dan pasangan parameter yang sesuai. Preview 540 memakai 480 frame. Full HD memakai 60 frame. Keduanya memakai `--shm`. Folder pemulihan harus baru.

```bash
python -B turbo.py unpack "${BASE[@]}" --work ../pulih13 --shm --archive ../simpan13.zip --sha256 "$HASH_TERVERIFIKASI"
python -B turbo.py resume "${BASE[@]}" --work ../pulih13 --shm
```

Sumber proyek, perangkat lunak dan font harus cocok. Pada CPU, font, driver atau OS yang berbeda, pisahkan folder dan buat pembanding baru. Checkpoint tidak membawa hak persetujuan. Ulangi QC setelah transfer. Untuk kembali ke jalur bawaan, pilih `PLAYWRIGHT_BROWSERS_PATH="$STOCK"` dan direktori kerja terpisah. Jalur GPU kit asli tetap tersedia melalui dokumentasi kit.

## Usulan kamera terpisah

```bash
python -B composition13.py --root "$ROOT" --output ../usulan13
PLAYWRIGHT_BROWSERS_PATH="$BARU" node "$ROOT/tools/frame_checks/check.mjs" "$(realpath ../usulan13/film.json)" --software --frames 0-239
```

Skrip hanya menerima demo yang diverifikasi. Laporan rencana pertama milik usulan sebelumnya. Rencana kedua diperiksa ulang dan hanya diterbitkan bila 42 pemeriksaan lulus. Rentang checker memakai angka pada rencana 30 Hz, sedangkan video menggunakan 60 fps. Hasil resmi mencatat jumlah titik yang benar-benar dipindai. Tinjau posisi teks dan karakter sebelum menyetujui perubahan kamera mana pun.

## Uji filter mandiri

```bash
SRC=driver/preview13/test_quad.cpp
TMP=$(mktemp -d)
g++ -std=c++17 -O2 -ffp-contract=off "$SRC" -o "$TMP/quad"
"$TMP/quad"
g++ -std=c++17 -Os -ffp-contract=off -fsanitize=address,undefined -fno-omit-frame-pointer "$SRC" -o "$TMP/guard"
ASAN_OPTIONS=detect_leaks=0 "$TMP/guard"
```

Kode keluar 77 menandai fitur CPU yang tidak tersedia. Uji mandiri ini membandingkan bilangan hingga dengan perhitungan skalar. Hasil konformitas terpisah terhadap kode LLVM tercatat di reports/v13/checks. Untuk membangun kembali driver, baca catatan driver (`driver/README.md` dalam paket).


---

## Data `Benchmark-V13.csv`

```csv
test,width,height,frames,fps,order,archive_reference,wall_original_s,wall_turbo_s,speedup,cpu_original_s,cpu_turbo_s,peak_tree_rss_original_bytes,peak_tree_rss_turbo_bytes,disk_written_original_bytes,disk_written_turbo_bytes,exact_png,bitstream_identical,mp4_sha256
hd60,1080,1920,60,60,turbo then stock,False,858.3665084849999,416.2404834699996,2.0621889089912764,2986.1000000000004,1028.2,2040631296,1505308672,1391222784,58277888,60,True,be41ce4f63db020551f7978150d73e7c20333c32e47188d0679f72a21123e947
repeat,1080,1920,60,60,stock then turbo,False,872.3885492279987,435.5665707040025,2.002882240980901,3005.53,1079.54,2038898688,1491222528,1391611904,58380288,60,True,be41ce4f63db020551f7978150d73e7c20333c32e47188d0679f72a21123e947
hd,1080,1920,12,60,stock then turbo,False,180.64950001399984,100.6653436849997,1.7945550414975509,603.23,224.08,1404952576,1249083392,323444736,14614528,12,True,fe51e08b79a95159055e3f726a1bce2d921445990eac53c9b366e0940a4ef093
sixty,540,960,60,60,turbo then stock,False,237.53791337599978,137.57173900099997,1.7266476029228153,786.62,300.0,1029283840,905797632,195596288,26107904,60,True,7a00b46ab5cba5d8e02b23d368d31f8509e6a1b40b6dc99b6e622150c4a3170e
eight,540,960,480,60,archive,True,1305.08284487,978.7732492720002,1.3333863035597928,4335.05,2322.0200000000004,1327894528,1256747008,1273896960,207872000,480,True,06e47d2084b16d202c987913cba11dc94e1bbd4f637ae588ea08bc506166404f
```

---

## Data `QC-8-detik.json`

```json
{"automatic": false, "baseline": true, "captions": {"frames": 480, "mismatch": [], "painted": 480, "passed": true}, "frames": 1, "input_sha256": "7974bf996459187e9c6a2771d3b1daf6c0048d747f6c26acb43d91d805d3cda0", "loop": 1, "manual_review_required": true, "metadata": {"avg_frame_rate": "60/1", "codec_name": "h264", "duration_ts": 122880, "height": 960, "pix_fmt": "yuv420p", "time_base": "1/15360", "width": 540}, "native": 1, "pixels": true, "plan_failures": [], "rick": {"checks": 18, "failed": ["P027", "P142"], "held": 6, "outside": ["Camera speed (median per shot)", "Colourfulness", "Fine detail (edge density)", "Sharpness (Laplacian variance)", "Light change inside a shot (luma IQR)"], "passed": false, "patterns": 8, "within": 13}, "rick_compare": 0, "rick_measure": 0, "same_bitstream": true, "video": "06e47d2084b16d202c987913cba11dc94e1bbd4f637ae588ea08bc506166404f", "visibility": 0, "visual_equivalence": true, "voice_present": false}
```

---

## Data `reports/v13/checks/verify13.json`

```json
{
  "samples": {
    "sixty": {
      "frames": 60,
      "width": 540,
      "native_fps": 60,
      "comparison": "paired",
      "seconds": [
        237.53791337599978,
        137.57173900099997
      ],
      "ratio": 1.7266476029228153,
      "sha256": "7a00b46ab5cba5d8e02b23d368d31f8509e6a1b40b6dc99b6e622150c4a3170e",
      "cache_hits": 0
    },
    "hd": {
      "frames": 12,
      "width": 1080,
      "native_fps": 60,
      "comparison": "paired",
      "seconds": [
        180.64950001399984,
        100.6653436849997
      ],
      "ratio": 1.7945550414975509,
      "sha256": "fe51e08b79a95159055e3f726a1bce2d921445990eac53c9b366e0940a4ef093",
      "cache_hits": 0
    },
    "hd60": {
      "frames": 60,
      "width": 1080,
      "native_fps": 60,
      "comparison": "paired",
      "seconds": [
        858.3665084849999,
        416.2404834699996
      ],
      "ratio": 2.0621889089912764,
      "sha256": "be41ce4f63db020551f7978150d73e7c20333c32e47188d0679f72a21123e947",
      "cache_hits": 0
    },
    "repeat": {
      "frames": 60,
      "width": 1080,
      "native_fps": 60,
      "comparison": "paired",
      "seconds": [
        872.3885492279987,
        435.5665707040025
      ],
      "ratio": 2.002882240980901,
      "sha256": "be41ce4f63db020551f7978150d73e7c20333c32e47188d0679f72a21123e947",
      "cache_hits": 0
    },
    "eight": {
      "frames": 480,
      "width": 540,
      "native_fps": 60,
      "comparison": "archive",
      "seconds": [
        1305.08284487,
        978.7732492720002
      ],
      "ratio": 1.3333863035597928,
      "sha256": "06e47d2084b16d202c987913cba11dc94e1bbd4f637ae588ea08bc506166404f",
      "cache_hits": 0
    }
  },
  "production_eligible": false
}
```

---

## Data `reports/v13/checks/motion60.json`

```json
{
  "diagnostic_only": true,
  "video": "06e47d2084b16d202c987913cba11dc94e1bbd4f637ae588ea08bc506166404f",
  "metadata": {
    "codec_name": "h264",
    "width": 540,
    "height": 960,
    "pix_fmt": "yuv420p",
    "avg_frame_rate": "60/1",
    "time_base": "1/15360",
    "duration_ts": 122880
  },
  "duration": 8,
  "reference_rate_hz": 30,
  "decoded_fps": 60,
  "native_reported_seconds": 16.0,
  "native_still_percent": 30.48016701461378,
  "native_rest_percent": 48.643006263048015,
  "measured": {
    "fitted": 479,
    "intervals_used": 479,
    "low_confidence": 0,
    "cuts": 0,
    "still_percent": 16.701461377870565,
    "rest_percent": 37.78705636743215,
    "median_px_per_1_30_s": 4.385303511352301,
    "p90_px_per_1_30_s": 27.541521959689703
  }
}
```

---

## Data `Verifikasi.json`

```json
{
  "package": "ProStickman-CPU-Turbo-V1.3.zip",
  "sha256": "cf6715aea946a58a42f6adbd183b36894fd82a20a6e329e7f45c427b9bfc8607",
  "files_in_zip": 847,
  "resume": {
    "eight": {
      "total": 6.210035228999914,
      "workers": 0,
      "cache_hits": 480,
      "frames": 480,
      "sha256": "06e47d2084b16d202c987913cba11dc94e1bbd4f637ae588ea08bc506166404f",
      "encode_verify": 0,
      "production_locked": true,
      "checkpoint": {
        "valid_frames": 480,
        "sha256": "f0df52fff9221937a7902f6471f1cb08ef287e84a5eb86055d7fbe2563b79551",
        "key": "7974bf996459187e9c6a2771d3b1daf6c0048d747f6c26acb43d91d805d3cda0"
      }
    },
    "hd60": {
      "total": 4.716467682999792,
      "workers": 0,
      "cache_hits": 60,
      "frames": 60,
      "sha256": "be41ce4f63db020551f7978150d73e7c20333c32e47188d0679f72a21123e947",
      "encode_verify": 0,
      "production_locked": true,
      "checkpoint": {
        "valid_frames": 60,
        "sha256": "ca1cf7951ef7991a6a67e907d80ecc8f9496e0ab001c350ecea12fd99309b053",
        "key": "61d3970a97cf5d4cec523fbf3b2e48815eeb79d735452b0e83380a90dafcf266"
      }
    }
  },
  "production_rendered": false,
  "source": {
    "protected_skill_files": 1206,
    "verified_total_including_BACA_DULU": 1207,
    "archive_sha256": "dc0b188727049c570d3fdf255f2f12f48894d34aa130dc7713266c64abab70d9",
    "verified_dev": "0cee52e9f3ba590280b688ce95cfd865fd1b4022e00151437b04b91fe93ff24e",
    "modified_originals": []
  },
  "qc": {
    "automatic": false,
    "baseline": true,
    "captions": {
      "frames": 480,
      "mismatch": [],
      "painted": 480,
      "passed": true
    },
    "frames": 1,
    "input_sha256": "7974bf996459187e9c6a2771d3b1daf6c0048d747f6c26acb43d91d805d3cda0",
    "loop": 1,
    "manual_review_required": true,
    "metadata": {
      "avg_frame_rate": "60/1",
      "codec_name": "h264",
      "duration_ts": 122880,
      "height": 960,
      "pix_fmt": "yuv420p",
      "time_base": "1/15360",
      "width": 540
    },
    "native": 1,
    "pixels": true,
    "plan_failures": [],
    "rick": {
      "checks": 18,
      "failed": [
        "P027",
        "P142"
      ],
      "held": 6,
      "outside": [
        "Camera speed (median per shot)",
        "Colourfulness",
        "Fine detail (edge density)",
        "Sharpness (Laplacian variance)",
        "Light change inside a shot (luma IQR)"
      ],
      "passed": false,
      "patterns": 8,
      "within": 13
    },
    "rick_compare": 0,
    "rick_measure": 0,
    "same_bitstream": true,
    "video": "06e47d2084b16d202c987913cba11dc94e1bbd4f637ae588ea08bc506166404f",
    "visibility": 0,
    "visual_equivalence": true,
    "voice_present": false
  },
  "internal_checksums_verified": 846,
  "comparisons": {
    "sixty": {
      "frames": 60,
      "width": 540,
      "native_fps": 60,
      "comparison": "paired",
      "seconds": [
        237.53791337599978,
        137.57173900099997
      ],
      "ratio": 1.7266476029228153,
      "sha256": "7a00b46ab5cba5d8e02b23d368d31f8509e6a1b40b6dc99b6e622150c4a3170e",
      "cache_hits": 0
    },
    "hd": {
      "frames": 12,
      "width": 1080,
      "native_fps": 60,
      "comparison": "paired",
      "seconds": [
        180.64950001399984,
        100.6653436849997
      ],
      "ratio": 1.7945550414975509,
      "sha256": "fe51e08b79a95159055e3f726a1bce2d921445990eac53c9b366e0940a4ef093",
      "cache_hits": 0
    },
    "hd60": {
      "frames": 60,
      "width": 1080,
      "native_fps": 60,
      "comparison": "paired",
      "seconds": [
        858.3665084849999,
        416.2404834699996
      ],
      "ratio": 2.0621889089912764,
      "sha256": "be41ce4f63db020551f7978150d73e7c20333c32e47188d0679f72a21123e947",
      "cache_hits": 0
    },
    "repeat": {
      "frames": 60,
      "width": 1080,
      "native_fps": 60,
      "comparison": "paired",
      "seconds": [
        872.3885492279987,
        435.5665707040025
      ],
      "ratio": 2.002882240980901,
      "sha256": "be41ce4f63db020551f7978150d73e7c20333c32e47188d0679f72a21123e947",
      "cache_hits": 0
    },
    "eight": {
      "frames": 480,
      "width": 540,
      "native_fps": 60,
      "comparison": "archive",
      "seconds": [
        1305.08284487,
        978.7732492720002
      ],
      "ratio": 1.3333863035597928,
      "sha256": "06e47d2084b16d202c987913cba11dc94e1bbd4f637ae588ea08bc506166404f",
      "cache_hits": 0
    }
  },
  "selftest": {
    "unit.log": 61,
    "unpacked.log": 61,
    "ubuntu": 61
  },
  "sampler": [
    "PASS 8388608 exact output channels",
    "PASS 8388608 exact output channels"
  ],
  "gallery": [
    "360 all five pairs pass",
    "1152 all five pairs pass"
  ],
  "viewer": [
    "sixty 1,73\u00d7 #059 \u00b7 0,983 s 60 dari 60",
    "hd 1,79\u00d7 #011 \u00b7 0,183 s 12 dari 12",
    "hd60 2,06\u00d7 #059 \u00b7 0,983 s 60 dari 60",
    "repeat 2,00\u00d7 #059 \u00b7 0,983 s 60 dari 60",
    "eight 1,33\u00d7 #479 \u00b7 7,983 s 480 dari 480"
  ],
  "lint": [
    "All checks passed!"
  ]
}
```
