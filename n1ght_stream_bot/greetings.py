"""Uvítanie nových divákov a automatický shoutout pri raide.

Uvítanie: keď divák prvýkrát napíše do chatu (Kick/Twitch/YouTube),
bot ho raz privíta @menom. Uvítaní sa pamätajú v welcomed-users.json
vedľa aplikácie, takže po reštarte bota sa nikto nevíta znova.
Moderátori, majiteľ kanála a bot účet sa nevítajú. Cooldown medzi
dvoma uvítaniami chráni chat pred spamom (napr. keď raid prinesie
desiatky nových ľudí naraz – privíta sa prvý, ostatní sa len
zapamätajú bez správy).

Raid shoutout: Twitch posiela raid cez EventSub (channel.raid),
bot poďakuje v chate a dá odkaz na kanál raidera. Kick oficiálny
raid/host webhook nemá (verejné Kick API ho neponúka), ale ak by
taká udalosť niekedy prišla, spracuje sa rovnako.
"""
from __future__ import annotations

import json
import os
import re
import threading
import time
from pathlib import Path

from .config import ROOT
from .engine import ChatMessage, _resolve_language
from .i18n import translate_message

WELCOMED_PATH = Path(os.environ.get("N1GHT_WELCOMED_USERS",
                                    ROOT / "welcomed-users.json"))

DEFAULT_WELCOME_MESSAGE = "Vitaj v N1GHT komunite, @{user}! 🌙"
DEFAULT_RAID_MESSAGE = ("🚨 RAID! Ďakujeme @{user} za raid "
                        "s {viewers} divákmi! Choďte ho podporiť: "
                        "{url} 🔥")

# Roly, ktoré sa nevítajú (tím kanála, nie noví diváci).
EXEMPT_ROLES = {"broadcaster", "moderator", "mod", "owner", "admin",
                "staff", "bot"}

RAID_EVENT_TYPES = {"channel.raid", "channel.hosted",
                    "livestream.hosted", "stream.hosted", "raid",
                    "host"}


def _norm(user: str) -> str:
    return str(user or "").strip().lstrip("@").strip().casefold()


def _render(template: str, values: dict) -> str:
    text = str(template or "")
    for key, value in values.items():
        text = text.replace("{" + key + "}", str(value))
    return re.sub(r"\s{2,}", " ", text).strip()


class CommunityGreeter:
    """Stav uvítaní (súbor) + cooldowny + dedup raidov."""

    def __init__(self, welcomed_path: Path | None = None,
                 language=None, config_provider=None):
        self.welcomed_path = welcomed_path or WELCOMED_PATH
        self._language = language
        self._config_provider = config_provider
        self._lock = threading.Lock()
        self._welcomed: set[tuple[str, str]] = self._load()
        self._last_welcome_at: dict[str, float] = {}
        self._recent_raids: dict[tuple[str, str], float] = {}
        self._last_follow_shoutout: dict[str, float] = {}
        self._follow_shoutout_users: dict[tuple[str, str], float] = {}
        self._last_raid_at: dict[str, float] = {}

    # ------------------------------------------------------------ súbor
    def _load(self) -> set[tuple[str, str]]:
        try:
            data = json.loads(
                self.welcomed_path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            return set()
        seen: set[tuple[str, str]] = set()
        if isinstance(data, dict):
            for platform, users in data.items():
                if isinstance(users, list):
                    for user in users:
                        if _norm(user):
                            seen.add((str(platform).lower(),
                                      _norm(user)))
        elif isinstance(data, list):
            for item in data:
                if isinstance(item, dict) and _norm(item.get("user")):
                    seen.add((str(item.get("platform", "")).lower(),
                              _norm(item["user"])))
        return seen

    def _save(self) -> None:
        by_platform: dict[str, list[str]] = {}
        for platform, user in sorted(self._welcomed):
            by_platform.setdefault(platform, []).append(user)
        tmp = self.welcomed_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(by_platform, ensure_ascii=False,
                                  indent=2), encoding="utf-8")
        tmp.replace(self.welcomed_path)

    # ------------------------------------------------------------ uvítanie
    def welcome_for(self, msg: ChatMessage, settings: dict,
                    exempt_users=(), now: float | None = None
                    ) -> str | None:
        """Text uvítania pre prvú správu diváka, inak None.

        Divák sa zapamätá pri prvej správe vždy (aj keď je uvítanie
        vypnuté alebo beží cooldown), aby sa po zapnutí funkcie
        nevítali starí pravidelní diváci a aby raid nezaspamoval chat.
        """
        user = str(msg.user or "").strip().lstrip("@").strip()
        key = (msg.platform.lower(), _norm(user))
        if not key[1] or key[1] == "?":
            return None
        roles = {str(r).strip().lower() for r in (msg.roles or [])}
        if roles & EXEMPT_ROLES:
            return None
        if key[1] in {_norm(u) for u in exempt_users if _norm(u)}:
            return None
        now = time.monotonic() if now is None else now
        settings = settings or {}
        with self._lock:
            if key in self._welcomed:
                return None
            self._welcomed.add(key)
            try:
                self._save()
            except OSError:
                pass  # uvítanie nesmie zhodiť spracovanie chatu
            if not settings.get("enabled", True):
                return None
            quiet = max(0.0, float(
                settings.get("raid_quiet_seconds", 0) or 0))
            if quiet and now - self._last_raid_at.get(
                    key[0], -1e18) < quiet:
                return None
            cooldown = max(0.0, float(
                settings.get("cooldown_seconds", 30) or 0))
            last = self._last_welcome_at.get(key[0], -1e18)
            if now - last < cooldown:
                return None
            self._last_welcome_at[key[0]] = now
        template = str(settings.get("message")
                       or DEFAULT_WELCOME_MESSAGE)
        # Preklad pred dosadením {user}: predvolená správa sa
        # preloží, vlastná správa používateľa ostane nedotknutá.
        template = translate_message(template, _resolve_language(
            self._language, self._config_provider))
        text = _render(template, {"user": user,
                                   "platform": msg.platform})
        if not re.search(re.escape("@" + user) + r"(?![\w.-])",
                         text, re.IGNORECASE):
            text = f"@{user} {text}".strip()
        return text or None

    # ------------------------------------------------------------ raid
    def raid_shoutout(self, platform: str, event_type: str,
                      payload: dict, settings: dict,
                      now: float | None = None) -> str | None:
        """Text poďakovania + shoutoutu za raid, inak None."""
        if str(event_type or "").lower() not in RAID_EVENT_TYPES:
            return None
        settings = settings or {}
        if not settings.get("enabled", True):
            return None
        parsed = parse_raid(platform, payload or {})
        if not parsed:
            return None
        now = time.monotonic() if now is None else now
        try:
            viewers = int(parsed["viewers"] or 0)
        except (TypeError, ValueError):
            viewers = 0
        min_viewers = max(0, int(settings.get("min_viewers", 1) or 0))
        if viewers and viewers < min_viewers:
            return None
        key = (platform.lower(), _norm(parsed["login"]
                                        or parsed["user"]))
        cooldown = max(120.0, float(
            settings.get("cooldown_seconds", 300) or 0))
        with self._lock:
            # EventSub/webhook duplikát aj opakovaný raid toho
            # istého raidera v cooldown okne ignoruj.
            if now - self._recent_raids.get(key, -1e18) < cooldown:
                return None
            self._recent_raids[key] = now
            self._last_raid_at[platform.lower()] = now
        template = str(settings.get("message")
                       or DEFAULT_RAID_MESSAGE)
        template = translate_message(template, _resolve_language(
            self._language, self._config_provider))
        text = _render(template, {
            "user": parsed["user"], "viewers": parsed["viewers"],
            "url": parsed["url"], "platform": platform})
        if not parsed["viewers"]:
            # Bez počtu divákov by „s  divákmi“ vyzeralo zle
            # (rovnako anglické „with  viewers“).
            text = re.sub(r"\bs\s+divákmi\b", "", text)
            if re.search(r"\bwith\s+viewers\b", text):
                text = re.sub(r"\bwith\s+viewers\b", "", text)
                text = re.sub(r"\s+!", "!", text)
            text = re.sub(r"\s{2,}", " ", text).strip()
        if parsed["url"] and parsed["url"] not in text:
            text = f"{text} {parsed['url']}".strip()
        return text or None


def _first_username(*objects) -> str:
    for obj in objects:
        if isinstance(obj, dict):
            name = (obj.get("username") or obj.get("user_name")
                    or obj.get("name") or obj.get("slug")
                    or obj.get("login") or "")
            if str(name).strip():
                return str(name).strip()
        elif obj and str(obj).strip():
            return str(obj).strip()
    return ""


def parse_raid(platform: str, payload: dict) -> dict | None:
    """Z raid udalosti vytiahne {user, login, viewers, url}."""
    platform = str(platform or "").lower()
    user = login = ""
    viewers = ""
    if platform == "twitch":
        # EventSub channel.raid: from_broadcaster_user_login/name,
        # viewers. Odkaz vedie na kanál raidera.
        login = str(payload.get("from_broadcaster_user_login")
                    or "").strip()
        user = str(payload.get("from_broadcaster_user_name")
                   or login).strip()
        viewers = payload.get("viewers", "")
        url = f"https://twitch.tv/{login}" if login else ""
    elif platform == "kick":
        # Kick oficiálny raid webhook nemá; toto je pripravené pre
        # prípadnú budúcu/kompatibilnú udalosť s raiderom/hostom.
        raider = (payload.get("raider") or payload.get("host")
                  or payload.get("hosted") or payload.get("sender")
                  or payload.get("user") or {})
        user = _first_username(
            raider, payload.get("host_username"),
            payload.get("raider_username"), payload.get("username"))
        login = _first_username(
            {"slug": raider.get("slug") if isinstance(raider, dict)
             else ""},
            payload.get("host_slug"), payload.get("raider_slug"),
            user).lower().replace(" ", "")
        viewers = (payload.get("viewers")
                   or payload.get("number_viewers")
                   or payload.get("viewer_count") or "")
        url = f"https://kick.com/{login}" if login else ""
    else:
        return None
    if not user or user == "?":
        return None
    try:
        viewers_text = str(int(viewers)) if int(viewers) > 0 else ""
    except (TypeError, ValueError):
        viewers_text = ""
    return {"user": user, "login": login, "viewers": viewers_text,
            "url": url}


FOLLOW_EVENT_TYPES = {"channel.followed", "channel.follow", "follow",
                      "channel.follower.new"}
DEFAULT_FOLLOW_MESSAGE = ("💜 Ďakujeme za follow, @{user}! "
                          "Vitaj v komunite 🎮")
# Starý predvolený text (s odkazom na kanál) sa pri načítaní
# nahradí novým – Ladislav nechce dávať kanál followera, stačí
# poďakovať. Vlastný text používateľa ostáva nedotknutý.
LEGACY_FOLLOW_MESSAGE = ("💜 Ďakujeme za follow, @{user}! "
                         "Choďte ho podporiť: {url}")


def parse_follow(platform: str, payload: dict) -> dict | None:
    """Z follow udalosti vytiahne {user, login, url}."""
    platform = str(platform or "").lower()
    payload = payload or {}
    if platform == "twitch":
        # EventSub channel.follow: user_login / user_name.
        login = str(payload.get("user_login") or "").strip()
        user = str(payload.get("user_name") or login).strip()
        url = f"https://twitch.tv/{login}" if login else ""
    elif platform == "kick":
        follower = payload.get("follower") or payload.get("user") or {}
        user = _first_username(follower, payload.get("username"))
        login = _first_username(
            {"slug": follower.get("slug")
             if isinstance(follower, dict) else ""}, user)
        login = login.lower().replace(" ", "")
        url = f"https://kick.com/{login}" if login else ""
    elif platform == "youtube":
        # YouTube follow/subscribe udalosť live chat neposiela;
        # pripravené pre prípadný budúci zdroj.
        user = _first_username(payload.get("user"),
                               payload.get("username"))
        login, url = user, ""
    else:
        return None
    if not user or user == "?":
        return None
    return {"user": user, "login": login, "url": url}


def _follow_shoutout(self, platform: str, event_type: str,
                     payload: dict, settings: dict,
                     now: float | None = None) -> str | None:
    """Poďakovanie pri followe (bez kanála), s ochranou proti spamu.

    Globálny cooldown medzi shoutoutmi + dlhší cooldown na toho
    istého používateľa (unfollow/follow spam shoutout nezopakuje).
    """
    if str(event_type or "").lower() not in FOLLOW_EVENT_TYPES:
        return None
    settings = settings or {}
    if not settings.get("follow_enabled", True):
        return None
    parsed = parse_follow(platform, payload or {})
    if not parsed:
        return None
    now = time.monotonic() if now is None else now
    platform = platform.lower()
    global_cd = float(settings.get("cooldown_seconds", 120) or 0)
    user_cd = float(settings.get("user_cooldown_seconds", 3600) or 0)
    user_key = (platform, _norm(parsed["login"] or parsed["user"]))
    with self._lock:
        if now - self._last_follow_shoutout.get(platform, -1e18) \
                < global_cd:
            return None
        if now - self._follow_shoutout_users.get(user_key, -1e18) \
                < user_cd:
            return None
        self._last_follow_shoutout[platform] = now
        self._follow_shoutout_users[user_key] = now
    template = str(settings.get("follow_message")
                   or DEFAULT_FOLLOW_MESSAGE)
    if template.strip() == LEGACY_FOLLOW_MESSAGE:
        template = DEFAULT_FOLLOW_MESSAGE
    template = translate_message(template, _resolve_language(
        self._language, self._config_provider))
    # {url} ostáva dostupné pre vlastný text používateľa, ale
    # bot ho sám nikdy nepridáva – follow = len poďakovanie.
    text = _render(template, {"user": parsed["user"],
                              "url": parsed["url"],
                              "platform": platform})
    return text or None


CommunityGreeter.follow_shoutout = _follow_shoutout
