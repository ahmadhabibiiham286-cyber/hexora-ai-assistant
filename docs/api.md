# 🟣 API Python Hexora

Panduan penggunaan class dan feature Hexora dari aplikasi Python lain.

## 🟣 Kompatibilitas dan Impor

API berikut ditujukan untuk Python 3.10+. Contoh dijalankan dari root repository atau setelah package editable terpasang.

```bash
python -m pip install -e .
```

API masih berkembang. Gunakan kelas feature secara langsung untuk operasi deterministik; gunakan chatbot untuk alur percakapan.

## 🟣 HexoraChatbot

```python
from hexora.core.chatbot import HexoraChatbot

bot = HexoraChatbot()
print(bot.respond("/hitung 6 * 7"))
print(bot.snapshot())
```

| Anggota | Tipe | Efek |
| --- | --- | --- |
| `__init__()` | Konstruktor | Membuat Session, Memory, Personality, Brain, command handlers, dan SlashCommands. |
| `respond(message)` | `str -> str` | Memproses satu pesan dan mengembalikan respons teks. |
| `snapshot()` | `dict[str, Any]` | Meringkas session, jumlah memory, dan personality. |
| `_route_command(message)` | Internal | Mencoba Basic, Fun, Tools, dan System natural command. |

`respond()` mengembalikan pesan bantuan untuk string kosong dan mengingat pasangan pesan lewat Memory. Metode privat bertanda underscore tidak dianggap kontrak publik.

## 🟣 Calculator

```python
from features.calculator import Calculator

calculator = Calculator()
result = calculator.evaluate("(10 + 5) * 2")
assert result == 30
```

| API | Perilaku | Kesalahan umum |
| --- | --- | --- |
| `evaluate(expression)` | Hasil numerik dari AST aritmetika yang diizinkan. | `ValueError`, `SyntaxError`, `ZeroDivisionError`. |
| `safe_divide(a, b)` | Pembagian terkontrol. | `ZeroDivisionError` saat pembagi nol. |

Jangan mengirim ekspresi pengguna ke `eval()`. Calculator sengaja tidak menerima nama variabel dan pemanggilan fungsi.

## 🟣 Converter

```python
from features.converter import Converter

converter = Converter()
print(converter.convert(1, "kilometer", "meter"))
print(converter.convert_temperature(0, "celsius", "fahrenheit"))
```

`convert(value, source, target)` memilih kategori berdasarkan unit yang dikenal. `convert_temperature()` dapat dipanggil langsung untuk suhu.

Unit tidak cocok menimbulkan `KeyError`; validasi input string/angka sebaiknya dilakukan oleh pemanggil API.

## 🟣 Memory dan Profile

```python
from hexora.core.memory import Memory

memory = Memory(limit=20, persist=False)
memory.set_profile("nama", "Nara")
assert memory.get_profile("nama") == "Nara"
print(memory.profile_items())
```

| Metode | Fungsi | Catatan |
| --- | --- | --- |
| `remember(user, assistant)` | Tambah satu pasangan pesan. | Menghormati batas `limit`. |
| `recent(count=5)` | Ambil pesan terbaru. | Count nonpositif mengembalikan list kosong. |
| `clear()` | Hapus rekaman percakapan. | Tidak menghapus profil. |
| `set_profile(key, value)` | Simpan atribut profil. | Key/value kosong menimbulkan `ValueError`. |
| `get_profile(key)` | Ambil nilai atribut. | Mengembalikan `None` bila tidak ada. |
| `profile_items()` | Salinan atribut profil. | Tidak memberi akses langsung ke dict internal. |
| `forget_profile(key)` | Hapus satu atribut. | Bool menunjukkan apakah key ditemukan. |
| `forget_all_profile()` | Kosongkan profil. | Berkas profil ditulis ulang bila persisten. |
| `export()` | Ekspor limit dan records. | Tidak termasuk rahasia eksternal. |

Gunakan `persist=False` untuk tes atau data sementara. Jangan menganggap `clear()` sebagai penghapusan semua jenis file runtime.

## 🟣 Session dan Personality

```python
from hexora.core.session import Session
from hexora.core.personality import Personality

session = Session.create()
session.add_message("user", "Halo")
print(session.to_dict())
print(Personality().time_greeting())
```

`Session.create()` membuat UUID; `add_message()` hanya menerima role `user`, `assistant`, atau `system`. Role tidak valid menimbulkan `ValueError`.

`Personality` memiliki mode dan salam berdasarkan jam lokal. Hasil salam acak dapat berubah di antara pemanggilan.

## 🟣 EmotionAnalyzer

```python
from hexora.core.emotions import EmotionAnalyzer

analysis = EmotionAnalyzer().analyze("Aku senang tapi capek")
print(analysis["emotion"])
```

`analyze(text)` mengembalikan kategori, intensitas hitungan, dan daftar emosi yang terdeteksi. `supportive_response(text)` menghasilkan respons dukungan sederhana.

Output adalah heuristik kata dan bukan diagnosis, analisis klinis, atau penilaian kondisi mental.

## 🟣 Feature Penyimpanan dan Utilitas

```python
from features.notes import NoteStore
from features.todo import TodoStore

notes = NoteStore()
notes.add("Tinjau dokumentasi")
print(notes.list_notes())
todos = TodoStore()
todos.add("Jalankan tes")
print(todos.list_items())
```

| Kelas | API penting | Efek samping |
| --- | --- | --- |
| `NoteStore` | `add`, `list_notes`, `remove`, `clear` | Membaca/menulis JSON lokal. |
| `TodoStore` | `add`, `complete`, `list_items`, `remove` | Membaca/menulis JSON lokal. |
| `PasswordGenerator` | `generate`, `strength` | Membuat hasil acak; tidak menyimpan otomatis. |
| `TextGames` | `new_guess`, `check_guess`, `choose` | State random objek dapat diberi seed. |

## 🟣 Provider Konten JSON

```python
from features.jokes import JokeProvider
from features.quotes import QuoteProvider
from features.facts import FactProvider
from features.dictionary import OfflineDictionary

print(JokeProvider().random())
print(QuoteProvider().all())
print(FactProvider().random())
print(OfflineDictionary().lookup("algoritma"))
```

Provider default membaca `data/` secara relatif ke lokasi source package. Beberapa provider menerima path eksplisit untuk fixture test.

## 🟣 SlashCommands

```python
from hexora.commands.slash import SlashCommands

commands = SlashCommands()
print(commands.match("/hitung 9 * 9"))
print(commands.match("/help"))
```

`COMMANDS` adalah registry label/deskripsi. `match(message, memory=None)` mengembalikan `None` untuk pesan non-slash dan string respons untuk slash input.

Perintah profil membutuhkan objek Memory bila ingin membaca/menulis profil. Router adalah objek stateful untuk permainan dan fasilitas lokal.

## 🟣 Konfigurasi dan CLI

```python
from config import CONFIG, describe_environment, ensure_directories

ensure_directories()
print(CONFIG.memory_directory)
print(describe_environment())
```

`main.main(argv=None)` adalah entry point command line dan mengembalikan integer exit status. Perintah install paket mendaftarkan nama `hexora` melalui metadata project.

## 🟣 Kesalahan dan Nilai Kembali

| Kondisi | Sikap API yang disarankan |
| --- | --- |
| Input teks kosong | Validasi di layer pemanggil dan berikan instruksi. |
| Expression tak valid | Tangani exception calculator yang terdokumentasi. |
| Unit tidak dikenal | Tangani KeyError dan jelaskan pilihan unit. |
| Index di luar batas | Tangani IndexError dari notes/todo. |
| Izin file ditolak | Periksa lokasi dan izin; jangan menelan error tanpa alasan. |
| JSON rusak | Pulihkan dari backup atau periksa file sebelum mengganti data. |

## 🟣 Contoh Menjalankan Unit Test API

```python
def test_api_response():
    from hexora.core.chatbot import HexoraChatbot

    bot = HexoraChatbot()
    answer = bot.respond("/hitung 8 * 8")
    assert "64" in answer
```

Untuk test file persistence, gunakan `tmp_path` dan berikan path eksplisit ke store. Jangan menulis pada profil pengembang.

## 🟣 Ringkasan

Import API secara langsung, validasi masukan, dan perlakukan semua file JSON profil sebagai data lokal yang sensitif.
