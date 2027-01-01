<a id="hexora-ai-assistant"></a>
# 🟣 HEXORA AI — AN ASSISTANT FROM THE NEBULA

<div align="center">

```text
            .       *             .         ✦
      ✦             .       .             *
   ██╗  ██╗███████╗██╗  ██╗ ██████╗ ██████╗  █████╗
   ██║  ██║██╔════╝╚██╗██╔╝██╔═══██╗██╔══██╗██╔══██╗
   ███████║█████╗   ╚███╔╝ ██║   ██║██████╔╝███████║
   ██╔══██║██╔══╝   ██╔██╗ ██║   ██║██╔══██╗██╔══██║
   ██║  ██║███████╗██╔╝ ██╗╚██████╔╝██║  ██║██║  ██║
   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝
                 A I  •  O F F L I N E
       casual · playful · clever · private · cosmic
```

**A local Indonesian-first Python assistant — no API key or internet is needed after the project is available on your device.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-7B2CBF?logo=python&logoColor=white)](https://www.python.org/)
[![MIT License](https://img.shields.io/badge/License-MIT-8A2BE2.svg)](LICENSE)
[![Offline](https://img.shields.io/badge/Mode-Offline-6A0DAD.svg)](#offline-principle)
[![Language](https://img.shields.io/badge/Docs-Indonesian-9D4EDD.svg)](README.md)
[![CLI](https://img.shields.io/badge/Interface-CLI-5A189A.svg)](#daily-usage)
[![Platforms](https://img.shields.io/badge/Platforms-Windows%20%7C%20Linux%20%7C%20macOS-7B2CBF.svg)](#cross-platform-installation)
[![Tests](https://img.shields.io/badge/Tests-pytest-9D4EDD.svg)](tests/)
[![Ruff](https://img.shields.io/badge/Quality-Ruff-5A189A.svg)](pyproject.toml)
[![Privacy](https://img.shields.io/badge/Privacy-Local-6A0DAD.svg)](#privacy-and-data)
[![Community](https://img.shields.io/badge/Community-Open%20Source-7B2CBF.svg)](CONTRIBUTING.md)

> “Among countless stars, one small step can still choose the direction of the journey.” — Hexora
</div>


<a id="table-of-contents"></a>
## 🟣 Table of Contents

- [The project and its limits](#the-project-and-its-limits)
- [Project principles](#project-principles)
- [Identity and visual design](#identity-and-visual-design)
- [Features at a glance](#features-at-a-glance)
- [Comparison with other AI approaches](#comparison-with-other-ai-approaches)
- [Requirements](#requirements)
- [Quick start](#quick-start)
- [Cross-platform installation](#cross-platform-installation)
- [Running Hexora](#running-hexora)
- [A 50-line chat example](#a-50-line-chat-example)
- [All 50 slash commands](#all-50-slash-commands)
- [Complete repository structure](#complete-repository-structure)
- [Architecture overview](#architecture-overview)
- [Explanation of every module](#explanation-of-every-module)
- [Language and personality](#language-and-personality)
- [Offline data catalogs](#offline-data-catalogs)
- [Privacy and data retention](#privacy-and-data-retention)
- [Configuration](#configuration)
- [Testing and development](#testing-and-development)
- [Roadmap: 1.0 through 5.0](#roadmap-10-through-50)
- [Changelog](#changelog)
- [Contributing](#contributing)
- [FAQ: 20 questions](#faq-20-questions)
- [Troubleshooting: 15 issues](#troubleshooting-15-issues)
- [Security](#security)
- [License](#license)
- [Credits](#credits)
- [Sponsors](#sponsors)
- [Closing](#closing)
- [Practical reference: all commands](#practical-reference-all-commands)

<a id="the-project-and-its-limits"></a>
## 🟣 The Project and Its Limits

Hexora AI Assistant is a local Python terminal assistant organized as a monorepo. It combines a rule-based conversation flow, utility commands, local JSON catalogs, persistent profile memory, and a purple cosmic terminal identity.

Hexora is not a large language model. It does not promise open-ended reasoning, unrestricted translation, current web facts, or cloud-scale knowledge. Conversation responses come from rules and local data; utility commands execute specific Python logic.

Getting the source code, Python interpreter, development tools, or a first Docker image may require internet. Once those components are available, built-in runtime features do not require API credentials or network access.


<a id="project-principles"></a>
## 🟣 Project Principles

| Principle | Implementation |
| --- | --- |
| Local-first | Built-in commands read source code and local files. |
| Privacy | Profile, notes, tasks, and memory remain on local storage. |
| Honest scope | Rules and static exchange rates are identified as limited. |
| Testability | Core features and JSON catalog requirements have automated tests. |
| Modularity | Core, language, commands, UI, features, docs, and data are separated. |
| Accessible operation | Text commands remain usable when ANSI color is unavailable. |

<a id="identity-and-visual-design"></a>
## 🟣 Identity and Visual Design

Hexora is a fictional 20-year-old AI character: casual, playful, clever, fond of purple, nebulae, hacker culture, and coffee. The persona is a product voice, not a claim that the software is a human being.

The terminal banner uses ASCII art, Unicode stars, and purple ANSI colors. The application also includes a short loading animation and a typewriter effect. Terminal font and color support affect presentation, not command behavior.


<a id="features-at-a-glance"></a>
## 🟣 Features at a Glance

| Area | Capability | Implementation | Offline |
| --- | --- | --- | --- |
| Conversation | Indonesian-first local replies | Rules, keywords, mood categories | Yes |
| Persona | Cosmic character voice | Personality and response data | Yes |
| Emotion | Seven Hexora moods | Time and keyword heuristics | Yes |
| Empathy | Basic sentiment recognition | Local word lists | Yes |
| Profile | Name, city, hobbies, preferences | JSON profile file | Yes |
| Slash commands | 50 terminal commands | Slash command registry | Yes |
| Math | Safe arithmetic subset | Restricted Python AST | Yes |
| Units | Length, mass, temperature | Local conversion tables | Yes |
| Currency | Demonstration conversion | Fixed local exchange rates | Yes |
| Notes and todos | Local CRUD operations | JSON stores | Yes |
| Password | Cryptographically strong random choices | Python `secrets` | Yes |
| Games | Guessing, coin, die, rock-paper-scissors | Local random state | Yes |
| Quiz | Questions and answers | `data/quiz.json` | Yes |
| Entertainment | Jokes, quotes, facts, stories | JSON and local text | Yes |
| Terminal UI | Banner, colors, spinner, typing | ANSI and Unicode | Yes |
| CI | Tests and lint workflows | GitHub Actions when triggered | Not runtime |

<a id="comparison-with-other-ai-approaches"></a>
## 🟣 Comparison with Other AI Approaches

This is a technical comparison of general approaches, not a ranking of named products. A specific cloud service or local model can behave differently depending on its model, tools, policies, and configuration.

| Dimension | Hexora today | Hosted cloud assistant | Full local language model |
| --- | --- | --- | --- |
| Runtime network | Not required for built-in commands | Usually required | Can be optional |
| API credential | Not required | Often required | Usually not |
| Hardware | Lightweight Python runtime | Lightweight client device | May need substantial RAM/GPU |
| Free-form generation | Limited, rule-based | Often broad | Broad, model dependent |
| Data processing | Local files | May leave device | Can remain local |
| Knowledge refresh | Edit data/code | Provider-managed | Update model or knowledge pack |
| Utility behavior | Explicit and testable | Tool dependent | Tool dependent |
| Runtime cost | No built-in API charges | May be paid or rate-limited | Hardware and model-license dependent |
| Best fit | CLI utilities, learning, offline use | Broad language tasks with managed service | Local generative experiments |
Hexora’s offline behavior is not equivalent to large-model capability. Verify important facts and use an appropriate professional source for consequential decisions.


<a id="requirements"></a>
## 🟣 Requirements

| Component | Requirement | Notes |
| --- | --- | --- |
| Python | 3.10 or newer | Declared in `pyproject.toml`. |
| Terminal | Unicode recommended | ANSI colors are optional. |
| Git | Optional for source archives | Needed to clone the repository. |
| Docker | Optional | Image must be available before offline startup. |
| API key | None | Built-in features require none. |
| Runtime package downloads | None listed | `requirements.txt` contains no external runtime package. |

<a id="quick-start"></a>
## 🟣 Quick Start

```bash
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
hexora
```

On Windows, create and activate the environment with `py -3.10 -m venv .venv` and `.venv\Scripts\Activate.ps1`, then run `python -m pip install .` and `hexora`. Runtime uses the Python standard library; `requirements.txt` does not install external runtime dependencies.


<a id="cross-platform-installation"></a>
## 🟣 Cross-Platform Installation


### 🟣 Windows PowerShell

```powershell
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
Set-Location hexora-ai-assistant
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python main.py
```
If script activation is restricted, run `.\.venv\Scripts\python.exe main.py` without changing a global execution policy.


### 🟣 Windows Command Prompt

```bat
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
py -3.10 -m venv .venv
.venv\Scripts\activate.bat
python main.py
```


### 🟣 Linux

```bash
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python3 -m venv .venv
. .venv/bin/activate
python main.py
```
Some Linux distributions package `venv` separately. Install it from the distribution package manager if environment creation reports that the module is unavailable.


### 🟣 macOS

```bash
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python3 -m venv .venv
source .venv/bin/activate
python main.py
```


### 🟣 Android Termux

```bash
pkg update
pkg install python git
git clone https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant.git
cd hexora-ai-assistant
python -m venv .venv
source .venv/bin/activate
python main.py
```
Install Termux from a trusted distribution channel. A phone terminal may render the banner or emoji differently; text commands remain available.

For a visual guide with copy buttons, download the [Hexora Android Tutorial APK](https://github.com/ahmadhabibiiham286-cyber/hexora-ai-assistant/releases/download/v1.0.0/Hexora-Install-Guide-v1.0.0.apk). This APK is a guide only; it does not automatically install or run Hexora.


### 🟣 Docker Compose

```bash
docker compose build
docker compose run --rm hexora
```
The first build needs the Python base image locally or must download it. Afterward, a prepared image can run without network for built-in features. Docker is optional.


### 🟣 Editable Developer Install

```bash
python -m pip install -r requirements-dev.txt
python -m pip install -e .
hexora --help
pytest -q
ruff check .
```
Development packages may need to be downloaded when they are not already available. They are not required to run Hexora.


<a id="running-hexora"></a>
## 🟣 Running Hexora

Start the interactive session with `python main.py`. Type `/help` to see the command table. Use `/keluar`, `keluar`, Ctrl+C, or EOF to exit.

Run one request as `python main.py "/hitung 12 * (4 + 3)"`. CLI flags include `--help`, `--version`, and `--info`. A non-flag argument is treated as one chat request.

```python
from hexora.core.chatbot import HexoraChatbot

bot = HexoraChatbot()
print(bot.respond("hello Hexora"))
print(bot.respond("/hitung 10 / 2"))
```


<a id="a-50-line-chat-example"></a>
## 🟣 A 50-Line Chat Example

The transcript contains exactly 50 non-empty speaker lines. Random content and local time can differ on a real run.
```text
You: /help
Hexora: The terminal table lists every command.
You: /status
Hexora: Hexora is active, offline, and ready.
You: hello Hexora
Hexora: Hi! Welcome to the purple orbit.
You: /waktu
Hexora: Time comes from the device clock.
You: /hitung 12 * (4 + 3)
Hexora: The result is 84.
You: /suhu 0 celsius fahrenheit
Hexora: The result is 32 fahrenheit.
You: /jarak 2 kilometer meter
Hexora: The result is 2000 meters.
You: /berat 3 kilogram gram
Hexora: The result is 3000 grams.
You: /matauang 1 usd ke idr
Hexora: The rate is static and for offline demonstration only.
You: /candaan
Hexora: I picked a joke from the local catalog.
You: /quote
Hexora: A local quote is ready for your day.
You: /fakta
Hexora: Space facts come from local data.
You: /catatan Buy coffee
Hexora: The note is stored on this device.
You: /tambahtodo Learn Python
Hexora: The task was added locally.
You: /password
Hexora: A random password candidate was generated.
You: /dadu
Hexora: The die shows five.
You: /suit batu
Hexora: Let us play; I chose scissors.
You: /kuis
Hexora: The question comes from the local question bank.
You: I feel sad
Hexora: Take your time; tell me what feels hardest.
You: my name is Nara
Hexora: I can store that name in the local profile.
You: /profil
Hexora: Your locally stored profile is shown.
You: /warna
Hexora: Nebula purple is my favorite color.
You: /luarangkasa
Hexora: A nebula is an interstellar cloud of gas and dust.
You: /motivasi
Hexora: Choose one small step and begin.
You: /keluar
Hexora: See you in the next orbit!
```


<a id="all-50-slash-commands"></a>
## 🟣 All 50 Slash Commands

Use `/help` or `/menu` in the CLI to render the same command registry as a terminal table.

| Command | Description | Example |
| --- | --- | --- |
| /help | Tampilkan tabel seluruh perintah. | /help |
| /menu | Tampilkan menu ringkas perintah. | /menu |
| /status | Tampilkan status Hexora. | /status |
| /keluar | Tutup sesi interaktif. | /keluar |
| /hapus | Hapus riwayat percakapan aktif. | /hapus |
| /bersihkan | Bersihkan layar terminal. | /bersihkan |
| /waktu | Tampilkan waktu lokal. | /waktu |
| /tanggal | Tampilkan tanggal lokal. | /tanggal |
| /hari | Tampilkan nama hari. | /hari |
| /hitung | Hitung ekspresi: /hitung 12 * (4 + 3) | /hitung 12 * (4 + 3) |
| /konversi | Konversi panjang, massa, atau suhu. | /konversi 10 meter ke centimeter |
| /suhu | Konversi suhu: /suhu 100 celsius fahrenheit | /suhu 0 celsius fahrenheit |
| /jarak | Konversi jarak: /jarak 10 meter centimeter | /jarak 3 kilometer meter |
| /berat | Konversi berat: /berat 2 kilogram gram | /berat 2 kilogram gram |
| /matauang | Konversi mata uang dari tabel lokal. | /matauang 1 usd ke idr |
| /candaan | Tampilkan candaan lokal. | /candaan |
| /quote | Tampilkan kutipan motivasi. | /quote |
| /fakta | Tampilkan fakta acak. | /fakta |
| /cerita | Tampilkan cerita singkat. | /cerita |
| /pantun | Tampilkan pantun. | /pantun |
| /tebak | Mulai tebak kata. | /tebak nebula |
| /catatan | Simpan catatan: /catatan isi catatan | /catatan Ide proyek |
| /lihatcatatan | Tampilkan seluruh catatan. | /lihatcatatan |
| /hapuscatatan | Hapus catatan: /hapuscatatan 1 | /hapuscatatan 1 |
| /todo | Tampilkan daftar tugas. | /todo |
| /tambahtodo | Tambah tugas: /tambahtodo belajar | /tambahtodo Baca API |
| /selesaitodo | Selesaikan tugas: /selesaitodo 1 | /selesaitodo 1 |
| /password | Buat kata sandi aman. | /password |
| /acak | Angka acak: /acak 1 100 | /acak 1 100 |
| /koin | Lempar koin. | /koin |
| /dadu | Lempar dadu. | /dadu |
| /game | Tampilkan daftar permainan. | /game |
| /tebakangka | Mulai tebak angka. | /tebakangka 50 |
| /suit | Suit: /suit batu | /suit batu |
| /kuis | Mulai atau lanjutkan kuis. | /kuis |
| /mood | Tampilkan emosi Hexora. | /mood |
| /profil | Tampilkan ingatan profil. | /profil |
| /ingat | Simpan ingatan: /ingat nama Raka | /ingat nama Nara |
| /lupa | Hapus satu ingatan profil. | /lupa nama |
| /warna | Tampilkan daftar warna. | /warna |
| /ungu | Tampilkan pesan bertema ungu. | /ungu |
| /luarangkasa | Tampilkan fakta luar angkasa. | /luarangkasa |
| /bintang | Tampilkan bintang acak. | /bintang |
| /motivasi | Tampilkan motivasi. | /motivasi |
| /semangat | Berikan dukungan semangat. | /semangat |
| /galau | Berikan dukungan saat galau. | /galau |
| /versi | Tampilkan versi Hexora. | /versi |
| /tentang | Tampilkan identitas Hexora. | /tentang |
| /pembuat | Tampilkan informasi pembuat. | /pembuat |
| /fitur | Tampilkan ringkasan fitur. | /fitur |

<a id="complete-repository-structure"></a>
## 🟣 Complete Repository Structure

```text
hexora-ai-assistant/
├── .env.example
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   ├── feature_request.md
│   │   └── question.md
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       ├── lint.yml
│       └── python.yml
├── .gitignore
├── AUTHORS.md
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── Dockerfile
├── LICENSE
├── Makefile
├── README.md
├── README_EN.md
├── SECURITY.md
├── SUPPORT.md
├── android-tutorial/
│   ├── AndroidManifest.xml
│   ├── README.md
│   ├── build-apk.sh
│   ├── res/values/strings.xml
│   └── src/id/hexora/tutorial/MainActivity.java
├── config.py
├── data/
│   ├── __init__.py
│   ├── dictionary.json
│   ├── facts.json
│   ├── jokes.json
│   ├── quiz.json
│   ├── quotes.json
│   └── responses.json
├── docker-compose.yml
├── docs/
│   ├── api.md
│   ├── arsitektur.md
│   ├── cara_install.md
│   ├── cara_pakai.md
│   ├── daftar_perintah.md
│   ├── faq.md
│   ├── index.md
│   ├── roadmap.md
│   └── troubleshooting.md
├── examples/
│   ├── __init__.py
│   ├── contoh_catatan.py
│   ├── contoh_chat.py
│   └── contoh_kalkulator.py
├── features/
│   ├── __init__.py
│   ├── calculator.py
│   ├── converter.py
│   ├── dictionary.py
│   ├── facts.py
│   ├── games.py
│   ├── jokes.py
│   ├── notes.py
│   ├── password_gen.py
│   ├── qr_text.py
│   ├── quiz.py
│   ├── quotes.py
│   ├── reminder.py
│   ├── story.py
│   ├── todo.py
│   └── translator_fake.py
├── hexora/
│   ├── __init__.py
│   ├── commands/
│   │   ├── __init__.py
│   │   ├── basic.py
│   │   ├── fun.py
│   │   ├── slash.py
│   │   ├── system.py
│   │   └── tools.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── brain.py
│   │   ├── chatbot.py
│   │   ├── context.py
│   │   ├── emotions.py
│   │   ├── memory.py
│   │   ├── personality.py
│   │   └── session.py
│   ├── language/
│   │   ├── __init__.py
│   │   ├── indonesia.py
│   │   ├── keywords.py
│   │   ├── sentiment.py
│   │   └── slang.py
│   └── ui/
│       ├── __init__.py
│       ├── banner.py
│       ├── colors.py
│       ├── menu.py
│       └── typing.py
├── main.py
├── pyproject.toml
├── requirements-dev.txt
├── requirements.txt
├── scripts/
│   ├── install.bat
│   ├── install.sh
│   └── run.bat
├── setup.py
└── tests/
    ├── __init__.py
    ├── test_calculator.py
    ├── test_chatbot.py
    ├── test_converter.py
    ├── test_data.py
    ├── test_games.py
    ├── test_memory.py
    └── test_personality.py
```


<a id="architecture-overview"></a>
## 🟣 Architecture Overview

```text
Terminal input
    │
    ▼
main.py — options, banner, spinner, output
    │
    ▼
HexoraChatbot.respond(message)
    ├── SlashCommands — explicit command routing
    ├── profile handlers — persistent profile access
    ├── Basic/Fun/Tools/System — natural command patterns
    └── Brain — keywords, mood, local response selection
              │
              ▼
         Memory + Session + JSON catalogs
```

| Layer | Responsibility | Representative modules |
| --- | --- | --- |
| CLI | Input, options, output | `main.py`, `hexora/ui/` |
| Orchestration | Coordinate a response | `hexora/core/chatbot.py` |
| Routing | Dispatch explicit and natural commands | `hexora/commands/` |
| Domain features | Math, conversion, persistence, games | `features/` |
| Language | Normalize Indonesian and detect cues | `hexora/language/` |
| Persistence | Conversation and profile JSON | `hexora/core/memory.py` |
| Catalogs | Jokes, facts, quotes, quiz, dictionary | `data/` |
One request flows through input normalization, session recording, slash routing, profile handling, natural command routing or Brain response generation, memory persistence, and terminal output. The order is deliberate: explicit commands should not be reinterpreted as free-form conversation.


<a id="explanation-of-every-module"></a>
## 🟣 Explanation of Every Module

| Module or path | Purpose |
| --- | --- |
| `main.py` | CLI entry point, flags, interactive loop, one-shot chat. |
| `config.py` | Environment-backed paths, locale labels, runtime directories. |
| `core/chatbot.py` | Coordinates session, commands, brain, and memory. |
| `core/brain.py` | Rule-based reply selection and profile phrase handling. |
| `core/memory.py` | Conversation records and persistent profile JSON. |
| `core/personality.py` | Greeting by local time and tone modes. |
| `core/emotions.py` | Seven Hexora moods and lightweight user emotion cues. |
| `core/context.py` | Short-lived keyword context. |
| `core/session.py` | UUID session metadata and role-based messages. |
| `language/indonesia.py` | Text normalization and token helpers. |
| `language/slang.py` | Local slang normalization. |
| `language/sentiment.py` | Lexicon-based positive/negative score. |
| `language/keywords.py` | Local phrase categories. |
| `commands/slash.py` | Registry, help table, and 50 slash handlers. |
| `commands/basic.py` | Basic natural-language command patterns. |
| `commands/fun.py` | Jokes, quote, facts, and story routes. |
| `commands/tools.py` | Calculator, converter, notes, todo natural routes. |
| `commands/system.py` | Runtime diagnostics and status text. |
| `ui/banner.py` | ASCII cosmic banner. |
| `ui/colors.py` | ANSI color helpers. |
| `ui/typing.py` | Typewriter and loading animation. |
| `ui/menu.py` | Text menu formatter. |
| `features/calculator.py` | Restricted AST arithmetic. |
| `features/converter.py` | Length, mass, and temperature conversions. |
| `features/notes.py` | Local JSON note store. |
| `features/todo.py` | Local JSON task store. |
| `features/reminder.py` | Local reminder records. |
| `features/password_gen.py` | Password candidate generation using `secrets`. |
| `features/qr_text.py` | URL-safe encoded payload and fingerprint. |
| `features/translator_fake.py` | Small offline phrase mapping, not a full translator. |
| `features/dictionary.py` | Local Indonesian word lookup. |
| `features/games.py` | Guessing and random-choice helpers. |
| `features/quiz.py` | Question bank reader and answer checking. |
| `features/jokes.py` | Joke catalog provider. |
| `features/quotes.py` | Quote catalog provider. |
| `features/facts.py` | Fact catalog provider. |
| `features/story.py` | Short local story generator. |
| `data/*.json` | Editable local content catalogs. |
| `tests/` | Unit, integration, and dataset contract checks. |
| `examples/` | Runnable demonstrations of chat, calculator, and notes. |
| `scripts/` | Windows and POSIX helper scripts. |
| `.github/workflows/` | GitHub Actions test and lint workflows. |
| `docs/` | Indonesian user and contributor guides. |

<a id="language-and-personality"></a>
## 🟣 Language and Personality

Hexora speaks Indonesian-first in a casual register. Slang detection is dictionary-based and incomplete. Long context, irony, regional language, typos, and ambiguous phrases can produce an unexpected reply.

The seven character mood labels are happy, energetic, ordinary, bored, sleepy, sad, and annoyed. Local time and cue words influence the chosen category. Mood detection is heuristic, not a medical or psychological assessment.


<a id="offline-data-catalogs"></a>
## 🟣 Offline Data Catalogs

| File | Shape | Purpose |
| --- | --- | --- |
| `data/jokes.json` | Array of strings | Indonesian jokes. |
| `data/quotes.json` | Array of strings | Motivational quotes. |
| `data/facts.json` | Array of strings | Space and purple-related facts. |
| `data/quiz.json` | Array of objects | Question, choices, answer. |
| `data/dictionary.json` | String-to-string object | Word definitions. |
| `data/responses.json` | Mood-to-array object | Hexora response variations. |
Use UTF-8 and preserve the existing shape. Validate JSON with `python -m json.tool data/quiz.json`; dataset contract tests are in `tests/test_data.py`.


<a id="privacy-and-data-retention"></a>
## 🟣 Privacy and Data Retention

| Path | Contents | User control |
| --- | --- | --- |
| .hexora_memory/profile.json | User attributes | Review, back up, forget selected keys. |
| .hexora_memory/memory.json | Conversation records | Use Memory APIs or manage the local file. |
| .hexora_notes.json | Notes | List/remove using commands or store API. |
| .hexora_todo.json | Tasks and completion flags | Complete/remove using TodoStore. |
| .hexora_reminders.json | Reminder items | Manage the local file and reminder feature. |
These files can contain personal information. Do not attach them to public issues. `/hapus` clears conversation records; profile, notes, and tasks are separate stores and are not automatically erased by that command.


<a id="configuration"></a>
## 🟣 Configuration

| Variable | Default | Meaning |
| --- | --- | --- |
| `HEXORA_APP_NAME` | `Hexora AI` | Display name. |
| `HEXORA_VERSION` | `1.0.0` | Displayed version value. |
| `HEXORA_DATA_DIR` | Project `data/` | Catalog directory label. |
| `HEXORA_MEMORY_DIR` | `.hexora_memory` | Memory and profile directory. |
| `HEXORA_LANGUAGE` | `id-ID` | Language label. |
| `HEXORA_TIMEZONE` | `Asia/Jakarta` | Timezone label. |
| `HEXORA_DEBUG` | `0` | Debug setting. |
The Python process reads environment variables through `config.py`. Copying `.env.example` to `.env` does not itself load that file; export variables in the shell, IDE, service, or Docker Compose environment.


<a id="testing-and-development"></a>
## 🟣 Testing and Development

```bash
python -m pip install -r requirements-dev.txt
pytest -q
ruff check .
ruff format --check .
```

Add focused tests when behavior changes. For persistent stores, use temporary paths so tests do not overwrite a contributor’s profile or notes. Update the Indonesian docs and this English guide together when user-facing behavior changes.


<a id="roadmap-10-through-50"></a>
## 🟣 Roadmap: 1.0 through 5.0

| Version | Theme | Direction |
| --- | --- | --- |
| 1.0 | Nebula CLI | Offline terminal foundation, JSON catalogs, commands, tests, docs. |
| 2.0 | Stable Orbit | Versioned persistence, import/export, broader CI. |
| 3.0 | Plugin Galaxy | Opt-in local extensions with explicit permissions. |
| 4.0 | Observatory | Accessibility, terminal navigation, documented stable API. |
| 5.0 | Offline Universe | Optional local model adapters and user-controlled knowledge packs. |
Roadmap entries are proposals, not delivery promises. Privacy, offline defaults, tests, and compatibility remain evaluation criteria.


<a id="changelog"></a>
## 🟣 Changelog

| Milestone | Summary |
| --- | --- |
| 1.0.0 | Initial Python monorepo, CLI, local utility features, docs, and CI. |
| Character update | Persistent profile, seven mood categories, and richer local responses. |
| Command update | Fifty slash commands and terminal help table. |
| Dataset update | Expanded jokes, quotes, facts, quiz, dictionary, and response catalogs. |
See `CHANGELOG.md` for repository-maintained change notes. This summary is not a claim that each milestone has a published Git tag.


<a id="contributing"></a>
## 🟣 Contributing

1. Read `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md`.
2. Create a focused branch.
3. Add or update tests for behavior changes.
4. Run `pytest -q` and `ruff check .`.
5. Update relevant documentation in Indonesian and English.
6. Open a pull request using the repository template.

Do not include secrets, personal profile files, unauthorized copyrighted data, or runtime JSON in a contribution. Report security vulnerabilities through `SECURITY.md`.


<a id="faq-20-questions"></a>
## 🟣 FAQ: 20 Questions


### 🟣 FAQ 01 — Is Hexora a large language model?

No. Built-in replies use local rules and catalogs.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 02 — Does it need an API key?

No API key is used by built-in features.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 03 — Does runtime need internet?

No, once source and runtime prerequisites are available.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 04 — Which Python version is required?

Python 3.10 or newer.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 05 — Are there runtime dependencies?

No third-party runtime dependencies are listed.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 06 — Where is the profile stored?

In `profile.json` under the configured local memory directory.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 07 — Is profile data uploaded?

There is no built-in upload path; protect local files and backups.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 08 — How do I forget a profile field?

Use `/lupa key`, for example `/lupa nama`.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 09 — Does `/hapus` delete notes?

No. It clears conversation records, not notes, tasks, or profile.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 10 — How do I list commands?

Run `/help` or `/menu` in the interactive session.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 11 — Does Hexora understand every slang phrase?

No. Detection is limited to local dictionaries and patterns.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 12 — Is mood detection a diagnosis?

No. It is a lightweight heuristic for conversational tone.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 13 — Is currency conversion live?

No. It uses fixed demonstration values.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 14 — Does the quiz hide its answer?

Current implementation may display the answer with the question.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 15 — Are generated passwords stored?

The password command returns a candidate and does not intentionally persist it.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 16 — Can I edit jokes or facts?

Yes, edit the corresponding JSON shape and run dataset tests.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 17 — Can I import Hexora from Python?

Yes, import `HexoraChatbot` or a standalone feature.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 18 — Is Docker mandatory?

No.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 19 — What is the primary documentation language?

Indonesian; this file is its English companion.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


### 🟣 FAQ 20 — How do I report security issues?

Follow the private reporting guidance in `SECURITY.md`.
For implementation-specific behavior, check the relevant source and tests. Do not include private user data in a public report.


<a id="troubleshooting-15-issues"></a>
## 🟣 Troubleshooting: 15 Issues


### 🟣 Issue 01 — Python command is missing

**Suggested action:** Try `python3 --version` or Windows `py --version`; install a supported interpreter and verify PATH.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 02 — Python version is too old

**Suggested action:** Create a new virtual environment with Python 3.10 or newer.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 03 — venv module is missing

**Suggested action:** Install the OS distribution package that provides Python venv, then retry environment creation.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 04 — PowerShell blocks activation

**Suggested action:** Run the venv interpreter directly or use Command Prompt; avoid changing a global policy blindly.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 05 — ModuleNotFoundError

**Suggested action:** Activate the project environment and run commands from the repository root.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 06 — ANSI colors are absent

**Suggested action:** Use a terminal with ANSI support; commands continue to work without colors.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 07 — Banner characters look broken

**Suggested action:** Choose a Unicode monospace font or ignore the visual banner and use text commands.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 08 — Profile is not saved

**Suggested action:** Check `HEXORA_MEMORY_DIR`, directory permissions, and JSON syntax.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 09 — Notes seem to disappear

**Suggested action:** Check the working directory for `.hexora_notes.json`; paths are local to where the app runs.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 10 — Todo list differs between shells

**Suggested action:** The working directory may differ; check `.hexora_todo.json` in each location.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 11 — Calculator rejects an expression

**Suggested action:** Use supported arithmetic operators and parentheses; calls, names, and attributes are intentionally rejected.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 12 — Division by zero

**Suggested action:** Change the denominator; the calculator reports this invalid operation.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 13 — Converter does not recognize a unit

**Suggested action:** Use a unit in `features/converter.py` and follow `value source to target` syntax.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 14 — Currency result is unexpected

**Suggested action:** Rates are static demonstration values, not a live quote.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


### 🟣 Issue 15 — pytest or Ruff is missing

**Suggested action:** Install `requirements-dev.txt` in the active virtual environment.
**Verify:** repeat the smallest relevant command or run the corresponding focused test. Remove personal values from any diagnostic output before sharing it.


<a id="security"></a>
## 🟣 Security

- Never commit API credentials, tokens, passwords, or private profile files.
- Protect local JSON files and backup media as personal data.
- Keep the calculator AST allowlist; do not replace it with `eval()`.
- Review shell scripts and Docker volume mounts before use.
- Use the private reporting procedure in `SECURITY.md` for vulnerabilities.
- Do not treat mood detection or generated text as professional advice.


<a id="license"></a>
## 🟣 License

Hexora AI Assistant is distributed under the MIT License. Read [`LICENSE`](LICENSE) for the complete terms and warranty disclaimer.


<a id="credits"></a>
## 🟣 Credits

- The Python community and Python Software Foundation for the language ecosystem.
- Project maintainers and contributors who improve code, tests, data, and documentation.
- Users who submit reproducible issues and thoughtful feedback.
- Open-source communities sharing practices for privacy and maintainability.


<a id="sponsors"></a>
## 🟣 Sponsors

No official sponsor or donation channel is configured in this repository at the time of writing. Contributions, documentation improvements, reviews, and reproducible bug reports are welcome. Verify any future sponsorship link with the project maintainers before sending funds.


<a id="closing"></a>
## 🟣 Closing

```text
Stay curious.
Keep private data private.
Start with one small step.
See you in the next orbit. 💜
```

[⬆ Back to the top](#hexora-ai-assistant)


<a id="practical-reference-all-commands"></a>
## 🟣 Practical Reference: All Commands

Use `/help` for the live terminal table. Each command entry below documents a useful invocation and its expected class of result.


### 🟣 01. `/help`

**Purpose:** Tampilkan tabel seluruh perintah.
**Example:** `/help`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 02. `/menu`

**Purpose:** Tampilkan menu ringkas perintah.
**Example:** `/menu`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 03. `/status`

**Purpose:** Tampilkan status Hexora.
**Example:** `/status`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 04. `/keluar`

**Purpose:** Tutup sesi interaktif.
**Example:** `/keluar`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 05. `/hapus`

**Purpose:** Hapus riwayat percakapan aktif.
**Example:** `/hapus`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 06. `/bersihkan`

**Purpose:** Bersihkan layar terminal.
**Example:** `/bersihkan`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 07. `/waktu`

**Purpose:** Tampilkan waktu lokal.
**Example:** `/waktu`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 08. `/tanggal`

**Purpose:** Tampilkan tanggal lokal.
**Example:** `/tanggal`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 09. `/hari`

**Purpose:** Tampilkan nama hari.
**Example:** `/hari`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 10. `/hitung`

**Purpose:** Hitung ekspresi: /hitung 12 * (4 + 3)
**Example:** `/hitung 12 * (4 + 3)`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 11. `/konversi`

**Purpose:** Konversi panjang, massa, atau suhu.
**Example:** `/konversi 10 meter ke centimeter`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 12. `/suhu`

**Purpose:** Konversi suhu: /suhu 100 celsius fahrenheit
**Example:** `/suhu 0 celsius fahrenheit`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 13. `/jarak`

**Purpose:** Konversi jarak: /jarak 10 meter centimeter
**Example:** `/jarak 3 kilometer meter`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 14. `/berat`

**Purpose:** Konversi berat: /berat 2 kilogram gram
**Example:** `/berat 2 kilogram gram`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 15. `/matauang`

**Purpose:** Konversi mata uang dari tabel lokal.
**Example:** `/matauang 1 usd ke idr`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 16. `/candaan`

**Purpose:** Tampilkan candaan lokal.
**Example:** `/candaan`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 17. `/quote`

**Purpose:** Tampilkan kutipan motivasi.
**Example:** `/quote`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 18. `/fakta`

**Purpose:** Tampilkan fakta acak.
**Example:** `/fakta`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 19. `/cerita`

**Purpose:** Tampilkan cerita singkat.
**Example:** `/cerita`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 20. `/pantun`

**Purpose:** Tampilkan pantun.
**Example:** `/pantun`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 21. `/tebak`

**Purpose:** Mulai tebak kata.
**Example:** `/tebak nebula`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 22. `/catatan`

**Purpose:** Simpan catatan: /catatan isi catatan
**Example:** `/catatan Ide proyek`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 23. `/lihatcatatan`

**Purpose:** Tampilkan seluruh catatan.
**Example:** `/lihatcatatan`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 24. `/hapuscatatan`

**Purpose:** Hapus catatan: /hapuscatatan 1
**Example:** `/hapuscatatan 1`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 25. `/todo`

**Purpose:** Tampilkan daftar tugas.
**Example:** `/todo`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 26. `/tambahtodo`

**Purpose:** Tambah tugas: /tambahtodo belajar
**Example:** `/tambahtodo Baca API`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 27. `/selesaitodo`

**Purpose:** Selesaikan tugas: /selesaitodo 1
**Example:** `/selesaitodo 1`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 28. `/password`

**Purpose:** Buat kata sandi aman.
**Example:** `/password`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 29. `/acak`

**Purpose:** Angka acak: /acak 1 100
**Example:** `/acak 1 100`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 30. `/koin`

**Purpose:** Lempar koin.
**Example:** `/koin`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 31. `/dadu`

**Purpose:** Lempar dadu.
**Example:** `/dadu`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 32. `/game`

**Purpose:** Tampilkan daftar permainan.
**Example:** `/game`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 33. `/tebakangka`

**Purpose:** Mulai tebak angka.
**Example:** `/tebakangka 50`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 34. `/suit`

**Purpose:** Suit: /suit batu
**Example:** `/suit batu`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 35. `/kuis`

**Purpose:** Mulai atau lanjutkan kuis.
**Example:** `/kuis`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 36. `/mood`

**Purpose:** Tampilkan emosi Hexora.
**Example:** `/mood`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 37. `/profil`

**Purpose:** Tampilkan ingatan profil.
**Example:** `/profil`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 38. `/ingat`

**Purpose:** Simpan ingatan: /ingat nama Raka
**Example:** `/ingat nama Nara`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 39. `/lupa`

**Purpose:** Hapus satu ingatan profil.
**Example:** `/lupa nama`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 40. `/warna`

**Purpose:** Tampilkan daftar warna.
**Example:** `/warna`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 41. `/ungu`

**Purpose:** Tampilkan pesan bertema ungu.
**Example:** `/ungu`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 42. `/luarangkasa`

**Purpose:** Tampilkan fakta luar angkasa.
**Example:** `/luarangkasa`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 43. `/bintang`

**Purpose:** Tampilkan bintang acak.
**Example:** `/bintang`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 44. `/motivasi`

**Purpose:** Tampilkan motivasi.
**Example:** `/motivasi`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 45. `/semangat`

**Purpose:** Berikan dukungan semangat.
**Example:** `/semangat`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 46. `/galau`

**Purpose:** Berikan dukungan saat galau.
**Example:** `/galau`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 47. `/versi`

**Purpose:** Tampilkan versi Hexora.
**Example:** `/versi`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 48. `/tentang`

**Purpose:** Tampilkan identitas Hexora.
**Example:** `/tentang`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 49. `/pembuat`

**Purpose:** Tampilkan informasi pembuat.
**Example:** `/pembuat`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.


### 🟣 50. `/fitur`

**Purpose:** Tampilkan ringkasan fitur.
**Example:** `/fitur`
Command responses are local. Validate user-supplied arguments and note any data change before relying on the result.
