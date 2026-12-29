# Pemecahan Masalah

## Python Tidak Ditemukan

Pastikan Python terpasang dan tersedia pada PATH. Jalankan `python --version` atau `py --version`.

## ModuleNotFoundError

Aktifkan virtual environment dan jalankan instalasi ulang.

```bash
python -m pip install -r requirements.txt
```

## Warna Tidak Tampak

Gunakan terminal yang mendukung ANSI. Fitur tetap dapat digunakan bila warna tidak ditampilkan.

## Catatan atau Memori Tidak Tersimpan

Periksa izin direktori, jalur data, dan variabel lingkungan pada `.env`.

## Tes Gagal

Jalankan satu modul pengujian untuk mendapatkan pesan ringkas.

```bash
pytest tests/test_calculator.py -q
```

## Port atau Docker Bermasalah

Pastikan Docker daemon aktif dan terminal mendukung mode interaktif.
