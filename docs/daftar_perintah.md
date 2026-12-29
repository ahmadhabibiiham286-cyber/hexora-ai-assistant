# 🟣 Daftar Perintah Hexora

Referensi sintaks, argumen, efek samping, contoh, dan cara memperluas 50 perintah slash.

## 🟣 Aturan Umum

Semua perintah slash dijalankan dari sesi interaktif atau sebagai teks tunggal `python main.py "/command ..."`.

Nama perintah tidak peka huruf besar-kecil karena router menormalisasi input. Argumen umumnya diturunkan menjadi huruf kecil sebelum diproses.

Jumlah perintah pada registry saat dokumen dibuat adalah 50. Jalankan `/help` untuk tabel yang dibangun langsung dari registry.

## 🟣 Tabel Referensi Lengkap

| Perintah | Deskripsi | Contoh |
| --- | --- | --- |
| /help | Tampilkan tabel seluruh perintah. | `/help` |
| /menu | Tampilkan menu ringkas perintah. | `/menu` |
| /status | Tampilkan status Hexora. | `/status` |
| /keluar | Tutup sesi interaktif. | `/keluar` |
| /hapus | Hapus riwayat percakapan aktif. | `/hapus` |
| /bersihkan | Bersihkan layar terminal. | `/bersihkan` |
| /waktu | Tampilkan waktu lokal. | `/waktu` |
| /tanggal | Tampilkan tanggal lokal. | `/tanggal` |
| /hari | Tampilkan nama hari. | `/hari` |
| /hitung | Hitung ekspresi: /hitung 12 * (4 + 3) | `/hitung 12 * (4 + 3)` |
| /konversi | Konversi panjang, massa, atau suhu. | `/konversi 10 meter ke centimeter` |
| /suhu | Konversi suhu: /suhu 100 celsius fahrenheit | `/suhu 0 celsius fahrenheit` |
| /jarak | Konversi jarak: /jarak 10 meter centimeter | `/jarak 3 kilometer meter` |
| /berat | Konversi berat: /berat 2 kilogram gram | `/berat 2 kilogram gram` |
| /matauang | Konversi mata uang dari tabel lokal. | `/matauang 1 usd ke idr` |
| /candaan | Tampilkan candaan lokal. | `/candaan` |
| /quote | Tampilkan kutipan motivasi. | `/quote` |
| /fakta | Tampilkan fakta acak. | `/fakta` |
| /cerita | Tampilkan cerita singkat. | `/cerita` |
| /pantun | Tampilkan pantun. | `/pantun` |
| /tebak | Mulai tebak kata. | `/tebak nebula` |
| /catatan | Simpan catatan: /catatan isi catatan | `/catatan Ide proyek` |
| /lihatcatatan | Tampilkan seluruh catatan. | `/lihatcatatan` |
| /hapuscatatan | Hapus catatan: /hapuscatatan 1 | `/hapuscatatan 1` |
| /todo | Tampilkan daftar tugas. | `/todo` |
| /tambahtodo | Tambah tugas: /tambahtodo belajar | `/tambahtodo Baca API` |
| /selesaitodo | Selesaikan tugas: /selesaitodo 1 | `/selesaitodo 1` |
| /password | Buat kata sandi aman. | `/password` |
| /acak | Angka acak: /acak 1 100 | `/acak 1 100` |
| /koin | Lempar koin. | `/koin` |
| /dadu | Lempar dadu. | `/dadu` |
| /game | Tampilkan daftar permainan. | `/game` |
| /tebakangka | Mulai tebak angka. | `/tebakangka 50` |
| /suit | Suit: /suit batu | `/suit batu` |
| /kuis | Mulai atau lanjutkan kuis. | `/kuis` |
| /mood | Tampilkan emosi Hexora. | `/mood` |
| /profil | Tampilkan ingatan profil. | `/profil` |
| /ingat | Simpan ingatan: /ingat nama Raka | `/ingat nama Nara` |
| /lupa | Hapus satu ingatan profil. | `/lupa nama` |
| /warna | Tampilkan daftar warna. | `/warna` |
| /ungu | Tampilkan pesan bertema ungu. | `/ungu` |
| /luarangkasa | Tampilkan fakta luar angkasa. | `/luarangkasa` |
| /bintang | Tampilkan bintang acak. | `/bintang` |
| /motivasi | Tampilkan motivasi. | `/motivasi` |
| /semangat | Berikan dukungan semangat. | `/semangat` |
| /galau | Berikan dukungan saat galau. | `/galau` |
| /versi | Tampilkan versi Hexora. | `/versi` |
| /tentang | Tampilkan identitas Hexora. | `/tentang` |
| /pembuat | Tampilkan informasi pembuat. | `/pembuat` |
| /fitur | Tampilkan ringkasan fitur. | `/fitur` |

## 🟣 Navigasi dan Status

`/help` dan `/menu` menampilkan dua kolom perintah dan deskripsi. Keduanya tidak mengubah data.

`/status` menampilkan status aktif/offline. `/versi`, `/tentang`, `/pembuat`, dan `/fitur` memberi informasi ringkas.

`/keluar` menutup loop saat dijalankan dari CLI interaktif. `/hapus` membersihkan rekaman memory percakapan, bukan file catatan.

`/bersihkan` mengirim karakter kontrol ANSI untuk membersihkan tampilan; terminal yang tidak mendukung ANSI mungkin menunjukkan hasil berbeda.

`/waktu`, `/tanggal`, dan `/hari` membaca clock sistem lokal, bukan server waktu jaringan.

## 🟣 Matematika dan Konversi

`/hitung` menerima operasi numerik AST terbatas. Contoh aman: `/hitung (2 + 3) * 4`.

`/konversi`, `/jarak`, dan `/berat` menggunakan Converter. Format umum: `angka satuan_asal ke satuan_tujuan`.

`/suhu` menerima Celsius, Fahrenheit, dan Kelvin; ejaan satuan ditulis dalam bahasa Inggris pada converter saat ini.

`/matauang` menggunakan tabel statis IDR, USD, EUR, dan SGD. Kursnya bukan real-time dan tidak cocok sebagai acuan transaksi.

Jika format salah, perintah memberi petunjuk atau pesan satuan tidak dikenal. Periksa unit yang didukung di `features/converter.py`.

## 🟣 Konten dan Permainan

`/candaan`, `/quote`, dan `/fakta` memilih konten dari file JSON lokal.

`/cerita` dan `/pantun` menghasilkan teks pendek bertema kosmik.

`/bintang` serta `/luarangkasa` memberi informasi lokal. Verifikasi fakta ketika dipakai untuk publikasi ilmiah.

`/tebak` memakai kata rahasia dari kumpulan kata pendek; tanpa argumen menampilkan petunjuk, dengan argumen memeriksa tebakan.

`/tebakangka` menerima tebakan integer. Pesan lebih besar/kecil membantu sampai tepat.

`/suit` menerima `batu`, `gunting`, atau `kertas`.

`/kuis` memilih satu item kuis lokal. Implementasi saat ini memperlihatkan jawaban bersama pertanyaan.

## 🟣 Catatan dan Tugas

`/catatan` menerima seluruh teks setelah command sebagai isi. Isi kosong ditolak.

`/lihatcatatan` menampilkan catatan bernomor mulai satu.

`/hapuscatatan N` menghapus catatan indeks N yang ditampilkan; nomor harus integer positif dan valid.

`/tambahtodo` membuat item belum selesai. `/todo` memperlihatkan penanda `[ ]` atau `[x]`.

`/selesaitodo N` mengubah status item N menjadi selesai. Item tetap disimpan sampai dihapus melalui API/fitur terkait.

## 🟣 Profil dan Mood

`/ingat key value` menyimpan atribut ke `profile.json`. Alias yang dikenal meliputi nama, panggilan, umur/usia, kota, hobi, makanan, warna, cita, dan cita-cita.

`/profil` mencetak atribut yang tersimpan. Jangan jalankan pada terminal bersama bila profil berisi data privat.

`/lupa nama` menghapus atribut yang disebutkan; `/lupa semua` atau `/lupa profil` menghapus seluruh profil.

`/mood`, `/semangat`, `/galau`, dan `/motivasi` memberi status atau dukungan ringan, bukan layanan kesehatan mental.

`/warna` dan `/ungu` menampilkan identitas warna Hexora.

## 🟣 Keamanan dan Batas Output

`/password` membuat kandidat password acak memakai modul `secrets`. Simpan di password manager dan jangan kirim ke chat publik.

`/acak` memakai rentang integer yang diberikan. Batas minimum dan maksimum dapat dibalik agar urutan tidak menghalangi hasil.

`/koin` dan `/dadu` hanya untuk permainan, bukan sumber acak untuk keputusan sensitif.

Argumen tidak boleh dianggap sebagai kode shell. Jangan menambahkan `eval` atau eksekusi perintah ke router tanpa model keamanan.

## 🟣 Mengubah Registry Perintah

Tambahkan nama command pada `SlashCommands.COMMANDS` dan handler pada tabel mapping dalam `SlashCommands.match()`.

Buat handler dengan validasi argumen dan respons kesalahan yang jelas.

Tambahkan command ke tes yang mengiterasi seluruh 50 command; perbarui jumlah ekspektasi bila registry berubah.

Perbarui README, dokumen ini, serta `CHANGELOG.md` agar bantuan CLI dan dokumentasi sejalan.

Jalankan `pytest -q` dan `ruff check .` setelah perubahan.

## 🟣 01. /help

**Fungsi:** Tampilkan tabel seluruh perintah.

**Contoh:** `/help`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 02. /menu

**Fungsi:** Tampilkan menu ringkas perintah.

**Contoh:** `/menu`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 03. /status

**Fungsi:** Tampilkan status Hexora.

**Contoh:** `/status`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 04. /keluar

**Fungsi:** Tutup sesi interaktif.

**Contoh:** `/keluar`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 05. /hapus

**Fungsi:** Hapus riwayat percakapan aktif.

**Contoh:** `/hapus`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 06. /bersihkan

**Fungsi:** Bersihkan layar terminal.

**Contoh:** `/bersihkan`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 07. /waktu

**Fungsi:** Tampilkan waktu lokal.

**Contoh:** `/waktu`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 08. /tanggal

**Fungsi:** Tampilkan tanggal lokal.

**Contoh:** `/tanggal`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 09. /hari

**Fungsi:** Tampilkan nama hari.

**Contoh:** `/hari`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 10. /hitung

**Fungsi:** Hitung ekspresi: /hitung 12 * (4 + 3)

**Contoh:** `/hitung 12 * (4 + 3)`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 11. /konversi

**Fungsi:** Konversi panjang, massa, atau suhu.

**Contoh:** `/konversi 10 meter ke centimeter`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 12. /suhu

**Fungsi:** Konversi suhu: /suhu 100 celsius fahrenheit

**Contoh:** `/suhu 0 celsius fahrenheit`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 13. /jarak

**Fungsi:** Konversi jarak: /jarak 10 meter centimeter

**Contoh:** `/jarak 3 kilometer meter`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 14. /berat

**Fungsi:** Konversi berat: /berat 2 kilogram gram

**Contoh:** `/berat 2 kilogram gram`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 15. /matauang

**Fungsi:** Konversi mata uang dari tabel lokal.

**Contoh:** `/matauang 1 usd ke idr`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 16. /candaan

**Fungsi:** Tampilkan candaan lokal.

**Contoh:** `/candaan`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 17. /quote

**Fungsi:** Tampilkan kutipan motivasi.

**Contoh:** `/quote`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 18. /fakta

**Fungsi:** Tampilkan fakta acak.

**Contoh:** `/fakta`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 19. /cerita

**Fungsi:** Tampilkan cerita singkat.

**Contoh:** `/cerita`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 20. /pantun

**Fungsi:** Tampilkan pantun.

**Contoh:** `/pantun`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 21. /tebak

**Fungsi:** Mulai tebak kata.

**Contoh:** `/tebak nebula`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 22. /catatan

**Fungsi:** Simpan catatan: /catatan isi catatan

**Contoh:** `/catatan Ide proyek`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 23. /lihatcatatan

**Fungsi:** Tampilkan seluruh catatan.

**Contoh:** `/lihatcatatan`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 24. /hapuscatatan

**Fungsi:** Hapus catatan: /hapuscatatan 1

**Contoh:** `/hapuscatatan 1`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 25. /todo

**Fungsi:** Tampilkan daftar tugas.

**Contoh:** `/todo`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 26. /tambahtodo

**Fungsi:** Tambah tugas: /tambahtodo belajar

**Contoh:** `/tambahtodo Baca API`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 27. /selesaitodo

**Fungsi:** Selesaikan tugas: /selesaitodo 1

**Contoh:** `/selesaitodo 1`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 28. /password

**Fungsi:** Buat kata sandi aman.

**Contoh:** `/password`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 29. /acak

**Fungsi:** Angka acak: /acak 1 100

**Contoh:** `/acak 1 100`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 30. /koin

**Fungsi:** Lempar koin.

**Contoh:** `/koin`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 31. /dadu

**Fungsi:** Lempar dadu.

**Contoh:** `/dadu`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 32. /game

**Fungsi:** Tampilkan daftar permainan.

**Contoh:** `/game`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 33. /tebakangka

**Fungsi:** Mulai tebak angka.

**Contoh:** `/tebakangka 50`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 34. /suit

**Fungsi:** Suit: /suit batu

**Contoh:** `/suit batu`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 35. /kuis

**Fungsi:** Mulai atau lanjutkan kuis.

**Contoh:** `/kuis`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 36. /mood

**Fungsi:** Tampilkan emosi Hexora.

**Contoh:** `/mood`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 37. /profil

**Fungsi:** Tampilkan ingatan profil.

**Contoh:** `/profil`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 38. /ingat

**Fungsi:** Simpan ingatan: /ingat nama Raka

**Contoh:** `/ingat nama Nara`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 39. /lupa

**Fungsi:** Hapus satu ingatan profil.

**Contoh:** `/lupa nama`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 40. /warna

**Fungsi:** Tampilkan daftar warna.

**Contoh:** `/warna`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 41. /ungu

**Fungsi:** Tampilkan pesan bertema ungu.

**Contoh:** `/ungu`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 42. /luarangkasa

**Fungsi:** Tampilkan fakta luar angkasa.

**Contoh:** `/luarangkasa`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 43. /bintang

**Fungsi:** Tampilkan bintang acak.

**Contoh:** `/bintang`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 44. /motivasi

**Fungsi:** Tampilkan motivasi.

**Contoh:** `/motivasi`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 45. /semangat

**Fungsi:** Berikan dukungan semangat.

**Contoh:** `/semangat`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 46. /galau

**Fungsi:** Berikan dukungan saat galau.

**Contoh:** `/galau`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 47. /versi

**Fungsi:** Tampilkan versi Hexora.

**Contoh:** `/versi`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 48. /tentang

**Fungsi:** Tampilkan identitas Hexora.

**Contoh:** `/tentang`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 49. /pembuat

**Fungsi:** Tampilkan informasi pembuat.

**Contoh:** `/pembuat`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 50. /fitur

**Fungsi:** Tampilkan ringkasan fitur.

**Contoh:** `/fitur`

**Pemeriksaan:** pastikan respons tidak kosong dan sesuai jenis output perintah.

## 🟣 Contoh Command Berurutan

```text
/help
/waktu
/hitung 12 * 3
/candaan
/keluar
```

Contoh shell untuk memulai aplikasi dan memvalidasi katalog:

```bash
python main.py
python -m json.tool data/responses.json
```

## 🟣 Ringkasan

Gunakan `/help` sebagai sumber tabel di aplikasi. Dokumentasi ini menjelaskan sintaks dan batas perilaku yang perlu diketahui pengguna.
