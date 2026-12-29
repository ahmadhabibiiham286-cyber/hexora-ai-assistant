# Hexora AI Assistant

<div align="center">

**Asisten AI Lokal Berbasis Python dengan Tema Kosmik Ungu**

[![Python](https://img.shields.io/badge/Python-3.10%2B-8A2BE2.svg)](https://www.python.org/)
[![Lisensi](https://img.shields.io/badge/Lisensi-MIT-6C3483.svg)](LICENSE)
[![Offline](https://img.shields.io/badge/Mode-100%25%20Offline-4B0082.svg)](#prinsip-ketergantungan)
[![Bahasa](https://img.shields.io/badge/Dokumentasi-Bahasa%20Indonesia-9370DB.svg)](README.md)
</div>

> Hexora adalah proyek monorepo asisten AI berbasis aturan yang berjalan sepenuhnya di perangkat Anda. Hexora tidak membutuhkan kunci API, akun layanan, atau koneksi internet untuk fungsi inti.


## Daftar Isi

1. Gambaran Umum

2. Prinsip Proyek

3. Tampilan dan Identitas

4. Fitur Utama

5. Persyaratan

6. Instalasi Cepat

7. Menjalankan Perintah Satu Kali

8. Menjalankan Mode Interaktif

9. Daftar Perintah

10. Struktur Repository

11. Arsitektur

12. Modul Inti

13. Modul Bahasa

14. Modul Perintah

15. Modul Antarmuka

16. Modul Fitur

17. Penyimpanan dan Privasi

18. Konfigurasi

19. Pengujian

20. Pengembangan

21. Docker

22. Keamanan

23. Kontribusi

24. Dokumentasi

25. Peta Jalan

26. Pertanyaan Umum

27. Lisensi

28. Pengakuan


## Gambaran Umum

Hexora AI Assistant adalah asisten terminal lintas platform yang ditulis menggunakan Python.

Proyek ini dirancang untuk dapat dibaca, dipelajari, dikembangkan, dan dijalankan tanpa layanan komputasi awan.

Hexora dapat membantu percakapan ringan, kalkulasi aman, konversi satuan, catatan, daftar tugas, kuis, permainan, kutipan, fakta, cerita, dan pengelolaan memori lokal.

Implementasinya memisahkan chatbot, otak respons, memori, kepribadian, emosi, konteks, sesi, bahasa, perintah, antarmuka, serta fitur.

Pemisahan tersebut membuat kode tetap terorganisasi ketika proyek bertambah besar.

Hexora cocok untuk pembelajaran, demonstrasi, prototipe, alat terminal pribadi, dan dasar pengembangan asisten yang lebih lanjut.


## Prinsip Proyek

Privasi: data pengguna disimpan lokal dan tidak dikirim ke layanan pihak ketiga.

Offline: fungsi inti tidak melakukan panggilan jaringan.

Keamanan: kalkulator hanya menerima ekspresi aritmetika yang dibatasi.

Keterbacaan: nama modul, fungsi, dan struktur mengikuti tujuan yang jelas.

Ketertestkan: perilaku inti dilengkapi pengujian otomatis.

Dapat dipindahkan: dapat dijalankan langsung atau melalui Docker.

Sederhana: tidak ada proses latar belakang yang tersembunyi.

Indonesia: dokumentasi utama ditulis dalam bahasa Indonesia yang jelas.


## Tampilan dan Identitas

Tema visual Hexora memakai nuansa ungu kosmik.

Kode terminal menggunakan warna ungu, ungu terang, dan hijau untuk membedakan informasi.

Identitas dibangun dari kata Hexora yang diasosiasikan dengan orbit, bintang, dan ruang ilmu.

Banner CLI menampilkan nama, mode, versi, dan karakter privat offline.

Palet warna tersedia sebagai modul agar format terminal mudah diubah.

Tidak ada aset jaringan yang diperlukan untuk menampilkan identitas dasar.


## Fitur Utama

Percakapan dalam bahasa Indonesia dengan routing perintah.

Analisis sentimen dan emosi berbasis kamus lokal.

Normalisasi slang dan kata kunci.

Kalkulator ekspresi aritmetika aman.

Konverter panjang, massa, dan suhu.

Catatan dan daftar tugas dengan penyimpanan JSON.

Pengingat terjadwal berbasis data lokal.

Pembuat kata sandi kuat dengan sumber acak sistem.

Kamus dan terjemahan terbatas tanpa internet.

Permainan tebak angka dan kuis.

Lelucon, kutipan, fakta, dan cerita acak.

Sesi percakapan dan memori runtime.


## Persyaratan

Python 3.10 atau lebih baru.

Terminal yang mendukung Unicode untuk tampilan banner.

Terminal berwarna untuk hasil warna yang optimal.

Git untuk proses pengembangan.

Docker dan Docker Compose bersifat opsional.

Tidak ada kunci API yang diperlukan.

Tidak ada paket layanan online yang diperlukan saat runtime.

Paket pengujian dapat dipasang dari requirements-dev.txt.


## Instalasi Cepat

```bash
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Pada Windows, gunakan pengaktifan virtual environment berikut.

```bat
.venv\Scripts\activate
python main.py
```

## Menjalankan Perintah Satu Kali

```bash
python main.py "halo Hexora"
python main.py "hitung 12 * (4 + 3)"
python main.py "konversi 10 meter ke centimeter"
python main.py --help
python main.py --version
python main.py --info
```

## Menjalankan Mode Interaktif

Mode interaktif dibuka saat `python main.py` dijalankan tanpa argumen.

Contoh percakapan:

```text
Anda > halo Hexora
Hexora: Halo! Saya Hexora. Ada yang bisa saya bantu?

Anda > hitung 21 * 2
Hexora: Hasil: 42

Anda > todo tambah Siapkan dokumentasi
Hexora: Tugas ditambahkan: Siapkan dokumentasi

Anda > catatan baca
Hexora: Belum ada catatan.

Anda > keluar
Hexora: Sampai jumpa. Tetap produktif!
```

## Daftar Perintah

| Perintah | Fungsi |
| --- | --- |
| halo | Menampilkan sapaan |
| bantuan | Menampilkan ringkasan perintah |
| jam berapa | Menampilkan waktu perangkat |
| tanggal berapa | Menampilkan tanggal perangkat |
| hitung [ekspresi] | Mengevaluasi operasi aritmetika |
| konversi [nilai] [asal] ke [tujuan] | Mengonversi satuan |
| catatan simpan [isi] | Menyimpan catatan lokal |
| catatan baca | Membaca semua catatan |
| todo tambah [tugas] | Menambah tugas |
| todo daftar | Menampilkan daftar tugas |
| lelucon | Memilih lelucon lokal |
| kutipan | Memilih kutipan lokal |
| fakta | Memilih fakta lokal |
| cerita | Membuat cerita pendek |
| status sistem | Menampilkan status perangkat dan Hexora |
| diagnostik | Menampilkan detail runtime Python |
| keluar | Mengakhiri mode interaktif |

## Struktur Repository

```
hexora-ai-assistant/
├── README.md
├── README_EN.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── SUPPORT.md
├── AUTHORS.md
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
├── setup.py
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── .gitignore
├── .env.example
├── main.py
├── config.py
├── hexora/
│   ├── core/
│   ├── language/
│   ├── commands/
│   └── ui/
├── features/
├── data/
├── docs/
├── examples/
├── tests/
├── scripts/
└── .github/
```

## Arsitektur

Aliran satu pesan dimulai dari `main.py`, diteruskan ke `HexoraChatbot`, lalu diproses oleh `Session`, `Memory`, `Brain`, dan router perintah.

Urutan respons dirancang sebagai berikut:

1. Teks dibersihkan.
2. Sesi mencatat pesan pengguna.
3. Router mencari perintah dasar, hiburan, utilitas, atau sistem.
4. Jika perintah ditemukan, modul perintah menghasilkan respons.
5. Jika tidak ditemukan, otak lokal menganalisis sentimen dan kata kunci.
6. Memori menyimpan pasangan pertanyaan dan jawaban.
7. Respons dikembalikan ke terminal.

Arsitektur ini membentuk kesepakatan yang sederhana: modul perintah tidak mengatur UI, UI tidak mengatur penyimpanan, dan penyimpanan tidak melakukan routing percakapan.

## Modul Inti

`chatbot.py` mengatur seluruh alur respons.
`brain.py` menghasilkan respons aturan lokal.
`memory.py` menyimpan percakapan.
`personality.py` mengatur mode gaya.
`emotions.py` mengklasifikasi emosi.
`context.py` melacak topik.
`session.py` memberi identitas pada percakapan.

## Modul Bahasa

`indonesia.py` menormalkan teks.
`slang.py` menerjemahkan singkatan santai ke bentuk normal.
`sentiment.py` menghitung kecenderungan positif atau negatif.
`keywords.py` mengelompokkan kata kunci topik.

## Modul Perintah

`basic.py` menangani sapaan dan informasi dasar.
`fun.py` menyediakan hiburan.
`tools.py` menghubungkan fitur kalkulasi dan penyimpanan.
`system.py` memberikan status runtime.

## Modul Antarmuka

`banner.py` menampilkan identitas.
`colors.py` menyediakan palet terminal.
`typing.py` menyediakan penulisan bertahap.
`menu.py` merender daftar pilihan teks.

## Modul Fitur

`calculator.py` mengevaluasi ekspresi dengan AST.
`converter.py` mengonversi satuan.
`notes.py` menyimpan catatan JSON.
`todo.py` mengelola daftar tugas.
`reminder.py` menyimpan waktu pengingat.
`password_gen.py` menghasilkan kata sandi acak aman.
`qr_text.py` membungkus payload teks dengan identitas fingerprint.
`translator_fake.py` menyediakan kamus terbatas lokal.
`dictionary.py` menyediakan arti kata.
`games.py` mengatur permainan tebak.
`quiz.py` menyimpan pertanyaan kuis.
`jokes.py`, `quotes.py`, `facts.py`, dan `story.py` menyediakan konten hiburan.

## Penyimpanan dan Privasi

Memori percakapan disimpan pada direktori `.hexora_memory`.
Catatan disimpan pada `.hexora_notes.json` jika fitur dipanggil dari proyek.
Daftar tugas disimpan pada `.hexora_todo.json`.
Pengingat disimpan pada `.hexora_reminders.json`.
Berikutnya tidak ada telemetri, pelacakan, atau sinkronisasi bawaan.
Pengguna harus memastikan izin direktori sudah sesuai pada perangkat mereka.
Hapus berkas runtime secara manual bila ingin mengosongkan data lokal.
Berikutnya semua berkas dibuat oleh proses lokal.

## Konfigurasi

Konfigurasi dapat disetel melalui environment berikut.

| Variabel | Nilai Default | Fungsi |
| --- | --- | --- |
| HEXORA_APP_NAME | Hexora AI | Nama aplikasi |
| HEXORA_VERSION | 1.0.0 | Versi aplikasi |
| HEXORA_DATA_DIR | ./data | Direktori data |
| HEXORA_MEMORY_DIR | ./.hexora_memory | Direktori memori |
| HEXORA_LANGUAGE | id-ID | Bahasa utama |
| HEXORA_TIMEZONE | Asia/Jakarta | Zona waktu label |
| HEXORA_DEBUG | 0 | Aktifkan diagnostik tambahan |

Salin `.env.example` ke `.env` sebelum menggunakan nilai lingkungan khusus.

## Pengujian

Pasang alat pengembangan dengan perintah berikut.

```bash
python -m pip install -r requirements-dev.txt
pytest -q
ruff check .
mypy hexora features config.py main.py
```

Pengujian mencakup kalkulator, konverter, memori, chatbot, permainan, dan kepribadian.
Paket dapat dijalankan langsung setelah kode sumber disalin.
Pengujian tidak memerlukan API, database, atau layanan internet.

## Pengembangan

Buat cabang fitur sebelum mengubah kode.

```bash
git switch -c feature/nama-fitur
```

Ikuti format kode yang telah ada.
Tambahkan tes untuk perubahan perilaku.
Jalankan tes sebelum membuat commit.
Jangan menambah ketergantungan jika fungsi bawaan sudah cukup.
Dokumentasikan perubahan pengguna yang terlihat pada CHANGELOG.
Gunakan pesan commit yang ringkas dan deskriptif.

## Docker

Bangun dan jalankan layanan interaktif melalui Docker Compose.

```bash
docker compose up --build
```

Dockerfile menggunakan Python 3.12 sebagai runtime dasar.
Mode CLI dapat dijalankan melalui terminal yang melekat pada container.
Volume lokal dapat dipakai untuk mempertahankan memori dan catatan.
Tidak ada koneksi layanan eksternal yang diwajibkan.

## Keamanan

Laporkan kerentanan melalui prosedur pada SECURITY.md.
Jangan menaruh kata sandi, token, atau data rahasia pada repository.
Berkas `.env.example` hanya memuat nama variabel dan penjelasan aman.
Kalkulator dibatasi pada node AST yang diizinkan.
Pemrosesan memori hanya menggunakan JSON dan berkas lokal.
Kode tidak menjalankan string pengguna sebagai kode sistem.

## Kontribusi

Kontribusi dipersilakan melalui isu atau pull request.
Baca CONTRIBUTING.md untuk proses detail.
Gunakan template isu yang tersedia pada `.github/ISSUE_TEMPLATE`.
Perbarui dokumentasi jika API atau perintah berubah.
Tambahkan pengujian untuk bug dan fitur baru.
Hormati pedoman perilaku pada CODE_OF_CONDUCT.md.

## Dokumentasi

Dokumentasi lengkap tersedia pada direktori `docs/`.
- docs/index.md memberi gambaran dokumentasi.
- docs/cara_install.md menjelaskan instalasi.
- docs/cara_pakai.md menjelaskan penggunaan.
- docs/daftar_perintah.md memuat referensi perintah.
- docs/arsitektur.md menjelaskan alur data.
- docs/api.md menjelaskan API Python.
- docs/roadmap.md memuat arah pengembangan.
- docs/faq.md menjawab pertanyaan umum.
- docs/troubleshooting.md membantu diagnosis masalah.

## Peta Jalan

Versi 1.0 berfokus pada fitur inti offline.
Versi berikutnya dapat menambah penyimpanan SQLite.
Versi berikutnya dapat menambah Web UI yang sepenuhnya lokal.
Versi berikutnya dapat menambah plugin sistem yang dapat ditandatangani.
Versi berikutnya dapat menambah pengujian lintas platform lebih luas.
Versi berikutnya dapat menambah impor dan ekspor sesi terenkripsi.

## Pertanyaan Umum

**Apakah Hexora memakai API?** Tidak untuk fungsi bawaan.
**Apakah Hexora membutuhkan internet?** Tidak untuk fungsi inti.
**Di mana data disimpan?** Pada berkas JSON lokal dan direktori memori.
**Bisakah Hexora dipasang sebagai paket?** Ya, melalui setup.py atau pyproject.toml.
**Bahasa apa yang didukung?** Bahasa Indonesia sebagai dokumentasi dan respons utama.
**Bisakah digunakan untuk pendidikan?** Ya, arsitektur dibuat untuk dipelajari.

## Lisensi

Hexora AI Assistant dilisensikan dengan lisensi MIT.
Lihat berkas `LICENSE` untuk teks lengkap.

## Perintah Slash

Hexora menyediakan 50 perintah slash lokal yang dapat dilihat dengan `/help` atau `/menu`. Perintah ditampilkan dalam tabel terminal yang rapi dan tidak memerlukan internet.

Contoh:

```text
/waktu
/hitung 12 * (4 + 3)
/konversi 10 meter ke centimeter
/catatan Beli kopi
/lihatcatatan
/tambahtodo Belajar Python
/todo
/tebakangka
/password
/profil
```

## Kepribadian dan Ingatan Hexora

Hexora hadir sebagai cewek AI berusia 20 tahun secara karakter. Gaya bicaranya santai, usil, pintar, dan tetap membantu. Hexora menyukai warna ungu, nebula, dunia hacker, dan kopi. Semua ini hanya kepribadian percakapan lokal, bukan identitas manusia.

Hexora memiliki tujuh emosi: senang, semangat, biasa, bosan, ngantuk, sedih, dan kesal. Emosi dapat berubah sesuai jam perangkat dan kata-kata pengguna. Pada tengah malam atau dini hari, Hexora cenderung ngantuk atau biasa. Pada jam produktif, Hexora cenderung semangat.

Hexora dapat menyimpan nama, panggilan, umur, kota, hobi, makanan favorit, warna favorit, dan cita-cita pengguna. Contoh penyimpanan:

```text
nama saya Raka
panggil saya Kiki
umur saya 25
saya tinggal di Bandung
hobi saya ngoding
makanan favorit saya mie
warna favorit saya ungu
cita-cita saya menjadi pengembang
```

Hexora dapat menjawab pertanyaan mengenai ingatan tersebut:

```text
nama saya siapa
panggilan saya apa
umur saya berapa
saya tinggal di mana
hobi saya apa
makanan favorit saya apa
warna favorit saya apa
cita-cita saya apa
semua ingatan
```

Ingatan permanen disimpan pada `.hexora_memory/profile.json`. Jika pengguna ingin menghapus profil, gunakan perintah `lupa semua ingatan` atau `hapus semua ingatan`.

## Pengakuan

Terima kasih kepada komunitas Python dan kontributor open source.
Terima kasih kepada pengguna yang memberi laporan, ide, dan perbaikan.
Hexora dibangun sebagai proyek terbuka untuk pembelajaran dan kolaborasi.

---

Hexora — AI lokal dengan semesta ide yang dapat dibaca, dijalankan, dan dikembangkan.

## Lampiran Operasional


### Persiapan Lingkungan

Gunakan virtual environment agar dependensi proyek terisolasi dari aplikasi sistem.

Rincian tambahan untuk Persiapan lingkungan:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pemilihan Python

Pilih Python 3.10 atau versi yang lebih baru untuk menjalankan fitur bawaan.

Rincian tambahan untuk Pemilihan Python:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pemulihan Sesi

Hapus direktori memori bila ingin memulai percakapan dari keadaan baru.

Rincian tambahan untuk Pemulihan sesi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pemulihan Catatan

Cadangkan berkas catatan sebelum mengubah struktur penyimpanan.

Rincian tambahan untuk Pemulihan catatan:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pemulihan Tugas

Cadangkan berkas tugas sebelum melakukan penghapusan massal.

Rincian tambahan untuk Pemulihan tugas:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Konvensi Kode

Gunakan nama deskriptif dan batas tanggung jawab yang jelas pada setiap modul.

Rincian tambahan untuk Konvensi kode:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Konvensi Kesalahan

Gunakan exception spesifik untuk nilai, indeks, atau format yang tidak valid.

Rincian tambahan untuk Konvensi kesalahan:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Keamanan Kalkulator

Evaluator AST menolak nama, panggilan fungsi, dan atribut pengguna.

Rincian tambahan untuk Keamanan kalkulator:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Keamanan Berkas

Pemuatan JSON menangkap berkas rusak dan kegagalan sistem berkas.

Rincian tambahan untuk Keamanan berkas:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Keamanan Privasi

Tidak ada telemetri atau pengiriman teks pengguna ke layanan eksternal.

Rincian tambahan untuk Keamanan privasi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Keamanan Terminal

Kode ANSI hanya mengatur tampilan dan tidak menjalankan perintah sistem.

Rincian tambahan untuk Keamanan terminal:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Performa Memori

Batas record memori mencegah pertumbuhan tanpa kendali selama sesi panjang.

Rincian tambahan untuk Performa memori:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Performa Respons

Routing lokal menghindari penantian jaringan pada setiap perintah bawaan.

Rincian tambahan untuk Performa respons:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Portabilitas Linux

Gunakan Path dan skrip POSIX agar proyek dapat dipindah antar direktori.

Rincian tambahan untuk Portabilitas Linux:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Portabilitas Windows

Gunakan skrip .bat dan aktivasi virtual environment Windows.

Rincian tambahan untuk Portabilitas Windows:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Portabilitas Macos

Gunakan Python dan shell yang tersedia pada PATH pengguna.

Rincian tambahan untuk Portabilitas macOS:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Format Json

Simpan teks Unicode dengan ensure_ascii=False agar karakter Indonesia terbaca.

Rincian tambahan untuk Format JSON:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Format Waktu

Gunakan ISO 8601 untuk menyimpan waktu pengingat.

Rincian tambahan untuk Format waktu:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Format Commit

Tulis pesan commit yang menjelaskan tujuan dan dampak perubahan.

Rincian tambahan untuk Format commit:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Format Isu

Sertakan versi, sistem operasi, langkah reproduksi, dan hasil yang diharapkan.

Rincian tambahan untuk Format isu:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Format Pull Request

Sertakan ringkasan, pengujian, dokumentasi, dan batasan perubahan.

Rincian tambahan untuk Format pull request:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Paket Python

Pyproject dan setup mendukung instalasi editable serta distribusi standar.

Rincian tambahan untuk Paket Python:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Entitas Cli

Main menerima argumen satu kali maupun mode percakapan interaktif.

Rincian tambahan untuk Entitas CLI:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Konfigurasi Data

Konfigurasi menyimpan jalur data dan memori sebagai objek Path.

Rincian tambahan untuk Konfigurasi data:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Sesi

Setiap sesi memiliki UUID, waktu pembuatan, dan riwayat pesan.

Rincian tambahan untuk Manajemen sesi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Memori

Memory menyimpan pasangan pertanyaan dan jawaban dalam jumlah terbatas.

Rincian tambahan untuk Manajemen memori:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Konteks

ContextManager melacak kata kunci terbaru dalam percakapan.

Rincian tambahan untuk Manajemen konteks:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Emosi

EmotionAnalyzer mengklasifikasikan emosi dengan kamus kata sederhana.

Rincian tambahan untuk Manajemen emosi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Sentimen

SentimentAnalyzer membandingkan tanda positif dan negatif pada teks.

Rincian tambahan untuk Manajemen sentimen:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Slang

SlangNormalizer memetakan bentuk singkat ke kata yang lebih jelas.

Rincian tambahan untuk Manajemen slang:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Kata Kunci

KeywordDetector mengelompokkan pertanyaan ke topik yang dikenal.

Rincian tambahan untuk Manajemen kata kunci:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Ui

UI dipisah dari logika data dan routing sehingga mudah diganti.

Rincian tambahan untuk Manajemen UI:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Banner

Banner tersedia sebagai teks mentah dan tampilan berwarna.

Rincian tambahan untuk Manajemen banner:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Warna

Kode ANSI terpusat pada modul colors untuk konsistensi tema.

Rincian tambahan untuk Manajemen warna:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Menu

Menu menghasilkan daftar perintah berformat kolom teks.

Rincian tambahan untuk Manajemen menu:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Manajemen Mengetik

Typewriter dapat mengatur jeda karakter untuk terminal.

Rincian tambahan untuk Manajemen mengetik:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pengembangan Fitur

Tambah fitur pada package features lalu hubungkan lewat package commands.

Rincian tambahan untuk Pengembangan fitur:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pengembangan Bahasa

Tambahkan kamus dan normalisasi pada package language.

Rincian tambahan untuk Pengembangan bahasa:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pengembangan Ui

Pertahankan keluaran teks untuk terminal yang tidak mendukung warna.

Rincian tambahan untuk Pengembangan UI:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pengembangan Test

Tempatkan fixture kecil dan deterministik dekat pengujian yang menggunakan.

Rincian tambahan untuk Pengembangan test:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pengembangan Data

Gunakan JSON sebagai format data bawaan yang mudah dibaca manusia.

Rincian tambahan untuk Pengembangan data:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pengembangan Dokumentasi

Utamakan contoh yang dapat dijalankan dan tidak memerlukan layanan online.

Rincian tambahan untuk Pengembangan dokumentasi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Deployment Docker

Container menjalankan Python dan berkas proyek pada filesystem tunggal.

Rincian tambahan untuk Deployment Docker:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Deployment Lokal

Pengguna dapat menjalankan source tree tanpa instalasi package.

Rincian tambahan untuk Deployment lokal:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Deployment Paket

Build dapat menghasilkan distribusi wheel dan source archive.

Rincian tambahan untuk Deployment paket:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Ci Pengujian

Workflow menjalankan matriks versi Python yang didukung.

Rincian tambahan untuk CI pengujian:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Ci Lint

Workflow lint memeriksa kode dan format pada perubahan baru.

Rincian tambahan untuk CI lint:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Observabilitas

Gunakan diagnostik lokal tanpa merekam pesan pribadi secara diam-diam.

Rincian tambahan untuk Observabilitas:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Dukungan Pengguna

SUPPORT menjelaskan jalur pertanyaan dan pelaporan isu.

Rincian tambahan untuk Dukungan pengguna:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Pelaporan Keamanan

SECURITY menjelaskan prosedur pelaporan kerentanan secara privat.

Rincian tambahan untuk Pelaporan keamanan:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Kode Etik

CODE_OF_CONDUCT mengatur interaksi komunitas yang aman dan terbuka.

Rincian tambahan untuk Kode etik:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Lisensi

MIT License memberi izin penggunaan, modifikasi, dan distribusi dengan persyaratan umum.

Rincian tambahan untuk Lisensi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Kompatibilitas Api

Pertahankan nama metode publik selama rilis versi minor.

Rincian tambahan untuk Kompatibilitas API:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Perubahan Besar

Dokumentasikan perubahan yang merusak kompatibilitas pada CHANGELOG.

Rincian tambahan untuk Perubahan besar:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Penyempurnaan Respons

Tambahkan aturan yang terukur dan mudah dipahami oleh pengguna.

Rincian tambahan untuk Penyempurnaan respons:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Penambahan Bahasa

Pisahkan kamus bahasa baru agar bahasa Indonesia tetap stabil.

Rincian tambahan untuk Penambahan bahasa:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Penambahan Perintah

Hubungkan pencocokan perintah ke fitur yang memiliki pengujian independen.

Rincian tambahan untuk Penambahan perintah:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Penambahan Pengingat

Validasi format waktu dan status selesai sebelum menyimpan data.

Rincian tambahan untuk Penambahan pengingat:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Penambahan Kata Sandi

Pastikan panjang minimum dan sumber acak sistem dipertahankan.

Rincian tambahan untuk Penambahan kata sandi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Penambahan Qr Teks

Adapter QR visual dapat ditambah tanpa mengubah encoding payload.

Rincian tambahan untuk Penambahan QR teks:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Penambahan Terjemahan

Perluas kamus lokal tanpa menambahkan pemanggilan API.

Rincian tambahan untuk Penambahan terjemahan:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Penambahan Permainan

Setiap permainan harus memiliki hasil yang dapat diuji secara deterministik.

Rincian tambahan untuk Penambahan permainan:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Penambahan Kuis

Pertanyaan kuis harus memiliki satu jawaban yang jelas dan opsi yang valid.

Rincian tambahan untuk Penambahan kuis:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Penambahan Cerita

Generator cerita harus menghasilkan teks utuh, aman, dan dapat dibaca.

Rincian tambahan untuk Penambahan cerita:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Kualitas Dokumentasi

Setiap contoh harus memiliki tujuan, hasil, dan prasyarat yang jelas.

Rincian tambahan untuk Kualitas dokumentasi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Kualitas Kode

Fungsi publik sebaiknya memiliki tipe dan dokumentasi ringkas.

Rincian tambahan untuk Kualitas kode:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Kualitas Dependensi

Tambahkan paket hanya bila manfaatnya lebih besar daripada biaya instalasi.

Rincian tambahan untuk Kualitas dependensi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Kualitas Rilis

Setiap rilis harus menjalankan pengujian, lint, dan pemeriksaan berkas.

Rincian tambahan untuk Kualitas rilis:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Strategi Backup

Pengguna dapat menyalin berkas runtime ke lokasi cadangan yang terkelola.

Rincian tambahan untuk Strategi backup:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Strategi Ekspor

Gunakan JSON agar data dapat dibaca dan dipindahkan oleh pengguna.

Rincian tambahan untuk Strategi ekspor:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Strategi Impor

Validasi struktur dan tipe data sebelum memasukkannya ke memori runtime.

Rincian tambahan untuk Strategi impor:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Strategi Migrasi

Catat versi format data untuk perubahan skema pada rilis mendatang.

Rincian tambahan untuk Strategi migrasi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Strategi Modularisasi

Pisahkan mekanisme penyimpanan dari aturan respons.

Rincian tambahan untuk Strategi modularisasi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Strategi Evaluasi

Bandingkan respons sebelum dan sesudah perubahan aturan.

Rincian tambahan untuk Strategi evaluasi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Strategi Batasan

Nyatakan batas kemampuan agar pengguna tidak menganggap hasil sebagai nasihat profesional.

Rincian tambahan untuk Strategi batasan:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Masa Depan Offline

Pencarian data lokal dapat ditingkatkan memakai indeks SQLite.

Rincian tambahan untuk Masa depan offline:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Masa Depan Plugin

Ekstensi dapat memakai kontrak manifest yang dibatasi dan ditinjau.

Rincian tambahan untuk Masa depan plugin:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Masa Depan Aksesibilitas

Format teks harus tetap berfungsi tanpa warna atau Unicode tingkat lanjut.

Rincian tambahan untuk Masa depan aksesibilitas:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Masa Depan Internasionalisasi

Tambahkan katalog pesan bila bahasa baru akan didukung secara resmi.

Rincian tambahan untuk Masa depan internasionalisasi:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.


### Masa Depan Eksperimen

Gunakan data simulasi agar fitur baru dapat diuji tanpa perangkat pengguna.

Rincian tambahan untuk Masa depan eksperimen:

- Tujuan pengguna adalah jelas dan dapat dipahami.
- Perilaku diuji pada jalur normal dan jalur kesalahan.
- Implementasi tidak memerlukan koneksi internet.
- Batas tanggung jawab tetap terpisah dari modul lain.
- Dokumentasi menyertakan contoh penggunaan yang tepat.
