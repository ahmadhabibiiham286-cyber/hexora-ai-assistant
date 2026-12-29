"""
Konfigurasi Hexora

Konfigurasi terpusat untuk mode CLI dan data aplikasi.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
HEXORA_DIR = BASE_DIR / "hexora"


@dataclass(frozen=True)
class HexoraConfig:
    """Nilai konfigurasi yang dapat digunakan lintas modul."""

    app_name: str = "Hexora AI"
    version: str = "1.0.0"
    data_directory: Path = DATA_DIR
    memory_directory: Path = BASE_DIR / ".hexora_memory"
    language: str = "id-ID"
    timezone: str = "Asia/Jakarta"
    debug: bool = False


DEFAULT_CONFIG = HexoraConfig()


def get_config() -> HexoraConfig:
    """Bangun konfigurasi dari environment tanpa layanan eksternal."""

    debug_value = os.getenv("HEXORA_DEBUG", "0").lower()
    return HexoraConfig(
        app_name=os.getenv("HEXORA_APP_NAME", DEFAULT_CONFIG.app_name),
        version=os.getenv("HEXORA_VERSION", DEFAULT_CONFIG.version),
        data_directory=Path(os.getenv("HEXORA_DATA_DIR", str(DATA_DIR))),
        memory_directory=Path(os.getenv("HEXORA_MEMORY_DIR", str(DEFAULT_CONFIG.memory_directory))),
        language=os.getenv("HEXORA_LANGUAGE", DEFAULT_CONFIG.language),
        timezone=os.getenv("HEXORA_TIMEZONE", DEFAULT_CONFIG.timezone),
        debug=debug_value in {"1", "true", "yes", "on"},
    )


CONFIG = get_config()


def ensure_directories(config: HexoraConfig | None = None) -> list[Path]:
    """Pastikan direktori runtime tersedia dan kembalikan daftar proses."""

    active = config or CONFIG
    directories = [active.data_directory, active.memory_directory]
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
    return directories


def describe_environment() -> dict[str, str | bool]:
    """Kembalikan ringkasan konfigurasi yang aman untuk ditampilkan."""

    return {
        "nama_aplikasi": CONFIG.app_name,
        "versi": CONFIG.version,
        "bahasa": CONFIG.language,
        "zona_waktu": CONFIG.timezone,
        "mode_debug": CONFIG.debug,
    }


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
