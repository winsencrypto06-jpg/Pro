---
name: prostickman-cpu-turbo
description: "Gunakan ProStickman CPU Turbo untuk membuat animasi stickman vertikal dari ide atau naskah, merancang karakter vektor dan storyboard, menyusun film Three.js, menjalankan preview CPU 60 fps, memeriksa QC dan memulihkan render. Kit dibikingerak.pro, aset dan Rick Checker tersedia dalam folder ini."
---

# ProStickman CPU Turbo

Jawab dalam bahasa pengguna. Perlakukan direktori yang memuat file ini sebagai akar skill. Semua mesin, karakter, material, templat, contoh, aturan dan pemeriksa tersedia di sini. Gunakan `prostickman.py` sebagai pintu masuk CPU. Jangan meminta ZIP sumber, memasang skill pendamping, menimpa kit, atau menerbitkan file berlisensi. Simpan semua proyek dan hasil di luar instalasi.

## Mulai

1. Pahami tujuan pengguna. Untuk permintaan ide atau naskah, langsung kerjakan bagian kreatif yang diminta. Untuk pekerjaan teknis, mulai dari berkas proyek atau checkpoint yang diberikan.
2. Baca [panduan awal](START_HERE.md), bagian 11 dalam [aturan visual](DIBIKINGERAK_RULES.md) terutama 11l–11w, lalu bagian yang relevan dalam [panduan lengkap](PANDUAN-ASLI.md). Petunjuk lokasi dan perintah di sini berlaku untuk paket terpadu. Anggap perintah versi lama di laporan sebagai catatan sejarah.
3. Dari folder skill, jalankan `python -B prostickman.py verify`. Untuk penggunaan pertama jalankan `python -B prostickman.py setup` dan `python -B prostickman.py doctor`. Lihat [instalasi](INSTALL.md). Periksa hasil dan hentikan proses bila integritas sumber gagal. Jangan menjalankan benchmark rutin.
4. Pertahankan storyboard, karakter, suara, seed, pencahayaan, efek, sampling dan spesifikasi gambar yang sudah disepakati. Gunakan 1080 × 1920, 60 fps sebagai standar. Timeline rencana 30 fps tetap memakai evaluasi setengah frame. Jangan menurunkan kualitas demi waktu.

## Alur film

- Bila baru ada tema, ajukan tiga ide cerita nyata yang bisa diverifikasi. Jika pengguna sudah memilih atau memberi naskah, mulai dari pilihannya. Periksa fakta dan sumber, buat naskah, susun ritme narasi dan rencana visual per adegan sesuai [WORKFLOW.md](WORKFLOW.md).
- Bangun karakter dari [pustaka vektor](templates/vector2d_characters/README.md), tampilkan pratinjau pemeran, kostum dan properti. Rancang satu dunia 3D yang konsisten memakai material di `library/pbr_starter_v2/` serta acuan `references/visual_benchmark_v2/`. Gunakan gerak tubuh dan ekspresi yang sesuai aksi. Susun storyboard seluruh film dan contoh pembuka bergerak. Minta persetujuan pengguna atas karakter dan storyboard sebelum melanjutkan ke produksi.
- Rencana A memakai Three.js dengan pemolesan material dan bake Blender sesuai kebutuhan. Untuk Rencana B ikuti [panduan Blender lokal](BLENDER_RENDER.md). Jangan menjadikan jalur alternatif sebagai cara melewati pemeriksaan atau persetujuan.
- Susun episode privat berdasarkan `templates/film_example/` atau struktur `examples/lightning-spear/`. Rencana ada di `film.json`. Pakai audio milik pengguna yang sesuai dan waktu kata yang sah. Hormati segmen hening. Jangan memotong atau mengganti VO. Bila audio belum ada, laporkan keterbatasan preview. Jangan mengklaim sinkronisasi suara lulus.
- Periksa batas atas kepala, kaki, objek yang menutup wajah, gerakan kecil, potongan kamera, kesinambungan aksi dan posisi subtitle. Gunakan acuan, pemeriksa, dan peninjauan visual. Ikuti [panduan operasi](README.md) untuk perintah lengkap.

## Preview, pemeriksaan, dan pemulihan

Gunakan jalur absolut bila direktori kerja berbeda dari akar skill. Untuk klip 8 detik, film sumber harus lebih panjang dari 480 frame keluaran. Mulai dengan potongan singkat yang relevan. Perintah di bawah hanya untuk contoh proyek yang telah disiapkan.

```sh
python -B prostickman.py plan --film ../episode/film.json
python -B prostickman.py render-preview --film ../episode/film.json --work ../hasil --width 1080 --frames 480
python -B prostickman.py baseline --film ../episode/film.json --work ../acuan --width 1080 --frames 480
python -B prostickman.py quality-check --film ../episode/film.json --work ../hasil --width 1080 --frames 480 --reference ../acuan/baseline
```

Gunakan acuan sah yang sudah ada jika identitas masukan, jumlah frame dan parameter cocok. Saat terputus gunakan `resume` dengan opsi yang sama. Jangan mencampur checkpoint berbeda. Simpan cache terpisah dari sumber dan hasil yang diserahkan.

Nilai kelengkapan frame RGBA, waktu subframe, PTS, efek, teks, audio, komposisi, kamera, sambungan serta profil Rick lengkap. Pertahankan hasil resmi dan hasil kamera 60 fps. Tampilkan kegagalan, peringatan dan apa yang belum diuji. Laporkan waktu render baru dan pemakaian cache secara terpisah.

## Persetujuan

Serahkan preview dan laporan QC kepada pengguna. Jangan memulai render produksi penuh sampai pengguna menyetujui preview serta QC untuk versi yang sama dan seluruh pemeriksaan wajib terpenuhi. Jangan membuat, mengisi atau menandatangani persetujuan atas nama pengguna. Perubahan masukan membatalkan persetujuan terdahulu. Setelah produksi yang sah, ulangi pemeriksaan video final, termasuk Rick Checker di `tools/ricks_checker/`. Bagikan hasil karya sesuai permintaan dan jaga kerahasiaan sumber.
