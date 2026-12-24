# ProStickman CPU Turbo V1.3.1 Final

**Paket perbaikan selesai. Preview belum lulus QC. Produksi terkunci.** Tidak ada render produksi, persetujuan pengguna, penggantian skill aktif, atau pengulangan benchmark berat dalam putaran ini.

Paket ini adalah skill pendamping dengan SKILL.md, CLI, driver, pengujian dan dokumentasi. Mesin serta aset privat tetap memerlukan prostickman.zip asli. Arsip awal yang diaudit adalah ProStickman-CPU-Turbo-V1.3-Publik.zip. Dokumen, video dan pengukuran V1.3 tetap tersedia sebagai riwayat.

## Hasil yang dapat diverifikasi

| Pemeriksaan | Hasil |
|---|---|
| Unit test | 78 lulus, 0 gagal. Termasuk 61 uji yang ada dan 17 uji tambahan. |
| Driver dan kit | Seluruh 24 berkas driver, 21 berkas preview serta 177 berkas laporan V1.3 identik dengan arsip awal. Pemasangan ulang memverifikasi 1.206 berkas skill dan BACA_DULU.md. |
| Preview baru terbatas | Tiga frame pertama 540 × 960 pada 60 fps dengan LLVM V1.3 cocok 3/3 dengan acuan asli. Nol piksel berubah. Waktu evaluasi pada timeline 30 fps adalah 0, 0,5 dan 1. |
| Kontrol ulang preview V1.3 | Kedua urutan arsip cocok 480/480 secara RGBA. Nol piksel berubah. MP4 identik dan semua 480 PTS tepat. Teks Rubik cocok pada seluruh frame. |
| Caption | Rubik, old dan Rick masing-masing menghasilkan urutan perintah gambar yang sama dengan fungsi asli pada 90 titik waktu, termasuk saat teks hilang. Uji ini memakai pencatat panggilan canvas. |
| Instalasi dan pemulihan | Instalasi baru dari arsip pemilik berhasil. Uji tujuan lama, gangguan penyalinan, hash, transfer dan jadwal pemulihan lulus. |
| Kualitas editorial | Belum lulus. Masih ada kegagalan kamera, komposisi, Rick dan sambungan loop. VO asli tidak tersedia. |

Tidak ada perubahan resolusi, laju frame, sampling, efek, shader, seed, lensa atau tata gambar pada jalur render utama. Hasil identik berlaku untuk sampel yang diperiksa. Belum ada pembuktian menyeluruh atas episode produksi atau render ulang 480 frame dengan adaptor final.

## Perbaikan audit

1. **Rick dan kelengkapan QC.** Pemeriksa mengunci profil ink-blender dengan 24 metrik dan 30 pola, termasuk 4 pengecualian metrik serta 17 pengecualian pola. Nama, jumlah, duplikasi, nilai terukur, status, rentang dan alasan pengecualian harus sesuai. Metrik audio yang belum diukur tidak dihitung sebagai lulus. QC memakai direktori baru, memvalidasi rencana, hasil komposisi, visibilitas, pengukuran film dan tabel waktu Rick. Hasil diikat ke sidik jari input, video, checkpoint dan berkas pemeriksaan. Kode keluar nol saja tidak cukup.
2. **Kamera 60 fps.** Kit asli tetap menghasilkan laporan resmi. Pemeriksaan tambahan memvalidasi setiap PTS, durasi, ukuran dan format video, lalu memakai 479 interval untuk 480 frame. Jendela penghalusan, waktu diam, perpindahan, potongan, putaran dan zoom memakai basis waktu 60 fps. Kecepatan dikonversi ke satuan acuan per 1/30 detik. Tidak ada pengambilan ulang sampel video.
3. **VO dan caption.** Preview memakai satu voice.wav atau voice.mp3 asli jika seluruh durasinya muat. Jika VO lebih panjang, preview tetap senyap dan QC tertahan. Dua sumber bersamaan ditolak. QC memeriksa stream AAC aktual, kanal, sample rate, durasi, waktu kata, offset, korelasi, drift, perubahan loudness dan jeda di kedua ujung. Batas selisih loudness 1 LU, batas offset dan drift setengah frame, korelasi minimum 0,90. Pemeriksaan H.264 terpisah dari suara karena acuan rentang bawaan senyap. Tidak ada pemotongan atau penggantian VO.
4. **Komparasi frame.** Mode standar memeriksa seluruh urutan PNG bernomor, termasuk alpha, indeks hilang dan frame berlebih. Flag --window hanya untuk awalan yang diminta secara eksplisit. Adegan diam yang identik di kedua sisi sah. Duplikasi ketika acuan bergerak, perubahan satu piksel dan kesalahan subframe tetap ditolak.
5. **Pemulihan.** Catatan evaluasi, pemanasan, tangkapan, penulisan dan waktu setiap tahap dipisahkan. Uji jadwal untuk kehilangan frame terakhir pada adegan berstatus menghasilkan 480 evaluasi, 479 pemanasan dan satu tangkapan. Ini simulasi penjadwalan. Tidak ada klaim percepatan pemulihan. Frame lama yang masih valid tidak ditimpa. Pemasang memverifikasi salinan di direktori sementara sebelum menempatkannya di tujuan baru.

## Keputusan QC atas klip arsip 8 detik

| Pemeriksaan | Hasil dan dampak |
|---|---|
| Kamera resmi kit | 16,0 detik, nyaris diam 30,48%. Lulus 20/21. Laporan asli dipertahankan. |
| Kamera sesuai PTS | 8,00 detik, nyaris diam 16,70%. Dari 21 pemeriksaan, 18 lulus, 2 gagal, 1 peringatan. Jeda 5,0 kali per 10 detik dan durasi gerak persentil ke-90 sebesar 1,35 detik gagal. Kecepatan persentil ke-90 sebesar 27,54 piksel per 1/30 detik memberi peringatan. |
| Komposisi | Lulus 37/38. Sanggul masih terpotong di sisi atas pada 10 dari 12 titik dalam rentang frame rencana 151–162. Usulan kamera terpisah dalam composition13.py memiliki bukti lama 39/39 pada 155 titik. Belum ada pembandingan kedua mesin untuk seluruh klip usulan. Kamera asli tetap digunakan. |
| Rick | Lulus 13/18 metrik dan 6/8 pola yang terukur. P027 dan P142 gagal. Dua metrik dan lima pola audio belum terukur. |
| Loop | Selisih gambar 56,4 melebihi batas 12. Klip ini hanya bagian awal episode sehingga hasil ini tidak menentukan sambungan akhir episode. |
| Suara | Nol stream audio. Tanpa VO asli yang sesuai, sinkronisasi suara nyata, ucapan per kata dan loudness belum dapat disahkan. Uji audio terarah menggunakan data uji dan simulasi. |
| Status | Kesetaraan visual lulus pada kontrol arsip. Validasi teknis, editorial dan otomatis bernilai false. Peninjauan manusia wajib. |

Manifest arsip V1.3 belum memiliki kolom timeline yang diwajibkan versi final. Ke-480 subframe dapat dibuktikan terpisah dari log peristiwa lama. Tidak ada pengisian ulang bukti ke manifest untuk meloloskan QC. Hasil resmi dan hasil 60 fps diperiksa terpisah. Kegagalan dan peringatan editorial tetap menahan kelulusan otomatis.

## Performa dan batas bukti

Dua pasangan Full HD 1080 × 1920 pada 60 fps berdurasi satu detik menghasilkan rasio waktu total 2,032× pada V1.3. Klip 540 × 960 berdurasi delapan detik mencapai 1,333× terhadap acuan arsip. Target 2×–3× dari awal untuk semua adegan, delapan detik Full HD atau satu episode belum terbukti. Performa versi final tidak diukur ulang. Semua angka waktu berasal dari V1.3.

## Verifikasi dan penggunaan

- Cocokkan checksum eksternal ZIP. Setelah ekstraksi, jalankan `sha256sum --quiet -c SHA256SUMS` dari direktori paket. Setiap berkas selain manifest itu sendiri memiliki hash.
- [Instalasi](INSTALLATION_GUIDE.md), [pemulihan](RECOVERY_GUIDE.md) dan [dependensi](DEPENDENCIES.md) menjelaskan pemakaian salinan terpisah. Gunakan folder kerja baru. Jangan pindahkan persetujuan lama.
- `python -B turbo.py selftest` menjalankan unit test. `python -B verify13.py` memeriksa bukti arsip. `node tests/caption_probe.cjs "$ROOT/templates/threejs_film/film.js"` memeriksa fungsi caption di salinan kit terverifikasi.
- [Bukti final](reports/final/) mencakup input.log, before.log, after.log, unit.log, media.log, captions.log, smoke.json, archive-control.json, integrity.json, perubahan.json dan hasil QC. Hasil pengukuran resmi serta hasil 60 fps berada di qc/native dan qc/timed. Log dapat menyebut lokasi kerja saat pengujian. Data privat, dua set PNG mentah dan proyek kerja tidak disertakan.
- [Laporan gabungan V1.3](LAPORAN-LENGKAP.md), [status awal](STATUS.md) dan [video pembanding](previews/Tinjau-Render-V13.html) merupakan bukti historis.

**Status akhir tetap terkunci.** Tidak ada berkas persetujuan yang dibuat atau persetujuan yang diberikan atas nama pemilik.
