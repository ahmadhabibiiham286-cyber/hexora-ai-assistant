"""Router dan implementasi seluruh perintah slash Hexora."""

from __future__ import annotations

import json
import random
import secrets
from datetime import datetime
from pathlib import Path

from features.calculator import Calculator
from features.converter import Converter
from features.notes import NoteStore
from features.password_gen import PasswordGenerator
from features.todo import TodoStore
from hexora.core.memory import Memory


class SlashCommands:
    """Menjalankan perintah slash secara deterministik dan offline."""

    COMMANDS = {
        "/help": "Tampilkan tabel seluruh perintah.",
        "/menu": "Tampilkan menu ringkas perintah.",
        "/status": "Tampilkan status Hexora.",
        "/keluar": "Tutup sesi interaktif.",
        "/hapus": "Hapus riwayat percakapan aktif.",
        "/bersihkan": "Bersihkan layar terminal.",
        "/waktu": "Tampilkan waktu lokal.",
        "/tanggal": "Tampilkan tanggal lokal.",
        "/hari": "Tampilkan nama hari.",
        "/hitung": "Hitung ekspresi: /hitung 12 * (4 + 3)",
        "/konversi": "Konversi panjang, massa, atau suhu.",
        "/suhu": "Konversi suhu: /suhu 100 celsius fahrenheit",
        "/jarak": "Konversi jarak: /jarak 10 meter centimeter",
        "/berat": "Konversi berat: /berat 2 kilogram gram",
        "/matauang": "Konversi mata uang dari tabel lokal.",
        "/candaan": "Tampilkan candaan lokal.",
        "/quote": "Tampilkan kutipan motivasi.",
        "/fakta": "Tampilkan fakta acak.",
        "/cerita": "Tampilkan cerita singkat.",
        "/pantun": "Tampilkan pantun.",
        "/tebak": "Mulai tebak kata.",
        "/catatan": "Simpan catatan: /catatan isi catatan",
        "/lihatcatatan": "Tampilkan seluruh catatan.",
        "/hapuscatatan": "Hapus catatan: /hapuscatatan 1",
        "/todo": "Tampilkan daftar tugas.",
        "/tambahtodo": "Tambah tugas: /tambahtodo belajar",
        "/selesaitodo": "Selesaikan tugas: /selesaitodo 1",
        "/password": "Buat kata sandi aman.",
        "/acak": "Angka acak: /acak 1 100",
        "/koin": "Lempar koin.",
        "/dadu": "Lempar dadu.",
        "/game": "Tampilkan daftar permainan.",
        "/tebakangka": "Mulai tebak angka.",
        "/suit": "Suit: /suit batu",
        "/kuis": "Mulai atau lanjutkan kuis.",
        "/mood": "Tampilkan emosi Hexora.",
        "/profil": "Tampilkan ingatan profil.",
        "/ingat": "Simpan ingatan: /ingat nama Raka",
        "/lupa": "Hapus satu ingatan profil.",
        "/warna": "Tampilkan daftar warna.",
        "/ungu": "Tampilkan pesan bertema ungu.",
        "/luarangkasa": "Tampilkan fakta luar angkasa.",
        "/bintang": "Tampilkan bintang acak.",
        "/motivasi": "Tampilkan motivasi.",
        "/semangat": "Berikan dukungan semangat.",
        "/galau": "Berikan dukungan saat galau.",
        "/versi": "Tampilkan versi Hexora.",
        "/tentang": "Tampilkan identitas Hexora.",
        "/pembuat": "Tampilkan informasi pembuat.",
        "/fitur": "Tampilkan ringkasan fitur.",
    }

    def __init__(self) -> None:
        """Initialize this component and its local state."""
        self.calculator = Calculator()
        self.converter = Converter()
        self.notes = NoteStore()
        self.todos = TodoStore()
        self.passwords = PasswordGenerator()
        self.secret_number = secrets.randbelow(100) + 1
        self.word_to_guess = random.choice(("nebula", "kopi", "ungu", "hacker", "bintang"))

    def match(self, message: str, memory: Memory | None=None) -> str | None:
        """Kembalikan hasil perintah slash, atau None untuk pesan normal."""

        lowered = message.strip().lower()
        if not lowered.startswith("/"):
            return None
        command, _, argument = lowered.partition(" ")
        argument = argument.strip()
        if command not in self.COMMANDS:
            return f"Perintah {command} belum dikenali. Ketik /help untuk daftar lengkap."

        handlers = {
            "/help": self._help,
            "/menu": self._help,
            "/status": lambda text: "Status: Hexora aktif, offline, dan siap menerima perintah.",
            "/keluar": lambda text: "Sesi Hexora ditutup.",
            "/hapus": lambda text: self._clear_history(memory),
            "/bersihkan": lambda text: "\033[2J\033[H",
            "/waktu": self._time,
            "/tanggal": self._date,
            "/hari": self._day,
            "/hitung": self._calculate,
            "/konversi": self._conversion,
            "/suhu": self._temperature,
            "/jarak": self._distance,
            "/berat": self._weight,
            "/matauang": self._currency,
            "/candaan": self._joke,
            "/quote": self._quote,
            "/fakta": self._fact,
            "/cerita": self._story,
            "/pantun": self._poem,
            "/tebak": lambda text: self._guess_word(text),
            "/catatan": self._save_note,
            "/lihatcatatan": lambda text: self._list_notes(),
            "/hapuscatatan": self._remove_note,
            "/todo": lambda text: self._list_todo(),
            "/tambahtodo": self._add_todo,
            "/selesaitodo": self._complete_todo,
            "/password": lambda text: self.passwords.generate(),
            "/acak": self._random,
            "/koin": lambda text: random.choice(("kepala", "ekor")),
            "/dadu": lambda text: f"Dadu menunjukkan: {secrets.randbelow(6) + 1}",
            "/game": self._games,
            "/tebakangka": lambda text: self._guess_number(text),
            "/suit": self._suit,
            "/kuis": lambda text: self._quiz(text),
            "/mood": lambda text: "Mood Hexora: santai, usil, pintar, dan bersemangat sedikit.",
            "/profil": lambda text: self._profile(memory),
            "/ingat": lambda text: self._remember(text, memory),
            "/lupa": lambda text: self._forget(text, memory),
            "/warna": lambda text: "Warna favorit Hexora: ungu nebula, violet, dan lilac.",
            "/ungu": lambda text: "Unguuu! Warna antara misteri, kreativitas, dan nebula.",
            "/luarangkasa": lambda text: "Di luar angkasa, nebula adalah gudang pembentuk bintang.",
            "/bintang": lambda text: random.choice(
                ("Sirius bersinar biru-putih.", "Betelgeuse adalah raksasa merah.", "Nebula Orion penuh awan gas.")
            ),
            "/motivasi": lambda text: random.choice(
                (
                    "Mulai dari satu langkah kecil hari ini.",
                    "Kemajuan kecil tetap kemajuan.",
                    "Arah yang konsisten mengalahkan langkah yang ragu.",
                )
            ),
            "/semangat": lambda text: "Gas pelan-pelan, kamu mampu. Pilih satu tugas paling penting sekarang.",
            "/galau": lambda text: "Tarik napas. Jangan ambil keputusan besar saat hati masih berisik.",
            "/versi": lambda text: "Hexora AI 1.0.0.",
            "/tentang": lambda text: (
                "Hexora adalah cewek AI 20 tahun yang santai, usil, pintar, ungu, nebula, hacker, dan suka kopi."
            ),
            "/pembuat": lambda text: "Hexora dikembangkan sebagai proyek open source oleh komunitas dan Ahmad Habibi.",
            "/fitur": lambda text: (
                "Hexora menyediakan percakapan, memori, kalkulasi, konversi, catatan, tugas, game, kuis, dan hiburan."
            ),
        }
        return handlers[command](argument)

    def _help(self, argument: str = "") -> str:
        """Handle the help operation for this component."""
        rows = list(self.COMMANDS.items())
        width_command = max(len(command) for command, _ in rows)
        width_description = max(len(description) for _, description in rows)
        border = "+" + "-" * (width_command + 2) + "+" + "-" * (width_description + 2) + "+"
        lines = [border, f"| {'Perintah'.ljust(width_command)} | {'Deskripsi'.ljust(width_description)} |", border]
        for command, description in rows:
            lines.append(f"| {command.ljust(width_command)} | {description.ljust(width_description)} |")
        lines.append(border)
        return "\n".join(lines)

    def _clear_history(self, memory: Memory | None) -> str:
        """Handle the clear history operation for this component."""
        if memory is not None:
            memory.clear()
        return "Riwayat percakapan aktif telah dihapus."

    def _time(self, _: str) -> str:
        """Handle the time operation for this component."""
        return f"Waktu lokal: {datetime.now().strftime('%H:%M:%S')}"

    def _date(self, _: str) -> str:
        """Handle the date operation for this component."""
        return f"Tanggal: {datetime.now().strftime('%d %B %Y')}"

    def _day(self, _: str) -> str:
        """Handle the day operation for this component."""
        return f"Hari: {datetime.now().strftime('%A')}"

    def _calculate(self, expression: str) -> str:
        """Handle the calculate operation for this component."""
        if not expression:
            return "Gunakan: /hitung 12 * (4 + 3)"
        try:
            return f"Hasil: {self.calculator.evaluate(expression)}"
        except (ValueError, SyntaxError, ZeroDivisionError):
            return "Ekspresi tidak valid."

    def _conversion(self, argument: str) -> str:
        """Handle the conversion operation for this component."""
        return self._convert_generic(argument)

    def _temperature(self, argument: str) -> str:
        """Handle the temperature operation for this component."""
        return self._convert_generic(argument)

    def _distance(self, argument: str) -> str:
        """Handle the distance operation for this component."""
        return self._convert_generic(argument)

    def _weight(self, argument: str) -> str:
        """Handle the weight operation for this component."""
        return self._convert_generic(argument)

    def _convert_generic(self, argument: str) -> str:
        """Handle the convert generic operation for this component."""
        parts = argument.split()
        if len(parts) < 3:
            return "Format: /konversi 10 meter ke centimeter"
        try:
            value = float(parts[0])
            source = parts[1]
            target = parts[3] if len(parts) >= 4 and parts[2] == "ke" else parts[2]
            result = self.converter.convert(value, source, target)
            return f"Hasil: {result:g} {target}"
        except (ValueError, KeyError):
            return "Satuan tidak dikenali."

    def _currency(self, argument: str) -> str:
        """Handle the currency operation for this component."""
        rates = {"idr": 1.0, "usd": 16700.0, "eur": 18200.0, "sgd": 12700.0}
        parts = argument.lower().split()
        if len(parts) < 3:
            return "Format: /matauang 10 usd ke idr"
        try:
            value = float(parts[0])
            source, target = parts[1], parts[3] if len(parts) >= 4 else parts[2]
            result = value * rates[source] / rates[target]
            return f"Hasil tetap offline: {result:g} {target.upper()}"
        except (ValueError, KeyError):
            return "Gunakan mata uang: IDR, USD, EUR, atau SGD."

    def _joke(self, _: str) -> str:
        """Handle the joke operation for this component."""
        return random.choice(self._load_data_list("jokes"))

    def _quote(self, _: str) -> str:
        """Handle the quote operation for this component."""
        return random.choice(self._load_data_list("quotes"))

    def _fact(self, _: str) -> str:
        """Handle the fact operation for this component."""
        return random.choice(self._load_data_list("facts"))

    def _story(self, _: str) -> str:
        """Handle the story operation for this component."""
        return (
            "Di tepi nebula ungu, seorang pilot dan seekor AI menemukan peta bintang "
            "yang hanya muncul saat secangkir kopi diminum bersama."
        )

    def _poem(self, _: str) -> str:
        """Handle the poem operation for this component."""
        poems = "Langit ungu bintang berkelip,\nKopi hangat menemani pip,\nWalau malam terasa tipis,\nHexora hadir, kamu tidak terpisah."
        return poems

    def _guess_word(self, argument: str) -> str:
        """Handle the guess word operation for this component."""
        if not argument:
            return f"Tebak kata dengan petunjuk tema Hexora: kata diawali {self.word_to_guess[0].upper()}. "
        if argument.lower() == self.word_to_guess:
            answer = f"Benar! Kata rahasianya adalah {self.word_to_guess}."
            self.word_to_guess = random.choice(("nebula", "kopi", "ungu", "hacker", "bintang"))
            return answer
        return "Belum tepat. Coba kata lain yang berhubungan dengan ruang, kopi, atau hacker."

    def _save_note(self, argument: str) -> str:
        """Handle the save note operation for this component."""
        if not argument:
            return "Format: /catatan isi catatan"
        return f"Catatan tersimpan: {self.notes.add(argument)}"

    def _list_notes(self) -> str:
        """Handle the list notes operation for this component."""
        notes = self.notes.list_notes()
        if not notes:
            return "Belum ada catatan."
        return "\n".join(f"{index}. {note}" for index, note in enumerate(notes, start=1))

    def _remove_note(self, argument: str) -> str:
        """Handle the remove note operation for this component."""
        try:
            index = int(argument) - 1
            removed = self.notes.remove(index)
            return f"Catatan dihapus: {removed}"
        except (ValueError, IndexError):
            return "Gunakan /hapuscatatan 1 untuk menghapus catatan nomor satu."

    def _list_todo(self) -> str:
        """Handle the list todo operation for this component."""
        items = self.todos.list_items()
        if not items:
            return "Belum ada tugas."
        return "\n".join(f"{index}. {item}" for index, item in enumerate(items, start=1))

    def _add_todo(self, argument: str) -> str:
        """Handle the add todo operation for this component."""
        if not argument:
            return "Format: /tambahtodo nama tugas"
        return f"Tugas ditambahkan: {self.todos.add(argument)}"

    def _complete_todo(self, argument: str) -> str:
        """Handle the complete todo operation for this component."""
        try:
            title = self.todos.complete(int(argument) - 1)
            return f"Tugas diselesaikan: {title}"
        except (ValueError, IndexError):
            return "Gunakan /selesaitodo 1 untuk menyelesaikan tugas nomor satu."

    def _random(self, argument: str) -> str:
        """Handle the random operation for this component."""
        parts = argument.split()
        try:
            minimum = int(parts[0]) if parts else 0
            maximum = int(parts[1]) if len(parts) > 1 else 100
            if minimum > maximum:
                minimum, maximum = maximum, minimum
            return f"Angka acak: {secrets.randbelow(maximum - minimum + 1) + minimum}"
        except (ValueError, IndexError):
            return "Format: /acak 1 100"

    def _games(self, _: str) -> str:
        """Handle the games operation for this component."""
        return "Permainan: /tebakangka, /tebak, /suit batu/gunting/kertas, dan /kuis."

    def _guess_number(self, argument: str) -> str:
        """Handle the guess number operation for this component."""
        if not argument:
            return "Aku sudah memilih angka 1 sampai 100. Tebak dengan /tebakangka 50."
        try:
            guess = int(argument)
        except ValueError:
            return "Masukkan angka, misalnya /tebakangka 50."
        if guess < self.secret_number:
            return "Lebih besar."
        if guess > self.secret_number:
            return "Lebih kecil."
        self.secret_number = secrets.randbelow(100) + 1
        return "Tepat! Angka baru sudah dipilih untuk ronde berikutnya."

    def _suit(self, argument: str) -> str:
        """Handle the suit operation for this component."""
        allowed = {"batu", "gunting", "kertas"}
        player = argument.lower().strip()
        if player not in allowed:
            return "Pilih: /suit batu, /suit gunting, atau /suit kertas."
        hexora = secrets.choice(tuple(allowed))
        wins = {("batu", "gunting"), ("gunting", "kertas"), ("kertas", "batu")}
        if player == hexora:
            result = "seri"
        elif (player, hexora) in wins:
            result = "kamu menang"
        else:
            result = "Hexora menang"
        return f"Kamu memilih {player}, Hexora memilih {hexora}: {result}."

    def _quiz(self, _: str) -> str:
        """Handle the quiz operation for this component."""
        data = self._load_data_list("quiz")
        item = random.choice(data)
        return f"{item['pertanyaan']} Pilihan: {', '.join(item['pilihan'])}. Jawaban: {item['jawaban']}."

    def _load_data_list(self, name: str) -> list:
        """Handle the load data list operation for this component."""
        path = Path(__file__).resolve().parents[2] / "data" / f"{name}.json"
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return data
        except (json.JSONDecodeError, OSError):
            pass
        return []

    def _profile(self, memory: Memory | None) -> str:
        """Handle the profile operation for this component."""
        if memory is None:
            return "Memori profil belum tersedia."
        profile = memory.profile_items()
        if not profile:
            return "Belum ada ingatan profil. Gunakan /ingat nama Raka."
        return "\n".join(f"{key.replace('_', ' ').title()}: {value}" for key, value in profile.items())

    def _remember(self, argument: str, memory: Memory | None) -> str:
        """Handle the remember operation for this component."""
        parts = argument.split(maxsplit=1)
        if len(parts) < 2 or memory is None:
            return "Format: /ingat nama Raka"
        aliases = {
            "nama": "nama",
            "panggilan": "panggilan",
            "umur": "umur",
            "usia": "umur",
            "kota": "kota",
            "hobi": "hobi",
            "makanan": "makanan_favorit",
            "warna": "warna_favorit",
            "cita-cita": "cita_cita",
            "cita": "cita_cita",
        }
        key = aliases.get(parts[0].lower(), parts[0].lower())
        memory.set_profile(key, parts[1])
        return f"Ingatan disimpan: {key.replace('_', ' ')} = {parts[1]}"

    def _forget(self, argument: str, memory: Memory | None) -> str:
        """Handle the forget operation for this component."""
        if memory is None:
            return "Memori profil belum tersedia."
        key = argument.strip().lower()
        aliases = {"makanan": "makanan_favorit", "warna": "warna_favorit", "cita-cita": "cita_cita"}
        key = aliases.get(key, key)
        if memory.forget_profile(key):
            return f"Ingatan {key.replace('_', ' ')} telah dihapus."
        if key in {"semua", "profil"}:
            memory.forget_all_profile()
            return "Seluruh ingatan profil telah dihapus."
        return f"Ingatan {key or 'tersebut'} tidak ditemukan."
