# Catatan Perubahan

Semua perubahan penting Hexora dicatat pada berkas ini.

## 1.0.0 — 2026-12-29

### Ditambahkan
- Dataset JSON berisi 101 candaan, 100 kutipan, 108 fakta, 50 soal kuis, 103 kata kamus, dan 350 respons.
- 50 perintah slash dengan tabel `/help` dan `/menu`.
- Perintah kalkulasi, konversi, catatan, tugas, hiburan, permainan, profil, dan sistem.
- Struktur monorepo Hexora AI lengkap.
- CLI percakapan interaktif dan perintah satu kali.
- Kalkulator, konverter, catatan, tugas, pengingat, dan kata sandi lokal.
- Permainan, kuis, kamus, kutipan, fakta, lelucon, dan cerita.
- Pengujian otomatis, Docker, workflow CI, dan dokumentasi Indonesia.

### Keamanan
- Fungsi kalkulator membatasi ekspresi yang dievaluasi.
- Data percakapan dan memori disimpan secara lokal.
- Container berjalan sebagai pengguna non-root dan memisahkan data runtime ke volume persisten.

### Instalasi dan Pengembangan
- Instal Hexora dari source dengan `python -m pip install .` dan jalankan melalui perintah `hexora`.
- Katalog JSON dibundel dalam distribusi sehingga fitur data tetap tersedia setelah instalasi.
- Skrip instalasi Windows dan Linux menyiapkan virtual environment lokal.
- Makefile menyediakan target install, test, lint, run, serta build dan run Docker.
- GitHub Actions menjalankan tes pada Python 3.10, 3.11, dan 3.12.
- Fungsi proyek dilengkapi docstring dan type hints untuk membantu pemeliharaan serta integrasi.

### Dokumentasi dan Validasi
- Panduan instalasi, API, arsitektur, perintah, FAQ, roadmap, dan troubleshooting diperluas.
- README tersedia dalam Bahasa Indonesia dan Bahasa Inggris.
- Seluruh 23 tes lulus; lint Ruff dan pemeriksaan kompilasi Python bersih.
- CLI diuji melalui 20 perintah berbeda dan alur percakapan interaktif.

## Fitur Karakter — 2026-12-29

### Ditambahkan
- Kepribadian cewek AI 20 tahun yang santai, usil, pintar, dan menyukai ungu serta nebula.
- Tujuh emosi Hexora yang berubah berdasarkan waktu dan percakapan.
- Memori permanen untuk nama, panggilan, umur, kota, hobi, makanan favorit, warna favorit, dan cita-cita.
- Deteksi emosi pengguna untuk sedih, senang, capek, marah, dan bosan.
- Lebih dari 300 variasi respons dan lebih dari 100 kata kunci Indonesia/slang.
- Sapaan otomatis untuk pagi, siang, sore, malam, dan tengah malam.
- Banner ASCII kosmik, efek mengetik, dan animasi loading terminal.
