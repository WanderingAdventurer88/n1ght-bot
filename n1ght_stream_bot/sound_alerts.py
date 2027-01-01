"""Zvukové alerty za body (!zvuk <meno>) pre OBS widget /sound-alerts.

Vstavané zvuky widget syntetizuje cez WebAudio (netreba žiadne súbory),
vlastné zvuky (.mp3/.wav/.ogg) patria do priečinka ``sounds`` vedľa
appky a meno súboru bez prípony je názov zvuku. Body sa strhnú len
vtedy, keď sa zvuk naozaj zaradí do fronty pre widget.
"""
from __future__ import annotations

import os
import re
import threading
import time
from pathlib import Path

from .config import ROOT
from .i18n import t

SOUNDS_DIR = Path(os.environ.get("N1GHT_SOUNDS", ROOT / "sounds"))
AUDIO_EXTENSIONS = {".mp3": "audio/mpeg", ".wav": "audio/wav",
                    ".ogg": "audio/ogg"}

# Vstavané zvuky: názov -> popis pre chat/dashboard. Samotný zvuk
# vyrába widget (static/sound-alerts.html) podľa názvu.
BUILTIN_SOUNDS = {
    "fanfara": "🎺 Fanfára",
    "bubon": "🥁 Bubny (drumroll)",
    "zvon": "🔔 Zvonček",
    "minca": "🪙 Minca (coin)",
    "laser": "🔫 Laser",
    "potlesk": "👏 Potlesk",
}

_NAME_RE = re.compile(r"^[\w\- ]+$", re.UNICODE)


def normalize_name(raw: str) -> str:
    return str(raw or "").strip().lower().lstrip("!").replace(" ", "-")


def custom_sounds(sounds_dir: Path | None = None) -> dict[str, Path]:
    """Vlastné zvuky z priečinka sounds: názov bez prípony -> súbor."""
    folder = sounds_dir or SOUNDS_DIR
    found: dict[str, Path] = {}
    try:
        entries = sorted(folder.iterdir()) if folder.is_dir() else []
    except OSError:
        return found
    for entry in entries:
        if entry.is_file() and entry.suffix.lower() in AUDIO_EXTENSIONS:
            name = normalize_name(entry.stem)
            if name and _NAME_RE.match(entry.stem):
                found.setdefault(name, entry)
    return found


class SoundAlertManager:
    """Fronta zvukových alertov pre OBS widget + cooldowny a ceny."""

    def __init__(self, sounds_dir: Path | None = None):
        self.sounds_dir = sounds_dir or SOUNDS_DIR
        self._lock = threading.Lock()
        self._queue: list[dict] = []
        self._next_id = 1
        self._last_global = -1e18
        self._last_user: dict[str, float] = {}

    # ------------------------------------------------------------ zoznam
    def available(self) -> dict[str, dict]:
        """{názov: {label, custom}} – vstavané + vlastné súbory."""
        out = {name: {"label": label, "custom": False}
               for name, label in BUILTIN_SOUNDS.items()}
        for name in custom_sounds(self.sounds_dir):
            out[name] = {"label": f"🎧 {name}", "custom": True}
        return out

    def price(self, name: str, settings: dict) -> int:
        prices = settings.get("prices") or {}
        try:
            return max(1, int(prices.get(name, settings.get(
                "default_price", 100))))
        except (TypeError, ValueError):
            return 100

    def custom_file(self, name: str) -> Path | None:
        """Súbor vlastného zvuku; názov sa nikdy neskladá do cesty
        priamo (ochrana pred ../), hľadá sa len medzi nájdenými."""
        return custom_sounds(self.sounds_dir).get(normalize_name(name))

    # ------------------------------------------------------------ fronta
    def try_enqueue(self, name: str, user: str, platform: str,
                    settings: dict, now: float | None = None,
                    language: str = "sk",
                    ) -> tuple[bool, str]:
        """Skontroluje existenciu a cooldowny a zaradí zvuk.

        Vracia (ok, dôvod). Body strháva volajúci až po ok=True,
        prípadne ich vráti, ak strhnutie zlyhá.
        """
        name = normalize_name(name)
        if name not in self.available():
            return False, t("neznámy zvuk", language)
        now = time.monotonic() if now is None else now
        global_cd = float(settings.get("cooldown_seconds", 30) or 0)
        user_cd = float(settings.get("user_cooldown_seconds", 60) or 0)
        user_key = f"{platform}:{str(user).lower()}"
        with self._lock:
            if now - self._last_global < global_cd:
                wait = int(global_cd - (now - self._last_global)) + 1
                return False, t("zvuky majú cooldown, skús o {wait} s",
                                language, wait=wait)
            if now - self._last_user.get(user_key, -1e18) < user_cd:
                wait = int(user_cd - (now - self._last_user[user_key])) + 1
                return False, t("tvoj ďalší zvuk bude možný o {wait} s",
                                language, wait=wait)
            self._last_global = now
            self._last_user[user_key] = now
            self._queue.append({
                "id": self._next_id, "name": name, "user": user,
                "platform": platform,
                "custom": name in custom_sounds(self.sounds_dir),
                "volume": max(0.0, min(1.0, float(
                    settings.get("volume", 0.8) or 0.8))),
            })
            self._next_id += 1
            # Fronta nesmie rásť donekonečna, keď widget v OBS chýba.
            self._queue = self._queue[-20:]
        return True, ""

    def cancel_last(self, name: str, user: str) -> None:
        """Zruší práve zaradený zvuk (keď strhnutie bodov zlyhá)."""
        with self._lock:
            for item in reversed(self._queue):
                if item["name"] == normalize_name(name) and \
                        item["user"] == user:
                    self._queue.remove(item)
                    return

    def state(self, after_id: int = 0) -> dict:
        """Stav pre widget: nové alerty od after_id (widget si pamätá
        posledné prehrané id, po reštarte OBS neprehrá staré znova)."""
        with self._lock:
            events = [dict(e) for e in self._queue if e["id"] > after_id]
            last_id = self._next_id - 1
        return {"events": events, "last_id": last_id,
                "sounds": sorted(self.available())}


MAX_CUSTOM_SOUND_BYTES = 10 * 1024 * 1024


def save_custom_sound(filename: str, data: bytes,
                      sounds_dir: Path | None = None,
                      ) -> tuple[bool, str, str]:
    """Uloží vlastný zvuk nahraný z dashboardu do priečinka sounds.

    Vracia (ok, správa, názov zvuku). Povolené sú len .mp3/.wav/.ogg
    do 10 MB; názov súboru sa sanitizuje, cesta sa nikdy neskladá
    z používateľského vstupu mimo priečinka sounds.
    """
    folder = sounds_dir or SOUNDS_DIR
    raw_name = Path(str(filename or "")).name
    suffix = Path(raw_name).suffix.lower()
    if suffix not in AUDIO_EXTENSIONS:
        return False, "Povolené sú len zvuky .mp3, .wav a .ogg.", ""
    stem = normalize_name(Path(raw_name).stem)
    if not stem or not _NAME_RE.match(stem):
        return False, ("Názov súboru môže mať len písmená, čísla, "
                       "pomlčku a podčiarkovník."), ""
    if stem in BUILTIN_SOUNDS:
        return False, "Tento názov patrí vstavanému zvuku, premenuj súbor.", ""
    if not data:
        return False, "Súbor je prázdny.", ""
    if len(data) > MAX_CUSTOM_SOUND_BYTES:
        return False, "Zvuk môže mať najviac 10 MB.", ""
    try:
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / f"{stem}{suffix}"
        target.write_bytes(data)
    except OSError as exc:
        return False, f"Zvuk sa nepodarilo uložiť: {exc}", ""
    return True, f"Vlastný zvuk {stem} uložený.", stem


def delete_custom_sound(name: str,
                        sounds_dir: Path | None = None,
                        ) -> tuple[bool, str]:
    """Zmaže vlastný zvuk podľa názvu (len z priečinka sounds)."""
    folder = sounds_dir or SOUNDS_DIR
    path = custom_sounds(folder).get(normalize_name(name))
    if path is None:
        return False, "Taký vlastný zvuk neexistuje."
    try:
        path.unlink()
    except OSError as exc:
        return False, f"Zvuk sa nepodarilo zmazať: {exc}"
    return True, f"Vlastný zvuk {normalize_name(name)} zmazaný."


def custom_sound_list(sounds_dir: Path | None = None) -> list[dict]:
    folder = sounds_dir or SOUNDS_DIR
    out = []
    for name, path in sorted(custom_sounds(folder).items()):
        try:
            size = path.stat().st_size
        except OSError:
            size = 0
        out.append({"name": name, "file": path.name, "size": size})
    return out
