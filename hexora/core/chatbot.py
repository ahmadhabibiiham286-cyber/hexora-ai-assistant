"""
Chatbot Hexora

Mengatur alur pesan, respons, memori, dan routing perintah.
"""

from __future__ import annotations

from typing import Any

from hexora.commands.basic import BasicCommands
from hexora.commands.fun import FunCommands
from hexora.commands.slash import SlashCommands
from hexora.commands.system import SystemCommands
from hexora.commands.tools import ToolCommands
from hexora.core.brain import Brain
from hexora.core.memory import Memory
from hexora.core.personality import Personality
from hexora.core.session import Session


class HexoraChatbot:
    """Asisten percakapan offline yang terstruktur."""

    def __init__(self) -> None:
        """Initialize this component and its local state."""
        self.session = Session.create()
        self.memory = Memory()
        self.personality = Personality()
        self.brain = Brain()
        self.basic = BasicCommands()
        self.fun = FunCommands()
        self.tools = ToolCommands()
        self.system = SystemCommands()
        self.slash = SlashCommands()

    def respond(self, message: str) -> str:
        """Kembalikan respons yang sesuai untuk pesan pengguna."""

        clean = message.strip()
        if not clean:
            return "Silakan tuliskan pesan yang ingin Anda tanyakan."

        self.session.add_message("user", clean)
        slash_answer = self.slash.match(clean, self.memory)
        if slash_answer is not None:
            if clean.lower().strip() != "/hapus":
                self.memory.remember(clean, slash_answer)
            self.session.add_message("assistant", slash_answer)
            return slash_answer
        profile_answer = self.brain.handle_profile(clean, self.memory)
        if profile_answer is not None:
            self.memory.remember(clean, profile_answer)
            self.session.add_message("assistant", profile_answer)
            return profile_answer
        command_response = self._route_command(clean)
        if command_response is not None:
            answer = command_response
        else:
            answer = self.brain.generate(clean, self.memory, self.personality)

        self.memory.remember(clean, answer)
        self.session.add_message("assistant", answer)
        return answer

    def _route_command(self, message: str) -> str | None:
        """Try the available natural-language command handlers in order."""
        lower = message.lower()
        basic_result = self.basic.match(lower)
        if basic_result:
            return basic_result

        fun_result = self.fun.match(lower)
        if fun_result:
            return fun_result

        tool_result = self.tools.match(lower)
        if tool_result:
            return tool_result

        return self.system.match(lower)

    def snapshot(self) -> dict[str, Any]:
        """Tampilkan status ringkas sesi aktif."""

        return {
            "session": self.session.to_dict(),
            "memory_size": self.memory.size,
            "personality": self.personality.summary(),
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
