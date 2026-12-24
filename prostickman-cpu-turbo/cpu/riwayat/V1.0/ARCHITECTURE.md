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
