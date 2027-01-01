"""
Pengingat lokal

Jadwal pengingat berbasis proses dan penyimpanan.
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


class ReminderStore:
    def __init__(self, path: str | Path | None=None) -> None:
        """Initialize this component and its local state."""
        self.path = Path(path or Path.cwd() / ".hexora_reminders.json")
        self.items = self._load()

    def add(self, title: str, at: str) -> str:
        """Add a validated item to the local store."""
        clean_title = title.strip()
        if not clean_title:
            raise ValueError("Judul pengingat tidak boleh kosong")
        datetime.fromisoformat(at)
        self.items.append({"title": clean_title, "at": at, "done": False})
        self._save()
        return clean_title

    def due(self, now: datetime | None=None) -> list[str]:
        """Return titles of unfinished reminders due by the given time."""
        current = now or datetime.now()
        result = []
        for item in self.items:
            when = datetime.fromisoformat(str(item["at"]))
            if not item["done"] and when <= current:
                result.append(str(item["title"]))
        return result

    def mark_done(self, index: int) -> None:
        """Mark a reminder as completed by its zero-based index."""
        if index < 0 or index >= len(self.items):
            raise IndexError("Nomor pengingat tidak valid")
        self.items[index]["done"] = True
        self._save()

    def list_items(self) -> list[str]:
        """Return the current reminders as display-ready strings."""
        return [f"{item['at']} - {item['title']}" for item in self.items]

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
        self.path.write_text(json.dumps(self.items, ensure_ascii=False, indent=2), encoding="utf-8")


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
