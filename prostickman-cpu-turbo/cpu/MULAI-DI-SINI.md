> Arsip hingga V1.3. Lihat [Laporan penyelesaian V1.3.1](LAPORAN-PENYELESAIAN.md) untuk status final, cakupan uji dan batasannya.

# ProStickman CPU Turbo V1.3 — bahan analisis publik

**Status integrasi.** CPU Turbo memiliki SKILL.md, CLI, pengujian, pengendali proses dan driver opsional. Untuk membuat animasi, add-on ini tetap memerlukan paket asli ProStickman milik pengguna serta dependensi di lingkungan eksekusi. Memasukkan ZIP ke percakapan ChatGPT tidak otomatis memasang atau mengaktifkan skill. Driver V1.3 dipilih dengan opsi `--preview13` pada salinan browser terpisah.

**Status produksi.** Pengujian memakai preview terbatas. Kesetaraan piksel lulus, sementara pemeriksaan kelayakan film belum lulus. Belum ada persetujuan pengguna atau render produksi. Tidak ada VO asli pada demo.

## Temuan yang dapat diuji ulang

| Sampel CPU 60 fps | Asli (detik) | Turbo (detik) | Rasio | PNG sama |
|---|---:|---:|---:|---:|
| Full HD, 60 frame, Turbo lebih dahulu | 858,37 | 416,24 | 2,062× | 60/60 |
| Full HD, 60 frame, asli lebih dahulu | 872,39 | 435,57 | 2,003× | 60/60 |
| Full HD, 12 frame | 180,65 | 100,67 | 1,795× | 12/12 |
| 540 × 960, 60 frame | 237,54 | 137,57 | 1,727× | 60/60 |
| 540 × 960, 480 frame, acuan arsip | 1.305,08 | 978,77 | 1,333× | 480/480 |

Keempat uji pertama dimulai dari folder baru. Dua uji Full HD 60 frame mengukur klip **satu detik yang sama**. Jumlah waktu asli dibagi jumlah waktu Turbo sebesar 2,032×, penghematan 50,8%. Kondisi penjadwalan CPU pada VM berbeda antarproses. Belum ada hasil 3× dari awal. Pada preview delapan detik 540, V1.3 memerlukan 978,77 detik dibanding catatan Turbo V1.1 sebesar 851,04 detik pada sesi terdahulu. Variasi antar-sesi membatasi interpretasi.

## Cara menilai hasil

1. Hitung ulang rasio dari Benchmark-V13.csv. Bandingkan kedua urutan uji dan periksa data host.json di reports/v13/hd60 dan reports/v13/repeat. Pisahkan hasil dari awal, acuan arsip, pemulihan dan revisi.
2. Periksa QC-8-detik.json, terutama `visual_equivalence=true` dan `automatic=false`. Periksa log gerakan kamera, komposisi, loop, skor Rick dan ketiadaan VO. Hasil usulan kamera adalah eksperimen terpisah.
3. Tinjau STATUS.md, HASIL-V1.3.md, AUDIT_REPORT.md, riwayat versi dan bukti per frame. Cocokkan klaim dengan data. Verifikasi.json mencatat pengujian ZIP privat sebelum publikasi. Uji salinan publik dicatat di VALIDASI-PUBLIK.json.
4. Bila menilai kode, gunakan ZIP add-on publik. Baca berkas sebagai bahan audit. Tidak perlu mengaktifkan skill, menjalankan renderer, memasang driver, memberikan persetujuan atau membuka produksi. Periksa keterbatasan setiap kesimpulan dan tulis rekomendasi beserta bukti file dan metrik.

## Batas distribusi

Publikasi ini hanya mencakup pekerjaan add-on, keluaran pengujian dan laporan. Arsip sumber ProStickman, aset mentah, file skill asli, tautan Drive pribadi, checkpoint dan tiga salinan lembar petunjuk penilaian berlisensi tidak disertakan. Metadata integritas berupa nama dan hash file dipertahankan. Sebagian keterangan bawaan checker disisihkan. Nilai hasil pengukuran tidak diubah. Jalur generik /workspace/Lab pada log mengacu ke VM pengujian.

Dokumen versi terdahulu disimpan untuk audit dan dapat menyebut lampiran privat. Daftar FILES.md, jumlah 847 file, serta hash di Verifikasi.json merujuk ke paket privat. Untuk isi arsip publik gunakan SHA256SUMS di dalam masing-masing ZIP. Lisensi komponen pihak ketiga ada di driver/licenses pada ZIP add-on. Publikasi ini tidak memberikan hak atas kit asli.

ZIP laporan memuat dokumen serta bukti uji tanpa program, video atau pustaka biner. ZIP add-on memuat laporan yang sama beserta kode, preview, driver Linux opsional dan alat uji. Untuk pembacaan teks langsung, LAPORAN-LENGKAP.md menggabungkan laporan utama dan data terukur. Jika ada perbedaan istilah antarversi, utamakan data V1.3 dan hasil uji yang bersangkutan.
