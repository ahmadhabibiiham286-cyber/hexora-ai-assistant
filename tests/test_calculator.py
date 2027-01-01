"""
test_calculator

Pengujian perilaku terisolasi untuk Hexora.
"""

from __future__ import annotations

import pytest

from features.calculator import Calculator


def test_calculator_basic() -> None:
    """Verify arithmetic expressions evaluate correctly."""
    assert Calculator().evaluate("12 * (4 + 3)") == 84


def test_calculator_rejects_names() -> None:
    """Verify arbitrary Python names are rejected by the calculator."""
    with pytest.raises(ValueError):
        Calculator().evaluate("__import__('os')")


# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
