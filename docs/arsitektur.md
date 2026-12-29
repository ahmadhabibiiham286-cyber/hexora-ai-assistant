# Arsitektur Hexora

## Lapisan

Lapisan masuk menerima teks dari terminal. Lapisan sesi mencatat pesan. Lapisan routing mengarahkan perintah ke modul. Lapisan otak membuat respons aturan lokal. Lapisan memori menyimpan konteks. Lapisan UI menampilkan hasil.

## Batas Modul

Modul inti tidak menampilkan terminal secara langsung. Modul perintah dapat memanggil fitur. Modul UI tidak mengakses penyimpanan data. Modul fitur harus dapat diuji secara terpisah.

## Alur Pesan

Pengguna memasukkan pesan. `main.py` meneruskan pesan ke chatbot. Chatbot mencatat sesi dan mencoba routing perintah. Jika tidak ada perintah, otak menganalisis sentimen dan kata kunci. Respons disimpan pada memori dan dikembalikan ke terminal.
