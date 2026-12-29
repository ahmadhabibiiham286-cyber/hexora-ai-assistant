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
        self.profile_path = CONFIG.memory_directory / "profile.json"
        self.profile: dict[str, str] = self._load_profile()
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

    def set_profile(self, key: str, value: str) -> None:
        """Simpan satu data identitas pengguna secara permanen."""

        clean_key = key.strip().lower()
        clean_value = value.strip()
        if not clean_key or not clean_value:
            raise ValueError("Nama dan nilai ingatan tidak boleh kosong")
        self.profile[clean_key] = clean_value
        self._save_profile()

    def get_profile(self, key: str) -> str | None:
        """Ambil satu data identitas pengguna jika sudah disimpan."""

        return self.profile.get(key.strip().lower())

    def profile_items(self) -> dict[str, str]:
        """Kembalikan salinan data identitas permanen."""

        return dict(self.profile)

    def forget_profile(self, key: str) -> bool:
        """Hapus satu data permanen pengguna."""

        clean_key = key.strip().lower()
        if clean_key not in self.profile:
            return False
        del self.profile[clean_key]
        self._save_profile()
        return True

    def forget_all_profile(self) -> None:
        """Hapus seluruh profil permanen pengguna."""

        self.profile.clear()
        self._save_profile()

    def _load_profile(self) -> dict[str, str]:
        if not self.persist:
            return {}
        self.profile_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.profile_path.exists():
            return {}
        try:
            data = json.loads(self.profile_path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                return {}
            return {str(key).lower(): str(value) for key, value in data.items()}
        except (json.JSONDecodeError, OSError):
            return {}

    def _save_profile(self) -> None:
        if not self.persist:
            return
        try:
            self.profile_path.write_text(
                json.dumps(self.profile, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
        except OSError:
            return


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
