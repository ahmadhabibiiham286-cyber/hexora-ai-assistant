"""
test_chatbot

Pengujian perilaku terisolasi untuk Hexora.
"""

from __future__ import annotations

from hexora.core.chatbot import HexoraChatbot


def test_chatbot_greeting():
    answer = HexoraChatbot().respond("halo")
    assert answer


def test_chatbot_calculation():
    answer = HexoraChatbot().respond("hitung 7 + 5")
    assert "12" in answer


def test_chatbot_remembers_profile_per_session():
    bot = HexoraChatbot()
    bot.memory.profile.clear()
    assert "Raka" in bot.respond("nama saya Raka")
    assert "Raka" in bot.respond("nama saya siapa")


def test_chatbot_detects_user_emotion():
    bot = HexoraChatbot()
    answer = bot.respond("Aku lagi sedih banget")
    assert "sedih" in answer.lower() or "berat" in answer.lower()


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
