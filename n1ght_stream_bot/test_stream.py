"""Testovací stream režim: všetko vyskúšať bez live streamu.

Simuluje follow, sub, raid, chat správu, giveaway, anketu a zvuk
z dashboardu. Nič sa neposiela do reálneho chatu, body ani história
giveaway sa nemenia – giveaway/anketa bežia na izolovaných
enginách s dočasnými súbormi a chat správy idú len do prehľadu
chatu označené ako TEST. Jediný viditeľný efekt vonku je zvuk
v OBS widgete a prípadná Windows notifikácia označená ako test.
"""
from __future__ import annotations

import copy
import random
import tempfile
from pathlib import Path

from . import health
from .config import DEFAULT_CONFIG
from .engine import ChatMessage, CommandEngine
from .features import InteractiveEngine, PointsStore, ShopStore
from .giveaway import GiveawayManager
from .greetings import CommunityGreeter
from .sound_alerts import SoundAlertManager

KINDS = ("follow", "sub", "raid", "chat", "giveaway", "poll",
         "sound", "all")
TEST_USER = "DemoDivák"


def _config(config: dict | None) -> dict:
    cfg = copy.deepcopy(DEFAULT_CONFIG)
    if isinstance(config, dict):
        for key, value in config.items():
            if isinstance(value, dict) and isinstance(cfg.get(key), dict):
                cfg[key] = {**cfg[key], **copy.deepcopy(value)}
            else:
                cfg[key] = copy.deepcopy(value)
    return cfg


def _feed(bot, platform: str, user: str, text: str) -> None:
    feed = getattr(bot, "chat_feed", None)
    if feed is not None:
        feed.add(platform, user, text, test=True)


def _notify(bot, cfg: dict, title: str, body: str) -> None:
    notifier = getattr(bot, "desktop_notifications", None)
    settings = (cfg.get("desktop_notifications") or {})
    if notifier is not None and settings.get("enabled", True) \
            is not False:
        notifier.notify_async("test", f"🧪 TEST {title}", body)


def _follow(cfg, bot) -> dict:
    result = health.demo_follow_shoutout(cfg, "twitch", TEST_USER)
    _feed(bot, "twitch", "TEST",
          f"🧪 TEST follow: @{TEST_USER} dal follow (twitch)")
    if result.get("text"):
        _feed(bot, "twitch", "N1GHT Bot (TEST)", result["text"])
    _notify(bot, cfg, "💜 Nový follow", f"@{TEST_USER} (twitch)")
    return {"ok": bool(result.get("ok")), "kind": "follow",
            "test": True, "text": result.get("text", ""),
            "message": ("🧪 TEST follow: " + (result.get("text")
                        or "shoutout sa nepodarilo vyrobiť.")
                        + " Nič sa neposlalo do reálneho chatu.")}


def _sub(cfg, bot) -> dict:
    template = (cfg.get("notifications") or {}).get(
        "kick_sub", "Ďakujeme za sub, @{user}! 🔥")
    text = str(template).replace("{user}", TEST_USER)
    _feed(bot, "kick", "TEST",
          f"🧪 TEST sub: @{TEST_USER} si kúpil sub (kick)")
    _feed(bot, "kick", "N1GHT Bot (TEST)", text)
    _notify(bot, cfg, "🔥 Nový sub", f"@{TEST_USER} (kick)")
    return {"ok": True, "kind": "sub", "test": True, "text": text,
            "message": (f"🧪 TEST sub: {text} Nič sa neposlalo do "
                        "reálneho chatu.")}


def _raid(cfg, bot) -> dict:
    settings = {**(cfg.get("raid_shoutout") or {}), "enabled": True,
                "min_viewers": 1, "cooldown_seconds": 0}
    payload = {"from_broadcaster_user_login": "demoraider",
               "from_broadcaster_user_name": "DemoRaider",
               "viewers": 42}
    with tempfile.TemporaryDirectory() as tmp:
        greeter = CommunityGreeter(
            welcomed_path=Path(tmp) / "welcomed.json",
            config_provider=lambda: cfg)
        text = greeter.raid_shoutout(
            "twitch", "channel.raid", payload, settings)
    _feed(bot, "twitch", "TEST",
          "🧪 TEST raid: @DemoRaider raidol s 42 divákmi (twitch)")
    if text:
        _feed(bot, "twitch", "N1GHT Bot (TEST)", text)
    _notify(bot, cfg, "🚨 Raid", "@DemoRaider (twitch) – 42 divákov")
    return {"ok": bool(text), "kind": "raid", "test": True,
            "text": text or "",
            "message": ("🧪 TEST raid: " + (text or
                        "raid shoutout sa nepodarilo vyrobiť.")
                        + " Nič sa neposlalo do reálneho chatu.")}


def _chat(cfg, bot) -> dict:
    _feed(bot, "kick", TEST_USER,
          "Ahoj! Toto je testovacia správa 🧪")
    _feed(bot, "twitch", "DemoDiváčka",
          "Zdravím z Twitchu, test chatu 🧪")
    engine = CommandEngine(cfg.get("commands", []),
                           config_provider=lambda: cfg)
    reply = engine.handle(ChatMessage(
        platform="kick", user=TEST_USER, text="!discord"))
    if reply:
        _feed(bot, "kick", "N1GHT Bot (TEST)", f"@{TEST_USER} {reply}")
    return {"ok": True, "kind": "chat", "test": True,
            "text": reply or "",
            "message": ("🧪 TEST chat: dve správy (Kick + Twitch) "
                        "nájdeš v kategórii 🗨️ Chat označené ako "
                        "TEST. Do reálneho chatu sa nič neposlalo.")}


def _giveaway(cfg, bot) -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        manager = GiveawayManager(
            history_path=Path(tmp) / "giveaway-history.json",
            rng=random.Random(42), config_provider=lambda: cfg)
        ok, start_text = manager.start(
            "TEST cena", keyword="!giveaway", duration_minutes=0)
        entrants = [("kick", "DemoDivák", []),
                    ("twitch", "DemoDiváčka", ["subscriber"]),
                    ("kick", "TestHráč", []),
                    ("twitch", "TestFanúšik", ["tier2"])]
        for platform, user, roles in entrants:
            manager.handle_message(ChatMessage(
                platform=platform, user=user, text="!giveaway",
                roles=roles))
        draw_ok, draw_text = manager.draw()
        status = manager.status()
    winner = (status.get("winner") or {}).get("user", "")
    _feed(bot, "kick", "TEST",
          f"🧪 TEST giveaway: {draw_text}")
    return {"ok": bool(ok and draw_ok), "kind": "giveaway",
            "test": True, "winner": winner, "entrants": len(entrants),
            "text": draw_text,
            "message": (f"🧪 TEST giveaway: {len(entrants)} "
                        f"testovacích účastníkov, {draw_text} "
                        "Reálna giveaway, body ani história sa "
                        "nezmenili.")}


def _poll(cfg, bot) -> dict:
    cfg = copy.deepcopy(cfg)
    predictions = cfg.setdefault("predictions", {})
    predictions["enabled"] = True
    platforms = list(predictions.get(
        "platforms", ["kick", "twitch", "youtube"]))
    if "kick" not in platforms:
        platforms.append("kick")
    predictions["platforms"] = platforms
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        engine = InteractiveEngine(
            cfg, points=PointsStore(path=tmp_path / "points.json"),
            shop=ShopStore(path=tmp_path / "shop.json"),
            sound_alerts=SoundAlertManager(sounds_dir=tmp_path))
        engine.giveaway.history_path = tmp_path / "history.json"
        mod = ChatMessage(platform="kick", user="DemoMod",
                          text="!anketa Ktorá hra ďalej? | GTA | CS2 | "
                               "Minecraft",
                          roles=["moderator"])
        start_text = engine.handle(mod)
        for user, vote in (("DemoDivák", 1), ("DemoDiváčka", 1),
                           ("TestHráč", 2), ("TestFanúšik", 1)):
            engine.handle(ChatMessage(
                platform="kick", user=user, text=f"!hlas {vote}"))
        end_text = engine.handle(ChatMessage(
            platform="kick", user="DemoMod", text="!anketa-koniec",
            roles=["moderator"]))
    _feed(bot, "kick", "TEST", f"🧪 TEST anketa: {end_text or ''}")
    return {"ok": bool(start_text and end_text), "kind": "poll",
            "test": True, "text": end_text or "",
            "message": ("🧪 TEST anketa: " + (end_text or
                        "anketu sa nepodarilo spustiť.")
                        + " Hlasovali len testovací diváci, do "
                        "reálneho chatu sa nič neposlalo.")}


def _sound(cfg, bot) -> dict:
    manager = getattr(getattr(bot, "interactive", None),
                      "sound_alerts", None)
    result = health.demo_sound_alert(manager, name="fanfara",
                                     user=TEST_USER, platform="test")
    _feed(bot, "kick", "TEST", "🧪 TEST zvuk: fanfára")
    return {"ok": bool(result.get("ok")), "kind": "sound",
            "test": True, "text": result.get("message", ""),
            "message": ("🧪 TEST zvuk: " + result.get("message", "")
                        + " Body sa nikomu nestrhli.")}


_HANDLERS = {"follow": _follow, "sub": _sub, "raid": _raid,
             "chat": _chat, "giveaway": _giveaway, "poll": _poll,
             "sound": _sound}


def simulate(kind: str, bot=None, config: dict | None = None) -> dict:
    """Spustí jednu simuláciu (alebo všetky cez kind="all")."""
    kind = str(kind or "").strip().lower()
    cfg = _config(config if config is not None
                  else getattr(bot, "config", None))
    if kind == "all":
        results = {name: handler(cfg, bot)
                   for name, handler in _HANDLERS.items()}
        ok = all(r["ok"] for r in results.values())
        return {"ok": ok, "kind": "all", "test": True,
                "results": results,
                "message": ("🧪 TESTOVACÍ STREAM: follow, sub, raid, "
                            "chat, giveaway, anketa aj zvuk "
                            "prebehli ako simulácia. Nič sa "
                            "neposlalo do reálneho chatu.")}
    handler = _HANDLERS.get(kind)
    if handler is None:
        return {"ok": False, "kind": kind, "test": True,
                "message": "Neznámy test. Vyber follow, sub, raid, "
                           "chat, giveaway, anketu alebo zvuk."}
    return handler(cfg, bot)
