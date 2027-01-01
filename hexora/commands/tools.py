"""
Perintah alat

Router untuk kalkulator, konverter, catatan, dan tugas.
"""

from __future__ import annotations

from features.calculator import Calculator
from features.converter import Converter
from features.notes import NoteStore
from features.todo import TodoStore


class ToolCommands:
    """Menangani perintah yang memanggil fitur utilitas."""

    def __init__(self) -> None:
        """Initialize this component and its local state."""
        self.calculator = Calculator()
        self.converter = Converter()
        self.notes = NoteStore()
        self.todos = TodoStore()

    def match(self, message: str) -> str | None:
        """Return a command response when the input matches this handler."""
        if message.startswith("hitung "):
            expression = message[len("hitung ") :].strip()
            return self._calculate(expression)

        if message.startswith("konversi "):
            return self._convert(message)

        if message.startswith("catatan simpan "):
            content = message[len("catatan simpan ") :].strip()
            if not content:
                return "Isi catatan tidak boleh kosong."
            return f"Catatan tersimpan: {self.notes.add(content)}"

        if message == "catatan baca":
            items = self.notes.list_notes()
            return "Belum ada catatan." if not items else "Catatan: " + " | ".join(items)

        if message.startswith("todo tambah "):
            title = message[len("todo tambah ") :].strip()
            if not title:
                return "Nama tugas tidak boleh kosong."
            return f"Tugas ditambahkan: {self.todos.add(title)}"

        if message == "todo daftar":
            items = self.todos.list_items()
            return "Belum ada tugas." if not items else "Tugas: " + " | ".join(items)

        return None

    def _calculate(self, expression: str) -> str:
        """Handle the calculate operation for this component."""
        try:
            return f"Hasil: {self.calculator.evaluate(expression)}"
        except (ValueError, SyntaxError, ZeroDivisionError):
            return "Ekspresi tidak valid. Contoh: hitung 12 * (4 + 3)"

    def _convert(self, message: str) -> str:
        """Handle the convert operation for this component."""
        parts = message.split()
        if len(parts) < 5:
            return "Format: konversi 10 meter ke centimeter"
        try:
            value = float(parts[1])
            source = parts[2]
            target = parts[4]
            result = self.converter.convert(value, source, target)
            return f"Hasil: {result:g} {target}"
        except (ValueError, KeyError):
            return "Satuan tidak dikenali atau format konversi salah."


# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Router utilitas memanggil modul fitur secara terpisah agar mudah diuji.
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
