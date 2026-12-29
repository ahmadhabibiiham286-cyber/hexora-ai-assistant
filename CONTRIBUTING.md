# Panduan Berkontribusi

Terima kasih atas minat Anda untuk membantu Hexora berkembang.

## Cara Memulai

1. Fork repository dan buat cabang baru.
2. Pasang lingkungan pengembangan.
3. Jalankan pengujian sebelum mengubah kode.
4. Terapkan perubahan yang kecil dan terfokus.
5. Tambahkan atau perbarui pengujian.
6. Perbarui dokumentasi yang terdampak.
7. Buat pull request dengan ringkasan jelas.

## Lingkungan Pengembangan

Gunakan Python 3.10 atau lebih baru. Buat virtual environment agar dependensi terisolasi.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
pytest -q
ruff check .
```

## Pedoman Kode

Gunakan nama deskriptif, hindari kode yang melakukan banyak tanggung jawab, dan tulis tipe data bila membantu pembaca. Semua fungsi inti harus dapat dijalankan tanpa internet. Jangan menambahkan kunci API sebagai syarat fitur baru.

## Pelaporan Bug

Gunakan template bug report dan sertakan versi Python, sistem operasi, langkah reproduksi, hasil yang diharapkan, dan hasil aktual.

## Usulan Fitur

Jelaskan masalah yang ingin diselesaikan, alasan perubahan diperlukan, alternatif yang telah dipertimbangkan, dan dampak terhadap kompatibilitas.

## Review

Setiap pull request harus memiliki deskripsi yang dapat dipahami, perubahan dokumen yang relevan, dan pengujian yang lulus.
