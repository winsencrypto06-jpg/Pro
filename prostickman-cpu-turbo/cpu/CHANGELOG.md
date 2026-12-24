# V1.3.1 Final

Perbaikan audit pada validasi Rick dan bukti QC, pengukuran kamera berdasarkan PTS 60 fps, audio preview, caption, perbandingan RGBA, instalasi dan pencatatan pemulihan. Driver, pengaturan visual dan preview arsip tetap sama. Hasil dan batasan tersedia dalam LAPORAN-PENYELESAIAN.md.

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
