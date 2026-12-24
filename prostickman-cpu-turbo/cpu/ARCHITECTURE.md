# Jalur pengujian V1.3

Pemasang menyalin Chromium build 1148 ke folder baru yang belum ada. Chromium memakai WebGL2 melalui ANGLE dan Vulkan perangkat lunak. Driver opsional memuat LLVM dari folder yang sama. Kode engine, worker dan aturan persetujuan tidak berubah dari V1.2. Hash runtime mencakup isi direktori shell, versi Playwright, adaptor, font dan FFmpeg. Perubahan driver membuat kunci checkpoint berbeda.

Di lapisan SwiftShader, CPU yang mendukung AVX2 dan F16C bisa menghitung empat posisi tekstur sekaligus saat format dan parameter sampler cocok. Filter memakai empat tetangga per posisi. Pembacaan ganda horizontal hanya dilakukan bila keduanya berada dalam baris yang sama. Saat posisi melewati tepi, nilai batas direplikasi sesuai aturan clamp. Operasi kali dan tambah tetap terpisah. Urutan penjumlahan dipertahankan hingga detail representasi NaN. Lihat [kode](driver/preview13/quad.hpp) dan [batas penggunaan](driver/README.md).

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
