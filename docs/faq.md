# 🟣 FAQ Hexora

Jawaban untuk dua puluh pertanyaan umum, batas produk, penggunaan data, dan dukungan.

## 🟣 Pertanyaan Umum

Pertanyaan berikut menjelaskan batas perilaku yang paling sering disalahpahami. Untuk diagnosis error tertentu, lanjutkan ke `troubleshooting.md`.

| No. | Topik | Jawaban singkat |
| --- | --- | --- |
| 1 | Apakah Hexora memakai model AI cloud? | Tidak dalam fitur bawaan. |
| 2 | Apakah Hexora memerlukan API key? | Tidak. |
| 3 | Apakah perlu koneksi internet? | Runtime standar tidak memerlukan internet setelah source, Python, dan image opsional tersedia. |
| 4 | Versi Python apa yang didukung? | Metadata proyek mensyaratkan Python 3. |
| 5 | Apakah runtime memiliki dependency eksternal? | `requirements. |
| 6 | Di mana file profil disimpan? | Memory menggunakan direktori dari `HEXORA_MEMORY_DIR`, default `. |
| 7 | Apakah profil otomatis dikirim ke cloud? | Tidak ada pengiriman jaringan bawaan. |
| 8 | Bagaimana menghapus ingatan profil? | Gunakan `/lupa nama` untuk atribut tertentu. |
| 9 | Apa beda `/hapus` dan `/lupa`? | `/hapus` membersihkan riwayat records Memory; `/lupa` menghapus atribut profil. |
| 10 | Bagaimana melihat daftar perintah? | Ketik `/help` atau `/menu` ketika sesi berjalan. |
| 11 | Apakah command slash peka kapital? | Router menormalkan command ke huruf kecil. |
| 12 | Apakah `/matauang` memakai nilai pasar? | Tidak. |
| 13 | Apakah `/kuis` interaktif? | Implementasi saat ini memilih item lokal dan menampilkan pertanyaan, pilihan, serta jawaban. |
| 14 | Apakah `/password` menyimpan sandi? | Generator mengembalikan teks hasil dan tidak menyimpannya otomatis. |
| 15 | Bisakah candaan, fakta, atau quote diubah? | Bisa dengan mengedit file JSON yang sesuai. |
| 16 | Apakah Hexora mengerti semua slang? | Tidak. |
| 17 | Apakah deteksi emosi adalah diagnosis? | Bukan. |
| 18 | Bisakah dipakai dari program Python? | Bisa. |
| 19 | Apakah Docker wajib? | Tidak. |
| 20 | Bagaimana berkontribusi atau melapor kerentanan? | Kontribusi mengikuti `CONTRIBUTING. |

## 🟣 01. Apakah Hexora memakai model AI cloud?

Tidak dalam fitur bawaan. Respons dibuat oleh aturan lokal, kata kunci, dan data JSON. Hexora bukan LLM dan tidak boleh dianggap memiliki kemampuan generatif model besar.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 02. Apakah Hexora memerlukan API key?

Tidak. Tidak ada API key yang diminta untuk menjalankan aplikasi standar.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 03. Apakah perlu koneksi internet?

Runtime standar tidak memerlukan internet setelah source, Python, dan image opsional tersedia. Clone repository atau memasang paket dev dapat memerlukan jaringan.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 04. Versi Python apa yang didukung?

Metadata proyek mensyaratkan Python 3.10 atau lebih baru. Gunakan versi stabil yang tersedia pada platform Anda.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 05. Apakah runtime memiliki dependency eksternal?

`requirements.txt` tidak mendaftarkan paket runtime eksternal. Development tools ada pada `requirements-dev.txt`.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 06. Di mana file profil disimpan?

Memory menggunakan direktori dari `HEXORA_MEMORY_DIR`, default `.hexora_memory`, dengan file profile JSON. Jalur aktual dapat diubah lewat environment.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 07. Apakah profil otomatis dikirim ke cloud?

Tidak ada pengiriman jaringan bawaan. Tetap lindungi berkas lokal, backup, dan akses komputer.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 08. Bagaimana menghapus ingatan profil?

Gunakan `/lupa nama` untuk atribut tertentu. Perintah penghapusan profil menyeluruh tersedia melalui `/lupa profil` atau permintaan lupa yang sesuai.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 09. Apa beda `/hapus` dan `/lupa`?

`/hapus` membersihkan riwayat records Memory; `/lupa` menghapus atribut profil. Catatan dan todo memiliki file terpisah.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 10. Bagaimana melihat daftar perintah?

Ketik `/help` atau `/menu` ketika sesi berjalan. Daftar rinci ada di `daftar_perintah.md`.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 11. Apakah command slash peka kapital?

Router menormalkan command ke huruf kecil. Format argumen tertentu dapat pula dinormalisasi, jadi gunakan sintaks contoh.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 12. Apakah `/matauang` memakai nilai pasar?

Tidak. Nilainya statis untuk demonstrasi offline, tidak memiliki timestamp feed, dan tidak cocok untuk pembayaran atau keputusan investasi.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 13. Apakah `/kuis` interaktif?

Implementasi saat ini memilih item lokal dan menampilkan pertanyaan, pilihan, serta jawaban. Itu bukan sesi tanya-jawab multi-turn.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 14. Apakah `/password` menyimpan sandi?

Generator mengembalikan teks hasil dan tidak menyimpannya otomatis. Simpan secara aman menggunakan password manager.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 15. Bisakah candaan, fakta, atau quote diubah?

Bisa dengan mengedit file JSON yang sesuai. Pertahankan skema array dan encoding UTF-8 lalu jalankan `pytest tests/test_data.py -q`.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 16. Apakah Hexora mengerti semua slang?

Tidak. Slang dikenal melalui kamus lokal dan cakupannya terbatas. Tambahkan kata yang relevan dengan tes bila ingin memperluasnya.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 17. Apakah deteksi emosi adalah diagnosis?

Bukan. Deteksi berbasis kata untuk memilih respons percakapan ringan dan dapat salah memahami sarkasme atau konteks.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 18. Bisakah dipakai dari program Python?

Bisa. Import `HexoraChatbot` dari `hexora.core.chatbot` atau gunakan feature secara langsung.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 19. Apakah Docker wajib?

Tidak. Docker hanya salah satu metode isolasi; Python langsung sudah cukup.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 20. Bagaimana berkontribusi atau melapor kerentanan?

Kontribusi mengikuti `CONTRIBUTING.md`; masalah keamanan dilaporkan melalui prosedur privat pada `SECURITY.md`.

Bila masalah terkait implementasi, jalankan tes yang relevan dari repository dan sertakan versi Python serta langkah reproduksi tanpa membagikan data pribadi.

## 🟣 Catatan Perintah dan Data

Perintah yang mengubah data lokal sebaiknya dicoba dengan informasi sintetis terlebih dahulu.

Baca dokumentasi command karena beberapa aksi menyimpan JSON pada working directory.

Backup file sebelum menghapus, mengedit skema, atau memindahkan repository.

Kurs mata uang, fakta, dan konten motivasi harus diperlakukan sesuai batasnya masing-masing.

## 🟣 Sumber Informasi Lanjutan

| Kebutuhan | Dokumen |
| --- | --- |
| Setup lintas platform | [cara_install.md](cara_install.md) |
| Pola interaksi | [cara_pakai.md](cara_pakai.md) |
| Sintaks command | [daftar_perintah.md](daftar_perintah.md) |
| Struktur source | [arsitektur.md](arsitektur.md) |
| Kelas importable | [api.md](api.md) |
| Rencana proyek | [roadmap.md](roadmap.md) |
| Error operasional | [troubleshooting.md](troubleshooting.md) |

## 🟣 Contoh Memulai Diagnosis

```bash
python --version
python -m json.tool data/responses.json
pytest -q
```

Jalankan perintah yang relevan saja. Untuk masalah dokumentasi atau setup, mulai dari [panduan instalasi](cara_install.md) dan [troubleshooting](troubleshooting.md).

```python
from hexora.core.chatbot import HexoraChatbot

bot = HexoraChatbot()
print(bot.respond("/help"))
```

## 🟣 Ringkasan

Jika jawaban di sini tidak menyelesaikan masalah, buat laporan dengan detail lingkungan yang aman dan langkah reproduksi yang dapat diulang.
