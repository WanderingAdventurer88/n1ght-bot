"""Konfigurácia: config.json (upravuje dashboard) + tajomstvá z env premenných.

Tokeny sa NIKDY neukladajú do config.json ani nelogujú.
"""
from __future__ import annotations

import copy
import json
import os
import sys
import threading
from pathlib import Path


def _writable(folder: Path) -> bool:
    try:
        folder.mkdir(parents=True, exist_ok=True)
        probe = folder / ".n1ght-write-test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return True
    except OSError:
        return False


def is_msix_install() -> bool:
    """True pri inštalácii z Microsoft Store (MSIX, WindowsApps)."""
    if os.environ.get("N1GHT_MSIX") == "1":
        return True
    return "windowsapps" in str(
        Path(sys.executable)).lower().replace("\\", "/")


def app_dir() -> Path:
    """Priečinok pre dáta (.env, config.json, points.json).

    Pri zabalenom .exe (PyInstaller) je to priečinok vedľa .exe, aby dáta
    prežili reštart; pri spustení zo zdrojákov koreň projektu.
    Pri MSIX inštalácii z Microsoft Store je priečinok appky len na
    čítanie, dáta preto idú do %LOCALAPPDATA%\\N1GHT Bot. Rovnako keď
    priečinok vedľa exe nie je zapisovateľný. N1GHT_DATA_DIR má prednosť.
    """
    override = os.environ.get("N1GHT_DATA_DIR", "").strip()
    if override:
        return Path(override)
    if getattr(sys, "frozen", False):
        beside = Path(sys.executable).resolve().parent
        if is_msix_install() or not _writable(beside):
            local = os.environ.get("LOCALAPPDATA", "").strip()
            base = Path(local) if local else Path.home() / "AppData" / "Local"
            data = base / "N1GHT Bot"
            data.mkdir(parents=True, exist_ok=True)
            return data
        return beside
    return Path(__file__).resolve().parent.parent


def resource_dir() -> Path:
    """Priečinok s pribalenými súbormi (static/) – v .exe je to _MEIPASS."""
    base = getattr(sys, "_MEIPASS", None)
    if base:
        return Path(base)
    # Zo zdrojákov je static/ v koreni projektu, aj keď dáta
    # (N1GHT_DATA_DIR) žijú inde.
    return Path(__file__).resolve().parent.parent


def ensure_app_folders(base: Path | None = None) -> Path:
    """Vytvorí všetky priečinky appky v priečinku bota.

    Jedna inštalácia = všetko na jednom mieste: spotify-widget
    (nastavenie zabudovaného Spotify widgetu), sounds (vlastné
    zvuky), backgrounds (vlastné pozadia), backups (zálohy)
    a logs. Nič netreba sťahovať ani rozbaľovať zvlášť.
    """
    root = Path(base) if base else app_dir()
    for name in ("spotify-widget", "sounds", "backgrounds",
                 "backups", "logs"):
        try:
            (root / name).mkdir(parents=True, exist_ok=True)
        except OSError:
            pass
    readme = root / "spotify-widget" / "README.txt"
    try:
        if not readme.exists():
            readme.write_text(
                "N1GHT Spotify widget je zabudovany v aplikacii "
                "N1GHT Bot.\nOBS Browser Source: "
                "http://127.0.0.1:8888/ (520x140)\nNastavenie: "
                "http://127.0.0.1:8888/setup\n", encoding="utf-8")
    except OSError:
        pass
    return root


ROOT = app_dir()
CONFIG_PATH = Path(os.environ.get("N1GHT_CONFIG", ROOT / "config.json"))

DEFAULT_CONFIG: dict = {
    "bot_name": "N1GHT Bot",
    # Stav appky: pre ktorú verziu už používateľ videl okno
    # „Čo je nové“ (patch notes). Prázdne = ešte žiadnu.
    # Jazyk dashboardu a jazyk správ bota do chatu (same = ako
    # appka). Čerstvo stiahnutá appka štartuje v angličtine,
    # pri inštalácii si používateľ jazyk vyberie s vlajkami;
    # uložená voľba existujúceho používateľa sa nemení.
    "app": {"seen_patch_notes_version": "",
            "language": "en", "bot_language": "same",
            "theme": "moderny", "accent_color": "", "layout": "sidebar",
            # Vlastné pozadie: none | gradient (dve farby) | image
            # (lokálny súbor z priečinka backgrounds alebo https URL
            # bez tokenu). Validuje appearance.normalize_background.
            "background": {"type": "none", "image_url": "",
                           "image_file": "", "color1": "#0a0a0c",
                           "color2": "#e11d48", "angle": 135},
            "update_notifications": True,
            "minimize_to_tray": True,
            # None = ešte nenastavené v appke; desktop.heal_autostart
            # vtedy rešpektuje existujúci Run kľúč vo Windowse.
            "autostart": None},
    "platforms": {
        "kick": {"enabled": False, "channel": ""},
        "twitch": {"enabled": False, "channel": ""},
        "youtube": {"enabled": False, "channel": ""},
        "tiktok": {"enabled": False, "channel": ""},
    },
    "commands": [
        {"name": "discord", "response": "Pridaj sa na náš Discord! Odkaz nájdeš v popise streamu.",
         "enabled": True, "platforms": ["kick", "twitch", "youtube"], "cooldown_seconds": 10},
        {"name": "socials", "response": "Moje sociálne siete nájdeš v popise streamu.",
         "enabled": True, "platforms": ["kick", "twitch", "youtube"], "cooldown_seconds": 10},
        {"name": "setup", "response": "Setup nájdeš v popise streamu a na Discorde v kanáli odkazy.",
         "enabled": True, "platforms": ["kick", "twitch", "youtube"], "cooldown_seconds": 15},
    ],
    "timers": [
        {"name": "discord-pozvanka", "message": "🔴 Pridaj sa do našej komunity na Discorde! Odkaz je v popise streamu.",
         "interval_minutes": 15, "enabled": True, "platforms": ["kick", "twitch", "youtube"],
         "min_chat_lines": 5},
    ],
    "moderation": {
        "enabled": True,
        "caps_enabled": True, "caps_min_length": 10, "caps_ratio": 0.8,
        "links_enabled": True, "allowed_domains": ["kick.com", "discord.gg", "youtube.com", "youtu.be", "twitch.tv"],
        "spam_enabled": True, "spam_repeat_limit": 3, "spam_window_seconds": 30,
        "banned_words": [],
        "timeout_seconds": 60,
        "exempt_roles": ["broadcaster", "moderator", "owner", "admin"],
        # Subovia/členovia môžu mať linky a caps povolené.
        "exempt_subs": False,
        "warning_enabled": True,
        "warning_message": "@{user}, prosím dodržiavaj pravidlá chatu.",
    },
    "games": {
        "enabled": True, "platforms": ["kick", "twitch", "youtube"],
        "starting_points": 100, "min_bet": 10, "max_bet": 1000,
        "cooldown_seconds": 5,
        # Minihry: duel (výzva vyprší a stávka sa vráti), kvíz
        # (ktokoľvek, ale s cooldownom; moderátor hneď), lotéria.
        "duel_timeout_seconds": 60,
        "quiz_reward": 100, "quiz_time_seconds": 60,
        "quiz_cooldown_seconds": 300,
        "lottery_seconds": 60,
        # Obchod za body (!obchod / !kupit); ceny v bodoch, nákupy
        # sa ukladajú do shop-purchases.json a vidno ich v dashboarde.
        "shop_prices": {"shoutout": 250, "vyber-hry": 1000,
                        "vlastny-prikaz": 2000},
    },
    "predictions": {
        "enabled": True, "platforms": ["kick", "twitch", "youtube"],
        "min_bet": 10, "max_bet": 1000, "cooldown_seconds": 5,
    },
    "song_requests": {
        "enabled": True, "platforms": ["kick", "twitch", "youtube"],
        "max_queue": 20, "max_per_user": 3, "cooldown_seconds": 10,
    },
    # Notifikácie do Windows pri follow/sub/raide (toast; mimo
    # Windowsu len log). Nastavuje sa v kategórii 🔔 Notifikácie.
    "desktop_notifications": {
        "enabled": True, "follow": True, "sub": True, "raid": True,
    },
    # Automatická záloha nastavení raz za týždeň do priečinka
    # backups (bez tokenov, ako ručná záloha), staré sa rotujú.
    "backup": {"auto_weekly": True, "keep": 8,
               "last_auto_backup": ""},
    "notifications": {
        "kick_follow": "Ďakujeme za follow, @{user}! Vitaj v N1GHT 🎮",
        "kick_sub": "Ďakujeme za sub, @{user}! 🔥",
        "kick_gift": "@{user} daroval sub pre @{target}! Ďakujeme! 🎁",
        "discord_webhook_enabled": False,
    },
    # Uvítanie nových divákov: prvá správa v chate = jedno uvítanie
    # @menom. Uvítaní sa pamätajú vo welcomed-users.json vedľa appky,
    # cooldown chráni chat pred spamom pri raide. Nastavuje sa
    # v dashboarde v kategórii 🔔 Notifikácie.
    "welcome": {
        "enabled": True,
        "message": "Vitaj v N1GHT komunite, @{user}! 🌙",
        "cooldown_seconds": 30,
        # Po raide sa individuálne uvítania na chvíľu stíšia, aby
        # chat nezaplavili desiatky správ; raid shoutout privíta
        # všetkých naraz. 0 = vypnuté.
        "raid_quiet_seconds": 120,
    },
    # Automatický shoutout pri raide (Twitch EventSub channel.raid;
    # Kick oficiálny raid webhook nemá). {user} = raider,
    # {viewers} = počet divákov, {url} = odkaz na jeho kanál.
    "raid_shoutout": {
        "enabled": True,
        "min_viewers": 1,
        "cooldown_seconds": 300,
        "message": ("🚨 RAID! Ďakujeme @{user} za raid "
                    "s {viewers} divákmi! Choďte ho podporiť: "
                    "{url} 🔥"),
    },
    # Widgety (napr. Spotify) spúšťané spolu s botom; priečinok widgetu
    # sa hľadá automaticky vedľa priečinka bota, "path" je vlastná cesta.
    "widgets": {
        "spotify": {"autostart": True, "path": ""},
    },
    # Tunel (ngrok) sa po štarte bota spustí sám, ak je v Setupe
    # vyplnená statická doména + authtoken. Vypnúť sa dá v dashboarde
    # v kategórii 🔌 Setup. Platí pre desktop aj server režim.
    "tunnel": {"autostart": True},
    # Socials rotátor widget pre OBS (/socials): ktoré siete sa
    # striedajú a ako často. Nastavuje sa v dashboarde (🧩 Widgety).
    "socials_widget": {
        "networks": ["kick", "youtube", "tiktok", "instagram", "discord"],
        "interval_seconds": 5,
        "handle": "",
    },
    # Giveaway battle animácia (/giveaway-battle): vzhľad arény a zvuky.
    # Nastavuje sa v dashboarde v kategórii 🎁 Giveaway; widget si
    # nastavenie prečíta zo scenára bitky. Zvuk je predvolene vypnutý
    # (v OBS sa dá zapnúť aj parametrom ?sound=1 v adrese zdroja).
    "giveaway_battle": {
        "arena": "gladiator",   # gladiator | night | winter | lava
        "sound": False,
    },
    # Discord modul pre verejných používateľov: vlastný bot token
    # (Setup), beží len keď beží appka. Live oznámenia sú len pre
    # kanály tohto používateľa, nie pre cudzí Discord server.
    "discord": {
        "enabled": False,
        # Uvítanie: text alebo embed, DM, automatická rola a
        # rozlúčka pri odchode člena. {user}=označenie,
        # {username}=meno, {server}=názov servera,
        # {member_count}=počet členov (ak ho Discord pošle).
        "welcome_enabled": True, "welcome_channel_id": "",
        "welcome_message": "Vitaj na serveri, {user}! 🌙",
        "welcome_embed": False, "welcome_title": "👋 Nový člen",
        "welcome_color": "#e11d48", "welcome_footer": "N1GHT Bot",
        "welcome_dm_enabled": False,
        "welcome_dm_message": "Vitaj na serveri {server}, {username}! 🌙",
        "welcome_role_id": "",
        "goodbye_enabled": False, "goodbye_channel_id": "",
        "goodbye_message": "{username} opustil server. 👋",
        # Live oznámenia: embed farba/pätička, cooldown medzi
        # oznámeniami tej istej platformy a voliteľný ping.
        "live_enabled": True, "live_channel_id": "",
        "live_role_id": "", "live_ping_role": False,
        "live_platforms": ["kick", "twitch", "youtube"],
        "live_message": "🔴 {channel} je práve live na {platform}!",
        "live_color": "", "live_footer": "N1GHT Bot",
        "live_cooldown_minutes": 30,
        # Príkazy: cooldown na používateľa, povolené kanály
        # (prázdne = všetky), označenie autora v odpovedi a
        # zmazanie príkazovej správy (treba Manage Messages).
        "commands_enabled": True, "prefix": "!",
        "commands_cooldown_seconds": 3,
        "commands_channel_ids": "",
        "commands_mention_user": True,
        "commands_delete_trigger": False,
        # Jednoduchá moderácia Discordu (predvolene vypnutá):
        # zakázané slová a linky sa mažú, autor dostane upozornenie.
        "moderation_enabled": False,
        "moderation_banned_words": "",
        "moderation_block_links": False,
        "moderation_warning": "{user}, táto správa porušuje pravidlá servera.",
    },
    # Zvukové alerty za body (!zvuk <meno>, zoznam !zvuky).
    # Vstavané zvuky hrá OBS widget /sound-alerts, vlastné súbory
    # (.mp3/.wav/.ogg) patria do priečinka sounds vedľa appky.
    "sound_alerts": {
        "enabled": True, "platforms": ["kick", "twitch", "youtube"],
        "default_price": 100, "prices": {},
        "cooldown_seconds": 30, "user_cooldown_seconds": 60,
        "volume": 0.8,
    },
    # Clip príkaz (!clip). Twitch cez Helix (treba scope clips:edit,
    # po aktualizácii znova Pripojiť Twitch), Kick/YouTube oficiálne
    # clip API pre botov neponúkajú – bot to v chate zrozumiteľne povie.
    "clips": {
        "enabled": True, "platforms": ["kick", "twitch", "youtube"],
        "cooldown_seconds": 60, "who": "everyone",  # everyone|mods|subs
        "discord_webhook": False,
        # Automatický klip pri raide (len Twitch, treba clips:edit
        # a živý stream; predvolene vypnuté, otestovať naživo).
        "auto_on_raid": False, "auto_min_viewers": 10,
    },
    # Cieľ followerov widget (/follower-goal) pre OBS.
    "follower_goal": {
        "enabled": True, "platform": "twitch", "goal": 100,
        "manual_current": 0, "use_api": True,
        "label": "Cieľ followerov",
    },
    # Poďakovanie pri followe (raid má vlastnú sekciu vyššie).
    # Bez odkazu na kanál followera – len poďakovať.
    "shoutout": {
        "follow_enabled": True,
        "follow_message": "💜 Ďakujeme za follow, @{user}! Vitaj v komunite 🎮",
        "cooldown_seconds": 120, "user_cooldown_seconds": 3600,
    },
    # Loyalty: body za aktívnu účasť v chate (platformy zoznam
    # divákov botovi nedávajú, preto sa počíta aktivita v chate).
    # Analytika streamu (kategória 📈 Analytika): počty správ,
    # príkazov, followerov a divákov sa ukladajú lokálne.
    "analytics": {"enabled": True, "retention_days": 90},
    # Plánovač streamov (kategória 🗓️ Plánovač): oznámenia pred
    # streamom do chatu a Discord modulu.
    "scheduler": {
        "enabled": True,
        "announce_offsets_minutes": [60, 15],
        "chat_enabled": True, "discord_enabled": True,
        "message": "🔴 O {minutes} min začína stream: {title}!",
    },
    # YouTube modul (kategória ▶️ YouTube): komentáre pod videami,
    # moderovanie/spam, upozornenia na nové komentáre a videá.
    # Predvolene vypnutý, automatické moderovanie tiež – zapína
    # si ho používateľ po pripojení Google účtu majiteľa kanála.
    "youtube_module": {
        "enabled": False,
        "check_interval_minutes": 15,
        "notify_new_comments": True,
        "notify_new_videos": True,
        "auto_moderation": False,
        "auto_action": "heldForReview",  # heldForReview | rejected
        "banned_words": [],
        "block_links": False,
        "max_videos": 10,
    },
    # Dobrovoľná podpora (Ko-fi/Patreon): predvolene vypnuté a bez
    # účtu, používateľ si vyplní vlastné odkazy v Nastaveniach.
    "support": {"enabled": False, "kofi_url": "",
                "patreon_url": "", "label": "Podporiť tvorbu"},
    # TikTok: oficiálne live-chat API pre botov neexistuje, appka
    # má pripravené len nastavenie účtu a odkazy (pozri extras.py).
    "tiktok": {"enabled": False, "username": ""},
    "loyalty": {
        "enabled": True, "platforms": ["kick", "twitch", "youtube"],
        "points_per_interval": 10, "interval_minutes": 10,
        "active_window_minutes": 15,
        "levels": [
            {"name": "Nový divák", "points": 0},
            {"name": "Pravidelný divák", "points": 500},
            {"name": "Verný fanúšik", "points": 2000},
            {"name": "Legenda N1GHT", "points": 10000},
        ],
    },
}

_lock = threading.Lock()


def _merge(base: dict, override: dict) -> dict:
    out = copy.deepcopy(base)
    for key, value in (override or {}).items():
        if isinstance(value, dict) and isinstance(out.get(key), dict):
            out[key] = _merge(out[key], value)
        else:
            out[key] = copy.deepcopy(value)
    return out


def load_config(path: Path | None = None) -> dict:
    path = path or CONFIG_PATH
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            data = {}
        return _merge(DEFAULT_CONFIG, data)
    return copy.deepcopy(DEFAULT_CONFIG)


def save_config(config: dict, path: Path | None = None) -> None:
    path = path or CONFIG_PATH
    with _lock:
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(path)


def env(name: str) -> str:
    """Tajomstvo z prostredia; hodnotu nikdy neloguj."""
    return os.environ.get(name, "").strip()


def server_mode() -> bool:
    """Nonstop prevádzka na serveri/VM (N1GHT_SERVER_MODE=1 alebo --server).

    V server režime dashboard vyžaduje heslo a widgety sa nespúšťajú
    (patria na PC pri OBS). Tunel sa spúšťa a stráži automaticky
    v oboch režimoch (config tunnel.autostart).
    """
    return env("N1GHT_SERVER_MODE").lower() in ("1", "true", "yes", "ano")
