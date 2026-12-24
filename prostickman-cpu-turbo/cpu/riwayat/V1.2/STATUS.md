# Cakupan 20 poin master prompt

**V1.2 masih pada tahap preview.** Kesetaraan teknis lulus pada sampel yang dilaporkan. Target 2×–3× hanya terbukti untuk pekerjaan tertentu dengan checkpoint. Render pertama belum mencapainya. Kelayakan produksi belum lulus. Persetujuan pengguna belum diberikan dan tidak ada produksi penuh.

Lihat [hasil dan batas pengukuran](HASIL-V1.2.md) serta [cara pengujian](PANDUAN-V1.2.md). Seluruh 46 tes otomatis lulus pada Debian dan kontainer Ubuntu.

|Poin|Status|Hasil dan batas bukti|
|---|---|---|
|1. Tujuan|Teruji pada preview|ProStickman asli, Three.js dan WebGL2 di CPU.|
|2. Perlindungan|Terverifikasi|SHA-256 ZIP cocok. Seluruh 1.206 file skill dan BACA_DULU.md diperiksa. Kode dan aset sumber tidak berubah.|
|3. Audit|Tersedia|Audit, indeks file, inventaris, pemetaan tahap serta pemisahan pengamatan dan dugaan. Tidak semua modul dieksekusi.|
|4. Acuan|Tersedia|480 frame pada dua resolusi. Sampel adegan ramai, eksterior, interior, malam, kendaraan, shadow, transparansi dan partikel di 540. Beberapa fase browser hanya bisa diukur gabungan.|
|5. Multi-core|Terbatas|Satu dan dua worker diukur. Tiga dan empat hanya diuji secara logika. Proyek berstate memakai replay berurutan dan fallback.|
|6. Cache|Teruji sebagian|Paket karakter, staging motion, blob aset, bahan Blender, snapshot kamera dan performance, frame, MP4. Cache resource WebGL hanya selama masa hidup browser.|
|7. Pemulihan|Teruji lokal|Interupsi, pemindahan, 960 hit dan deteksi kerusakan. Pemulihan satu frame dari 12 Full HD 3,78×. Indeks 324 dari 480 dan MP4 rusak terpisah juga pulih. Belum diuji lintas komputer.|
|8. Revisi|Terbatas|Revisi ekspresi spesifik demo 540 mendapat 2,35×, seluruh 56 frame cocok dengan acuan baru. Episode lain memakai replay konservatif.|
|9. Scene graph|Eksperimen|Mask, transformasi statis dan lazy SVG diuji terpisah pada sampel. Tidak diaktifkan untuk produksi.|
|10. Capture|Teruji|PNG screenshot dipertahankan. Uji canvas dan CDP. Buffer GL sendiri tidak memuat overlay lengkap.|
|11. Encoding|Teruji sebagian|H.264 CRF 20 yuv420p, urutan PTS dan bitstream sama. Eksperimen pipe, thread dan mux sinyal sintetis. VO nyata tidak tersedia.|
|12. Resource manager|Teruji sebagian|Kuota, RAM, disk, progres, ETA, timeout dan retry. Tidak menjamin keselamatan pada OOM sistem mendadak.|
|13. Quality lock|Aktif|Persetujuan terikat hash. Produksi diblokir. Sinkronisasi VO, lip-sync dan penilaian artistik tetap diperlukan.|
|14. Regresi|Lulus teknis, gagal editorial|960 frame sama. Pemeriksa komposisi usulan 38/38. Pemeriksaan film bawaan, loop, Rick dan VO belum lulus seluruhnya. Hasil diagnosis 60 Hz tidak membuka produksi.|
|15. Kinerja|Sebagian|Tanpa cache 1,89× di Full HD dan 1,53× di 540 pada dua preview delapan detik. Sebagian acuan HD berimpit dengan beban lain. Kontrol klip kamera 1,35×. Empat percobaan driver tidak diintegrasikan.|
|16. Kompatibilitas|Terbatas|Debian 13 serta Ubuntu 24.04 dalam kontainer di VM yang sama. Perlu kesesuaian font. Biner LLVM Linux x86-64. Windows, mesin lain dan GPU fisik belum diuji.|
|17. CLI|Tersedia|11 fungsi utama ditambah baseline, bake-materials, pack dan unpack. Perintah produksi sengaja tidak dieksekusi sampai menghasilkan film.|
|18. Preview|Lengkap|Dua pasangan 8 detik, 60 fps native, perbandingan waktu, RAM, CPU, disk dan regresi. Tanpa narasi karena kit tidak memuat VO demo.|
|19. Paket|Tersedia|Add-on V1.2, panduan, biner opsional, resep build, laporan, empat preview lama, cuplikan usulan dan revisi, pengujian dan checksum. Checkpoint privat tetap terpisah. Versi lama dipertahankan.|
|20. Pelaksanaan|Sampai batas pengujian|Pengerjaan berjalan pada salinan. Tidak ada persetujuan yang dibuat sendiri, perubahan standar visual, publikasi aset atau render produksi.|

## Dokumentasi utama

Baca OPERASI.md untuk perintah. Gunakan CHECKSUM dari SHA256SUMS sebelum menjalankan perangkat lunak. Versi V1.0 menggunakan driver bawaan. Bukti terbaru tersedia di reports/v12. Data lama di reports/v10 menjelaskan pengujian terdahulu. Bukti V1.1 berada di reports/v11 dan uji tambahan V1.1.1 di reports/prefix. Lihat driver/README.md untuk lingkungan dan lisensi komponen pihak ketiga.
