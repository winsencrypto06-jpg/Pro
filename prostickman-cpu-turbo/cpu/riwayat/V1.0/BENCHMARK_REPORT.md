# Hasil benchmark CPU

## Keputusan

**Belum mencapai target 1,5× untuk render baru.** Tidak ada bukti percepatan 2× atau 3×. Pada pekerjaan identik yang sudah lengkap, cache dapat melewati render dan encode. Ukur ulang pada film pengguna sebelum mengambil keputusan kapasitas.

|Uji|Asli|Turbo|Hasil|
|---|---:|---:|---|
|Demo, 540×960, 480 frame, 60 fps|1.305,08 dtk|1.312,85 dtk|0,994×, Turbo 0,60% lebih lama|
|Puncak jumlah RSS sampel untuk klip itu|1.266,38 MiB|1.076,96 MiB|15,0% lebih rendah pada run ini|
|Pengecekan ulang klip identik|—|4,54 dtk|480 cache hit, 0 worker, tidak encode lagi|
|Demo, 1080×1920, 4 frame|50,27 dtk|51,41 dtk|4 tepat|
|Interior nave, 540×960, 2 frame|14,14 dtk|16,80 dtk|2 tepat|
|Set malam, 540×960, 2 frame|24,82 dtk|29,31 dtk|2 tepat|

Satu run per kondisi. Acuan memakai render_gpu.mjs --software --seed 8371 --animatic --fps 60 --scale .5 --range 0-239 --grab screenshot pada salinan asli dengan npm ci. Full HD memakai --scale 1 --range 0-1. Demo berdurasi 15,33 detik. Log awal 920 frame menunjukkan panjang timeline tersedia, loop pengukuran dibatasi ke 480 frame atau kurang. Perekam hard link di depan FFmpeg mempertahankan PNG tanpa mengubah program renderer. Seluruh indeks dinilai dari file yang benar-benar dihasilkan, timestamp dan dekode. Turbo memakai kode kit yang sama dengan worker.cjs, checkpoint, encode dan verifikasi. Statistik pohon proses memakai batas luar proses. Total CLI internal hanya berbeda sedikit untuk pengukuran waktu peluncuran. Film sudah di-bake untuk acuan, snapshot demo tersedia untuk preview Turbo, tidak satu pun memakai cache frame pada render panjang pertama. Lihat reports/summary.json dan CPU_PROFILING_REPORT.md.

## Eksperimen

* Kandidat pada proyeksi kuota empat CPU dibatasi ke satu dan dua worker, masing-masing enam frame, 540×960. Satu memerlukan 21,08 detik, dua 23,70 detik termasuk encode dan verifikasi setelah persiapan bersama. PNG dan bitstream cocok. Dipilih satu. Sampel pendek mencakup startup. Tiga dan empat worker tidak diuji karena setiap SwiftShader pada uji awal sudah memakai 2,8–3,0 CPU rata-rata.
* Baseline software screenshot enam frame 20,67 detik. Canvas bawaan 22,59 detik. RGBA tepat, termasuk caption di layer kedua. Pertahankan screenshot. Pembacaan buffer GL tanpa overlay berisiko mengubah gambar dan tidak diterapkan. Eksperimen lazy SVG enam frame 25,32 detik dari proses luar, tepat pada seluruh sampel. Tidak ditemukan bukti peningkatan terisolasi. Tidak diaktifkan otomatis.
* Enam PNG asli lewat FFmpeg dengan thread otomatis 0,393 detik. Pipe PNG lossless dengan backpressure 0,454 detik, bitstream identik. Pembatasan dua thread 0,521 detik menghasilkan hash bitstream berbeda meski hasil dekode sama pada sampel. Pertahankan file berurutan dan thread bawaan. Tanpa concat segmen lossy, tanpa encoding bersamaan dengan browser. Lihat reports/encode.json.
* Interupsi nyata SIGINT setelah frame ke-2 dari 6 meninggalkan dua hash sah. Resume 19,57 detik, empat render. Kerusakan PNG indeks 3 membuat satu render ulang 12,15 detik dan lima hit. Kedua hasil identik dengan render acuan kontinu. Semua enam cache hit 2,85 detik. Percobaan membuka writer kedua gagal dengan EAGAIN sementara QA mengunci folder, lalu berhasil sesudah lock dilepaskan.
* Ekspresi master pada cue kedua diubah di salinan uji. Enam frame sebelum cue diwarisi dan terverifikasi identik. Interval detik 20–25 diuji sebagai tes logika dengan data sintetis, bukan klip 25 detik. Tidak ada jaminan reuse selektif umum lintas proyek.
* Demo luar ruang memuat tiga pemeran, kereta statis, debu/transparansi, jam dan bayangan bawaan. Interior dan malam memakai set asli lightning-spear dan plan demo yang diadaptasi sebagai stress test teknis, bukan episode cerita baru. Uji awal church memuat interior tetapi kamera di luar, sehingga dikeluarkan dari tabel. Translasi pertama salah memindahkan titik via dan gagal dua pemeriksaan kecepatan. Perbaikan memindahkan semua titik dengan offset konsisten tanpa mengubah set. Hasil interior dikonfirmasi visual. Malam menampilkan atap, hujan dan menara. Belum ada uji kendaraan bergerak, kerumunan besar, tiap kombinasi PBR/HDRI, simulasi panjang, atau produksi penuh.
