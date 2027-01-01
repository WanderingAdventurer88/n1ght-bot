"""Clip príkaz (!clip) – vytvorenie klipu cez API platformy.

Twitch: Helix POST /clips?broadcaster_id=... vyžaduje scope
clips:edit na tokene a kanál musí byť live (alebo mať VOD). Ak token
scope nemá (pripojený pred touto verziou), Twitch vráti 401 a bot
v chate povie, že treba znova Pripojiť Twitch v Setupe.

Kick a YouTube oficiálne API na vytvorenie klipu pre botov neponúkajú,
preto bot namiesto falošného sľubu zrozumiteľne povie, že klip treba
spraviť ručne tlačidlom na stránke streamu.
"""
from __future__ import annotations

import threading
import time

from .config import env
from .engine import ChatMessage, _resolve_language
from .i18n import t
from .features import is_mod
from .http_util import request_json

SUB_ROLES = {"subscriber", "sub", "member", "sponsor", "founder",
             "tier1", "tier2", "tier3"}


class ClipService:
    def __init__(self, http=None, language=None,
                 config_provider=None):
        self._http = http or request_json
        self._language = language
        self._config_provider = config_provider
        self._lock = threading.Lock()
        self._last: dict[str, float] = {}

    # ------------------------------------------------------------ oprávnenie
    @staticmethod
    def allowed(msg: ChatMessage, settings: dict,
                language: str = "sk") -> tuple[bool, str]:
        who = str(settings.get("who", "everyone")).lower()
        roles = {r.lower() for r in msg.roles}
        if who == "mods" and not is_mod(msg):
            return False, t("klipy môžu vytvárať len moderátori",
                            language)
        if who == "subs" and not (is_mod(msg) or roles & SUB_ROLES):
            return False, t(
                "klipy môžu vytvárať len subovia/členovia a moderátori",
                language)
        return True, ""

    def cooldown_left(self, platform: str, settings: dict,
                      now: float | None = None) -> int:
        now = time.monotonic() if now is None else now
        cooldown = float(settings.get("cooldown_seconds", 60) or 0)
        with self._lock:
            left = cooldown - (now - self._last.get(platform, -1e18))
        return max(0, int(left) + 1) if left > 0 else 0

    def _mark(self, platform: str, now: float) -> None:
        with self._lock:
            self._last[platform] = now

    # ------------------------------------------------------------ vytvorenie
    def create(self, msg: ChatMessage, settings: dict,
               now: float | None = None,
               language: str | None = None) -> tuple[bool, str, str]:
        """Vracia (ok, správa do chatu, url klipu alebo '')."""
        lang = language or _resolve_language(
            self._language, self._config_provider)
        now = time.monotonic() if now is None else now
        if not settings.get("enabled", True) or \
                msg.platform not in settings.get(
                    "platforms", ["kick", "twitch", "youtube"]):
            return False, "", ""
        ok, reason = self.allowed(msg, settings, lang)
        if not ok:
            return False, t("@{user}, {reason}.", lang,
                            user=msg.user, reason=reason), ""
        left = self.cooldown_left(msg.platform, settings, now)
        if left:
            return False, t(
                "@{user}, ďalší klip bude možný o {left} s.", lang,
                user=msg.user, left=left), ""
        if msg.platform == "twitch":
            ok, text, url = self._twitch_clip(msg, lang)
        elif msg.platform == "kick":
            ok, text, url = False, t(
                "@{user}, Kick zatiaľ nemá oficiálne API na tvorbu "
                "klipov pre botov, klip sprav tlačidlom Clip priamo "
                "na stránke streamu. 🎬", lang, user=msg.user), ""
        elif msg.platform == "youtube":
            ok, text, url = False, t(
                "@{user}, YouTube nemá API na tvorbu klipov pre botov, "
                "klip sprav tlačidlom ✂️ pod videom. 🎬", lang,
                user=msg.user), ""
        else:
            return False, "", ""
        if ok:
            self._mark(msg.platform, now)
        return ok, text, url

    def _twitch_clip(self, msg: ChatMessage,
                     language: str = "sk") -> tuple[bool, str, str]:
        token = env("TWITCH_ACCESS_TOKEN")
        client_id = env("TWITCH_CLIENT_ID")
        broadcaster_id = env("TWITCH_BROADCASTER_ID")
        if not token or not client_id or not broadcaster_id:
            return False, t(
                "@{user}, Twitch nie je pripojený, klip sa nedá "
                "vytvoriť.", language, user=msg.user), ""
        status, data = self._http(
            "POST",
            "https://api.twitch.tv/helix/clips"
            f"?broadcaster_id={broadcaster_id}",
            token=token, headers={"Client-Id": client_id})
        items = data.get("data") or []
        if status in (200, 201, 202) and items and items[0].get("id"):
            clip_id = str(items[0]["id"])
            url = f"https://clips.twitch.tv/{clip_id}"
            return True, t(
                "🎬 Klip vytvorený, @{user}! {url} (chvíľu môže "
                "trvať, kým sa spracuje)", language, user=msg.user,
                url=url), url
        detail = str(data.get("message", ""))[:200]
        if status in (401, 403):
            return False, t(
                "@{user}, klip sa nepodarilo vytvoriť: botovmu Twitch "
                "tokenu chýba oprávnenie clips:edit. Streamer musí "
                "v Setupe znova kliknúť Pripojiť Twitch a povoliť ho.",
                language, user=msg.user), ""
        if status == 404:
            return False, t(
                "@{user}, klip sa nedá vytvoriť – kanál práve nie je "
                "live alebo nemá VOD.", language, user=msg.user), ""
        return False, t(
            "@{user}, klip sa nepodarilo vytvoriť (Twitch HTTP "
            "{status}{detail}).", language, user=msg.user,
            status=status,
            detail=": " + detail if detail else ""), ""
