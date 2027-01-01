"""
Daftar tugas

Pengelolaan tugas dengan status selesai dan penyimpanan lokal.
"""

from __future__ import annotations

import json
from pathlib import Path


class TodoStore:
    """Daftar tugas lokal yang mendukung penambahan dan penyelesaian."""

    def __init__(self, path: str | Path | None = None) -> None:
        """Initialize this component and its local state."""
        self.path = Path(path or Path.cwd() / ".hexora_todo.json")
        self.items: list[dict[str, object]] = self._load()

    def add(self, title: str) -> str:
        """Add a validated item to the local store."""
        clean = title.strip()
        if not clean:
            raise ValueError("Judul tugas tidak boleh kosong")
        self.items.append({"title": clean, "done": False})
        self._save()
        return clean

    def complete(self, index: int) -> str:
        """Mark a task complete by its zero-based index."""
        if index < 0 or index >= len(self.items):
            raise IndexError("Nomor tugas tidak valid")
        self.items[index]["done"] = True
        self._save()
        return str(self.items[index]["title"])

    def list_items(self) -> list[str]:
        """Return the current reminders as display-ready strings."""
        return [("[x] " if bool(item["done"]) else "[ ] ") + str(item["title"]) for item in self.items]

    def remove(self, index: int) -> str:
        """Remove an item by its zero-based index."""
        if index < 0 or index >= len(self.items):
            raise IndexError("Nomor tugas tidak valid")
        removed = str(self.items.pop(index)["title"])
        self._save()
        return removed

    def _load(self) -> list[dict[str, object]]:
        """Load the local data catalog, falling back to built-in entries when needed."""
        if not self.path.exists():
            return []
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def _save(self) -> None:
        """Persist the current state to its local JSON file."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.items, ensure_ascii=False, indent=2), encoding="utf-8")


# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Modul ini menggunakan data dan pustaka bawaan Python.
# Tidak ada panggilan jaringan pada jalur operasi standar.
# Fungsi dapat diuji secara terpisah tanpa proses latar belakang.
# Penyimpanan tugas dapat dipindahkan dengan mengganti lokasi berkas konstruktor.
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
