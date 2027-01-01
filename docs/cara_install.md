# 🟣 Cara Instalasi Hexora

Langkah pemasangan dan verifikasi untuk Windows, Linux, macOS, Android Termux, source langsung, serta Docker.

## 🟣 Persyaratan Sebelum Memulai

| Komponen | Minimum / opsi | Cara memeriksa |
| --- | --- | --- |
| Python | 3.10 atau lebih baru. | `python --version` atau `python3 --version`. |
| Git | Diperlukan untuk clone repository. | `git --version`. |
| Terminal | PowerShell, CMD, Bash, Zsh, atau Termux. | Jalankan perintah dasar di terminal. |
| Docker | Opsional untuk container. | `docker --version` dan `docker compose version`. |
| Internet | Hanya saat mendapatkan source/image atau paket dev. | Setelah source siap, runtime offline. |

Runtime Hexora menggunakan standard library Python. Instalasi dari source dilakukan dengan `python -m pip install .`; `requirements.txt` tidak memasang dependency eksternal. Paket pada `requirements-dev.txt` hanya diperlukan untuk pengembangan dan tes.

## 🟣 Windows PowerShell

Gunakan Python Launcher `py` agar versi interpreter eksplisit. Jalankan dari lokasi folder kerja yang Anda pilih.

```powershell
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
Set-Location hexora-ai-assistant
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install .
hexora
```

Jika aktivasi script ditolak oleh kebijakan PowerShell, jangan ubah kebijakan global tanpa memahami risikonya. Gunakan interpreter langsung: ` .\.venv\Scripts\python.exe main.py` (tanpa spasi awal pada perintah).

Untuk keluar dari virtual environment, ketik `deactivate`.

## 🟣 Windows Command Prompt

```bat
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
py -3.10 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install .
hexora
```

Skrip proyek tersedia di `scripts\install.bat` dan `scripts\run.bat`. Tinjau script sebelum mengeksekusi file apa pun yang diunduh.

## 🟣 Linux

```bash
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
hexora
```

Pada distro yang memisahkan modul venv, pasang paket venv menggunakan package manager distro. Jangan memasang proyek dengan hak root hanya untuk menjalankan CLI.

Skrip instalasi shell dapat dipanggil dengan `sh scripts/install.sh`; periksa isinya terlebih dahulu. Skrip membuat environment lokal proyek.

## 🟣 macOS

```bash
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
hexora
```

Pastikan `python3` menunjuk pada interpreter yang Anda maksud. Gunakan `which python3` atau `python3 --version` untuk memeriksa lokasi dan versi.

## 🟣 Android dengan Termux

Gunakan distribusi Termux yang tepercaya. Saat koneksi tersedia, pasang alat dan clone source:

```bash
pkg update
pkg install python git
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python -m venv .venv
source .venv/bin/activate
python main.py
```

Terminal ponsel mungkin tidak menampilkan emoji, warna ANSI, atau banner lebar dengan benar. Fitur teks tetap dapat dipakai. Simpan repository di direktori yang memiliki izin baca-tulis yang sesuai.

Jika lebih nyaman mengikuti petunjuk dari aplikasi, unduh [APK Tutorial Android Hexora](https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant/releases/download/v1.0.0/Hexora-Install-Guide-v1.0.0.apk). APK ini menampilkan langkah Termux dan tombol untuk menyalin perintah; APK tidak menjalankan shell atau memasang Hexora otomatis.

## 🟣 Docker Compose

Bangun image dan jalankan layanan interaktif:

```bash
docker compose build
docker compose run --rm hexora
```

Build pertama membutuhkan image dasar tersedia secara lokal atau diunduh dari registry. Setelah build selesai, jalankan image tersebut secara offline selama seluruh material yang diperlukan sudah tersedia.

Volume Compose dipasang ke `/data`, yang menjadi working directory container. Profil, catatan, todo, dan memori runtime tersimpan di volume bernama tersebut.

## 🟣 Menjalankan Source Tanpa Instalasi

Setelah repository tersedia, jalankan `python main.py` langsung. Virtual environment tetap dianjurkan untuk mencegah kebingungan interpreter, tetapi runtime tidak membutuhkan paket pihak ketiga.

Untuk sekali jalan, gunakan `python main.py "/hitung 12 * (4 + 3)"`. Shell akan mengirim teks tersebut sebagai argumen tunggal.

## 🟣 Instalasi Paket

```bash
python -m pip install .
hexora --help
```

Perintah ini memasang package beserta katalog JSON dan entry point `hexora`. Kontributor dapat menggunakan `python -m pip install -e .` untuk mode editable. Jika build tools belum tersedia, `pip` mungkin perlu mengunduh build dependency.

## 🟣 Verifikasi Setelah Instalasi

| Pemeriksaan | Perintah | Hasil yang diharapkan |
| --- | --- | --- |
| Versi interpreter | `python --version` | Python 3.10+. |
| Versi Hexora | `python main.py --version` | Menampilkan Hexora AI 1.0.0. |
| Status konfigurasi | `python main.py --info` | Nama aplikasi, versi, bahasa, zona waktu, debug. |
| Perintah dasar | `python main.py "/hitung 2 + 2"` | Respons menyebut hasil 4. |
| Tes dev | `pytest -q` | Tes tersedia lulus. |
| Lint dev | `ruff check .` | Tidak ada temuan lint. |

## 🟣 Mengelola Virtual Environment

Jangan commit `.venv/`; direktori tersebut bersifat lokal dan sudah dikecualikan oleh `.gitignore`.

Buat ulang environment bila interpreter dasar berganti versi. Jangan salin environment binary antar sistem operasi.

Di PowerShell, nonaktifkan dengan `deactivate`; di Bash dan Zsh perintah yang sama tersedia setelah environment aktif.

Jika beberapa versi Python terpasang, gunakan interpreter eksplisit saat membuat environment lalu verifikasi versi setelah aktivasi.

## 🟣 Penggunaan Offline

Clone repository dan siapkan Python ketika jaringan tersedia. Sesudah itu, fitur standar dapat berjalan tanpa API key dan tanpa internet.

Pemasangan package dev, Docker image pertama, dokumentasi remote, dan pembaruan source bukan bagian dari runtime offline.

Jangan mengartikan kata “offline” sebagai jaminan bahwa OS atau distribusi Python tidak membuat aktivitas jaringan lain.

## 🟣 Keselamatan Instalasi

Gunakan HTTPS untuk clone repository resmi dan periksa URL repository sebelum memasukkan kredensial Git.

Jangan memasukkan API key atau password pada command line yang dapat tercatat di shell history.

Jalankan CLI sebagai pengguna biasa. Hindari `sudo python main.py` kecuali ada alasan sistem yang terverifikasi.

Periksa Docker volume sebelum memetakan direktori home yang memuat file pribadi.

## 🟣 Ringkasan

Instalasi selesai ketika versi Python sesuai, `python main.py --version` bekerja, dan satu perintah kalkulator menghasilkan respons yang diharapkan.
