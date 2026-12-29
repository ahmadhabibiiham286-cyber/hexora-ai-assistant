# 🟣 Cara Pakai Hexora

Manual praktis untuk sesi CLI, perintah, profil, utilitas, hiburan, dan penggunaan sebagai library.

## 🟣 Konsep Pemakaian

Hexora menerima teks bebas atau perintah eksplisit. Perintah slash cocok untuk aksi yang hasilnya terukur; percakapan biasa memakai aturan, kata kunci, emosi, dan variasi jawaban lokal.

| Mode | Cara mulai | Siklus hidup |
| --- | --- | --- |
| Interaktif | `python main.py` | Berjalan sampai `/keluar`, `keluar`, EOF, atau Ctrl+C. |
| Satu pesan | `python main.py "teks"` | Menampilkan satu respons lalu mengakhiri proses. |
| Import Python | `from hexora.core.chatbot import HexoraChatbot` | Panggil `respond()` selama objek hidup. |

## 🟣 Memulai Sesi Interaktif

Aktifkan virtual environment jika digunakan, lalu jalankan `python main.py` dari root repository.

Banner ungu menunjukkan aplikasi sudah mulai. Ketik `/help` untuk melihat tabel command.

Pesan kosong diabaikan. Teks dapat berisi spasi, angka, atau tanda baca.

Gunakan `/keluar` atau kata `keluar` untuk mengakhiri loop CLI secara teratur.

Ctrl+C dan EOF ditangani sebagai penutupan sesi oleh main loop.

## 🟣 Perintah Sekali Jalan

```bash
python main.py "/hitung 21 * 2"
python main.py "/suhu 0 celsius fahrenheit"
python main.py --help
python main.py --version
python main.py --info
```

Argumen `--help`, `--version`, dan `--info` adalah opsi CLI utama. Argumen lain digabung menjadi pesan chatbot.

## 🟣 Kalkulasi dan Satuan

| Kebutuhan | Contoh | Keterangan |
| --- | --- | --- |
| Matematika | `/hitung (12 + 8) * 3` | Ekspresi harus berupa operasi aritmetika yang didukung. |
| Panjang | `/jarak 1 kilometer meter` | Nama satuan dan alias diatur Converter. |
| Suhu | `/suhu 100 celsius fahrenheit` | Konversi Celsius, Fahrenheit, Kelvin. |
| Massa | `/berat 2 kilogram gram` | Konversi kilogram, gram, ton, pound. |
| Mata uang | `/matauang 1 usd ke idr` | Kurs statis demonstrasi, bukan live quote. |

Kalkulator menolak ekspresi Python arbitrer. Jangan mengetik `eval`, nama variabel, pemanggilan fungsi, atau atribut sebagai ekspresi.

## 🟣 Catatan dan Daftar Tugas

Simpan catatan menggunakan `/catatan Ide artikel`. Lihat hasil dengan `/lihatcatatan`. Hapus berdasarkan urutan tampilan dengan `/hapuscatatan 1`.

Tambahkan tugas menggunakan `/tambahtodo Baca dokumentasi`. Periksa daftar dengan `/todo` dan tandai selesai dengan `/selesaitodo 1`.

Catatan dan tugas disimpan pada berkas lokal relatif terhadap direktori kerja. Cadangkan sebelum menghapus file atau memindahkan proyek.

Indeks yang ditampilkan kepada pengguna dimulai dari satu; implementasi mengonversi indeks itu menjadi indeks Python.

## 🟣 Profil dan Ingatan

Profil permanen menyimpan atribut yang dimasukkan pengguna secara eksplisit. Contoh: `/ingat nama Nara`, `/ingat kota Bandung`, `/ingat hobi membaca`.

Gunakan `/profil` untuk melihat atribut. Gunakan `/lupa nama` atau `/lupa profil` untuk menghapus atribut atau profil sesuai implementasi.

Bahasa biasa juga dapat menyimpan beberapa pola profil, misalnya `nama saya Nara` dan `warna favorit saya ungu`.

Tanyakan ingatan dengan bentuk seperti `nama saya siapa`, `hobi saya apa`, atau `semua ingatan`.

Profil adalah data pribadi: jangan berbagi file JSON profil di issue publik.

## 🟣 Hiburan dan Game

Pakai `/candaan`, `/quote`, `/fakta`, `/cerita`, `/pantun`, `/bintang`, dan `/luarangkasa` untuk konten lokal.

Permainan `/tebakangka` menggunakan angka rahasia sesi; masukkan tebakan sebagai argumen command.

Suit memakai `/suit batu`, `/suit gunting`, atau `/suit kertas`.

Kuis membaca bank soal lokal. Implementasi saat ini dapat menampilkan jawaban bersama pertanyaan; periksa source sebelum mengharapkan mode kuis interaktif.

Hasil acak dapat berulang. Ini perilaku normal dari pemilihan acak, bukan kehilangan data.

## 🟣 Password dan Random

`/password` membangkitkan string acak memakai `secrets`; salin hasilnya ke password manager tepercaya.

`/acak 1 100` menghasilkan bilangan pada rentang yang ditentukan.

`/koin` menghasilkan kepala atau ekor; `/dadu` menghasilkan nilai satu sampai enam.

Jangan menyimpan password generator pada catatan Hexora bila catatan tidak dilindungi sesuai kebutuhan keamanan Anda.

## 🟣 Mood dan Respons

Hexora menggunakan tujuh label mood: senang, semangat, biasa, bosan, ngantuk, sedih, dan kesal.

Pemilihan mood merespons kata tertentu serta jam lokal. Analisis ini heuristik dan bukan pengukuran psikologis.

Respons umum dipilih dari `data/responses.json`. Perintah yang spesifik dapat memiliki respons deterministik atau memanggil provider data.

Jika Hexora salah memahami slang atau emosi, coba perintah slash eksplisit atau jelaskan maksud dengan kalimat lebih spesifik.

## 🟣 Contoh Pemakaian Library

```python
from hexora.core.chatbot import HexoraChatbot

bot = HexoraChatbot()
print(bot.respond("halo"))
print(bot.respond("/hitung 7 * 6"))
print(bot.snapshot())
```

Objek `HexoraChatbot` menjaga session dan memory di dalam proses. Membuat objek baru akan membuat session baru, sedangkan profil persisten tetap dibaca dari lokasi memori yang sama.

## 🟣 Perawatan Data

| File | Dikelola oleh | Aksi pengguna |
| --- | --- | --- |
| .hexora_memory/profile.json | Memory | Periksa, backup, dan hapus atribut. |
| .hexora_memory/memory.json | Memory | Riwayat percakapan yang tersimpan. |
| .hexora_notes.json | NoteStore | Tambah, daftar, hapus catatan. |
| .hexora_todo.json | TodoStore | Tambah, selesaikan, daftar, hapus tugas. |
| data/*.json | Provider konten | Edit konten repository; jangan campur dengan data privat. |

## 🟣 Kebiasaan yang Disarankan

Gunakan virtual environment untuk memisahkan alat dev dari interpreter sistem.

Tinjau `/matauang` sebagai nilai statis sebelum menafsirkan output.

Simpan hanya profil yang memang ingin dipersistenkan.

Gunakan command yang sesuai agar operasi terprediksi.

Jalankan tes setelah mengedit provider, command router, atau file dataset.

## 🟣 Kombinasi Perintah yang Aman

```text
/help
/hitung (25 + 5) / 2
/konversi 3 kilometer ke meter
/candaan
/keluar
```

Urutan tersebut hanya meminta bantuan, menghitung, mengonversi, membaca katalog lokal, lalu menutup sesi.

## 🟣 Contoh Integrasi Skrip

```python
from hexora.core.chatbot import HexoraChatbot

bot = HexoraChatbot()
for text in ("halo", "/hitung 9 * 9", "/versi"):
    print(text, "=>", bot.respond(text))
```

Loop ini memakai objek chatbot yang sama sehingga session hidup sepanjang proses Python. Jika proses berhenti, state RAM sesi tidak lagi tersedia.

## 🟣 Ringkasan Efek Samping

| Aksi | Efek yang perlu dipahami |
| --- | --- |
| `/profil` | Membaca atribut profil lokal dan menampilkannya di terminal. |
| `/ingat` | Menulis atribut ke file profil persisten. |
| `/lupa` | Menghapus satu atau semua atribut profil yang diminta. |
| `/catatan` | Menulis catatan ke file lokal pada working directory. |
| `/tambahtodo` | Menulis task baru ke file lokal. |
| `/hapus` | Membersihkan records Memory; bukan seluruh file aplikasi. |

## 🟣 Ringkasan

Pilih command eksplisit untuk tugas yang terukur, dan gunakan percakapan biasa untuk respons santai yang tidak menuntut penalaran model besar.
