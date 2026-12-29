# 🟣 Indeks Dokumentasi Hexora

Panduan navigasi dokumentasi, alur belajar, dan rujukan pemeliharaan.

## 🟣 Tujuan Dokumentasi

Folder ini adalah peta kerja Hexora AI. Setiap halaman menjelaskan satu kebutuhan, memberi contoh yang dapat dijalankan, dan merujuk ke modul terkait.

Dokumentasi utama memakai Bahasa Indonesia. README utama berada di root; README_EN.md adalah ringkasan/adaptasi berbahasa Inggris.

| Pembaca | Mulai dari | Hasil yang dicari |
| --- | --- | --- |
| Pengguna baru | cara_install.md | Menjalankan CLI untuk pertama kali. |
| Pengguna harian | cara_pakai.md | Menggunakan percakapan, profil, dan utilitas. |
| Pengguna perintah | daftar_perintah.md | Menemukan sintaks dan contoh seluruh 50 perintah slash. |
| Kontributor kode | arsitektur.md lalu api.md | Memahami batas modul dan kontrak API. |
| Pemelihara proyek | roadmap.md | Menilai arah dan kriteria perubahan. |
| Pengguna yang mengalami gangguan | troubleshooting.md lalu faq.md | Mendiagnosis secara aman dan cepat. |

## 🟣 Peta Halaman

| Halaman | Bahasan | Kapan dibaca |
| --- | --- | --- |
| cara_install.md | Python, virtual environment, OS, Termux, Docker. | Sebelum menjalankan aplikasi. |
| cara_pakai.md | Mode interaktif, argumen, contoh percakapan, data. | Saat mempelajari alur pemakaian. |
| daftar_perintah.md | Tabel lengkap 50 perintah dan contoh. | Saat membutuhkan sintaks tertentu. |
| arsitektur.md | Lapisan, urutan pesan, penyimpanan, dan batas modul. | Sebelum mengubah implementasi. |
| api.md | Kelas dan fungsi yang dapat diimpor. | Saat memakai Hexora dari Python. |
| roadmap.md | Status dan rencana versi 1.0–5.0. | Saat mengusulkan arah pengembangan. |
| faq.md | Jawaban untuk pertanyaan berulang. | Saat butuh jawaban ringkas. |
| troubleshooting.md | Gejala, penyebab, solusi, dan verifikasi. | Saat perintah atau setup gagal. |

## 🟣 Jalur Baca Pengguna Baru

Baca persyaratan Python di cara_install.md.

Buat virtual environment agar paket proyek terisolasi.

Jalankan `python main.py` dari root repository.

Ketik `/help` untuk membuka tabel perintah terminal.

Coba `/hitung 7 * 8` sebelum mencoba perintah yang mengubah data.

Simpan data profil contoh yang tidak sensitif dengan `/ingat panggilan Teman`.

Gunakan `/profil` untuk memeriksa hasil simpan.

Hapus data contoh melalui `/lupa panggilan`.

Baca FAQ bila batas offline atau penyimpanan belum jelas.

## 🟣 Jalur Baca Kontributor

Mulai dengan membaca `CONTRIBUTING.md` dan `CODE_OF_CONDUCT.md`.

Pelajari arsitektur sebelum memilih modul yang akan diedit.

Baca API untuk melihat bagaimana kelas digunakan oleh chatbot dan CLI.

Tambahkan tes yang gagal sebelum memperbaiki perilaku bug bila sesuai.

Jalankan `pytest -q` dan `ruff check .` pada virtual environment dev.

Perbarui dokumentasi halaman yang perilakunya berubah.

Catat dampak pengguna pada `CHANGELOG.md`.

Gunakan template pull request pada `.github/PULL_REQUEST_TEMPLATE.md`.

## 🟣 Ruang Lingkup dan Batasan

Hexora merupakan asisten terminal lokal berbasis aturan dan data JSON. Ia bukan model bahasa besar dan tidak menjanjikan percakapan bebas tanpa batas.

Pembuatan salinan repository, instalasi Python, serta instalasi alat pengembangan dapat membutuhkan jaringan. Fitur runtime tidak memanggil API eksternal.

Kurs mata uang merupakan nilai tetap demonstrasi; nilai itu bukan data pasar terkini.

Analisis emosi menggunakan kamus kata. Hasilnya tidak bersifat klinis dan dapat salah memahami konteks.

## 🟣 Referensi File dan Data

| Lokasi | Deskripsi | Catatan pemeliharaan |
| --- | --- | --- |
| README.md | Panduan utama dan ringkasan fitur. | Perbarui saat ada perubahan pengalaman pengguna. |
| README_EN.md | Dokumentasi pembaca berbahasa Inggris. | Selaraskan fitur, perintah, batasan, dan versi. |
| data/jokes.json | Koleksi candaan. | Array string JSON UTF-8. |
| data/quotes.json | Koleksi kutipan motivasi. | Array string JSON UTF-8. |
| data/facts.json | Kumpulan fakta antariksa dan ungu. | Periksa fakta sebelum penambahan. |
| data/quiz.json | Pertanyaan dan kunci jawaban kuis. | Objek memuat pertanyaan, pilihan, dan jawaban. |
| data/dictionary.json | Kamus kata dan arti. | Objek string-ke-string. |
| data/responses.json | Variasi respons berdasarkan emosi. | Kunci adalah kategori emosi. |
| tests/test_data.py | Pengecekan jumlah dan bentuk data. | Jalankan ketika data JSON berubah. |

## 🟣 Kamus Istilah Dokumentasi

| Istilah | Arti dalam proyek |
| --- | --- |
| CLI | Antarmuka baris perintah untuk input dan output terminal. |
| Offline | Fitur bawaan berjalan tanpa permintaan jaringan saat runtime. |
| Profil | Atribut pengguna yang disimpan permanen di JSON lokal. |
| Memori | Rekaman pesan dan profil yang dikelola oleh kelas Memory. |
| Perintah slash | Perintah terminal yang dimulai dengan garis miring. |
| Feature | Modul utilitas terpisah seperti kalkulator atau converter. |
| Provider | Kelas yang membaca dan menyajikan konten dari data lokal. |
| Virtual environment | Lingkungan Python terisolasi untuk proyek. |

## 🟣 Cara Menemukan Informasi

Gunakan daftar isi README untuk orientasi proyek dan halaman khusus untuk panduan yang lebih rinci.

Gunakan pencarian teks repository untuk menemukan nama kelas, variabel konfigurasi, atau perintah.

Nama file pada contoh mengacu pada jalur relatif dari root repository.

Bila contoh dokumentasi berbeda dari kode saat ini, perilaku source code dan tes adalah acuan implementasi; laporkan perbedaannya agar dokumentasi diperbaiki.

## 🟣 Contoh Alur Cepat

```bash
python main.py --version
python main.py "/hitung 6 * 7"
python main.py
```

Pada mode interaktif, minta bantuan, coba perintah non-destruktif, lalu tutup dengan `/keluar`.

```text
Anda > /help
Anda > /waktu
Anda > /keluar
```

Contoh import minimal dari skrip Python:

```python
from hexora.core.chatbot import HexoraChatbot

assistant = HexoraChatbot()
print(assistant.respond("/hitung 6 * 7"))
```

## 🟣 Memilih Halaman Berdasarkan Pekerjaan

| Pekerjaan | Halaman pertama | Halaman lanjutan |
| --- | --- | --- |
| Menyiapkan laptop baru | `cara_install.md` | `troubleshooting.md` |
| Memahami command | `daftar_perintah.md` | `cara_pakai.md` |
| Mengintegrasikan sebagai library | `api.md` | `arsitektur.md` |
| Mengedit katalog konten | `cara_pakai.md` | Tes `tests/test_data.py` |
| Mengusulkan versi besar | `roadmap.md` | `CONTRIBUTING.md` |
| Menyelidiki penyimpanan | `arsitektur.md` | `api.md` |

## 🟣 Contoh Pemeriksaan Data

```bash
python -m json.tool data/responses.json
pytest tests/test_data.py -q
```

Jika tes data gagal, periksa struktur JSON terlebih dahulu. Jangan memasukkan profil pengguna ke folder katalog repository.

## 🟣 Ringkasan

Pilih halaman sesuai pekerjaan, jalankan contoh pada virtual environment, dan kirim koreksi dokumentasi bila menemukan ketidaksesuaian.
