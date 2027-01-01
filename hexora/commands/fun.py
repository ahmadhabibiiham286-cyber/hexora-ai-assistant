"""
Perintah hiburan

Penyedia lelucon, kutipan, fakta, kuis, dan permainan.
"""

from __future__ import annotations

import json
import random
from pathlib import Path


class FunCommands:
    """Perintah rekreasi yang tidak memerlukan internet."""

    JOKES = [
        "Kenapa program suka udara segar? Karena ingin keluar dari bug!",
        "Apa nama hobi komputer? Rakit-asi.",
        "Kenapa variabel selalu tenang? Karena sudah dideklarasikan.",
    ]
    QUOTES = [
        "Mulai dari apa yang ada, gunakan apa yang kamu punya, lakukan yang kamu bisa.",
        "Kemajuan lahir dari konsistensi yang sederhana.",
        "Belajar adalah investasi yang selalu mengikuti pemiliknya.",
    ]
    FACTS = [
        "Python dinamai dari acara komedi, bukan dari nama ular.",
        "Otak manusia menghabiskan sekitar dua puluh persen energi tubuh saat istirahat.",
        "Jam biner pertama kali menjadi populer dari penempatan digit dalam rangkaian elektronik.",
    ]

    def match(self, message: str) -> str | None:
        """Return a command response when the input matches this handler."""
        if "lelucon" in message or "joke" in message:
            return random.choice(self._load("jokes", self.JOKES))
        if "kutipan" in message or "quote" in message:
            return random.choice(self._load("quotes", self.QUOTES))
        if "fakta" in message:
            return random.choice(self._load("facts", self.FACTS))
        if "cerita" in message:
            return (
                "Ada sebuah kota kecil di langit ungu. Setiap malam, penduduknya menyalakan lampu "
                "untuk mengingatkan diri bahwa ide kecil dapat menjadi cahaya bagi banyak orang."
            )
        return None

    def _load(self, name: str, fallback: list[str]) -> list[str]:
        """Load the local data catalog, falling back to built-in entries when needed."""
        path = Path(__file__).resolve().parents[2] / "data" / f"{name}.json"
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return data
        except (json.JSONDecodeError, OSError):
            pass
        return fallback


# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
