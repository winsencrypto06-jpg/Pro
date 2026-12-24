# Cakupan master prompt

**Keputusan V1.1.1**  
Preview CPU delapan detik lolos kesetaraan pada dua resolusi. Target awal tercapai pada pengukuran preview. Target utama 2× belum terbukti. Kelayakan produksi belum lulus dan pengguna belum memberikan izin. Tidak ada produksi penuh.

### Pembaruan pengujian

Kedua checkpoint kembali memulihkan 960 frame di VM ini. Uji perubahan durasi 480 ke 56 lalu ke 58 serta 480 ke 12 lulus tanpa selisih piksel. Dalam uji perubahan ekspresi, Turbo mempertahankan 46 PNG, memutar kembali state lalu menangkap 10 frame. Semua 56 gambar dan MP4 sesuai acuan revisi. Semua 33 tes otomatis lulus. Lihat [bukti dan cara menjalankan](PREVIEW_PREFIX.md).

|Poin|Status|Hasil dan batas bukti|
|---|---|---|
|1. Tujuan|Teruji pada preview|ProStickman asli, Three.js dan WebGL2 di CPU.|
|2. Perlindungan|Terverifikasi|SHA-256 ZIP cocok. Seluruh 1.206 file skill dan BACA_DULU.md diperiksa. Kode dan aset sumber tidak berubah.|
|3. Audit|Tersedia|Audit, indeks file, inventaris, pemetaan tahap serta pemisahan pengamatan dan dugaan. Tidak semua modul dieksekusi.|
|4. Acuan|Tersedia|480 frame pada dua resolusi. Sampel adegan ramai, eksterior, interior, malam, kendaraan, shadow, transparansi dan partikel di 540. Beberapa fase browser hanya bisa diukur gabungan.|
|5. Multi-core|Terbatas|Satu dan dua worker diukur. Tiga dan empat hanya diuji secara logika. Proyek berstate memakai replay berurutan dan fallback.|
|6. Cache|Teruji sebagian|Paket karakter, staging motion, blob aset, bahan Blender, snapshot kamera dan performance, frame, MP4. Cache resource WebGL hanya selama masa hidup browser.|
|7. Pemulihan|Teruji lokal|Interupsi, perbaikan PNG, ekspor dan impor checksum, 480 hit sesudah pemindahan di VM yang sama pada kedua resolusi. Belum diuji lintas komputer.|
|8. Revisi|Terbatas|Uji 56 frame mencakup transisi ekspresi, invalidasi mulai dua frame sebelum perubahan, revisi audio saja pada demo senyap, rerender indeks. Episode arbitrer memakai invalidasi konservatif.|
|9. Scene graph|Eksperimen|Mask, transformasi statis dan lazy SVG diuji terpisah pada sampel. Tidak diaktifkan untuk produksi.|
|10. Capture|Teruji|PNG screenshot dipertahankan. Uji canvas dan CDP. Buffer GL sendiri tidak memuat overlay lengkap.|
|11. Encoding|Teruji sebagian|H.264 CRF 20 yuv420p, urutan PTS dan bitstream sama. Eksperimen pipe, thread dan mux sinyal sintetis. VO nyata tidak tersedia.|
|12. Resource manager|Teruji sebagian|Kuota, RAM, disk, progres, ETA, timeout dan retry. Tidak menjamin keselamatan pada OOM sistem mendadak.|
|13. Quality lock|Aktif|Persetujuan terikat hash. Produksi diblokir. Sinkronisasi VO, lip-sync dan penilaian artistik tetap diperlukan.|
|14. Regresi|Lulus teknis, gagal editorial|Nol beda piksel di 960 frame. Lihat QUALITY_REGRESSION_REPORT.md untuk detail native, framing, loop dan Rick.|
|15. Kinerja|Target awal pada preview|Rasio 1,89× di Full HD dan 1,53× di 540. Ada beban lain saat sebagian acuan HD. Angka kontrol terpisah di BENCHMARK_REPORT.md.|
|16. Kompatibilitas|Terbatas|Debian 13 x86-64 di Cloud Codex. Biner LLVM terbatas pada Linux x86-64. Jalur legacy GPU dipertahankan. Windows, Ubuntu, VPS dan mesin fisik belum diuji.|
|17. CLI|Tersedia|11 fungsi utama ditambah baseline, bake-materials, pack dan unpack. Perintah produksi sengaja tidak dieksekusi sampai menghasilkan film.|
|18. Preview|Lengkap|Dua pasangan 8 detik, 60 fps native, perbandingan waktu, RAM, CPU, disk dan regresi. Tanpa narasi karena kit tidak memuat VO demo.|
|19. Paket|Tersedia|Add-on V1.1.1, biner opsional, resep build, laporan, preview, pengujian dan SHA256SUMS. Checkpoint privat terpisah. V1.0 dan V1.1 dipertahankan.|
|20. Pelaksanaan|Sampai batas pengujian|Pengerjaan berjalan pada salinan. Tidak ada persetujuan yang dibuat sendiri, perubahan standar visual, publikasi aset atau render produksi.|

## Dokumentasi utama

Baca OPERASI.md untuk perintah. Gunakan CHECKSUM dari SHA256SUMS sebelum menjalankan perangkat lunak. Versi sebelumnya menggunakan driver bawaan. Data lama di reports/v10 menjelaskan pengujian terdahulu. Bukti V1.1 berada di reports/v11 dan uji tambahan V1.1.1 di reports/prefix. Lihat driver/README.md untuk lingkungan dan lisensi komponen pihak ketiga.
