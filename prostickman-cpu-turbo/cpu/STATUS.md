> Arsip hingga V1.3. Lihat [Laporan penyelesaian V1.3.1](LAPORAN-PENYELESAIAN.md) untuk status final, cakupan uji dan batasannya.

# Cakupan 20 poin master prompt

**V1.3 masih pada tahap preview.** Semua perbandingan digital pada klip yang diuji lulus. Target 2× sudah tercatat pada sampel Full HD dari awal, tetapi belum tercapai konsisten di semua beban. Produksi terkunci. Tidak ada persetujuan yang dibuat atau render produksi penuh.

Baca [hasil dan QC](HASIL-V1.3.md) serta [panduan](PANDUAN-V1.3.md). Data V1.3 tersedia di reports/v13. Cakupan versi terdahulu tetap dicantumkan agar hasil lama dan pengukuran baru bisa dibedakan.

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
