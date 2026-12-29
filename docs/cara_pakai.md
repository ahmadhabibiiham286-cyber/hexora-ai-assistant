# Cara Pakai

Jalankan mode interaktif.

```bash
python main.py
```

Masukkan perintah dari keyboard. Tekan Ctrl+C atau ketik keluar untuk menghentikan program.

Kirim satu pesan langsung.

```bash
python main.py "hitung 12 + 8"
```

Gunakan modul Python dari kode sendiri.

```python
from hexora.core.chatbot import HexoraChatbot

bot = HexoraChatbot()
print(bot.respond("fakta"))
```
