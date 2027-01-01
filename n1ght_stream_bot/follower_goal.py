"""Cieľ followerov widget (/follower-goal) pre OBS.

Aktuálny počet sa berie z API platformy, kde to ide:
- Twitch: Helix channels/followers (total), treba token so scope
  moderator:read:followers a bot musí byť moderátor kanála.
- Kick: channels endpoint (followers_count), ak ho API vráti.
- YouTube: channels statistics (subscriberCount) vlastného kanála.
Keď API počet nedá, použije sa ručne nastavený počet z dashboardu.
Výsledok sa cachuje na minútu, aby widget nezahltil API.
"""
from __future__ import annotations

import threading
import time

from .config import env
from .http_util import request_json
from .i18n import bot_language, translate_message

CACHE_SECONDS = 60


class FollowerGoal:
    def __init__(self, config_provider, http=None):
        self._config = config_provider
        self._http = http or request_json
        self._lock = threading.Lock()
        self._cache: tuple[float, int | None, str] = (0.0, None, "")

    def settings(self) -> dict:
        return (self._config() or {}).get("follower_goal", {}) or {}

    def state(self, now: float | None = None) -> dict:
        settings = self.settings()
        goal = max(1, int(settings.get("goal", 100) or 100))
        manual = max(0, int(settings.get("manual_current", 0) or 0))
        platform = str(settings.get("platform", "twitch")).lower()
        current, source = manual, "ručne"
        if settings.get("use_api", True):
            api_value, api_source = self._api_count(platform, now)
            if api_value is not None:
                current, source = api_value, api_source
        percent = min(100.0, current * 100.0 / goal) if goal else 0.0
        return {
            "enabled": bool(settings.get("enabled", True)),
            "platform": platform, "current": current, "goal": goal,
            "percent": round(percent, 1),
            # Popisok widgetu v streame: predvolený sa preloží
            # podľa jazyka bota, vlastný ostane nedotknutý.
            "label": translate_message(
                str(settings.get("label") or "Cieľ followerov"),
                bot_language(self._config())),
            "source": source,
        }

    def _api_count(self, platform: str,
                   now: float | None) -> tuple[int | None, str]:
        now = time.monotonic() if now is None else now
        with self._lock:
            cached_at, cached_value, cached_source = self._cache
            if now - cached_at < CACHE_SECONDS:
                return cached_value, cached_source
        value, source = self._fetch(platform)
        with self._lock:
            self._cache = (now, value, source)
        return value, source

    def _fetch(self, platform: str) -> tuple[int | None, str]:
        config = self._config() or {}
        channel = str((config.get("platforms", {}).get(platform, {})
                       or {}).get("channel", "")).strip()
        try:
            if platform == "twitch":
                token, client_id = env("TWITCH_ACCESS_TOKEN"), \
                    env("TWITCH_CLIENT_ID")
                broadcaster_id = env("TWITCH_BROADCASTER_ID")
                if not token or not client_id or not broadcaster_id:
                    return None, ""
                status, data = self._http(
                    "GET", "https://api.twitch.tv/helix/channels/"
                    f"followers?broadcaster_id={broadcaster_id}",
                    token=token, headers={"Client-Id": client_id})
                if status == 200 and isinstance(data.get("total"), int):
                    return int(data["total"]), "Twitch API"
            elif platform == "kick":
                token = env("KICK_ACCESS_TOKEN")
                if not token or not channel:
                    return None, ""
                status, data = self._http(
                    "GET", "https://api.kick.com/public/v1/channels"
                    f"?slug={channel.lower()}", token=token)
                items = data.get("data") or []
                if status == 200 and items:
                    for key in ("followers_count", "follower_count",
                                "followers"):
                        value = items[0].get(key)
                        if isinstance(value, int):
                            return value, "Kick API"
            elif platform == "youtube":
                token = env("YOUTUBE_ACCESS_TOKEN")
                if not token:
                    return None, ""
                status, data = self._http(
                    "GET", "https://www.googleapis.com/youtube/v3/"
                    "channels?part=statistics&mine=true", token=token)
                items = data.get("items") or []
                if status == 200 and items:
                    stats = items[0].get("statistics") or {}
                    value = stats.get("subscriberCount")
                    if value is not None and str(value).isdigit():
                        return int(value), "YouTube API"
        except Exception:  # widget nesmie padnúť kvôli API
            return None, ""
        return None, ""
