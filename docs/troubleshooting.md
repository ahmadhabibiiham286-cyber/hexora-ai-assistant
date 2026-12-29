# 🟣 Troubleshooting Hexora

Diagnosis lima belas masalah umum dan langkah pemulihan yang dapat diverifikasi.

## 🟣 Prosedur Diagnosis Aman

Mulai dari pesan error pertama, bukan hanya stack trace terakhir. Catat command yang dijalankan dan working directory.

Jangan kirim token, password, isi profil, atau file runtime ke issue publik.

| Tahap | Pertanyaan | Contoh verifikasi |
| --- | --- | --- |
| Interpreter | Python versi berapa? | `python --version` |
| Lingkungan | Apakah `.venv` aktif? | Periksa prompt shell dan executable. |
| Direktori | Apakah berada di root repository? | `pwd` atau `cd`. |
| Data | Apakah file JSON dapat dibaca? | Jalankan tes data. |
| Reproduksi | Apakah error terjadi lagi? | Ulangi satu command sederhana. |

## 🟣 Daftar Gejala dan Solusi

| No. | Gejala | Penyebab umum | Tindakan |
| --- | --- | --- | --- |
| 1 | Python tidak ditemukan | Shell tidak menemukan interpreter bernama `python`. | Coba `python3 --version` pada Unix atau `py --version` pada Windows. Pasang Python dari sumber tepercaya dan verifikasi PATH. |
| 2 | Versi Python di bawah 3.10 | Interpreter lama digunakan saat membuat environment. | Periksa versi sebelum membuat `.venv`; pilih `py -3.10` atau `python3.10`, lalu buat environment baru. |
| 3 | Modul venv tidak tersedia | Distribusi Python tidak menyertakan paket venv secara default. | Pasang paket venv dari package manager distro, kemudian ulangi `python3 -m venv .venv`. |
| 4 | PowerShell menolak Activate.ps1 | Kebijakan eksekusi lokal membatasi script activation. | Gunakan CMD atau panggil `.venv\Scripts\python.exe main.py` langsung. Hindari mengubah kebijakan global tanpa peninjauan. |
| 5 | ModuleNotFoundError saat import | Environment tidak aktif atau command dijalankan di luar root. | Aktifkan `.venv`, pindah ke root repository, dan pastikan package berada pada tree yang benar. |
| 6 | Warna ANSI tidak terlihat | Terminal tidak mendukung escape sequence atau warna dinonaktifkan. | Coba terminal modern; gunakan output teks biasa bila warna tidak ada. Fitur inti tidak bergantung warna. |
| 7 | Banner terpotong atau emoji kotak | Font/terminal tidak mendukung lebar Unicode yang digunakan. | Lebarkan terminal atau gunakan font monospace dengan dukungan Unicode. Ketik command tanpa mengandalkan banner. |
| 8 | Profil tidak tersimpan | Direktori memori tidak dapat ditulis atau variabel jalur berubah. | Periksa `HEXORA_MEMORY_DIR`, permission direktori, dan file JSON. Gunakan data sementara untuk mereproduksi. |
| 9 | Catatan hilang setelah restart | Working directory berbeda atau file notes lokal terhapus. | Cari `.hexora_notes.json` pada direktori tempat proses dijalankan; backup file sebelum memindahkan project. |
| 10 | Todo tidak ditemukan | File todo bergantung working directory dan dapat dibuat terpisah di folder lain. | Jalankan Hexora dari folder yang sama dan periksa `.hexora_todo.json`. |
| 11 | Ekspresi kalkulator ditolak | Input berisi syntax yang tidak diizinkan atau salah ketik. | Gunakan angka, kurung, serta operator yang didukung seperti `+ - * / // % **`; jangan gunakan fungsi atau nama variabel. |
| 12 | Pembagian nol | Penyebut bernilai nol. | Ubah ekspresi agar pembagi bukan nol. Kalkulator memang menolak operasi tersebut. |
| 13 | Unit converter tidak dikenal | Nama unit tidak ada di tabel atau urutan argumen salah. | Ikuti pola `/konversi angka asal ke tujuan`; lihat unit pada `features/converter.py`. |
| 14 | Mata uang tampak tidak realistis | Kurs demonstrasi lokal statis dan dapat basi. | Jangan gunakan output sebagai kurs pasar. Gunakan layanan finansial resmi bila kurs real-time dibutuhkan. |
| 15 | Pytest atau Ruff tidak ditemukan | Development dependencies belum dipasang pada environment aktif. | Aktifkan virtual environment dan pasang `python -m pip install -r requirements-dev.txt` ketika sumber paket tersedia. |

## 🟣 01. Python tidak ditemukan

**Kemungkinan penyebab:** Shell tidak menemukan interpreter bernama `python`.

**Langkah pemulihan:** Coba `python3 --version` pada Unix atau `py --version` pada Windows. Pasang Python dari sumber tepercaya dan verifikasi PATH.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 02. Versi Python di bawah 3.10

**Kemungkinan penyebab:** Interpreter lama digunakan saat membuat environment.

**Langkah pemulihan:** Periksa versi sebelum membuat `.venv`; pilih `py -3.10` atau `python3.10`, lalu buat environment baru.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 03. Modul venv tidak tersedia

**Kemungkinan penyebab:** Distribusi Python tidak menyertakan paket venv secara default.

**Langkah pemulihan:** Pasang paket venv dari package manager distro, kemudian ulangi `python3 -m venv .venv`.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 04. PowerShell menolak Activate.ps1

**Kemungkinan penyebab:** Kebijakan eksekusi lokal membatasi script activation.

**Langkah pemulihan:** Gunakan CMD atau panggil `.venv\Scripts\python.exe main.py` langsung. Hindari mengubah kebijakan global tanpa peninjauan.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 05. ModuleNotFoundError saat import

**Kemungkinan penyebab:** Environment tidak aktif atau command dijalankan di luar root.

**Langkah pemulihan:** Aktifkan `.venv`, pindah ke root repository, dan pastikan package berada pada tree yang benar.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 06. Warna ANSI tidak terlihat

**Kemungkinan penyebab:** Terminal tidak mendukung escape sequence atau warna dinonaktifkan.

**Langkah pemulihan:** Coba terminal modern; gunakan output teks biasa bila warna tidak ada. Fitur inti tidak bergantung warna.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 07. Banner terpotong atau emoji kotak

**Kemungkinan penyebab:** Font/terminal tidak mendukung lebar Unicode yang digunakan.

**Langkah pemulihan:** Lebarkan terminal atau gunakan font monospace dengan dukungan Unicode. Ketik command tanpa mengandalkan banner.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 08. Profil tidak tersimpan

**Kemungkinan penyebab:** Direktori memori tidak dapat ditulis atau variabel jalur berubah.

**Langkah pemulihan:** Periksa `HEXORA_MEMORY_DIR`, permission direktori, dan file JSON. Gunakan data sementara untuk mereproduksi.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 09. Catatan hilang setelah restart

**Kemungkinan penyebab:** Working directory berbeda atau file notes lokal terhapus.

**Langkah pemulihan:** Cari `.hexora_notes.json` pada direktori tempat proses dijalankan; backup file sebelum memindahkan project.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 10. Todo tidak ditemukan

**Kemungkinan penyebab:** File todo bergantung working directory dan dapat dibuat terpisah di folder lain.

**Langkah pemulihan:** Jalankan Hexora dari folder yang sama dan periksa `.hexora_todo.json`.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 11. Ekspresi kalkulator ditolak

**Kemungkinan penyebab:** Input berisi syntax yang tidak diizinkan atau salah ketik.

**Langkah pemulihan:** Gunakan angka, kurung, serta operator yang didukung seperti `+ - * / // % **`; jangan gunakan fungsi atau nama variabel.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 12. Pembagian nol

**Kemungkinan penyebab:** Penyebut bernilai nol.

**Langkah pemulihan:** Ubah ekspresi agar pembagi bukan nol. Kalkulator memang menolak operasi tersebut.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 13. Unit converter tidak dikenal

**Kemungkinan penyebab:** Nama unit tidak ada di tabel atau urutan argumen salah.

**Langkah pemulihan:** Ikuti pola `/konversi angka asal ke tujuan`; lihat unit pada `features/converter.py`.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 14. Mata uang tampak tidak realistis

**Kemungkinan penyebab:** Kurs demonstrasi lokal statis dan dapat basi.

**Langkah pemulihan:** Jangan gunakan output sebagai kurs pasar. Gunakan layanan finansial resmi bila kurs real-time dibutuhkan.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 15. Pytest atau Ruff tidak ditemukan

**Kemungkinan penyebab:** Development dependencies belum dipasang pada environment aktif.

**Langkah pemulihan:** Aktifkan virtual environment dan pasang `python -m pip install -r requirements-dev.txt` ketika sumber paket tersedia.

**Verifikasi:** ulangi command terkait. Bila gagal lagi, jalankan tes modul yang berdekatan dan simpan output error yang sudah disanitasi.

## 🟣 Kegagalan Docker

Jika `docker compose` tidak dikenal, periksa instalasi Compose plugin dan jalankan `docker compose version`.

Jika daemon mati, aktifkan Docker Desktop atau service Docker sesuai sistem operasi.

Build pertama dapat gagal tanpa jaringan bila image dasar belum tersedia. Build saat jaringan tersedia lalu jalankan image lokal.

Terminal non-interaktif mungkin tidak menyediakan TTY; gunakan `docker compose run --rm hexora` dari terminal interaktif.

## 🟣 Kegagalan JSON

JSON harus memiliki tanda kutip ganda untuk string dan tidak boleh memiliki koma terakhir.

Gunakan `python -m json.tool data/jokes.json` untuk memvalidasi sintaks.

Sebelum memperbaiki JSON profil, salin file sebagai backup. Jangan menimpa file yang mungkin berisi data personal tanpa persetujuan pemiliknya.

## 🟣 Membuat Laporan Bug

Sertakan versi Python, OS, command, output error, dan hasil yang diharapkan.

Gunakan fixture data sintetis untuk reproduksi.

Sertakan hasil `pytest` yang relevan, bukan seluruh file profil.

Untuk kerentanan, gunakan kanal privat pada `SECURITY.md` dan jangan menaruh detail exploit di issue umum.

## 🟣 Perintah Diagnosis Minimum

```bash
python --version
python -m json.tool data/profile.json
pytest -q
```

File profil mungkin belum ada sebelum pengguna menyimpan ingatan; dalam kondisi itu, abaikan pemeriksaan profil dan jangan membuat file berisi data pribadi untuk sekadar menguji sintaks.

Contoh validasi katalog aman:

```bash
python -m json.tool data/jokes.json
python -m json.tool data/quotes.json
python -m json.tool data/responses.json
```

## 🟣 Ringkasan

Diagnosis yang baik mempertahankan bukti error tanpa membocorkan informasi privat. Jika langkah aman tidak menyelesaikan masalah, laporkan reproduksi minimum.
