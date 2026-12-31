"""Jadro bota: príkazy, moderácia, časovače. Bez závislosti na platforme."""
from __future__ import annotations

import re
import time
from collections import defaultdict, deque
from dataclasses import dataclass, field

URL_RE = re.compile(r"(https?://|www\.)[^\s]+|[\w-]+\.(com|sk|cz|net|org|gg|tv|io|xyz|ru|me|co)(/\S*)?", re.I)


@dataclass
class ChatMessage:
    platform: str          # kick | twitch | youtube
    user: str
    text: str
    roles: list[str] = field(default_factory=list)
    message_id: str = ""


@dataclass
class ModerationResult:
    action: str            # allow | delete | timeout
    reason: str = ""
    warning: str = ""


class CommandEngine:
    """Vlastné príkazy typu !discord s cooldownom a zapnutím per platforma."""

    def __init__(self, commands: list[dict]):
        self.commands = {c["name"].lower().lstrip("!"): c for c in commands}
        self._last_used: dict[tuple[str, str], float] = {}

    def handle(self, msg: ChatMessage, now: float | None = None) -> str | None:
        text = msg.text.strip()
        if not text.startswith("!"):
            return None
        name = text[1:].split()[0].lower() if len(text) > 1 else ""
        cmd = self.commands.get(name)
        if not cmd or not cmd.get("enabled", True):
            return None
        if msg.platform not in cmd.get("platforms", [msg.platform]):
            return None
        now = time.monotonic() if now is None else now
        key = (msg.platform, name)
        cooldown = float(cmd.get("cooldown_seconds", 0))
        if now - self._last_used.get(key, -1e18) < cooldown:
            return None
        self._last_used[key] = now
        return cmd["response"].replace("{user}", msg.user)


class Moderator:
    """Spam / caps / linky / zakázané slová. Vracia akciu, vykoná ju adaptér."""

    def __init__(self, rules: dict):
        self.rules = rules
        self._recent: dict[tuple[str, str], deque] = defaultdict(deque)

    def _exempt(self, msg: ChatMessage) -> bool:
        exempt = {r.lower() for r in self.rules.get("exempt_roles", [])}
        return bool(exempt & {r.lower() for r in msg.roles})

    def check(self, msg: ChatMessage, now: float | None = None) -> ModerationResult:
        rules = self.rules
        if not rules.get("enabled", True) or self._exempt(msg):
            return ModerationResult("allow")
        now = time.monotonic() if now is None else now
        text = msg.text.strip()
        lower = text.lower()
        warning = rules.get("warning_message", "").replace("{user}", msg.user)

        for word in rules.get("banned_words", []):
            if word and word.lower() in lower:
                return ModerationResult("timeout", f"zakázané slovo: {word}", warning)

        if rules.get("links_enabled", True):
            for match in URL_RE.finditer(text):
                url = match.group(0).lower()
                if not any(domain in url for domain in rules.get("allowed_domains", [])):
                    return ModerationResult("delete", "nepovolený link", warning)

        if rules.get("caps_enabled", True) and len(text) >= int(rules.get("caps_min_length", 10)):
            letters = [c for c in text if c.isalpha()]
            if letters and sum(c.isupper() for c in letters) / len(letters) >= float(rules.get("caps_ratio", 0.8)):
                return ModerationResult("delete", "priveľa veľkých písmen", warning)

        if rules.get("spam_enabled", True):
            window = float(rules.get("spam_window_seconds", 30))
            history = self._recent[(msg.platform, msg.user.lower())]
            while history and now - history[0][0] > window:
                history.popleft()
            history.append((now, lower))
            repeats = sum(1 for _, t in history if t == lower)
            if repeats > int(rules.get("spam_repeat_limit", 3)):
                return ModerationResult("timeout", "spam (opakované správy)", warning)

        return ModerationResult("allow")


class TimerEngine:
    """Časované správy; voliteľne len keď chat žije (min_chat_lines)."""

    def __init__(self, timers: list[dict]):
        self.timers = timers
        self._last_sent: dict[str, float] = {}
        self._chat_lines = 0

    def note_chat_line(self) -> None:
        self._chat_lines += 1

    def due(self, platform: str, now: float | None = None) -> list[str]:
        now = time.monotonic() if now is None else now
        out: list[str] = []
        for timer in self.timers:
            if not timer.get("enabled", True) or platform not in timer.get("platforms", [platform]):
                continue
            key = f"{platform}:{timer['name']}"
            interval = float(timer.get("interval_minutes", 15)) * 60
            if key not in self._last_sent:
                self._last_sent[key] = now  # prvý interval od štartu, nie hneď
                continue
            if now - self._last_sent[key] < interval:
                continue
            if self._chat_lines < int(timer.get("min_chat_lines", 0)):
                continue
            self._last_sent[key] = now
            self._chat_lines = 0
            out.append(timer["message"])
        return out
