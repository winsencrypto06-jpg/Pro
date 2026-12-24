# Profil CPU aktual

## Lingkungan

Debian 13, lima core dan lima thread vCPU terlihat pada VM (Xeon Platinum 8573C), affinity 5. cpu.max = 400000 100000 membatasi throughput gabungan ke 4 CPU. RAM terlihat 35.743.723.520 byte, memory.max 34.359.738.368 byte = 32 GiB. Disk bebas awal sekitar 59,7 GiB. Tidak ditemukan node GPU /dev/dri atau NVIDIA. Pengecekan perangkat yang penting adalah konteks aplikasi sendiri. Kedua run mencatat WebGL 2.0, ANGLE, Vulkan 1.3.0, SwiftShader Device (Subzero), Chromium 131.0.6778.33, software, grab screenshot. Lihat reports/golden/run.log, reports/turbo/ dan DEPENDENCIES.md. Chromium 131 memberi peringatan deprecation fallback WebGL. Kunci versi dan gunakan lokal saja.

## Profil preview 540×960, 60 fps, 480 frame

Satu pengukuran per jalur. Waktu adalah wall clock. Skrip tests/measure.py menyampel tiap sekitar 0,2 detik, menjumlahkan RSS pohon proses (halaman bersama mungkin dihitung lebih dari sekali), pemakaian CPU terakhir per PID dan penghitung byte I/O OS. Proses singkat dapat terlewat. Cache filesystem dapat menekan angka baca disk dan byte tulis juga mencakup temp Chromium. Angka ini bukan PSS atau ukuran berkas video. Tidak ada kegagalan OOM teramati.

|Metrik|Asli|Turbo|
|---|---:|---:|
|Total termasuk encode (detik)|1.305,083|1.312,848|
|Rata-rata seluruh proses (ms/frame)|2.718,92|2.735,10|
|CPU (detik inti)|4.335,05|4.432,51|
|Inti rata-rata|3,322|3,376|
|Persentase kuota empat CPU|83,0%|84,4%|
|Puncak RSS teramati (MiB)|1.266,38|1.076,96|
|Baca OS (KiB)|64|96|
|Tulis OS (MiB)|1.214,88|1.320,25|
|Encode beserta penutupan atau verifikasi (detik)|16,28|18,14|
|Berhasil / gagal|480 / 0|480 / 0|

## Batas tahap

* Asli mencapai log perangkat dalam sekitar 2,03 detik dari spawn. Baseline CLI asli tidak memisahkan startup dari setup scene untuk --animatic. Waktu akhir mencakup shim pengarsipan dan shutdown. Tidak ada perubahan kode sumber acuan.
* Log event Turbo dimulai dari hook Node, setelah verifikasi Python. Menuju launch 523 ms, launch sampai halaman 490 ms, navigasi dan pemasangan guard 319 ms, setup hingga validasi perangkat 485 ms. Browser melaporkan antialias aktif. Setup proyek bersama sudah tersedia dari tes sebelumnya.
* Pada 480 frame Turbo, rata-rata page.evaluate(renderFrame) 38,64 ms, stage.screenshot 2.645,85 ms, menulis buffer PNG worker 1,14 ms. Angka tulis tidak mencakup verifikasi dan fsync induk. Pada empat frame 1080p vertikal, masing-masing 333,28 / 10.731,37 / 2,22 ms. Sampel ini termasuk startup shader frame pertama.
* Waktu tunggu screenshot mendominasi sisi pemanggil. Perintah WebGL asinkron, sehingga waktu ini mencakup penyelesaian raster/post, sinkronisasi, komposisi dua layer, encode PNG di browser dan transfer. Tidak valid menyebut semua waktu ini biaya PNG saja. Biaya GPU virtual per shader dan waktu murni kompresi Chromium tidak terisolasi. Pengukuran terpisah di luar renderer dapat dipakai untuk biaya verifikasi PNG dan encode.
* Risiko pengukuran meliputi variasi beban VM, fase cache OS serta proses uji singkat yang sempat beririsan dengan baseline panjang. Selisih sekitar 0,6% tidak membuktikan peningkatan kecepatan. Penurunan puncak RSS sekitar 15,0% hanya observasi pasangan run ini. I/O tulis bertambah dengan checkpoint dan QA.

Tidak ada alasan terukur untuk mengurangi sample, jumlah pass atau resolusi, mengubah codec, menghilangkan overlay, atau meniadakan benda dalam set. Optimasi rekomendasi pada mesin ini adalah penggunaan kembali output identik dan pemulihan terverifikasi.

## Probe terpisah

Pada 480 PNG acuan yang sudah berada di disk, pemeriksaan Pillow (verify, dekode ulang, alpha jika ada dan SHA-256) memerlukan rata-rata 32,92 ms, median 32,27 ms dengan checker lain aktif. Lihat reports/png.json. Ini kerja induk yang dapat bertumpang tindih dengan render berikutnya.

Pada probe dua frame interior, DEBUG=pw:api hanya mengaktifkan log Playwright pada kode asli. reports/nave/run.log mencatat launch 276 ms, setup scene 1.169 ms, probe GL 200 ms, dua panggilan render masing-masing 1.606 dan 102 ms, dua screenshot berikut penulisan masing-masing 5.864 dan 3.040 ms. Angka pendek ini termasuk pemanasan. Bukan estimasi durasi seluruh film.
