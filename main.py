"""
Titik masuk Hexora

CLI Hexora yang sepenuhnya berjalan secara lokal.
"""

from __future__ import annotations

import sys

from config import describe_environment, ensure_directories
from hexora.core.chatbot import HexoraChatbot
from hexora.ui.banner import print_banner
from hexora.ui.colors import cyan, dim, green, red, reset
from hexora.ui.typing import loading_animation, type_text


def main(argv: list[str] | None = None) -> int:
    """Jalankan mode interaktif atau satu perintah Hexora."""

    arguments = list(sys.argv[1:] if argv is None else argv)
    ensure_directories()

    if "--version" in arguments:
        print("Hexora AI 1.0.0")
        return 0

    if "--help" in arguments:
        print_help()
        return 0

    if "--info" in arguments:
        for key, value in describe_environment().items():
            print(f"{key}: {value}")
        return 0

    print_banner()
    assistant = HexoraChatbot()

    if arguments:
        response = assistant.respond(" ".join(arguments))
        loading_animation("Hexora berpikir")
        type_text(green("Hexora:") + reset() + " " + response, delay=0.006)
        return 0

    print(cyan("Ketik 'bantuan' untuk melihat perintah atau 'keluar' untuk berhenti.") + reset())
    while True:
        try:
            user_input = input(cyan("Anda > ") + reset()).strip()
        except (EOFError, KeyboardInterrupt):
            print("\n" + dim("Sesi ditutup.") + reset())
            return 0

        if not user_input:
            continue

        if user_input.lower().strip() in {"keluar", "exit", "quit", "/keluar"}:
            print(green("Hexora: Sampai jumpa. Tetap produktif!") + reset())
            return 0

        try:
            loading_animation("Hexora menjawab", duration=0.35)
            answer = assistant.respond(user_input)
            type_text(green("Hexora:") + reset() + " " + answer, delay=0.008)
        except Exception as error:
            print(red("Hexora mengalami gangguan lokal:") + reset(), str(error))


def print_help() -> None:
    """Tampilkan bantuan penggunaan CLI."""

    print("Hexora AI 1.0.0")
    print("Penggunaan:")
    print("  python main.py                 Mode percakapan interaktif")
    print("  python main.py 'halo Hexora'   Jawab satu pesan")
    print("  python main.py --help          Tampilkan bantuan")
    print("  python main.py --version       Tampilkan versi")
    print("  python main.py --info          Tampilkan konfigurasi")


if __name__ == "__main__":
    raise SystemExit(main())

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
