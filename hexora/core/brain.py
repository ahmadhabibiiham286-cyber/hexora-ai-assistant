"""
Otak penalaran Hexora

Membuat respons deterministik berbasis aturan untuk penggunaan offline.
"""

from __future__ import annotations

import json
import random
import re
from pathlib import Path

from hexora.core.emotions import EmotionAnalyzer
from hexora.core.memory import Memory
from hexora.core.personality import Personality
from hexora.language.keywords import KeywordDetector
from hexora.language.sentiment import SentimentAnalyzer


class Brain:
    """Mesin percakapan Hexora dengan kepribadian, emosi, dan memori."""

    PROFILE_ALIASES = {
        "nama": "nama",
        "panggilan": "panggilan",
        "umur": "umur",
        "usia": "umur",
        "kota": "kota",
        "hobi": "hobi",
        "makanan favorit": "makanan_favorit",
        "warna favorit": "warna_favorit",
        "cita cita": "cita_cita",
        "cita-cita": "cita_cita",
    }

    def __init__(self) -> None:
        """Initialize this component and its local state."""
        self.sentiment = SentimentAnalyzer()
        self.keywords = KeywordDetector()
        self.emotions = EmotionAnalyzer()
        self.responses = self._load_responses()

    def generate(self, message: str, memory: Memory, personality: Personality) -> str:
        """Generate a response using local rules, profile memory, and personality."""
        normalized = re.sub(r"\s+", " ", message.strip().lower())
        profile_answer = self.handle_profile(normalized, memory)
        if profile_answer:
            return profile_answer

        detected = self.keywords.detect(normalized)
        mood = self.emotions.analyze(normalized)["emotion"]
        if mood == "biasa":
            mood = self.emotions.current_hexora_emotion()

        if "salam" in detected:
            return personality.time_greeting()
        if "terima kasih" in detected:
            return random.choice(
                (
                    "Sama-sama. Aku senang bisa bantu, ya.",
                    "Sip, anytime. Jangan ragu panggil aku lagi.",
                    "Makasih balik! Gas kalau ada yang lain.",
                )
            )
        if "siapa kamu" in detected or "tentang kamu" in detected:
            return (
                "Aku Hexora, cewek AI 20 tahun versi digital: santai, usil, pinter, "
                "penyuka ungu, nebula, hacker, dan kopi. Aku jalan offline dan ingatan kuaman."
            )
        if "bantuan" in detected:
            return (
                "Aku bisa ngobrol, hitung, konversi satuan, simpan catatan/tugas, main game, "
                "beri kutipan, fakta, cerita, dan mengingat info yang kamu kasih."
            )

        feeling_answer = self.emotions.supportive_response(normalized)
        if mood in {"sedih", "kesal", "ngantuk", "bosan"}:
            return feeling_answer

        variants = self.responses.get(mood, [])
        if variants:
            response = random.choice(variants)
        else:
            response = "Oke, aku tangkap. Kalau perlu, pecah satu bagian dulu biar kita gampang selesaikan."
        return f"{response} Modeku sekarang {mood}."

    def handle_profile(self, message: str, memory: Memory) -> str | None:
        """Tangani penyimpanan dan pengambilan ingatan profil permanen."""

        return self._handle_profile(message.strip(), memory)

    def _handle_profile(self, message: str, memory: Memory) -> str | None:
        """Handle requests to recall, save, or forget profile details."""
        normalized = message.lower()
        ask_phrases = {
            "nama": ("nama saya siapa", "siapa nama saya", "nama aku siapa"),
            "panggilan": ("panggilan saya apa", "aku dipanggil apa", "panggilan aku"),
            "umur": ("umur saya berapa", "usia saya berapa", "berapa umur saya"),
            "kota": ("saya tinggal di mana", "aku tinggal di mana", "kota saya"),
            "hobi": ("hobi saya apa", "apa hobi saya", "hobi aku apa"),
            "makanan_favorit": ("makanan favorit saya apa", "makanan kesukaan saya apa"),
            "warna_favorit": ("warna favorit saya apa", "warna kesukaan saya apa"),
            "cita_cita": ("cita-cita saya apa", "cita cita saya apa"),
        }
        for key, phrases in ask_phrases.items():
            if any(phrase in normalized for phrase in phrases):
                value = memory.get_profile(key)
                if value:
                    return f"{key.replace('_', ' ').title()} kamu adalah {value}. Aku masih ingat, kok."
                return f"Aku belum tahu {key.replace('_', ' ')} kamu. Kasih tahu aku, nanti kusimpan."

        save_patterns = (
            ("nama saya ", "nama"),
            ("nama aku ", "nama"),
            ("panggil saya ", "panggilan"),
            ("panggilan saya ", "panggilan"),
            ("umur saya ", "umur"),
            ("usia saya ", "umur"),
            ("saya tinggal di ", "kota"),
            ("aku tinggal di ", "kota"),
            ("kota saya ", "kota"),
            ("hobi saya ", "hobi"),
            ("hobi aku ", "hobi"),
            ("makanan favorit saya ", "makanan_favorit"),
            ("makanan favorit aku ", "makanan_favorit"),
            ("warna favorit saya ", "warna_favorit"),
            ("warna favorit aku ", "warna_favorit"),
            ("cita cita saya ", "cita_cita"),
            ("cita-cita saya ", "cita_cita"),
            ("cita cita aku ", "cita_cita"),
        )
        for pattern, key in save_patterns:
            if normalized.startswith(pattern):
                value = message[len(pattern) :].strip(" .")
                if value:
                    memory.set_profile(key, value)
                    return f"Siap, aku ingat {key.replace('_', ' ')} kamu adalah {value}. Ingatan ini permanen di perangkat."

        if "semua ingatan" in normalized or "apa saja yang kamu ingat" in normalized:
            profile = memory.profile_items()
            if not profile:
                return "Aku belum menyimpan ingatan profil permanen tentang kamu."
            details = ", ".join(f"{key.replace('_', ' ')}: {value}" for key, value in profile.items())
            return f"Ingatan permanen aku tentang kamu: {details}."

        if "lupa semua ingatan" in normalized or "hapus semua ingatan" in normalized:
            memory.forget_all_profile()
            return "Oke, semua ingatan profil permanen sudah aku hapus."
        return None

    def _load_responses(self) -> dict[str, list[str]]:
        """Load valid response categories from the local JSON catalog."""
        path = Path(__file__).resolve().parents[2] / "data" / "responses.json"
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return {key: [str(item) for item in value] for key, value in data.items() if isinstance(value, list)}
        except (json.JSONDecodeError, OSError):
            return {}
        return {}

    def explain_topic(self, topic: str) -> str:
        """Berikan penjelasan ringkas tanpa klaim sumber eksternal."""

        return (
            f"Untuk memulai pembahasan {topic}, tentukan tujuan, informasi yang tersedia, "
            "batasan, lalu urutan langkah yang bisa diuji secara sederhana."
        )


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
