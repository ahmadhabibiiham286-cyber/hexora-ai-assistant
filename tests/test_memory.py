"""
test_memory

Pengujian perilaku terisolasi untuk Hexora.
"""

from __future__ import annotations

from hexora.core.memory import Memory


def test_memory_remembers_recent(tmp_path, monkeypatch):
    memory = Memory(limit=2, persist=False)
    memory.remember("halo", "hai")
    assert memory.recent(1)[0]["user"] == "halo"


def test_profile_memory():
    memory = Memory(persist=False)
    memory.set_profile("nama", "Raka")
    memory.set_profile("hobi", "ngoding")
    assert memory.get_profile("nama") == "Raka"
    assert memory.profile_items()["hobi"] == "ngoding"
    assert memory.forget_profile("nama")
    assert memory.get_profile("nama") is None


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
# Pengujian ini dibuat deterministik dan tidak bergantung pada waktu.
# Pengujian tidak memerlukan kunci API atau koneksi internet.
# Tambahan kasus uji harus menargetkan satu perilaku yang jelas.
