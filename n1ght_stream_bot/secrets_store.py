"""Lokálne úložisko tajomstiev (.env vedľa aplikácie).

Hodnoty sa nikdy neposielajú do chatu ani nelogujú; GUI zobrazuje len to,
či je pole vyplnené. Ukladanie je atomické a zachová ostatné riadky .env.
"""
from __future__ import annotations

import os
import threading
from pathlib import Path

from .config import ROOT

ENV_PATH = Path(os.environ.get("N1GHT_ENV", ROOT / ".env"))
_lock = threading.Lock()

# Polia setup obrazovky: (env kľúč, popisok, je tajomstvo)
SETUP_FIELDS: list[tuple[str, str, bool]] = [
    ("KICK_CLIENT_ID", "Kick Client ID", False),
    ("KICK_CLIENT_SECRET", "Kick Client Secret", True),
    ("KICK_PUBLIC_URL", "Verejná HTTPS URL pre webhooky (tunel)", False),
    ("NGROK_STATIC_DOMAIN",
     "ngrok statická doména (napr. nieco.ngrok-free.app)", False),
    ("NGROK_AUTHTOKEN", "ngrok authtoken", True),
    ("TWITCH_CLIENT_ID", "Twitch Client ID", False),
    ("TWITCH_CLIENT_SECRET", "Twitch Client Secret", True),
    ("TWITCH_BROADCASTER_ID", "Twitch ID tvojho kanála (doplní sa samo)", False),
    ("YOUTUBE_CLIENT_ID", "YouTube (Google) Client ID", False),
    ("YOUTUBE_CLIENT_SECRET", "YouTube (Google) Client Secret", True),
    ("DISCORD_WEBHOOK_URL", "Discord webhook URL (clip/oznámenia)", True),
    ("DISCORD_CLIENT_ID", "Discord Application ID (pre invite link)", False),
    ("DISCORD_BOT_TOKEN", "Discord bot token (modul, len lokálne)", True),
]

# Tokeny, ktoré spravuje OAuth flow (GUI ich len zobrazuje ako stav)
TOKEN_KEYS = [
    "KICK_ACCESS_TOKEN", "KICK_REFRESH_TOKEN", "KICK_TOKEN_EXPIRES_AT",
    "KICK_BROADCASTER_USER_ID", "KICK_CONNECTED_USER_ID",
    "KICK_CONNECTED_USERNAME",
    "TWITCH_ACCESS_TOKEN", "TWITCH_REFRESH_TOKEN", "TWITCH_TOKEN_EXPIRES_AT",
    "TWITCH_BOT_USER_ID",
    "YOUTUBE_ACCESS_TOKEN", "YOUTUBE_REFRESH_TOKEN", "YOUTUBE_TOKEN_EXPIRES_AT",
    "YOUTUBE_LIVE_CHAT_ID", "YOUTUBE_CHANNEL_ID",
]


def read_env_file(path: Path | None = None) -> dict[str, str]:
    path = path or ENV_PATH
    values: dict[str, str] = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                values[key.strip()] = value.strip()
    return values


def load_into_environ(path: Path | None = None) -> None:
    for key, value in read_env_file(path).items():
        os.environ.setdefault(key, value)


def save_values(values: dict[str, str], path: Path | None = None) -> None:
    """Uloží hodnoty do .env (prázdna hodnota kľúč vymaže) a do os.environ."""
    path = path or ENV_PATH
    with _lock:
        current = read_env_file(path)
        for key, value in values.items():
            value = (value or "").strip()
            if value:
                current[key] = value
                os.environ[key] = value
            else:
                current.pop(key, None)
                os.environ.pop(key, None)
        lines = ["# N1GHT Bot – lokálne tajomstvá. NIKDY nezdieľaj ani neposielaj do chatu!"]
        lines += [f"{key}={value}" for key, value in sorted(current.items())]
        tmp = path.with_suffix(".env.tmp")
        tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
        try:
            tmp.chmod(0o600)
        except OSError:
            pass
        tmp.replace(path)


def setup_status() -> dict:
    """Stav pre GUI: len či je vyplnené, nikdy samotné hodnoty tajomstiev.

    Netajné hodnoty (Client ID, verejná URL, ID kanála) sa vrátia, aby ich
    GUI vedelo predvyplniť; tajomstvá sa vrátia len ako boolean.
    """
    fields = []
    for key, label, secret in SETUP_FIELDS:
        value = os.environ.get(key, "").strip()
        fields.append({
            "key": key, "label": label, "secret": secret,
            "set": bool(value), "value": "" if secret else value,
        })
    tokens = {key: bool(os.environ.get(key, "").strip()) for key in TOKEN_KEYS}
    return {"fields": fields, "tokens": tokens, "env_path": str(ENV_PATH)}
