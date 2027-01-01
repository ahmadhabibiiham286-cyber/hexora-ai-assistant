"""
Detektor kata kunci

Mengenali topik umum untuk routing respons Hexora.
"""

from __future__ import annotations


class KeywordDetector:
    """Deteksi kata kunci yang disimpan sebagai daftar."""

    KEYWORDS = {
        "kata_001_salam": ("hai",),
        "kata_002_salam": ("halo",),
        "kata_003_salam": ("selamat pagi",),
        "kata_004_salam": ("selamat siang",),
        "kata_005_salam": ("selamat sore",),
        "kata_006_salam": ("selamat malam",),
        "kata_007_salam": ("bro",),
        "kata_008_salam": ("sis",),
        "kata_009_wkwk": ("wkwk",),
        "kata_010_anjir": ("anjir",),
        "kata_011_anjay": ("anjay",),
        "kata_012_gabut": ("gabut",),
        "kata_013_mager": ("mager",),
        "kata_014_bucin": ("bucin",),
        "kata_015_healing": ("healing",),
        "kata_016_capek": ("capek",),
        "kata_017_lelah": ("lelah",),
        "kata_018_ngantuk": ("ngantuk",),
        "kata_019_bete": ("bete",),
        "kata_020_sebel": ("sebel",),
        "kata_021_galau": ("galau",),
        "kata_022_sedih": ("sedih",),
        "kata_023_senang": ("senang",),
        "kata_024_bahagia": ("bahagia",),
        "kata_025_mantap": ("mantap",),
        "kata_026_semangat": ("semangat",),
        "kata_027_keren": ("keren",),
        "kata_028_gila": ("gila",),
        "kata_029_kaget": ("kaget",),
        "kata_030_parah": ("parah",),
        "kata_031_gokil": ("gokil",),
        "kata_032_santai": ("santai",),
        "kata_033_tenang": ("tenang",),
        "kata_034_rileks": ("rileks",),
        "kata_035_mikir": ("mikir",),
        "kata_036_baper": ("baper",),
        "kata_037_ciye": ("ciye",),
        "kata_038_kepan": ("kepan",),
        "kata_039_kepoo": ("kepoo",),
        "kata_040_nanya": ("nanya",),
        "kata_041_gimana": ("gimana",),
        "kata_042_gmn": ("gmn",),
        "kata_043_gitu": ("gitu",),
        "kata_044_banget": ("banget",),
        "kata_045_bgt": ("bgt",),
        "kata_046_sumpah": ("sumpah",),
        "kata_047_btw": ("btw",),
        "kata_048_yaudah": ("yaudah",),
        "kata_049_sip": ("sip",),
        "kata_050_siap": ("siap",),
        "kata_051_fix": ("fix",),
        "kata_052_mungkin": ("mungkin",),
        "kata_053_kayaknya": ("kayaknya",),
        "kata_054_emang": ("emang",),
        "kata_055_udah": ("udah",),
        "kata_056_udh": ("udh",),
        "kata_057_belum": ("belum",),
        "kata_058_blm": ("blm",),
        "kata_059_jangan": ("jangan",),
        "kata_060_jgn": ("jgn",),
        "kata_061_ngapa": ("ngapa",),
        "kata_062_kenapa": ("kenapa",),
        "kata_063_kok": ("kok",),
        "kata_064_dong": ("dong",),
        "kata_065_nih": ("nih",),
        "kata_066_kamu": ("kamu",),
        "kata_067_gue": ("gue",),
        "kata_068_gw": ("gw",),
        "kata_069_aku": ("aku",),
        "kata_070_lo": ("lo",),
        "kata_071_lu": ("lu",),
        "kata_072_guys": ("guys",),
        "kata_073_bestie": ("bestie",),
        "kata_074_nongkrong": ("nongkrong",),
        "kata_075_ghosting": ("ghosting",),
        "kata_076_vibe": ("vibe",),
        "kata_077_vibes": ("vibes",),
        "kata_078_skill": ("skill",),
        "kata_079_level": ("level",),
        "kata_080_toxic": ("toxic",),
        "kata_081_cringe": ("cringe",),
        "kata_082_fomo": ("fomo",),
        "kata_083_jajan": ("jajan",),
        "kata_084_nugas": ("nugas",),
        "kata_085_selfie": ("selfie",),
        "kata_086_scroll": ("scroll",),
        "kata_087_online": ("online",),
        "kata_088_offline": ("offline",),
        "kata_089_lag": ("lag",),
        "kata_090_bug": ("bug",),
        "kata_091_hack": ("hack",),
        "kata_092_hacker": ("hacker",),
        "kata_093_nebula": ("nebula",),
        "kata_094_kosmik": ("kosmik",),
        "kata_095_ungu": ("ungu",),
        "kata_096_kopi": ("kopi",),
        "kata_097_python": ("python",),
        "kata_098_algoritma": ("algoritma",),
        "kata_099_kalkulator": ("kalkulator",),
        "kata_100_konversi": ("konversi",),
        "kata_101_catatan": ("catatan",),
        "kata_102_todo": ("todo",),
        "kata_103_tugas": ("tugas",),
        "kata_104_kuis": ("kuis",),
        "kata_105_game": ("game",),
        "kata_106_lelucon": ("lelucon",),
        "kata_107_kutipan": ("kutipan",),
        "kata_108_fakta": ("fakta",),
        "kata_109_cerita": ("cerita",),
        "kata_110_bantuan": ("bantuan",),
        "kata_111_bantuan": ("menu",),
        "kata_112_bantuan": ("perintah",),
        "kata_113_waktu": ("waktu",),
        "kata_114_waktu": ("tanggal",),
        "kata_115_nama": ("nama",),
        "kata_116_umur": ("umur",),
        "kata_117_kota": ("kota",),
        "kata_118_hobi": ("hobi",),
        "kata_119_cita-cita": ("cita-cita",),
        "kata_120_makanan": ("makanan",),
        "kata_121_warna": ("warna",),
        "kata_122_ingat": ("ingat",),
        "kata_123_lupa": ("lupa",),
        "kata_124_keluar": ("keluar",),
    }

    def detect(self, text: str) -> list[str]:
        """Return recognized keywords and topics in the input."""
        lowered = text.lower()
        found = []
        for category, phrases in self.KEYWORDS.items():
            if any(phrase in lowered for phrase in phrases):
                parts = category.split("_", 2)
                found.append(parts[2] if len(parts) == 3 else category)
        return found

    def is_topic(self, text: str, category: str) -> bool:
        """Check whether text matches one of the known topics."""
        lowered = text.lower()
        return any(phrase in lowered for phrase in self.KEYWORDS.get(category, ()))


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
