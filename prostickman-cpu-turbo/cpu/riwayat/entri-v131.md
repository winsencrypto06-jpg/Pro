---
name: prostickman-cpu-turbo
description: Jalankan add-on CPU untuk paket pribadi ProStickman v2 terverifikasi dan tinjau regresi preview 60 fps sebelum meminta izin produksi.
---

## V1.3.1 Final

Baca LAPORAN-PENYELESAIAN.md terlebih dahulu. Pisahkan folder kerja dari V1.3. Pastikan seluruh urutan RGBA, timeline, hasil kamera 60 fps, kelengkapan Rick, VO asli dan persetujuan manusia dapat diverifikasi. Mode --window hanya memeriksa awalan dan tidak membuktikan kelengkapan. Jangan membatalkan kegagalan dengan hasil arsip, kode keluar nol, atau bukti dari proyek lain. Jangan jalankan produksi selama persetujuan pengguna untuk preview dan QC terkait belum ada.

Gunakan README.md, INSTALLATION_GUIDE.md, hasil inspect, dan aturan visual paket asli. Baca START_HERE.md serta DIBIKINGERAK_RULES.md §11, terutama 11t–w. Gunakan salinan dev dan episode tepercaya terpisah. Jangan bagikan skill maupun aset. Pertahankan pilihan GPU dan Blender, karakter vektor, look, seed, alur naskah, aturan VO dan subtitle. Gunakan jalur software untuk uji CPU.

Periksa dokter lingkungan, selftest, bake, profil, perbandingan piksel dan QA otomatis serta manual. Laporkan warning, frame yang belum diperiksa, cache hit dan render dingin secara terpisah. Jangan jalankan produksi dari CLI lama untuk melewati gerbang. Jangan membuat bukti persetujuan sendiri. Tunggu persetujuan pengguna pada storyboard, karakter, preview dan laporan kualitas versi terkait. Hentikan bila ada perbedaan yang tidak dijelaskan atau suara tidak dapat dipertahankan. Jangan mengubah standar demi kecepatan. Gunakan RECOVERY_GUIDE.md untuk melanjutkan checkpoint.

## Pembaruan V1.2

Lihat [panduan V1.2](PANDUAN-V1.2.md) serta [hasil dan batas verifikasi](HASIL-V1.2.md). Gunakan repair.py hanya untuk checkpoint demo yang sebelumnya lengkap. revise.py dan shot_pair.py menyediakan uji preview terpisah. Hasil eksperimen atau usulan kamera tidak memberikan persetujuan produksi.

## Pembaruan V1.3

Baca PANDUAN-V1.3.md dan HASIL-V1.3.md. Verifikasi paket memakai SHA256SUMS dan verify13.py. Gunakan coldbench.py untuk mengukur waktu dari awal. Laporkan ukuran, jumlah frame, adanya acuan arsip dan batas perbandingan. Gunakan driver uji hanya secara eksplisit di browser terpisah. Usulan composition13.py terpisah dari demo. Kecocokan PNG, PTS dan bitstream harus disertai pemeriksaan editorial, VO dan persetujuan pengguna sesuai versi yang ditinjau sebelum produksi.
