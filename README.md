<a id="hexora-ai--asisten-dari-nebula"></a>
# 🟣 HEXORA AI — ASISTEN DARI NEBULA

<div align="center">

```text
            .       *             .         ✦
      ✦             .       .             *
   ██╗  ██╗███████╗██╗  ██╗ ██████╗ ██████╗  █████╗
   ██║  ██║██╔════╝╚██╗██╔╝██╔═══██╗██╔══██╗██╔══██╗
   ███████║█████╗   ╚███╔╝ ██║   ██║██████╔╝███████║
   ██╔══██║██╔══╝   ██╔██╗ ██║   ██║██╔══██╗██╔══██║
   ██║  ██║███████╗██╔╝ ██╗╚██████╔╝██║  ██║██║  ██║
   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝
                 A I  •  O F F L I N E
       santai · usil · pintar · privat · kosmik
```

**Asisten AI lokal berbahasa Indonesia — bekerja tanpa API key dan tanpa internet setelah proyek tersedia di perangkat.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-7B2CBF?logo=python&logoColor=white)](https://www.python.org/)
[![Lisensi MIT](https://img.shields.io/badge/Lisensi-MIT-8A2BE2.svg)](LICENSE)
[![Offline](https://img.shields.io/badge/Mode-Offline-6A0DAD.svg)](#prinsip-offline)
[![Bahasa](https://img.shields.io/badge/Bahasa-Indonesia-9D4EDD.svg)](#bahasa-dan-gaya)
[![CLI](https://img.shields.io/badge/Antarmuka-CLI-5A189A.svg)](#cara-pakai-sehari-hari)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-7B2CBF.svg)](#perjalanan-instalasi-lintas-platform)
[![Tes](https://img.shields.io/badge/Tes-pytest-9D4EDD.svg)](tests/)
[![Ruff](https://img.shields.io/badge/Kualitas-Ruff-5A189A.svg)](pyproject.toml)
[![Privasi](https://img.shields.io/badge/Privasi-Lokal-6A0DAD.svg)](#privasi-dan-data)
[![Komunitas](https://img.shields.io/badge/Komunitas-Open%20Source-7B2CBF.svg)](CONTRIBUTING.md)

> “Di antara bintang yang tak terhitung, satu langkah kecil tetap bisa menentukan arah perjalanan.” — Hexora

</div>

<a id="daftar-isi"></a>
## 🟣 Daftar Isi

- [Tentang Hexora](#tentang-hexora)
- [Prinsip Proyek](#prinsip-proyek)
- [Tampilan dan Identitas](#tampilan-dan-identitas)
- [Fitur Utama](#fitur-utama)
- [Persyaratan](#persyaratan)
- [Instalasi Cepat](#instalasi-cepat)
- [Menjalankan Perintah Satu Kali](#menjalankan-perintah-satu-kali)
- [Menjalankan Mode Interaktif](#menjalankan-mode-interaktif)
- [50 Perintah Hexora](#50-perintah-hexora)
- [Struktur Repository](#struktur-repository)
- [Arsitektur](#arsitektur)
- [Modul Inti](#modul-inti)
- [Modul Bahasa](#modul-bahasa)
- [Modul Perintah](#modul-perintah)
- [Modul Antarmuka](#modul-antarmuka)
- [Modul Fitur](#modul-fitur)
- [Penyimpanan dan Privasi](#penyimpanan-dan-privasi)
- [Konfigurasi](#konfigurasi)
- [Pengujian](#pengujian)
- [Pengembangan](#pengembangan)
- [Docker](#docker)
- [Keamanan](#keamanan)
- [Kontribusi](#kontribusi)
- [Dokumentasi](#dokumentasi)
- [Peta Jalan](#peta-jalan)
- [Pertanyaan Umum](#pertanyaan-umum)
- [Lisensi](#lisensi)
- [Perintah Slash](#perintah-slash)
- [Kepribadian dan Ingatan Hexora](#kepribadian-dan-ingatan-hexora)
- [Pengakuan](#pengakuan)
- [Filosofi Nama](#filosofi-nama)
- [Cerita Pembuatan](#cerita-pembuatan)
- [Fitur dalam Satu Pandangan](#fitur-dalam-satu-pandangan)
- [Perbandingan dengan Jenis Asisten AI Lain](#perbandingan-dengan-jenis-asisten-ai-lain)
- [Perjalanan Instalasi Lintas Platform](#perjalanan-instalasi-lintas-platform)
- [Contoh Percakapan 50 Baris](#contoh-percakapan-50-baris)
- [Cara Pakai Sehari-hari](#cara-pakai-sehari-hari)
- [Tabel Perintah Terminal](#tabel-perintah-terminal)
- [Struktur Folder Lengkap](#struktur-folder-lengkap)
- [Arsitektur Hexora](#arsitektur-hexora)
- [Penjelasan Setiap Modul](#penjelasan-setiap-modul)
- [Bahasa dan Gaya](#bahasa-dan-gaya)
- [Data dan Dataset](#data-dan-dataset)
- [Privasi dan Data](#privasi-dan-data)
- [Prinsip Offline](#prinsip-offline)
- [Konfigurasi](#konfigurasi)
- [Pengujian dan Kualitas](#pengujian-dan-kualitas)
- [Roadmap 1.0 sampai 5.0](#roadmap-10-sampai-50)
- [Changelog Ringkas](#changelog-ringkas)
- [Kontribusi](#kontribusi)
- [FAQ — 20 Pertanyaan](#faq--20-pertanyaan)
- [Troubleshooting — 15 Masalah](#troubleshooting--15-masalah)
- [Keamanan](#keamanan)
- [Lisensi](#lisensi)
- [Kredit](#kredit)
- [Sponsor](#sponsor)
- [Penutup](#penutup)
- [Referensi Praktis 50 Perintah](#referensi-praktis-50-perintah)

<a id="tentang-hexora"></a>
## 🟣 Tentang Hexora

Hexora AI Assistant adalah asisten terminal lintas platform yang ditulis menggunakan Python.

Proyek ini dirancang untuk dapat dibaca, dipelajari, dikembangkan, dan dijalankan tanpa layanan komputasi awan.

Hexora dapat membantu percakapan ringan, kalkulasi aman, konversi satuan, catatan, daftar tugas, kuis, permainan, kutipan, fakta, cerita, dan pengelolaan memori lokal.

Implementasinya memisahkan chatbot, otak respons, memori, kepribadian, emosi, konteks, sesi, bahasa, perintah, antarmuka, serta fitur.

Pemisahan tersebut membuat kode tetap terorganisasi ketika proyek bertambah besar.

Hexora cocok untuk pembelajaran, demonstrasi, prototipe, alat terminal pribadi, dan dasar pengembangan asisten yang lebih lanjut.


<a id="prinsip-proyek"></a>
## 🟣 Prinsip Proyek
Privasi: data pengguna disimpan lokal dan tidak dikirim ke layanan pihak ketiga.

Offline: fungsi inti tidak melakukan panggilan jaringan.

Keamanan: kalkulator hanya menerima ekspresi aritmetika yang dibatasi.

Keterbacaan: nama modul, fungsi, dan struktur mengikuti tujuan yang jelas.

Ketertestkan: perilaku inti dilengkapi pengujian otomatis.

Dapat dipindahkan: dapat dijalankan langsung atau melalui Docker.

Sederhana: tidak ada proses latar belakang yang tersembunyi.

Indonesia: dokumentasi utama ditulis dalam bahasa Indonesia yang jelas.


<a id="tampilan-dan-identitas"></a>
## 🟣 Tampilan dan Identitas
Tema visual Hexora memakai nuansa ungu kosmik.

Kode terminal menggunakan warna ungu, ungu terang, dan hijau untuk membedakan informasi.

Identitas dibangun dari kata Hexora yang diasosiasikan dengan orbit, bintang, dan ruang ilmu.

Banner CLI menampilkan nama, mode, versi, dan karakter privat offline.

Palet warna tersedia sebagai modul agar format terminal mudah diubah.

Tidak ada aset jaringan yang diperlukan untuk menampilkan identitas dasar.


<a id="fitur-utama"></a>
## 🟣 Fitur Utama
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


<a id="persyaratan"></a>
## 🟣 Persyaratan
Python 3.10 atau lebih baru.

Terminal yang mendukung Unicode untuk tampilan banner.

Terminal berwarna untuk hasil warna yang optimal.

Git untuk proses pengembangan.

Docker dan Docker Compose bersifat opsional.

Tidak ada kunci API yang diperlukan.

Tidak ada paket layanan online yang diperlukan saat runtime.

Paket pengujian dapat dipasang dari requirements-dev.txt.


<a id="instalasi-cepat"></a>
## 🟣 Instalasi Cepat
```bash
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
hexora
```

Pada Windows, gunakan pengaktifan virtual environment berikut.

```bat
.venv\Scripts\activate
python main.py
```

<a id="menjalankan-perintah-satu-kali"></a>
## 🟣 Menjalankan Perintah Satu Kali
```bash
python main.py "halo Hexora"
python main.py "hitung 12 * (4 + 3)"
python main.py "konversi 10 meter ke centimeter"
python main.py --help
python main.py --version
python main.py --info
```

<a id="menjalankan-mode-interaktif"></a>
## 🟣 Menjalankan Mode Interaktif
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

<a id="50-perintah-hexora"></a>
## 🟣 50 Perintah Hexora

Semua perintah dimulai dengan `/` dan tersedia dalam mode interaktif. Tabel terminal juga dapat dilihat langsung dengan `/help` atau `/menu`.

| Perintah | Fungsi | Contoh |
| --- | --- | --- |
| `/help` | Tampilkan tabel seluruh perintah. | `/help` |
| `/menu` | Tampilkan menu ringkas perintah. | `/menu` |
| `/status` | Tampilkan status Hexora. | `/status` |
| `/keluar` | Tutup sesi interaktif. | `/keluar` |
| `/hapus` | Hapus riwayat percakapan aktif. | `/hapus` |
| `/bersihkan` | Bersihkan layar terminal. | `/bersihkan` |
| `/waktu` | Tampilkan waktu lokal. | `/waktu` |
| `/tanggal` | Tampilkan tanggal lokal. | `/tanggal` |
| `/hari` | Tampilkan nama hari. | `/hari` |
| `/hitung` | Hitung ekspresi: /hitung 12 * (4 + 3) | `/hitung 12 * (4 + 3)` |
| `/konversi` | Konversi panjang, massa, atau suhu. | `/konversi 10 meter ke centimeter` |
| `/suhu` | Konversi suhu: /suhu 100 celsius fahrenheit | `/suhu 100 celsius fahrenheit` |
| `/jarak` | Konversi jarak: /jarak 10 meter centimeter | `/jarak 10 kilometer meter` |
| `/berat` | Konversi berat: /berat 2 kilogram gram | `/berat 2 kilogram gram` |
| `/matauang` | Konversi mata uang dari tabel lokal. | `/matauang 10 usd ke idr` |
| `/candaan` | Tampilkan candaan lokal. | `/candaan` |
| `/quote` | Tampilkan kutipan motivasi. | `/quote` |
| `/fakta` | Tampilkan fakta acak. | `/fakta` |
| `/cerita` | Tampilkan cerita singkat. | `/cerita` |
| `/pantun` | Tampilkan pantun. | `/pantun` |
| `/tebak` | Mulai tebak kata. | `/tebak nebula` |
| `/catatan` | Simpan catatan: /catatan isi catatan | `/catatan Beli kopi` |
| `/lihatcatatan` | Tampilkan seluruh catatan. | `/lihatcatatan` |
| `/hapuscatatan` | Hapus catatan: /hapuscatatan 1 | `/hapuscatatan 1` |
| `/todo` | Tampilkan daftar tugas. | `/todo` |
| `/tambahtodo` | Tambah tugas: /tambahtodo belajar | `/tambahtodo Belajar Python` |
| `/selesaitodo` | Selesaikan tugas: /selesaitodo 1 | `/selesaitodo 1` |
| `/password` | Buat kata sandi aman. | `/password` |
| `/acak` | Angka acak: /acak 1 100 | `/acak 1 100` |
| `/koin` | Lempar koin. | `/koin` |
| `/dadu` | Lempar dadu. | `/dadu` |
| `/game` | Tampilkan daftar permainan. | `/game` |
| `/tebakangka` | Mulai tebak angka. | `/tebakangka 50` |
| `/suit` | Suit: /suit batu | `/suit batu` |
| `/kuis` | Mulai atau lanjutkan kuis. | `/kuis` |
| `/mood` | Tampilkan emosi Hexora. | `/mood` |
| `/profil` | Tampilkan ingatan profil. | `/profil` |
| `/ingat` | Simpan ingatan: /ingat nama Raka | `/ingat nama Raka` |
| `/lupa` | Hapus satu ingatan profil. | `/lupa nama` |
| `/warna` | Tampilkan daftar warna. | `/warna` |
| `/ungu` | Tampilkan pesan bertema ungu. | `/ungu` |
| `/luarangkasa` | Tampilkan fakta luar angkasa. | `/luarangkasa` |
| `/bintang` | Tampilkan bintang acak. | `/bintang` |
| `/motivasi` | Tampilkan motivasi. | `/motivasi` |
| `/semangat` | Berikan dukungan semangat. | `/semangat` |
| `/galau` | Berikan dukungan saat galau. | `/galau` |
| `/versi` | Tampilkan versi Hexora. | `/versi` |
| `/tentang` | Tampilkan identitas Hexora. | `/tentang` |
| `/pembuat` | Tampilkan informasi pembuat. | `/pembuat` |
| `/fitur` | Tampilkan ringkasan fitur. | `/fitur` |

<a id="struktur-repository"></a>
## 🟣 Struktur Repository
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

<a id="arsitektur"></a>
## 🟣 Arsitektur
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

<a id="modul-inti"></a>
## 🟣 Modul Inti
`chatbot.py` mengatur seluruh alur respons.
`brain.py` menghasilkan respons aturan lokal.
`memory.py` menyimpan percakapan.
`personality.py` mengatur mode gaya.
`emotions.py` mengklasifikasi emosi.
`context.py` melacak topik.
`session.py` memberi identitas pada percakapan.

<a id="modul-bahasa"></a>
## 🟣 Modul Bahasa
`indonesia.py` menormalkan teks.
`slang.py` menerjemahkan singkatan santai ke bentuk normal.
`sentiment.py` menghitung kecenderungan positif atau negatif.
`keywords.py` mengelompokkan kata kunci topik.

<a id="modul-perintah"></a>
## 🟣 Modul Perintah
`basic.py` menangani sapaan dan informasi dasar.
`fun.py` menyediakan hiburan.
`tools.py` menghubungkan fitur kalkulasi dan penyimpanan.
`system.py` memberikan status runtime.

<a id="modul-antarmuka"></a>
## 🟣 Modul Antarmuka
`banner.py` menampilkan identitas.
`colors.py` menyediakan palet terminal.
`typing.py` menyediakan penulisan bertahap.
`menu.py` merender daftar pilihan teks.

<a id="modul-fitur"></a>
## 🟣 Modul Fitur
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

<a id="penyimpanan-dan-privasi"></a>
## 🟣 Penyimpanan dan Privasi
Memori percakapan disimpan pada direktori `.hexora_memory`.
Catatan disimpan pada `.hexora_notes.json` jika fitur dipanggil dari proyek.
Daftar tugas disimpan pada `.hexora_todo.json`.
Pengingat disimpan pada `.hexora_reminders.json`.
Berikutnya tidak ada telemetri, pelacakan, atau sinkronisasi bawaan.
Pengguna harus memastikan izin direktori sudah sesuai pada perangkat mereka.
Hapus berkas runtime secara manual bila ingin mengosongkan data lokal.
Berikutnya semua berkas dibuat oleh proses lokal.

<a id="konfigurasi"></a>
## 🟣 Konfigurasi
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

<a id="pengujian"></a>
## 🟣 Pengujian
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

<a id="pengembangan"></a>
## 🟣 Pengembangan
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

<a id="docker"></a>
## 🟣 Docker
Bangun dan jalankan layanan interaktif melalui Docker Compose.

```bash
docker compose up --build
```

Dockerfile menggunakan Python 3.12 sebagai runtime dasar.
Mode CLI dapat dijalankan melalui terminal yang melekat pada container.
Volume lokal dapat dipakai untuk mempertahankan memori dan catatan.
Tidak ada koneksi layanan eksternal yang diwajibkan.

<a id="keamanan"></a>
## 🟣 Keamanan
Laporkan kerentanan melalui prosedur pada SECURITY.md.
Jangan menaruh kata sandi, token, atau data rahasia pada repository.
Berkas `.env.example` hanya memuat nama variabel dan penjelasan aman.
Kalkulator dibatasi pada node AST yang diizinkan.
Pemrosesan memori hanya menggunakan JSON dan berkas lokal.
Kode tidak menjalankan string pengguna sebagai kode sistem.

<a id="kontribusi"></a>
## 🟣 Kontribusi
Kontribusi dipersilakan melalui isu atau pull request.
Baca CONTRIBUTING.md untuk proses detail.
Gunakan template isu yang tersedia pada `.github/ISSUE_TEMPLATE`.
Perbarui dokumentasi jika API atau perintah berubah.
Tambahkan pengujian untuk bug dan fitur baru.
Hormati pedoman perilaku pada CODE_OF_CONDUCT.md.

<a id="dokumentasi"></a>
## 🟣 Dokumentasi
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

<a id="peta-jalan"></a>
## 🟣 Peta Jalan
Versi 1.0 berfokus pada fitur inti offline.
Versi berikutnya dapat menambah penyimpanan SQLite.
Versi berikutnya dapat menambah Web UI yang sepenuhnya lokal.
Versi berikutnya dapat menambah plugin sistem yang dapat ditandatangani.
Versi berikutnya dapat menambah pengujian lintas platform lebih luas.
Versi berikutnya dapat menambah impor dan ekspor sesi terenkripsi.

<a id="pertanyaan-umum"></a>
## 🟣 Pertanyaan Umum
**Apakah Hexora memakai API?** Tidak untuk fungsi bawaan.
**Apakah Hexora membutuhkan internet?** Tidak untuk fungsi inti.
**Di mana data disimpan?** Pada berkas JSON lokal dan direktori memori.
**Bisakah Hexora dipasang sebagai paket?** Ya, melalui setup.py atau pyproject.toml.
**Bahasa apa yang didukung?** Bahasa Indonesia sebagai dokumentasi dan respons utama.
**Bisakah digunakan untuk pendidikan?** Ya, arsitektur dibuat untuk dipelajari.

<a id="lisensi"></a>
## 🟣 Lisensi
Hexora AI Assistant dilisensikan dengan lisensi MIT.
Lihat berkas `LICENSE` untuk teks lengkap.

<a id="perintah-slash"></a>
## 🟣 Perintah Slash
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

<a id="kepribadian-dan-ingatan-hexora"></a>
## 🟣 Kepribadian dan Ingatan Hexora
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

<a id="pengakuan"></a>
## 🟣 Pengakuan
Terima kasih kepada komunitas Python dan kontributor open source.
Terima kasih kepada pengguna yang memberi laporan, ide, dan perbaikan.
Hexora dibangun sebagai proyek terbuka untuk pembelajaran dan kolaborasi.

---

Hexora — AI lokal dengan semesta ide yang dapat dibaca, dijalankan, dan dikembangkan.
<a id="filosofi-nama"></a>
## 🟣 Filosofi Nama

**Hexora** adalah nama rekaan yang memadukan nuansa heksagonal, harmoni, dan aura kosmik. “Hex” mengingatkan pada pola enam sisi yang kuat dan teratur; “ora” memberi bunyi yang ringan, ramah, dan mudah diingat. Nama ini bukan akronim resmi dan tidak mengklaim arti etimologis tertentu.

Bagi proyek ini, Hexora adalah sebuah teman terminal: pintar mengolah perintah yang jelas, jujur mengenai batas kemampuannya, dan menjaga percakapan tetap berada di perangkat.

<a id="cerita-pembuatan"></a>
## 🟣 Cerita Pembuatan

Hexora berawal dari gagasan sederhana: asisten terminal yang tetap berguna ketika koneksi internet tidak tersedia. Proyek disusun sebagai monorepo Python agar logika percakapan, perintah, fitur, data, dokumentasi, serta tes dapat dikembangkan pada satu tempat.

Karakter ungu kosmik memberi Hexora identitas visual yang berbeda dari utilitas terminal biasa. Kepribadian santai dan sedikit usil membuat interaksi terasa hangat, sementara struktur kode modular menjaga fitur tetap dapat diuji.

Hexora bukan model bahasa besar dan tidak berpura-pura mempunyai pengetahuan tak terbatas. Respons percakapan umum dibuat dengan aturan lokal; fungsi utilitas memakai kode Python dan data JSON yang dapat diperiksa.

<a id="fitur-dalam-satu-pandangan"></a>
## 🟣 Fitur dalam Satu Pandangan

| Area | Kemampuan | Cara kerja | Status offline |
| --- | --- | --- | --- |
| Percakapan | Respons lokal bahasa Indonesia | Aturan, kata kunci, emosi, dan data respons | Ya |
| Karakter | Cewek AI fiktif berusia 20 tahun, santai, usil, pintar | Modul personality dan respons lokal | Ya |
| Waktu | Sapaan pagi, siang, sore, malam, dan tengah malam | Jam perangkat | Ya |
| Emosi Hexora | Senang, semangat, biasa, bosan, ngantuk, sedih, kesal | Jam dan konteks kata | Ya |
| Empati | Deteksi senang, sedih, capek, marah, bosan | Kamus kata lokal | Ya |
| Profil | Nama, panggilan, umur, kota, hobi, favorit, cita-cita | JSON pada perangkat | Ya |
| Memori | Riwayat dan memori profil | Berkas JSON lokal | Ya |
| Bahasa santai | Slang Indonesia dan kata kunci | Kamus lokal | Ya |
| Kalkulator | Operasi aritmetika dasar | AST terbatas | Ya |
| Konverter | Panjang, massa, suhu | Tabel satuan lokal | Ya |
| Mata uang | Konversi berdasarkan kurs tetap di kode | Tabel offline; bukan kurs real-time | Ya |
| Catatan | Tambah, lihat, hapus | JSON lokal | Ya |
| Tugas | Tambah, daftar, selesaikan | JSON lokal | Ya |
| Kata sandi | Pembangkitan acak | Modul `secrets` | Ya |
| Permainan | Tebak angka, tebak kata, suit, koin, dadu | Random lokal | Ya |
| Kuis | Soal pilihan dan jawaban lokal | `data/quiz.json` | Ya |
| Hiburan | Candaan, quote, fakta, cerita, pantun | JSON dan konten tertanam | Ya |
| Bantuan | Tabel 50 perintah | Registry perintah | Ya |
| Terminal | Banner ungu, spinner, efek ketik | ANSI/Unicode | Ya |
| Pengujian | Unit test dan pemeriksaan data | pytest dan Ruff | Ya |
| CI | Workflow pengujian dan lint | GitHub Actions saat CI berjalan | Tidak saat runtime |

<a id="perbandingan-dengan-jenis-asisten-ai-lain"></a>
## 🟣 Perbandingan dengan Jenis Asisten AI Lain

Perbandingan ini menjelaskan pendekatan teknis secara umum, bukan klaim bahwa satu jenis asisten selalu lebih baik. Hasil model lain bergantung pada produk, konfigurasi, dan kebijakan masing-masing.

| Aspek | Hexora saat ini | Asisten berbasis layanan cloud | Model bahasa lokal penuh |
| --- | --- | --- | --- |
| Koneksi saat runtime | Tidak diperlukan untuk fitur bawaan | Umumnya diperlukan | Tidak selalu diperlukan |
| API key | Tidak | Sering diperlukan | Biasanya tidak |
| Kebutuhan perangkat | Ringan | Ringan di perangkat pengguna | Bisa membutuhkan RAM/GPU besar |
| Generasi bahasa bebas | Terbatas pada aturan dan variasi lokal | Biasanya luas | Luas sesuai model yang terpasang |
| Data pribadi | Berkas tetap lokal pada fitur bawaan | Dikirim untuk pemrosesan layanan | Dapat tetap lokal |
| Pembaruan pengetahuan | Memerlukan perubahan data atau kode | Umumnya dikelola penyedia | Perlu mengganti atau memperbarui model |
| Konsistensi utilitas | Perintah deterministik dan mudah diuji | Bergantung tool dan konfigurasi | Bergantung tool dan konfigurasi |
| Transparansi data | JSON dan source dapat diperiksa | Bergantung kebijakan layanan | Bergantung implementasi model |
| Biaya runtime | Tidak ada biaya API bawaan | Dapat berbayar atau dibatasi | Bergantung perangkat dan lisensi model |
| Cocok untuk | CLI ringan, belajar, privasi, eksperimen offline | Tugas bahasa luas dan layanan terkelola | Eksperimen generatif lokal dengan perangkat memadai |

**Batas penting:** Hexora offline tidak berarti memiliki kapabilitas generatif setara model besar. Untuk penalaran terbuka, fakta terkini, atau terjemahan luas, gunakan sumber yang sesuai dan verifikasi hasilnya.

<a id="perjalanan-instalasi-lintas-platform"></a>
## 🟣 Perjalanan Instalasi Lintas Platform

Prasyarat semua platform: Python 3.10+, source repository sudah berada di perangkat, dan terminal atau shell. Langkah mengunduh repository pertama kali memerlukan jaringan; setelah source serta dependensi tersedia, fitur inti berjalan offline. `requirements.txt` sengaja tidak memasang paket runtime eksternal.

### 🟣 Windows PowerShell

```powershell
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
Set-Location hexora-ai-assistant
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install .
hexora
```

Jika kebijakan PowerShell mencegah aktivasi, jalankan interpreter langsung: `.\.venv\Scripts\python.exe main.py`. Hindari mengubah kebijakan sistem secara global hanya untuk mengaktifkan proyek.

### 🟣 Windows Command Prompt

```bat
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
py -3.10 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install .
hexora
```

Untuk menjalankan skrip yang tersedia, gunakan `scripts\install.bat` atau `scripts\run.bat` setelah memeriksa isi skrip.

### 🟣 Linux

```bash
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
hexora
```

Pada distribusi yang memisahkan modul virtual environment, pasang paket Python venv dari repositori sistem operasi terlebih dahulu. Hexora tidak mengubah interpreter sistem.

### 🟣 macOS

```bash
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
hexora
```

Jika `python3` tidak tersedia, pasang Python dari sumber tepercaya yang Anda pilih. Gunakan virtual environment proyek agar dependensi terisolasi.

### 🟣 Android melalui Termux

Pasang Termux dari kanal distribusi resminya. Saat jaringan tersedia, pasang alat dan clone source:

```bash
pkg update
pkg install python git
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python -m venv .venv
source .venv/bin/activate
python main.py
```

Terminal ponsel mungkin tidak menampilkan semua karakter banner dengan sempurna. Perintah teks tetap dapat dipakai. Ketersediaan `venv` bergantung pada build Python Termux.

Untuk panduan visual dengan tombol salin perintah, unduh [APK Tutorial Android Hexora](https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant/releases/download/v1.0.0/Hexora-Install-Guide-v1.0.0.apk). APK ini hanya tutorial; ia tidak memasang atau menjalankan Hexora secara otomatis.

### 🟣 Docker dan Compose

```bash
docker compose build
docker compose run --rm hexora
```

Build image pertama perlu image dasar tersedia secara lokal atau diunduh. Setelah image terbentuk, container tidak membutuhkan internet untuk fungsi Hexora. Compose mempertahankan memori, catatan, dan todo melalui volume bernama yang dipasang ke `/data`. Docker tidak wajib untuk menjalankan proyek.

### 🟣 Menjalankan Tanpa Instalasi Paket

Dari direktori source, gunakan `python main.py`. Mode ini tidak memerlukan `pip install` untuk fitur runtime karena proyek memakai pustaka standar Python.

### 🟣 Instalasi Pengembangan

```bash
python -m pip install -r requirements-dev.txt
pytest -q
ruff check .
```

Paket pengembangan memerlukan sumber paket ketika belum tersedia di cache. Pengguna runtime tidak perlu memasang dependensi pengembangan.

<a id="contoh-percakapan-50-baris"></a>
## 🟣 Contoh Percakapan 50 Baris

Percakapan berikut menunjukkan bentuk interaksi ilustratif; keluaran candaan, quote, fakta, mood, dan angka acak dapat berbeda. Setiap baris diawali peran agar contoh berjumlah tepat 50 baris.

```text
Anda: /help
Hexora: Semua perintah tampil dalam tabel terminal.
Anda: /status
Hexora: Hexora aktif, offline, dan siap.
Anda: halo Hexora
Hexora: Hai! Selamat datang di orbit ungu.
Anda: /waktu
Hexora: Waktu dibaca dari jam perangkat.
Anda: /hitung 12 * (4 + 3)
Hexora: Hasilnya 84.
Anda: /suhu 0 celsius fahrenheit
Hexora: Hasilnya 32 fahrenheit.
Anda: /jarak 2 kilometer meter
Hexora: Hasilnya 2000 meter.
Anda: /berat 3 kilogram gram
Hexora: Hasilnya 3000 gram.
Anda: /matauang 1 usd ke idr
Hexora: Kursnya statis dan hanya untuk demonstrasi offline.
Anda: /candaan
Hexora: Aku memilih candaan dari koleksi lokal.
Anda: /quote
Hexora: Kutipan lokal siap menemani harimu.
Anda: /fakta
Hexora: Fakta antariksa diambil dari data lokal.
Anda: /catatan Beli kopi
Hexora: Catatan tersimpan di perangkatmu.
Anda: /tambahtodo Belajar Python
Hexora: Tugas sudah masuk ke daftar.
Anda: /password
Hexora: Kata sandi acak sudah dibuat.
Anda: /dadu
Hexora: Dadu menunjukkan angka lima.
Anda: /suit batu
Hexora: Suit dimulai; pilihanku gunting.
Anda: /kuis
Hexora: Pertanyaan kuis berasal dari bank lokal.
Anda: aku lagi sedih
Hexora: Pelan-pelan, ceritakan bagian yang paling berat.
Anda: nama saya Nara
Hexora: Siap, nama Nara kusimpan pada profil lokal.
Anda: /profil
Hexora: Profil lokalmu siap ditampilkan.
Anda: /warna
Hexora: Ungu nebula adalah warna favoritku.
Anda: /luarangkasa
Hexora: Nebula adalah awan gas dan debu antarbintang.
Anda: /motivasi
Hexora: Pilih satu langkah kecil dan mulai sekarang.
Anda: /keluar
Hexora: Sampai jumpa di orbit berikutnya!
```

<a id="cara-pakai-sehari-hari"></a>
## 🟣 Cara Pakai Sehari-hari

### 🟣 Mode Interaktif

Jalankan `python main.py`, tunggu banner selesai, lalu masukkan pesan atau perintah slash. Ketik `/help` untuk menu lengkap. Ketik `/keluar` atau `Ctrl+C` untuk menutup sesi.

### 🟣 Satu Pesan dari Shell

`python main.py "hitung 12 * (4 + 3)"` memulai proses, mengirim satu pesan, menampilkan respons, lalu keluar. Perintah slash satu kali seperti `python main.py /help` juga dapat digunakan.

### 🟣 Import sebagai Library

```python
from hexora.core.chatbot import HexoraChatbot

bot = HexoraChatbot()
print(bot.respond("halo"))
print(bot.respond("/hitung 10 / 2"))
```

Gunakan satu objek chatbot untuk mempertahankan state sesi selama proses berjalan. Memori profil persisten dikelola oleh `Memory` dan disimpan pada direktori konfigurasi lokal.

### 🟣 Sintaks Konversi

Panjang dan berat menerima angka, satuan asal, opsional kata `ke`, serta satuan tujuan. Contoh: `/konversi 10 meter ke centimeter`, `/jarak 3 kilometer meter`, `/berat 2 kilogram gram`, dan `/suhu 20 celsius fahrenheit`.

### 🟣 Profil Pengguna

Simpan data melalui `/ingat nama Nara`, `/ingat panggilan Nara`, `/ingat umur 20`, `/ingat kota Bandung`, `/ingat hobi membaca`, `/ingat makanan nasi goreng`, `/ingat warna ungu`, atau `/ingat cita-cita astronom`. Lihat dengan `/profil` dan hapus data tertentu memakai `/lupa nama`.

### 🟣 Batasan Penggunaan

Perintah `/matauang` hanya memakai kurs contoh yang tertanam, bukan feed pasar. Perintah `/kuis` saat ini menampilkan pertanyaan beserta jawaban. Respons percakapan bukan fakta terverifikasi. Gunakan kalkulator untuk nilai numerik dan sumber tepercaya untuk keputusan penting.

<a id="tabel-perintah-terminal"></a>
## 🟣 Tabel Perintah Terminal

`/help` dan `/menu` menghasilkan tabel berkolom `Perintah` dan `Deskripsi`. Tabel tersebut berasal dari registry router sehingga perubahan nama perintah tercermin pada bantuan. Ada 50 entri.

### 🟣 Navigasi dan Sistem

| Perintah | Hasil |
| --- | --- |
| `/help` | Seluruh perintah dalam tabel. |
| `/menu` | Alias untuk tabel bantuan. |
| `/status` | Status offline Hexora. |
| `/keluar` | Pesan penutupan; di CLI interaktif perintah ini mengakhiri loop. |
| `/hapus` | Mengosongkan rekaman memori percakapan aktif. |
| `/bersihkan` | Mengirim kode ANSI pembersih terminal. |
| `/waktu` | Jam lokal perangkat. |
| `/tanggal` | Tanggal lokal perangkat. |
| `/hari` | Nama hari sistem. |
| `/versi` | Versi aplikasi. |
| `/tentang` | Identitas karakter Hexora. |
| `/pembuat` | Informasi kredit proyek. |
| `/fitur` | Ringkasan kemampuan. |

### 🟣 Hitung dan Konversi

| Perintah | Sintaks contoh | Catatan |
| --- | --- | --- |
| `/hitung` | `/hitung (8 + 2) * 5` | AST dibatasi pada operator aritmetika yang diizinkan. |
| `/konversi` | `/konversi 1 meter ke cm` | Panjang, berat, atau suhu. |
| `/suhu` | `/suhu 0 celsius fahrenheit` | Celsius, Fahrenheit, Kelvin. |
| `/jarak` | `/jarak 5 kilometer meter` | Meter, kilometer, centimeter, milimeter, dan alias. |
| `/berat` | `/berat 2 kilogram gram` | Kilogram, gram, ton, pound, dan alias. |
| `/matauang` | `/matauang 1 usd ke idr` | Nilai kurs statis lokal; bukan finansial real-time. |
| `/acak` | `/acak 1 100` | Bilangan acak inklusif dalam rentang. |
| `/password` | `/password` | Membuat kata sandi dengan modul `secrets`. |

### 🟣 Hiburan dan Permainan

| Perintah | Hasil |
| --- | --- |
| `/candaan` | Candaan Indonesia dari file data. |
| `/quote` | Kutipan motivasi acak. |
| `/fakta` | Fakta dari kumpulan lokal. |
| `/cerita` | Cerita pendek kosmik. |
| `/pantun` | Pantun singkat tema Hexora. |
| `/tebak` | Tebak kata bertema Hexora. |
| `/koin` | Hasil kepala atau ekor. |
| `/dadu` | Hasil satu sampai enam. |
| `/game` | Daftar permainan yang tersedia. |
| `/tebakangka` | Tebak angka rahasia 1–100. |
| `/suit` | Batu-gunting-kertas, misalnya `/suit batu`. |
| `/kuis` | Soal pilihan dari bank kuis offline. |
| `/motivasi` | Kalimat motivasi. |
| `/semangat` | Dukungan dan dorongan untuk memulai. |
| `/galau` | Respons suportif saat merasa galau. |
| `/mood` | Ringkasan karakter dan mood. |
| `/warna` | Warna favorit Hexora. |
| `/ungu` | Pesan bertema ungu. |
| `/luarangkasa` | Fakta singkat tentang antariksa. |
| `/bintang` | Informasi bintang atau nebula secara acak. |

### 🟣 Catatan, Tugas, dan Profil

| Perintah | Hasil |
| --- | --- |
| `/catatan teks` | Tambah catatan lokal. |
| `/lihatcatatan` | Daftar catatan. |
| `/hapuscatatan 1` | Hapus catatan pada indeks satu berbasis tampilan. |
| `/todo` | Daftar tugas. |
| `/tambahtodo tugas` | Tambah tugas baru. |
| `/selesaitodo 1` | Tandai tugas sebagai selesai. |
| `/profil` | Lihat atribut profil yang tersimpan. |
| `/ingat nama Nara` | Simpan atribut profil. |
| `/lupa nama` | Hapus atribut tertentu. |
| `/hapus` | Hapus rekaman percakapan; profil terpisah tetap tersimpan. |

<a id="struktur-folder-lengkap"></a>
## 🟣 Struktur Folder Lengkap

```text
hexora-ai-assistant/
├── .env.example
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   └── question.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       ├── lint.yml
│       └── python.yml
├── .gitignore
├── AUTHORS.md
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── Dockerfile
├── LICENSE
├── Makefile
├── README.md
├── README_EN.md
├── SECURITY.md
├── SUPPORT.md
├── android-tutorial/
│   ├── AndroidManifest.xml
│   ├── README.md
│   ├── build-apk.sh
│   ├── res/values/strings.xml
│   └── src/id/hexora/tutorial/MainActivity.java
├── config.py
├── data/
│   ├── __init__.py
│   ├── dictionary.json
│   ├── facts.json
│   ├── jokes.json
│   ├── quiz.json
│   ├── quotes.json
│   └── responses.json
├── docker-compose.yml
├── docs/
│   ├── api.md
│   ├── arsitektur.md
│   ├── cara_install.md
│   ├── cara_pakai.md
│   ├── daftar_perintah.md
│   ├── faq.md
│   ├── index.md
│   ├── roadmap.md
│   └── troubleshooting.md
├── examples/
│   ├── __init__.py
│   ├── contoh_catatan.py
│   ├── contoh_chat.py
│   └── contoh_kalkulator.py
├── features/
│   ├── __init__.py
│   ├── calculator.py
│   ├── converter.py
│   ├── dictionary.py
│   ├── facts.py
│   ├── games.py
│   ├── jokes.py
│   ├── notes.py
│   ├── password_gen.py
│   ├── qr_text.py
│   ├── quiz.py
│   ├── quotes.py
│   ├── reminder.py
│   ├── story.py
│   ├── todo.py
│   └── translator_fake.py
├── hexora/
│   ├── __init__.py
│   ├── commands/
│   │   ├── __init__.py
│   │   ├── basic.py
│   │   ├── fun.py
│   │   ├── slash.py
│   │   ├── system.py
│   │   └── tools.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── brain.py
│   │   ├── chatbot.py
│   │   ├── context.py
│   │   ├── emotions.py
│   │   ├── memory.py
│   │   ├── personality.py
│   │   └── session.py
│   ├── language/
│   │   ├── __init__.py
│   │   ├── indonesia.py
│   │   ├── keywords.py
│   │   ├── sentiment.py
│   │   └── slang.py
│   └── ui/
│       ├── __init__.py
│       ├── banner.py
│       ├── colors.py
│       ├── menu.py
│       └── typing.py
├── main.py
├── pyproject.toml
├── requirements-dev.txt
├── requirements.txt
├── scripts/
│   ├── install.bat
│   ├── install.sh
│   └── run.bat
├── setup.py
└── tests/
    ├── __init__.py
    ├── test_calculator.py
    ├── test_chatbot.py
    ├── test_converter.py
    ├── test_data.py
    ├── test_games.py
    ├── test_memory.py
    └── test_personality.py
```

<a id="arsitektur-hexora"></a>
## 🟣 Arsitektur Hexora

```text
Terminal pengguna
      │
      ▼
main.py ── banner, loading, input, output, mode sekali jalan
      │
      ▼
HexoraChatbot.respond()
      ├── SlashCommands ── 50 perintah utilitas dan hiburan
      ├── Basic/Fun/Tool/SystemCommands ── routing percakapan biasa
      └── Brain ── deteksi kata, emosi, profil, pemilihan respons
              │
              ├── KeywordDetector / SentimentAnalyzer / SlangNormalizer
              ├── Personality / EmotionAnalyzer / ContextManager
              ├── Memory ── riwayat dan profile.json
              └── data/*.json ── konten offline
```

### 🟣 Siklus Satu Pesan

1. CLI menerima teks dan mempertahankan spasi isi argumen.
2. Chatbot memangkas input kosong dan mencatat pesan ke sesi.
3. Router mengenali perintah slash jika pesan dimulai dengan `/`.
4. Perintah spesifik memvalidasi argumen lalu memanggil feature yang sesuai.
5. Pesan biasa diperiksa terhadap pola profil dan kata kunci.
6. Penganalisis emosi memilih respons suportif bila relevan.
7. Otak memilih variasi respons dari kategori lokal jika tidak ada route khusus.
8. Respons disimpan ke memori percakapan dan dikirim kembali ke terminal.
9. Lapisan UI memberikan warna, efek mengetik, atau animasi singkat.
10. Tidak ada permintaan jaringan dari jalur runtime bawaan.

### 🟣 Batas Tanggung Jawab

- `main.py` mengurus siklus CLI, bukan penyimpanan profil.
- `chatbot.py` mengorkestrasi komponen dan tidak menyimpan katalog konten sendiri.
- `slash.py` memiliki registry dan implementasi perintah slash.
- `features/` menjalankan operasi yang dapat dipakai tanpa chatbot.
- `data/` menyimpan konten JSON yang dapat ditinjau dan diperbarui.
- `ui/` hanya mengatur presentasi terminal.
- `tests/` memverifikasi perilaku dan syarat dataset.

<a id="penjelasan-setiap-modul"></a>
## 🟣 Penjelasan Setiap Modul

### 🟣 Akar dan Konfigurasi

| File | Tanggung jawab |
| --- | --- |
| `main.py` | Titik masuk CLI, argumen `--help`, `--version`, `--info`, percakapan interaktif, efek output. |
| `config.py` | Konfigurasi jalur data, bahasa, zona waktu, debug, dan direktori runtime. |
| `setup.py` | Integrasi metadata paket dengan setuptools. |
| `pyproject.toml` | Metadata build, entry point `hexora`, aturan Ruff, dan pengaturan pytest. |
| `requirements.txt` | Menjelaskan runtime memakai pustaka standar Python. |
| `requirements-dev.txt` | Alat pytest, Ruff, mypy, dan build untuk pengembangan. |

### 🟣 Modul `hexora/core/`

| Modul | Tanggung jawab | Hal penting |
| --- | --- | --- |
| `chatbot.py` | Orkestrasi percakapan. | Menyambungkan perintah, brain, memory, session. |
| `brain.py` | Respons berbasis aturan. | Profil, kategori respons, salam, dan routing semantik sederhana. |
| `memory.py` | Penyimpanan runtime dan profil. | JSON lokal; berkas profil berisi data pribadi pengguna. |
| `personality.py` | Gaya bahasa dan salam waktu. | Pilihan salam pagi sampai tengah malam. |
| `emotions.py` | Deteksi tujuh emosi Hexora dan perasaan pengguna. | Berbasis daftar kata, bukan diagnosis psikologis. |
| `context.py` | Topik singkat sesi. | Membatasi jumlah topik yang disimpan. |
| `session.py` | ID dan riwayat sesi. | UUID, waktu pembuatan, role, dan isi pesan. |

### 🟣 Modul `hexora/language/`

| Modul | Tanggung jawab |
| --- | --- |
| `indonesia.py` | Normalisasi Unicode dan token teks Indonesia. |
| `slang.py` | Kamus bentuk santai seperti `wkwk`, `gabut`, `mager`, dan `bucin`. |
| `sentiment.py` | Skor kata positif dan negatif yang sederhana. |
| `keywords.py` | Kumpulan frasa untuk mengelompokkan topik percakapan. |

### 🟣 Modul `hexora/commands/`

| Modul | Tanggung jawab |
| --- | --- |
| `slash.py` | Registry 50 perintah slash dan format tabel bantuan. |
| `basic.py` | Bantuan, identitas, waktu, serta tanggal untuk percakapan biasa. |
| `fun.py` | Routing candaan, kutipan, fakta, dan cerita berbasis data. |
| `tools.py` | Kalkulator natural command, converter, catatan, dan todo natural command. |
| `system.py` | Status dan diagnosa platform. |

### 🟣 Modul `hexora/ui/`

| Modul | Tanggung jawab |
| --- | --- |
| `banner.py` | Banner ASCII Hexora. |
| `colors.py` | Kode warna terminal ungu, sian, hijau, merah, dan redup. |
| `typing.py` | Efek mengetik dan loading spinner; menangani pipe tertutup. |
| `menu.py` | Render daftar teks menjadi menu kolom. |

### 🟣 Modul `features/`

| File | Peran |
| --- | --- |
| `calculator.py` | Evaluator AST untuk ekspresi matematika terbatas. |
| `converter.py` | Konversi panjang, massa, dan suhu. |
| `notes.py` | CRUD catatan JSON lokal. |
| `todo.py` | Tambah, selesaikan, daftar, dan hapus tugas. |
| `reminder.py` | Data waktu pengingat yang disimpan lokal. |
| `password_gen.py` | Kata sandi acak dengan `secrets`. |
| `qr_text.py` | Pengodean payload teks Base64 URL-safe dan fingerprint. |
| `translator_fake.py` | Contoh kamus terjemahan yang sengaja terbatas dan offline. |
| `dictionary.py` | Lookup dan pencarian kamus Indonesia lokal. |
| `games.py` | Mesin permainan tebak sederhana. |
| `quiz.py` | Bank soal pilihan dari JSON. |
| `jokes.py` | Provider candaan dari JSON. |
| `quotes.py` | Provider kutipan motivasi dari JSON. |
| `facts.py` | Provider fakta dari JSON. |
| `story.py` | Generator cerita pendek kombinatorial. |

### 🟣 Data, Dokumen, dan Otomasi Repository

| Lokasi | Peran |
| --- | --- |
| `data/jokes.json` | Candaan Bahasa Indonesia. |
| `data/quotes.json` | Kutipan motivasi. |
| `data/facts.json` | Fakta antariksa, warna, dan pengetahuan terkait. |
| `data/quiz.json` | Pertanyaan, jawaban, dan pilihan kuis. |
| `data/dictionary.json` | Pasangan kata dan arti. |
| `data/responses.json` | Variasi jawaban berdasarkan emosi. |
| `docs/` | Manual instalasi, API, arsitektur, FAQ, dan diagnosis. |
| `examples/` | Contoh import chatbot, kalkulator, dan catatan. |
| `.github/workflows/` | CI pengujian lint dan pytest. |

<a id="bahasa-dan-gaya"></a>
## 🟣 Bahasa dan Gaya

Hexora dirancang untuk percakapan Bahasa Indonesia dan gaya chat santai. Kamus lokal menangani variasi kata yang umum, tetapi pencocokan berbasis kata kunci memiliki batas: ejaan yang sangat berbeda, konteks panjang, ironi, atau kalimat ambigu dapat salah dibaca.

Hexora tidak melakukan tokenisasi linguistik penuh, inferensi semantik model bahasa besar, atau analisis emosi klinis. Hasil pendeteksian emosi adalah sinyal percakapan kasar untuk memilih respons yang lebih ramah.

<a id="data-dan-dataset"></a>
## 🟣 Data dan Dataset

Dataset berada di `data/`, berformat UTF-8 JSON, dan dapat diedit tanpa kompilasi. Provider pada `features/` serta router hiburan membaca data sesuai kebutuhan.

| Dataset | Bentuk | Isi yang diharapkan |
| --- | --- | --- |
| `jokes.json` | Array string | Candaan Bahasa Indonesia. |
| `quotes.json` | Array string | Kutipan motivasi. |
| `facts.json` | Array string | Fakta antariksa dan ungu. |
| `quiz.json` | Array objek | `pertanyaan`, `jawaban`, `pilihan`. |
| `dictionary.json` | Objek string-ke-string | Kata dan arti Bahasa Indonesia. |
| `responses.json` | Objek emosi-ke-array | Variasi jawaban Hexora. |

Gunakan `ensure_ascii=False` dan encoding UTF-8 agar aksara Indonesia tersimpan sebagai teks yang terbaca. `tests/test_data.py` memeriksa jumlah minimum dan bentuk dasar dataset.

<a id="privasi-dan-data"></a>
## 🟣 Privasi dan Data

Hexora menyimpan memori di direktori yang diatur oleh `HEXORA_MEMORY_DIR`; secara default lokasinya `.hexora_memory/`. Profil permanen berada pada `profile.json`. Catatan, tugas, dan pengingat disimpan pada berkas lokal di working directory saat ini.

Periksa atau hapus data melalui fitur yang tersedia, atau tutup Hexora lalu kelola berkas terkait secara manual. Buat salinan cadangan sebelum memindahkan atau menghapus direktori. Jangan membagikan berkas profil atau memori ke issue publik karena dapat berisi informasi pribadi.

### 🟣 File Runtime yang Mungkin Terbentuk

| Jalur | Isi |
| --- | --- |
| `.hexora_memory/memory.json` | Pasangan pesan percakapan yang dipertahankan oleh Memory. |
| `.hexora_memory/profile.json` | Nama dan atribut profil yang disimpan pengguna. |
| `.hexora_notes.json` | Catatan teks. |
| `.hexora_todo.json` | Tugas serta status selesai. |
| `.hexora_reminders.json` | Data pengingat. |

`/hapus` membersihkan rekaman memori percakapan melalui objek Memory. Perintah itu tidak setara dengan menghapus seluruh profil, catatan, todo, atau file runtime lain. Gunakan `/lupa` atau perintah lupa profil untuk atribut profil; file lain dikelola melalui fitur masing-masing.

<a id="prinsip-offline"></a>
## 🟣 Prinsip Offline

- Tidak ada API key yang diminta oleh fitur bawaan.
- Perintah runtime tidak memanggil API jaringan.
- File data dibaca dari filesystem lokal.
- Kurs mata uang merupakan nilai contoh yang tertanam dan dapat basi.
- Instalasi pertama dari GitHub atau pemasangan alat developer bisa perlu internet.
- Docker image perlu tersedia sebelum container dapat dijalankan tanpa jaringan.
- Tidak ada jaminan bahwa Python atau Docker sudah terpasang pada perangkat baru.

Offline menggambarkan desain runtime Hexora, bukan proses mendapatkan source code atau interpreter pertama kali.

<a id="konfigurasi"></a>
## 🟣 Konfigurasi

| Nama | Nilai default | Kegunaan |
| --- | --- | --- |
| `HEXORA_APP_NAME` | `Hexora AI` | Label aplikasi. |
| `HEXORA_VERSION` | `1.0.0` | Versi tampilan konfigurasi. |
| `HEXORA_DATA_DIR` | folder `data` proyek | Direktori sumber data. |
| `HEXORA_MEMORY_DIR` | `.hexora_memory` | Direktori memori profil dan percakapan. |
| `HEXORA_LANGUAGE` | `id-ID` | Bahasa konfigurasi. |
| `HEXORA_TIMEZONE` | `Asia/Jakarta` | Zona waktu konfigurasi. |
| `HEXORA_DEBUG` | `0` | Penanda mode diagnostik. |

Salin `.env.example` bila ingin mengelola variabel secara eksplisit. Python tidak membaca file `.env` secara otomatis pada implementasi saat ini; ekspor variabel melalui shell, IDE, service, atau Compose.

<a id="pengujian-dan-kualitas"></a>
## 🟣 Pengujian dan Kualitas

```bash
python -m pip install -r requirements-dev.txt
pytest -q
ruff check .
ruff format --check .
```

Tes mencakup kalkulasi, konversi, chatbot, profil, emosi, permainan, kepribadian, dan syarat dataset. GitHub Actions menjalankan job CI ketika workflow terpicu oleh event repository.

### 🟣 Menjalankan Tes Tertentu

```bash
pytest tests/test_calculator.py -q
pytest tests/test_chatbot.py -q
pytest tests/test_data.py -q
```

Tes yang menggunakan file runtime sebaiknya memakai direktori sementara agar tidak menyentuh data profil pribadi pengembang. Jangan memasukkan profil pribadi ke fixture repository.

<a id="roadmap-10-sampai-50"></a>
## 🟣 Roadmap 1.0 sampai 5.0

Roadmap ini adalah arah pengembangan, bukan janji bahwa semua fitur sudah tersedia pada versi saat ini.

| Versi | Fokus | Ide pengembangan |
| --- | --- | --- |
| **1.0 — Nebula CLI** | Fondasi proyek offline. | CLI, perintah utilitas, JSON, karakter, dokumentasi, dan tes. |
| **2.0 — Orbit Stabil** | Kualitas data dan API. | Migrasi data berversi, ekspor/impor profil, dukungan lintas platform lebih luas. |
| **3.0 — Galaksi Plugin** | Perluasan terkendali. | Kontrak plugin lokal, izin kemampuan, registry, dan pengujian ekstensi. |
| **4.0 — Observatorium** | Interaksi dan aksesibilitas. | UI terminal lebih aksesibel, tema, mode navigasi keyboard, dokumentasi API stabil. |
| **5.0 — Semesta Offline** | Pengalaman lokal terpadu. | Integrasi model lokal opsional, knowledge pack yang dapat dipilih, serta sinkronisasi pilihan pengguna. |

### 🟣 Prinsip Roadmap

- Fitur opsional tidak boleh diam-diam mengirim data keluar perangkat.
- Integrasi model lokal harus menjadi pilihan, bukan kebutuhan dasar.
- Format memori perlu dapat diekspor dan dihapus pengguna.
- Fitur baru harus memiliki tes dan dokumentasi Indonesia.
- Kompatibilitas dipertimbangkan sebelum perubahan format atau API.

<a id="changelog-ringkas"></a>
## 🟣 Changelog Ringkas

| Rilis | Sorotan |
| --- | --- |
| `1.0.0` | Monorepo Python, CLI offline, fitur lokal, dokumentasi, pengujian, dan CI. |
| Karakter Hexora | Emosi, respons lebih variatif, profil persisten, dan identitas kosmik. |
| Command update | 50 perintah slash, tabel `/help`, permainan, dan utilitas terminal. |
| Dataset update | Koleksi candaan, quote, fakta, kuis, kamus, dan respons lokal. |

Catatan perubahan terperinci ada pada [CHANGELOG.md](CHANGELOG.md). Tabel di atas memberi ringkasan isi repository, bukan riwayat rilis bertag yang diverifikasi.

<a id="kontribusi"></a>
## 🟣 Kontribusi

Kontribusi Bahasa Indonesia sangat disambut. Mulai dari typo dokumentasi, contoh penggunaan, perbaikan bug, hingga fitur baru dapat membantu proyek berkembang.

1. Baca `CONTRIBUTING.md` dan `CODE_OF_CONDUCT.md`.
2. Buat fork dan cabang terpisah dengan nama yang menggambarkan perubahan.
3. Buat perubahan sekecil mungkin untuk satu tujuan.
4. Tambahkan tes untuk perilaku baru atau bug yang diperbaiki.
5. Jalankan `pytest -q` dan `ruff check .`.
6. Perbarui README atau dokumen terkait.
7. Buka pull request dengan ringkasan, alasan, dan hasil validasi.

Jangan menyertakan kunci API, token, dataset berhak cipta tanpa izin, data profil pengguna, atau file runtime pribadi. Untuk masalah keamanan, ikuti prosedur privat di `SECURITY.md`.

<a id="faq--20-pertanyaan"></a>
## 🟣 FAQ — 20 Pertanyaan

### 🟣 FAQ 01 — Apakah Hexora benar-benar AI?

Hexora adalah asisten lokal berbasis aturan dan data, bukan model bahasa besar. Istilah AI menggambarkan karakter dan sistem responsnya; jangan menganggapnya memahami semua konteks seperti manusia.

### 🟣 FAQ 02 — Apakah perlu API key?

Tidak. Kode runtime bawaan tidak meminta kunci API.

### 🟣 FAQ 03 — Apakah perlu internet?

Tidak setelah Python dan source tersedia. Clone repository dan instalasi alat developer dapat membutuhkan jaringan.

### 🟣 FAQ 04 — Versi Python apa yang dibutuhkan?

Python 3.10 atau lebih baru sesuai metadata proyek.

### 🟣 FAQ 05 — Apakah ada paket runtime eksternal?

Tidak ada paket runtime pihak ketiga yang diperlukan pada `requirements.txt` saat ini.

### 🟣 FAQ 06 — Bisakah dipakai di Windows?

Bisa melalui PowerShell atau Command Prompt dan virtual environment Python.

### 🟣 FAQ 07 — Bisakah dipakai di Linux dan macOS?

Bisa memakai `python3 -m venv` dan shell yang sesuai.

### 🟣 FAQ 08 — Apakah Termux didukung?

Dapat dijalankan jika Python dan source tersedia; tampilan Unicode bergantung terminal dan build Termux.

### 🟣 FAQ 09 — Apakah Docker wajib?

Tidak. Docker hanya pilihan untuk menjalankan dalam container.

### 🟣 FAQ 10 — Di mana profil disimpan?

Profil persisten disimpan sebagai JSON di direktori memori lokal yang diatur konfigurasi.

### 🟣 FAQ 11 — Bagaimana menghapus ingatan profil?

Gunakan `/lupa nama` untuk atribut tertentu atau perintah hapus profil yang tersedia.

### 🟣 FAQ 12 — Bagaimana melihat seluruh perintah?

Ketik `/help` atau `/menu` pada sesi interaktif.

### 🟣 FAQ 13 — Apakah Hexora belajar sendiri dari chat?

Tidak ada pembelajaran model otomatis. Profil dan riwayat hanya disimpan melalui mekanisme eksplisit.

### 🟣 FAQ 14 — Apakah perintah mata uang memakai nilai terkini?

Tidak. Kurs adalah nilai offline contoh yang bisa basi; jangan gunakan untuk transaksi.

### 🟣 FAQ 15 — Apakah `/kuis` menyembunyikan jawaban?

Saat ini implementasinya menyajikan pertanyaan, pilihan, dan jawaban dalam satu respons.

### 🟣 FAQ 16 — Apakah kata sandi tersimpan?

Perintah generator menghasilkan kata sandi untuk ditampilkan dan tidak menyimpannya secara sengaja.

### 🟣 FAQ 17 — Apakah Hexora mengirim telemetry?

Tidak ada telemetry jaringan bawaan dalam jalur runtime yang didokumentasikan.

### 🟣 FAQ 18 — Bisakah saya mengubah candaan dan fakta?

Bisa. Edit file JSON terkait, pertahankan struktur JSON, lalu jalankan tes data.

### 🟣 FAQ 19 — Apakah `README_EN.md` dokumentasi utama?

README.md adalah dokumentasi utama Bahasa Indonesia; README_EN.md memberi ringkasan bahasa Inggris.

### 🟣 FAQ 20 — Bagaimana melaporkan celah keamanan?

Jangan publikasikan detail eksploit di issue umum; ikuti `SECURITY.md`.

<a id="troubleshooting--15-masalah"></a>
## 🟣 Troubleshooting — 15 Masalah

### 🟣 Masalah 01 — Perintah `python` tidak ditemukan

Coba `python3 --version` pada Linux/macOS atau `py --version` pada Windows. Pasang Python dari sumber tepercaya dan pastikan interpreter berada pada PATH.

### 🟣 Masalah 02 — Python terlalu lama

Periksa dengan `python --version`. Gunakan Python 3.10 atau lebih baru, lalu buat ulang virtual environment dengan interpreter yang didukung.

### 🟣 Masalah 03 — Modul `venv` tidak ditemukan

Pada sebagian Linux, paket venv dipisahkan dari instalasi Python. Pasang paket venv melalui package manager sistem lalu ulangi perintah `python3 -m venv .venv`.

### 🟣 Masalah 04 — Aktivasi PowerShell ditolak

Jangan ubah kebijakan global tanpa memahami konsekuensinya. Jalankan `.venv\Scripts\python.exe main.py` langsung atau gunakan Command Prompt.

### 🟣 Masalah 05 — Tidak ada warna terminal

Beberapa terminal menonaktifkan ANSI. Hexora tetap dapat digunakan sebagai teks biasa; gunakan terminal modern atau pengaturan warna terminal.

### 🟣 Masalah 06 — Banner ASCII terlihat berantakan

Atur terminal ke font monospace yang mendukung Unicode dan lebar karakter. Banner bukan syarat untuk perintah.

### 🟣 Masalah 07 — Karakter emoji tidak tampil di Termux

Pilih font yang mendukung emoji atau terima tampilan fallback. Perilaku ini berasal dari terminal, bukan logika perintah.

### 🟣 Masalah 08 — Catatan tidak muncul setelah restart

Pastikan proses dijalankan dari lokasi kerja yang sama dan berkas `.hexora_notes.json` tidak dihapus. Catatan menggunakan jalur lokal relatif.

### 🟣 Masalah 09 — Profil tidak tersimpan

Periksa `HEXORA_MEMORY_DIR`, izin tulis direktori, dan format JSON pada file profil. Jangan bagikan profil ke publik.

### 🟣 Masalah 10 — `/hitung` menolak ekspresi

Gunakan hanya operator aritmetika yang didukung, angka, dan tanda kurung. Pemanggilan fungsi, nama variabel, dan akses atribut memang ditolak.

### 🟣 Masalah 11 — Konversi satuan tidak dikenal

Gunakan unit yang tersedia dalam Converter, misalnya `meter`, `cm`, `kilometer`, `kilogram`, `gram`, `celsius`, `fahrenheit`, atau `kelvin`.

### 🟣 Masalah 12 — Hasil mata uang tampak tidak masuk akal

Konversi memakai kurs statis untuk demonstrasi offline. Jangan pakai sebagai kurs pasar atau basis keputusan finansial.

### 🟣 Masalah 13 — Candaan atau fakta berulang

Pemilihan bersifat acak, jadi pengulangan tetap mungkin. Tambahkan entri unik ke JSON bila ingin memperbesar variasi.

### 🟣 Masalah 14 — Docker tidak dapat build tanpa jaringan

Image dasar Python mungkin belum ada secara lokal. Pull atau build saat jaringan tersedia, lalu gunakan image lokal untuk runtime offline.

### 🟣 Masalah 15 — Tes atau Ruff tidak ditemukan

Aktifkan virtual environment dan pasang `requirements-dev.txt`. Tool tersebut hanya diperlukan untuk pengembangan, bukan runtime.

<a id="keamanan"></a>
## 🟣 Keamanan

Keamanan merupakan bagian dari pengalaman penggunaan, bukan jaminan bahwa perangkat atau data pasti aman.

- Jangan menyimpan kata sandi, token, kunci rahasia, atau data sensitif di source repository.
- Ingatan profil dan catatan adalah file biasa di perangkat; lindungi akun sistem dan backup perangkat.
- Jangan mengirim file `.hexora_memory/`, `.hexora_notes.json`, atau `.hexora_todo.json` ke issue publik.
- Kalkulator membatasi sintaks AST; jangan menghapus pembatas tersebut tanpa desain dan tes keamanan.
- Jangan menjalankan skrip dari sumber yang tidak dipercaya tanpa memeriksa isinya.
- Gunakan release dan dependensi dari sumber yang tepercaya.
- Periksa kebijakan lokal sebelum memakai Docker dengan akses volume sensitif.
- Laporkan kerentanan melalui `SECURITY.md`, bukan detail publik yang dapat disalahgunakan.

<a id="lisensi"></a>
## 🟣 Lisensi

Hexora AI Assistant menggunakan lisensi MIT. Lihat berkas [`LICENSE`](LICENSE) untuk ketentuan pemberian hak, pemberitahuan hak cipta, dan disclaimer. Pastikan perubahan yang Anda kontribusikan kompatibel dengan lisensi proyek.

<a id="kredit"></a>
## 🟣 Kredit

- Python Software Foundation dan komunitas Python untuk bahasa serta ekosistem.
- Pengelola proyek dan kontributor yang memperbaiki kode, konten, pengujian, dan dokumentasi.
- Pengguna yang mengirim laporan masalah dan saran dengan konteks yang dapat direproduksi.
- Komunitas open source yang berbagi praktik dokumentasi, privasi, dan rekayasa perangkat lunak.

Nama produk, merek, dan proyek pihak ketiga tetap milik pemiliknya masing-masing. Data fakta perlu diperiksa kembali jika digunakan dalam konteks pendidikan atau publikasi formal.

<a id="sponsor"></a>
## 🟣 Sponsor

Hexora dapat dikembangkan melalui waktu, review, dokumentasi, kontribusi kode, dan dukungan komunitas. Belum ada kanal sponsor resmi yang dikonfigurasi di repository ini. Jangan mengirim uang ke akun yang mengaku sebagai sponsor resmi Hexora tanpa verifikasi pengelola.

Jika ingin mendukung proyek, cara paling aman saat ini adalah memberikan kontribusi melalui pull request, melaporkan bug, memperbaiki dokumentasi, atau membagikan repository. Kanal donasi dapat ditambahkan setelah pengelola menetapkan tujuan dan tautan resmi.

<a id="penutup"></a>
## 🟣 Penutup

Hexora adalah teman terminal lokal dengan identitas ungu kosmik, fitur yang dapat diperiksa, dan batas kemampuan yang dijelaskan secara terbuka. Jalankan, pelajari, uji, ubah, lalu bagikan perbaikannya dengan komunitas.

```text
Terus penasaran.
Tetap jaga privasi.
Mulai dari satu langkah.
Sampai jumpa di orbit berikutnya. 💜
```

[⬆ Kembali ke atas](#hexora-ai--asisten-dari-nebula)

<a id="referensi-praktis-50-perintah"></a>
## 🟣 Referensi Praktis 50 Perintah

Gunakan bagian ini sebagai panduan singkat saat belum menghafal sintaks. Untuk tabel ringkas di aplikasi, jalankan `/help`.

### 🟣 01. `/help`

Tampilkan tabel seluruh perintah. Ketik `/help`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 02. `/menu`

Tampilkan menu ringkas perintah. Ketik `/menu`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 03. `/status`

Tampilkan status Hexora. Ketik `/status`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 04. `/keluar`

Tutup sesi interaktif. Ketik `/keluar` di sesi interaktif.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 05. `/hapus`

Hapus riwayat percakapan aktif. Ketik `/hapus` untuk membersihkan riwayat percakapan.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 06. `/bersihkan`

Bersihkan layar terminal. Ketik `/bersihkan`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 07. `/waktu`

Tampilkan waktu lokal. Ketik `/waktu`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 08. `/tanggal`

Tampilkan tanggal lokal. Ketik `/tanggal`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 09. `/hari`

Tampilkan nama hari. Ketik `/hari`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 10. `/hitung`

Hitung ekspresi: /hitung 12 * (4 + 3) Contoh: `/hitung 8 * (2 + 3)`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 11. `/konversi`

Konversi panjang, massa, atau suhu. Contoh: `/konversi 10 meter ke centimeter`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 12. `/suhu`

Konversi suhu: /suhu 100 celsius fahrenheit Contoh: `/suhu 100 celsius fahrenheit`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 13. `/jarak`

Konversi jarak: /jarak 10 meter centimeter Contoh: `/jarak 2 kilometer meter`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 14. `/berat`

Konversi berat: /berat 2 kilogram gram Contoh: `/berat 2 kilogram gram`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 15. `/matauang`

Konversi mata uang dari tabel lokal. Contoh: `/matauang 1 usd ke idr`; hasil memakai kurs statis.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 16. `/candaan`

Tampilkan candaan lokal. Ketik `/candaan` untuk memilih candaan.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 17. `/quote`

Tampilkan kutipan motivasi. Ketik `/quote` untuk kutipan acak.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 18. `/fakta`

Tampilkan fakta acak. Ketik `/fakta` untuk fakta acak.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 19. `/cerita`

Tampilkan cerita singkat. Ketik `/cerita`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 20. `/pantun`

Tampilkan pantun. Ketik `/pantun`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 21. `/tebak`

Mulai tebak kata. Gunakan `/tebak` untuk petunjuk, lalu `/tebak jawaban`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 22. `/catatan`

Simpan catatan: /catatan isi catatan Contoh: `/catatan Ide proyek`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 23. `/lihatcatatan`

Tampilkan seluruh catatan. Ketik `/lihatcatatan`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 24. `/hapuscatatan`

Hapus catatan: /hapuscatatan 1 Contoh: `/hapuscatatan 1`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 25. `/todo`

Tampilkan daftar tugas. Ketik `/todo`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 26. `/tambahtodo`

Tambah tugas: /tambahtodo belajar Contoh: `/tambahtodo Baca dokumentasi`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 27. `/selesaitodo`

Selesaikan tugas: /selesaitodo 1 Contoh: `/selesaitodo 1`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 28. `/password`

Buat kata sandi aman. Ketik `/password` untuk membuat sandi acak.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 29. `/acak`

Angka acak: /acak 1 100 Contoh: `/acak 1 100`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 30. `/koin`

Lempar koin. Ketik `/koin`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 31. `/dadu`

Lempar dadu. Ketik `/dadu`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 32. `/game`

Tampilkan daftar permainan. Ketik `/game`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 33. `/tebakangka`

Mulai tebak angka. Mulai dengan `/tebakangka`, lalu masukkan tebakan angka.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 34. `/suit`

Suit: /suit batu Contoh: `/suit gunting`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 35. `/kuis`

Mulai atau lanjutkan kuis. Ketik `/kuis`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 36. `/mood`

Tampilkan emosi Hexora. Ketik `/mood`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 37. `/profil`

Tampilkan ingatan profil. Ketik `/profil`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 38. `/ingat`

Simpan ingatan: /ingat nama Raka Contoh: `/ingat nama Nara`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 39. `/lupa`

Hapus satu ingatan profil. Contoh: `/lupa nama`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 40. `/warna`

Tampilkan daftar warna. Ketik `/warna`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 41. `/ungu`

Tampilkan pesan bertema ungu. Ketik `/ungu`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 42. `/luarangkasa`

Tampilkan fakta luar angkasa. Ketik `/luarangkasa`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 43. `/bintang`

Tampilkan bintang acak. Ketik `/bintang`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 44. `/motivasi`

Tampilkan motivasi. Ketik `/motivasi`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 45. `/semangat`

Berikan dukungan semangat. Ketik `/semangat`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 46. `/galau`

Berikan dukungan saat galau. Ketik `/galau`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 47. `/versi`

Tampilkan versi Hexora. Ketik `/versi`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 48. `/tentang`

Tampilkan identitas Hexora. Ketik `/tentang`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 49. `/pembuat`

Tampilkan informasi pembuat. Ketik `/pembuat`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.

### 🟣 50. `/fitur`

Tampilkan ringkasan fitur. Ketik `/fitur`.

Jika perintah memiliki argumen, letakkan teks argumen setelah nama command. Semua data diproses lokal; format tidak valid akan menghasilkan petunjuk atau pesan penolakan, bukan permintaan ke layanan jaringan.
