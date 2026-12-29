# 🟣 Arsitektur Hexora

Penjelasan lapisan, aliran pesan, batas state, error, dan praktik pengembangan komponen.

## 🟣 Gambaran Sistem

Hexora membagi aplikasi menjadi entry point terminal, orkestrator chatbot, routing command, fitur domain, layanan core, data JSON, dan tampilan terminal.

Pemisahan ini menjaga fitur utilitas bisa dipanggil tanpa menjalankan seluruh pengalaman CLI, sekaligus memudahkan unit test.

| Lapisan | Contoh | Tanggung jawab |
| --- | --- | --- |
| Entry point | main.py | Baca input, opsi, tampilkan hasil. |
| Orkestrasi | hexora/core/chatbot.py | Atur session, routing, memory, brain. |
| Command | hexora/commands/ | Pemetaan intent eksplisit ke aksi. |
| Domain feature | features/ | Perhitungan, konversi, catatan, todo. |
| Data | data/*.json | Koleksi konten yang dapat diedit. |
| UI | hexora/ui/ | Banner, ANSI, animasi, menu. |

## 🟣 Diagram Aliran Pesan

```text
Input terminal
    │
    ▼
main.py ── opsi, banner, spinner, output
    │
    ▼
HexoraChatbot.respond(message)
    ├── SlashCommands.match() ── aksi eksplisit
    ├── profile patterns ── memory profile
    ├── Basic/Fun/Tools/System ── natural command
    └── Brain.generate() ── mood, keyword, response data
             │
             ▼
    Memory + Session ── JSON/runtime state
```

Urutan route penting: perintah slash diproses lebih dulu sehingga input eksplisit tidak bercampur dengan respons bebas.

## 🟣 Urutan Siklus Pesan

| Langkah | Komponen | Input | Output |
| --- | --- | --- | --- |
| 1 | CLI | Argumen atau satu baris stdin. | String pesan. |
| 2 | Session | Role dan isi pesan. | Riwayat sesi. |
| 3 | Slash router | Command slash dan argumen. | Respons fitur atau None. |
| 4 | Profile handler | Pola simpan/tanya profil. | Respons profil atau None. |
| 5 | Natural routers | Frasa utilitas dan hiburan. | Respons command atau None. |
| 6 | Brain | Teks biasa, mood, memory. | Respons lokal berbasis aturan. |
| 7 | Memory | Pesan dan respons. | JSON persisten bila aktif. |
| 8 | UI | String hasil. | Output terminal berwarna/beranimasi. |

## 🟣 Batas Modul

`main.py` tidak seharusnya mengandung aturan domain seperti konversi satuan.

`SlashCommands` mengorkestrasi command spesifik; validasi domain sebaiknya berada di feature terkait bila dapat digunakan ulang.

`Memory` mengelola persistensi percakapan dan profil; jangan mencampurkan logika tampilan ke kelas ini.

`Brain` memilih respons; ia tidak perlu mengakses stdin atau stdout.

`features/` dapat diuji secara langsung dan menghindari ketergantungan jaringan.

`data/` menyimpan konten statis; skema perlu diverifikasi dalam `tests/test_data.py`.

`ui/` bertanggung jawab untuk presentasi, bukan keputusan produk atau penyimpanan.

## 🟣 Model State

| State | Umur state | Tempat | Contoh |
| --- | --- | --- | --- |
| Session messages | Satu objek session. | RAM proses. | Pesan ber-role user/assistant. |
| Memory records | Persisten sesuai konfigurasi. | memory.json. | Pasangan pesan yang dipilih untuk disimpan. |
| Profile | Lintas proses. | profile.json. | Nama, kota, hobi. |
| Notes | Lintas proses. | .hexora_notes.json. | Teks catatan. |
| Todos | Lintas proses. | .hexora_todo.json. | Judul dan status selesai. |
| Command game state | Objek router. | RAM proses. | Angka atau kata rahasia. |
| Content catalog | Repository. | data/*.json. | Candaan, quiz, facts. |

## 🟣 Penanganan Kesalahan

Input kosong ditolak sebelum pemrosesan command.

Kalkulator menangkap syntax dan operasi yang dibatasi, lalu mengembalikan petunjuk umum.

Konverter menerjemahkan unit yang tidak dikenal menjadi respons kesalahan terkontrol.

Provider JSON menyediakan fallback untuk beberapa data ketika berkas tidak dapat dimuat; tes harus memverifikasi data utama tetap tersedia.

Kesalahan berkas profil tidak boleh menampilkan data pribadi dalam pesan publik.

Jangan menangkap `Exception` luas di level library tanpa mencatat atau meneruskan error yang tidak diharapkan.

## 🟣 Keamanan Batas Kalkulator

Calculator mem-parse expression memakai `ast.parse(..., mode="eval")`, lalu mengizinkan node angka, binary operation, dan unary operation tertentu.

Pemanggilan fungsi, nama, atribut, indexing, comprehension, dan kode lain bukan bagian dari bahasa kalkulator.

Jika menambah operator, pertimbangkan pembatasan eksponen, ukuran input, nilai float ekstrem, serta overflow.

Tes harus mencakup ekspresi legal dan ekspresi yang ditolak; jangan mengganti evaluator dengan `eval()`.

## 🟣 Dependency dan Arah Data

| Modul | Boleh bergantung pada | Hindari |
| --- | --- | --- |
| UI | String, stream terminal. | Database dan API eksternal. |
| Commands | Core dan fitur domain. | Logika visual kompleks. |
| Core | Bahasa, data provider, session. | `input()` dan efek samping UI. |
| Features | Standard library atau port interface. | Chatbot secara langsung. |
| Tests | Semua unit yang dites. | Akun layanan nyata. |

## 🟣 Strategi Pengujian Arsitektur

Unit test memeriksa Calculator, Converter, Game, Memory, dan Personality secara langsung.

Tes chatbot memastikan pesan melewati route yang benar.

Tes data memastikan struktur JSON memenuhi kontrak provider.

Tes command lintas daftar memastikan perintah slash tidak kehilangan handler.

Gunakan direktori sementara untuk file test agar state developer tidak tertimpa.

Jalankan `pytest -q` dan `ruff check .` sebagai pemeriksaan minimal sebelum pull request.

## 🟣 Menambah Komponen Baru

Tentukan siapa pemilik data dan kontrak input/output sebelum membuat file.

Letakkan fungsi domain di `features/`, integrasi command di `hexora/commands/`, dan interaksi terminal di `hexora/ui/` atau `main.py`.

Hindari impor melingkar dengan menempatkan tipe bersama pada lapisan yang lebih rendah.

Perbarui diagram, dokumentasi API, daftar command, tes, dan changelog jika komponen terlihat oleh pengguna.

## 🟣 Contoh Pemanggilan Orkestrator

```python
from hexora.core.chatbot import HexoraChatbot

bot = HexoraChatbot()
response = bot.respond("/hitung (3 + 4) * 2")
assert "14" in response
```

Contoh ini menjalankan alur di luar terminal, sehingga tidak menampilkan banner atau spinner. `main.py` merupakan lapisan presentasi yang membungkus orkestrator.

## 🟣 Sumber Kebenaran Perilaku

| Pertanyaan implementasi | Sumber acuan |
| --- | --- |
| Command apa yang tersedia? | `SlashCommands.COMMANDS` di `hexora/commands/slash.py`. |
| Operator kalkulator apa yang didukung? | Allowlist AST pada `features/calculator.py`. |
| Unit apa yang bisa dikonversi? | Peta unit pada `features/converter.py`. |
| Respons mood berasal dari mana? | `data/responses.json` dan `hexora/core/brain.py`. |
| Format profil disimpan bagaimana? | `Memory` pada `hexora/core/memory.py`. |
| Perilaku yang dipertahankan apa? | Tes pada `tests/`. |

## 🟣 Prinsip Evolusi Arsitektur

Perubahan schema file persisten memerlukan migrasi atau strategi kompatibilitas.

Command baru harus memiliki handler dan kasus uji yang memeriksa hasilnya.

Integrasi jaringan baru harus dijelaskan sebagai opsional, termasuk data yang keluar dari perangkat.

Jangan menambah ketergantungan antarlapisan tanpa menjelaskan kebutuhan dan dampak pengujiannya.

Periksa import cycle bila sebuah modul core mulai mengimpor command atau UI.

## 🟣 Ringkasan

Arsitektur yang baik membuat setiap modul dapat diuji sendiri dan tidak menyembunyikan efek jaringan atau persistensi.
