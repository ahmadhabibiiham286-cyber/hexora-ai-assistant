"""
Memori Hexora

Penyimpanan percakapan lokal berbasis berkas dan struktur runtime.
"""

from __future__ import annotations

import json
from typing import Any

from config import CONFIG


class Memory:
    """Menyimpan pasangan pesan dalam sesi dan secara opsional ke berkas."""

    def __init__(self, limit: int = 100, persist: bool = True) -> None:
        self.limit = max(1, limit)
        self.persist = persist
        self.records: list[dict[str, str]] = []
        self.path = CONFIG.memory_directory / "memory.json"
        if persist:
            self._load()

    def remember(self, user_message: str, assistant_message: str) -> None:
        record = {"user": user_message, "assistant": assistant_message}
        self.records.append(record)
        if len(self.records) > self.limit:
            del self.records[: -self.limit]
        if self.persist:
            self._save()

    def recent(self, count: int = 5) -> list[dict[str, str]]:
        if count <= 0:
            return []
        return list(self.records[-count:])

    @property
    def size(self) -> int:
        return len(self.records)

    def clear(self) -> None:
        self.records.clear()
        if self.persist:
            self._save()

    def _load(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            return
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                self.records = data[-self.limit :]
        except (json.JSONDecodeError, OSError):
            self.records = []

    def _save(self) -> None:
        try:
            self.path.write_text(json.dumps(self.records, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError:
            return

    def export(self) -> dict[str, Any]:
        return {"limit": self.limit, "records": list(self.records)}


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
