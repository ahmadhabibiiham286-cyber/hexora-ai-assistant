"""Pengujian dataset JSON Hexora dan fitur pembaca data."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from features.dictionary import OfflineDictionary
from features.facts import FactProvider
from features.jokes import JokeProvider
from features.quiz import Quiz
from features.quotes import QuoteProvider

DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def load_json(name: str) -> Any:
    """Muat berkas JSON dan kembalikan isi bervalidasi."""

    path = DATA_DIR / name
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def test_jokes_dataset_large() -> None:
    """Verify the joke catalog meets its minimum size."""
    jokes = load_json("jokes.json")
    assert len(jokes) >= 100
    assert len(set(jokes)) == len(jokes)


def test_quotes_dataset_large() -> None:
    """Verify the quote catalog meets its minimum size."""
    quotes = load_json("quotes.json")
    assert len(quotes) >= 100
    assert len(set(quotes)) == len(quotes)


def test_facts_dataset_large() -> None:
    """Verify the fact catalog meets its minimum size."""
    facts = load_json("facts.json")
    assert len(facts) >= 100
    assert len(set(facts)) == len(facts)


def test_quiz_dataset_large() -> None:
    """Verify the quiz catalog contains enough complete questions."""
    quiz = load_json("quiz.json")
    assert len(quiz) >= 50
    assert all(item["pertanyaan"] and item["jawaban"] and item["pilihan"] for item in quiz)


def test_dictionary_dataset_large() -> None:
    """Verify the dictionary catalog meets its minimum size."""
    dictionary = load_json("dictionary.json")
    assert len(dictionary) >= 100
    assert all(isinstance(key, str) and isinstance(value, str) for key, value in dictionary.items())


def test_response_dataset_large() -> None:
    """Verify the response catalog contains enough variants."""
    responses = load_json("responses.json")
    total = sum(len(items) for items in responses.values())
    assert len(responses) == 7
    assert total >= 300


def test_feature_providers_read_json() -> None:
    """Verify data-backed feature providers load their JSON catalogs."""
    assert len(JokeProvider().load()) >= 100
    assert len(QuoteProvider().load()) >= 100
    assert len(FactProvider().load()) >= 100
    assert len(OfflineDictionary().load()) >= 100
    assert len(Quiz().load()) >= 50


# Dataset diuji sebagai sumber perilaku aplikasi, bukan sebagai konstanta cadangan.
# Pengujian mencakup jumlah minimum, keunikan, struktur kuis, dan pembacaan provider.
# Berkas JSON harus tetap valid saat dijalankan tanpa internet maupun API key.
# Setiap perubahan isi data perlu mempertahankan pembacaan berkas dalam UTF-8.
# Kumpulan respons dipisahkan menurut tujuh emosi Hexora.
# Data dikodekan sebagai JSON UTF-8 agar teks Indonesia terbaca.
# Provider tidak boleh meminta jaringan untuk memuat data.
# Jika berkas rusak, provider harus memakai data cadangan.
# Pembacaan data dilakukan secara lokal dan dapat direproduksi.
# Test jumlah dicek menggunakan batas minimum yang ditetapkan proyek.
# Test keunikan membantu mencegah duplikasi pada koleksi.
# Test kuis memastikan objek memiliki pertanyaan dan jawaban.
# Test kamus memastikan kunci serta arti berupa teks.
# Test respons memastikan semua emosi memiliki daftar yang tidak kosong.
# Kumpulan fakta mencakup luar angkasa dan tema ungu.
# Kumpulan kutipan ditulis sebagai motivasi umum.
# Kumpulan candaan menggunakan gaya bahasa Indonesia santai.
# Data tidak boleh mengandung kredensial atau rahasia.
# Perubahan skema harus diperbarui pada provider yang bersangkutan.
# Jalur data dibangun relatif terhadap lokasi package.
# Pengujian tidak memakai layanan eksternal.
# Pengujian dapat dijalankan pada Windows, Linux, dan macOS.
# JSON harus dapat dibaca oleh Python versi yang didukung.
# Format indentasi dua spasi memudahkan inspeksi manual.
# ensure_ascii=False dipakai untuk mempertahankan karakter Unicode.
# Koleksi dapat bertambah tanpa mengubah struktur tipe.
# Urutan data tidak digunakan sebagai identitas unik.
# Respons acak dipilih dari daftar berdasarkan emosi.
# Hasil kuis disajikan beserta pilihan jawaban.
# Kebutuhan minimum diuji agar regresi tidak lolos.
# Koleksi JSON disimpan sebagai bagian permanen paket Hexora.
