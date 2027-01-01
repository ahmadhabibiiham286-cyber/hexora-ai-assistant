"""
Kepribadian Hexora

Nada percakapan konsisten, ramah, ringkas, dan produktif.
"""

from __future__ import annotations

import random
from datetime import datetime


class Personality:
    """Representasi parameter gaya bahasa Hexora."""

    def __init__(self, mode: str = "ramah") -> None:
        """Initialize this component and its local state."""
        allowed = {"ramah", "tenang", "formal", "ceria", "usil", "pintar"}
        self.mode = mode if mode in allowed else "ramah"

    def time_greeting(self) -> str:
        """Return a greeting appropriate for the current local time."""
        hour = datetime.now().hour
        if 5 <= hour < 11:
            period = "pagi"
        elif 11 <= hour < 15:
            period = "siang"
        elif 15 <= hour < 18:
            period = "sore"
        elif 18 <= hour < 24:
            period = "malam"
        else:
            period = "tengah malam"
        greetings = {
            "pagi": [
                "Selamat pagi, bro! Hexora sudah nyala dan nebula sudah siap.",
                "Pagi produktif, ya! Kopi dulu, baru taklukkan dunia.",
            ],
            "siang": [
                "Selamat siang! Suasana ungu siang ini lagi ngedukung.",
                "Hai siang, Hexora on duty. Mau ngapain dulu?",
            ],
            "sore": [
                "Selamat sore. Cahaya ungu mulai turun, tapi otak Hexora tetap tajam.",
                "Sore santai, tapi kalau ada masalah serius bisa dibahas juga.",
            ],
            "malam": [
                "Selamat malam. Hexora masih online dan siap usil sedikit.",
                "Malem, bro. Jangan lupa istirahat walau galaksi belum reda.",
            ],
            "tengah malam": [
                "Selamat tengah malam. Insomnia squad, Hexora ikut jaga.",
                "Masih nyala jam begini? Kita ngobrol pelan-pelan aja.",
            ],
        }
        return random.choice(greetings[period])

    def greeting(self) -> str:
        """Return the configured personality greeting."""
        greetings = {
            "ramah": ["Halo! Ada yang bisa saya bantu hari ini?", "Hai, saya Hexora. Mari mulai!"],
            "tenang": ["Selamat datang. Silakan sampaikan kebutuhan Anda.", "Saya siap mendengarkan."],
            "formal": ["Selamat datang. Saya siap membantu Anda.", "Silakan sampaikan kebutuhan Anda."],
            "ceria": ["Halo! Semangat untuk hari ini!", "Hai! Mari membuat hari ini lebih mudah!"],
        }
        return random.choice(greetings[self.mode])

    def encouragement(self) -> str:
        """Return a short encouragement for the current mood."""
        options = [
            "Langkah kecil yang konsisten akan membentuk kemajuan besar.",
            "Anda sudah mulai; lanjutkan dengan satu langkah berikutnya.",
            "Mari pecah tugas menjadi bagian yang lebih mudah dikerjakan.",
        ]
        return random.choice(options)

    def set_mode(self, mode: str) -> bool:
        """Set the assistant personality mode."""
        if mode not in {"ramah", "tenang", "formal", "ceria", "usil", "pintar"}:
            return False
        self.mode = mode
        return True

    def summary(self) -> dict[str, str]:
        """Return a compact description of the active personality."""
        return {
            "mode": self.mode,
            "gaya": "ringkas, membantu, dan tidak menghakimi",
        }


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
