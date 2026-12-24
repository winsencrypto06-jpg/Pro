# ProStickman CPU Turbo V1.3.1 Final

**[Unduh ZIP final beserta laporan (67,28 MB)](https://raw.githubusercontent.com/winsencrypto06-jpg/Pro/main/unduhan/ProStickman-CPU-Turbo-V1.3.1-Final.zip)** · [Laporan penyelesaian](https://raw.githubusercontent.com/winsencrypto06-jpg/Pro/main/unduhan/ProStickman-CPU-Turbo-V1.3.1-Final-Laporan.md) · [Checksum SHA-256](https://raw.githubusercontent.com/winsencrypto06-jpg/Pro/main/unduhan/ProStickman-CPU-Turbo-V1.3.1-Final.zip.sha256)

Paket pendamping ini memerlukan kit ProStickman asli untuk merender. Semua 78 unit test lulus. Preview masih belum lulus QC editorial dan belum memiliki VO asli untuk verifikasi. Produksi tetap terkunci.

Verifikasi ZIP dan checksum dari direktori unduhan yang sama.

```sh
sha256sum -c ProStickman-CPU-Turbo-V1.3.1-Final.zip.sha256
```

## Arsip V1.3

Bahan untuk meninjau add-on CPU, pengujian visual dan hasil benchmark. Mulai dengan **[laporan gabungan](LAPORAN-LENGKAP.md)** atau [teks mentah untuk analisis](https://raw.githubusercontent.com/winsencrypto06-jpg/Pro/main/LAPORAN-LENGKAP.md).

### Unduhan V1.3

| Berkas | Isi |
|---|---|
| [ZIP add-on dan semua laporan publik](https://raw.githubusercontent.com/winsencrypto06-jpg/Pro/main/unduhan/ProStickman-CPU-Turbo-V1.3-Publik.zip) | Kode, SKILL.md, alat uji, driver Linux opsional, video uji, laporan dan riwayat versi |
| [ZIP khusus laporan](https://raw.githubusercontent.com/winsencrypto06-jpg/Pro/main/unduhan/ProStickman-Laporan-V1.3.zip) | Laporan, histori, pengukuran dan bukti QC tanpa program atau video |
| [Benchmark CSV](Benchmark-V13.csv) · [QC 8 detik](QC-8-detik.json) · [Validasi](VALIDASI-PUBLIK.json) · [SHA-256](SHA256SUMS) | Bukti ringkas dan checksum unduhan |

**Untuk analisis di ChatGPT**, berikan tautan teks mentah atau lampirkan ZIP laporan. Untuk audit implementasi, gunakan ZIP add-on. Kedua file ZIP tersedia langsung di direktori unduhan. Untuk mengecek SHA-256, letakkan file unduhan dan SHA256SUMS dalam satu direktori.

### Hasil V1.3

- Dua kali pengujian render dari awal pada klip 60 frame Full HD yang sama memberi rasio waktu gabungan **2,03×**. V1.3 menghasilkan PNG dan MP4 identik dengan mesin asli pada pasangan tersebut. Kondisi CPU cloud bervariasi.
- Preview 8 detik 540 × 960 memberi **1,33×** dibanding acuan arsip dari sesi berbeda. Hasil 3× belum tercapai pada render pertama.
- Seluruh 61 tes otomatis lulus. QC editorial belum lulus. Persetujuan pengguna dan produksi penuh belum dilakukan.

CPU Turbo berfungsi sebagai **add-on**. Penggunaan untuk merender memerlukan paket asli ProStickman yang diperoleh secara sah, lingkungan yang sesuai dan instalasi terpisah. Mengunggah ZIP untuk analisis tidak otomatis memasang skill atau mengaktifkan driver.

Kit, aset sumber, tautan privat, checkpoint dan lembar referensi penilaian berlisensi tidak dibagikan. Versi publik memiliki checksum tersendiri. Baca MULAI-DI-SINI.md dalam ZIP untuk batasan, metode dan rincian versi.
