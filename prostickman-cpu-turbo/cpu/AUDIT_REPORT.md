> Arsip hingga V1.3. Lihat [Laporan penyelesaian V1.3.1](LAPORAN-PENYELESAIAN.md) untuk status final, cakupan uji dan batasannya.

> [Pembaruan V1.2](HASIL-V1.2.md) mencakup pengukuran baru dan batas bukti. Data terdahulu berikut dipertahankan sebagai acuan.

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
