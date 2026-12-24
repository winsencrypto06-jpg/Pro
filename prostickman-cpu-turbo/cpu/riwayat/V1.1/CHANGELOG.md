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
