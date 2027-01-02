"""Discord modul pre verejných používateľov appky.

Používateľ si vytvorí vlastnú Discord bot aplikáciu, vloží jej token
do Setupu (DISCORD_BOT_TOKEN, len lokálne v .env, nikdy sa neloguje)
a pozve bota na vlastný server. Modul beží len keď beží appka na PC.

Funkcie: uvítacia správa pri príchode člena, live oznámenia pre
vlastné Kick/Twitch/YouTube kanály používateľa (embed, voliteľný ping
roly), prefix príkazy (!ping + vlastné príkazy zo stream bota).

Toto NIE je Ladislavov vlastný Discord bot/server – ten beží inde a
modul sa ho nedotýka. Live oznámenia modulu idú len na server toho
používateľa, ktorý si token vložil.
"""
from __future__ import annotations

import json
import re
import socket
import threading
import time
from urllib.parse import urlencode

from .config import env
from .http_util import request_json
from .i18n import bot_language, t, translate_message

API = "https://discord.com/api/v10"
GATEWAY = "wss://gateway.discord.gg/?v=10&encoding=json"
# GUILDS | GUILD_MEMBERS | GUILD_MESSAGES | MESSAGE_CONTENT
INTENTS = 1 | 2 | 512 | 32768
# Oprávnenia pre invite link: View Channel, Send Messages,
# Embed Links, Read Message History, Manage Messages (mazanie
# príkazov/moderácia) a Manage Roles (automatická rola pri
# uvítaní; rola bota musí byť v zozname nad prideľovanou rolou).
INVITE_PERMISSIONS = 1024 | 2048 | 16384 | 65536 | 8192 | 268435456

PLATFORM_LABELS = {"kick": "Kick", "twitch": "Twitch",
                   "youtube": "YouTube"}
PLATFORM_COLORS = {"kick": 0x53FC18, "twitch": 0x9146FF,
                   "youtube": 0xFF0000}


def invite_url(client_id: str) -> str:
    client_id = str(client_id or "").strip()
    if not client_id.isdigit():
        return ""
    params = {"client_id": client_id, "scope": "bot",
              "permissions": str(INVITE_PERMISSIONS)}
    return "https://discord.com/oauth2/authorize?" + urlencode(params)


def render(template: str, values: dict) -> str:
    text = str(template or "")
    for key, value in values.items():
        text = text.replace("{" + key + "}", str(value))
    return text.strip()


def parse_color(value, default: int = 0xE11D48) -> int:
    """#e11d48 / e11d48 / číslo -> Discord farba (int)."""
    if isinstance(value, int) and 0 <= value <= 0xFFFFFF:
        return value
    text = str(value or "").strip().lstrip("#")
    if len(text) == 6:
        try:
            return int(text, 16)
        except ValueError:
            pass
    return default


def build_welcome_embed(settings: dict, values: dict,
                        language: str = "sk") -> dict:
    """Embed uvítania podľa nastavení (nadpis, text, farba, pätička)."""
    title = render(translate_message(
        str(settings.get("welcome_title") or "👋 Nový člen"), language),
        values)
    body = render(translate_message(
        str(settings.get("welcome_message")
            or "Vitaj na serveri, {user}! 🌙"), language), values)
    embed = {"title": title[:256] or "👋 Nový člen",
             "description": body[:2000],
             "color": parse_color(settings.get("welcome_color")),
             "footer": {"text": str(settings.get("welcome_footer")
                                     or "N1GHT Bot")[:100]}}
    return embed


def build_live_embed(platform: str, channel: str, title: str = "",
                     url: str = "", message: str = "",
                     language: str = "sk", color="", footer: str = "") -> dict:
    label = PLATFORM_LABELS.get(platform, platform)
    # Preklad pred dosadením zástupných znakov: nezmenená
    # predvolená správa sa preloží, vlastná ostane nedotknutá.
    headline = render(translate_message(message, language),
                      {"channel": channel, "platform": label,
                       "url": url, "title": title}) \
        or t("🔴 {channel} je práve live na {platform}!", language,
             channel=channel, platform=label)
    embed = {"title": headline,
             "color": parse_color(
                 color, PLATFORM_COLORS.get(platform, 0xE11D48))
             if str(color or "").strip()
             else PLATFORM_COLORS.get(platform, 0xE11D48),
             "footer": {"text": (footer or "N1GHT Bot")[:100]}}
    if title:
        embed["description"] = title[:500]
    if url:
        embed["url"] = url
    return embed


def channel_url(platform: str, channel: str) -> str:
    channel = str(channel or "").strip().lstrip("@")
    if not channel:
        return ""
    if platform == "kick":
        return f"https://kick.com/{channel}"
    if platform == "twitch":
        return f"https://twitch.tv/{channel}"
    if platform == "youtube":
        return f"https://youtube.com/@{channel.lstrip('@')}"
    return ""


class LiveTracker:
    """Prechody offline -> live, aby oznámenie išlo raz za stream.

    Prvý úspešný dotaz po štarte len nastaví stav (neoznamuje stream,
    ktorý už bežal pred spustením appky).
    """

    def __init__(self):
        self._live: dict[str, bool] = {}

    def update(self, platform: str, is_live: bool) -> bool:
        """True = práve začal stream a treba oznámiť."""
        was = self._live.get(platform)
        self._live[platform] = bool(is_live)
        return was is False and bool(is_live)


def parse_command(content: str, prefix: str, commands: list[dict],
                  language: str = "sk") -> str | None:
    """Odpoveď na prefix príkaz v Discorde, inak None.

    !ping a !help sú vstavané, ostatné sú vlastné príkazy používateľa
    zo stream bota (tie zapnuté), aby mal rovnaké odpovede všade.
    """
    text = str(content or "").strip()
    prefix = prefix or "!"
    if not text.startswith(prefix) or len(text) <= len(prefix):
        return None
    name = text[len(prefix):].split()[0].lower()
    if name == "ping":
        return t("🏓 Pong! N1GHT Bot beží.", language)
    enabled = [c for c in commands or [] if c.get("enabled", True)]
    if name in ("help", "prikazy"):
        names = ", ".join(f"{prefix}{c['name']}" for c in enabled)
        return (t("🎮 Príkazy: {prefix}ping", language, prefix=prefix)
                + (f" · {names}" if names else ""))
    for command in enabled:
        if str(command.get("name", "")).lower().lstrip("!") == name:
            return translate_message(
                str(command.get("response", "")).strip(),
                language) or None
    return None


class DiscordModule:
    """Gateway + REST klient len so štandardnou knižnicou."""

    def __init__(self, config_provider, on_log=None, http=None):
        self._config = config_provider      # callable -> celý config
        self._log = on_log or (lambda text: None)
        self._http = http or request_json
        self._stop = threading.Event()
        self._connected = False
        self._bot_user = ""
        self._guilds: dict[str, dict] = {}  # id -> {name, channels[]}
        self._tracker = LiveTracker()
        self._last_live_check = 0.0
        self._last_live_announce: dict[str, float] = {}
        self._command_cooldowns: dict[tuple[str, str], float] = {}
        self._error = ""

    # ------------------------------------------------------------ nastavenia
    def settings(self) -> dict:
        return (self._config() or {}).get("discord", {}) or {}

    @property
    def token(self) -> str:
        return env("DISCORD_BOT_TOKEN")

    def enabled(self) -> bool:
        return bool(self.settings().get("enabled")) and bool(self.token)

    def status(self) -> dict:
        settings = self.settings()
        if not self.token:
            state = "nepripojený – vlož Discord bot token v Setupe"
        elif not settings.get("enabled"):
            state = "vypnutý (zapni ho v kategórii Discord)"
        elif self._connected:
            state = f"pripojený ako {self._bot_user or 'bot'}"
        elif self._error:
            state = f"chyba: {self._error}"
        else:
            state = "pripája sa…"
        return {
            "state": state, "connected": self._connected,
            "bot_user": self._bot_user,
            "invite_url": invite_url(env("DISCORD_CLIENT_ID")),
            "guilds": [
                {"id": gid, "name": guild.get("name", ""),
                 "member_count": guild.get("member_count", 0),
                 "channels": guild.get("channels", []),
                 "roles": guild.get("roles", [])}
                for gid, guild in sorted(
                    self._guilds.items(),
                    key=lambda item: item[1].get("name", ""))],
        }

    # ------------------------------------------------------------ REST
    def _headers(self) -> dict:
        return {"Authorization": f"Bot {self.token}"}

    def send_message(self, channel_id: str, content: str = "",
                     embed: dict | None = None,
                     ping_role_id: str = "") -> bool:
        channel_id = str(channel_id or "").strip()
        if not self.token or not channel_id.isdigit():
            return False
        body: dict = {}
        if ping_role_id and str(ping_role_id).isdigit():
            content = f"<@&{ping_role_id}> {content}".strip()
            body["allowed_mentions"] = {"roles": [str(ping_role_id)]}
        if content:
            body["content"] = content[:2000]
        if embed:
            body["embeds"] = [embed]
        if not body:
            return False
        status, data = self._http(
            "POST", f"{API}/channels/{channel_id}/messages",
            headers=self._headers(), body=body)
        if status not in (200, 201):
            self._log("[discord] správa sa nepodarilo odoslať "
                      f"(HTTP {status}: "
                      f"{str(data.get('message', ''))[:160]}). "
                      "Skontroluj ID kanála a oprávnenia bota.")
            return False
        return True

    def delete_message(self, channel_id: str, message_id: str) -> bool:
        if not self.token or not str(channel_id).isdigit() \
                or not str(message_id).isdigit():
            return False
        status, _ = self._http(
            "DELETE",
            f"{API}/channels/{channel_id}/messages/{message_id}",
            headers=self._headers())
        return status in (200, 204)

    def send_dm(self, user_id: str, content: str) -> bool:
        """Súkromná správa členovi (uvítacie DM)."""
        if not self.token or not str(user_id).isdigit() or not content:
            return False
        status, data = self._http(
            "POST", f"{API}/users/@me/channels",
            headers=self._headers(),
            body={"recipient_id": str(user_id)})
        channel_id = str((data or {}).get("id", ""))
        if status not in (200, 201) or not channel_id.isdigit():
            self._log("[discord] DM kanál sa nepodarilo otvoriť "
                      f"(HTTP {status}).")
            return False
        return self.send_message(channel_id, content=content)

    def add_role(self, guild_id: str, user_id: str,
                 role_id: str) -> bool:
        """Automatická rola novému členovi (Manage Roles)."""
        if not self.token or not all(
                str(x).isdigit() for x in (guild_id, user_id, role_id)):
            return False
        status, data = self._http(
            "PUT",
            f"{API}/guilds/{guild_id}/members/{user_id}/roles/{role_id}",
            headers=self._headers())
        if status not in (200, 204):
            self._log("[discord] automatickú rolu sa nepodarilo "
                      f"pridať (HTTP {status}: "
                      f"{str((data or {}).get('message', ''))[:120]}). "
                      "Rola bota musí byť nad prideľovanou rolou.")
            return False
        return True

    def refresh_guilds(self) -> dict:
        """Načíta servery a textové kanály cez REST (pre dashboard)."""
        if not self.token:
            return self.status()
        status, data = self._http("GET", f"{API}/users/@me/guilds",
                                  headers=self._headers())
        if status != 200 or not isinstance(data, list):
            # request_json balí zoznam do {"data": [...]}
            guilds = data.get("data") if isinstance(data, dict) else None
            if not isinstance(guilds, list):
                self._error = (f"token Discord odmietol (HTTP {status})"
                               if status in (401, 403)
                               else f"Discord API HTTP {status}")
                return self.status()
        else:
            guilds = data
        self._error = ""
        for guild in guilds[:25]:
            gid = str(guild.get("id", ""))
            if not gid:
                continue
            entry = self._guilds.setdefault(
                gid, {"name": "", "channels": [], "roles": []})
            entry["name"] = str(guild.get("name", ""))
            rstatus, rdata = self._http(
                "GET", f"{API}/guilds/{gid}/roles",
                headers=self._headers())
            roles = rdata if isinstance(rdata, list) else \
                (rdata.get("data") if isinstance(rdata, dict) else [])
            if rstatus == 200 and isinstance(roles, list):
                entry["roles"] = [
                    {"id": str(r.get("id", "")),
                     "name": str(r.get("name", "")),
                     "position": int(r.get("position") or 0)}
                    for r in sorted(
                        (r for r in roles if isinstance(r, dict)
                         and not r.get("managed")
                         and r.get("name") != "@everyone"),
                        key=lambda r: -int(r.get("position") or 0))]
            cstatus, cdata = self._http(
                "GET", f"{API}/guilds/{gid}/channels",
                headers=self._headers())
            channels = cdata if isinstance(cdata, list) else \
                (cdata.get("data") if isinstance(cdata, dict) else [])
            if cstatus == 200 and isinstance(channels, list):
                entry["channels"] = [
                    {"id": str(c.get("id", "")),
                     "name": str(c.get("name", ""))}
                    for c in channels
                    if isinstance(c, dict) and c.get("type") in (0, 5)]
        return self.status()

    # ------------------------------------------------------------ udalosti
    def _guild_name(self, guild_id: str) -> str:
        return str((self._guilds.get(str(guild_id)) or {})
                   .get("name", ""))

    def _welcome_values(self, data: dict, user: dict) -> dict:
        guild_id = str(data.get("guild_id", ""))
        guild = self._guilds.get(guild_id) or {}
        return {"user": f"<@{user.get('id', '')}>",
                "username": user.get("username", ""),
                "server": guild.get("name", ""),
                "member_count": guild.get("member_count", "")}

    def handle_event(self, event_type: str, data: dict) -> None:
        settings = self.settings()
        language = bot_language(self._config())
        if event_type == "READY":
            user = data.get("user", {}) or {}
            self._bot_user = str(user.get("username", ""))
            self._connected = True
            self._error = ""
            self._log(f"[discord] modul pripojený ako "
                      f"{self._bot_user or 'bot'} "
                      f"({len(data.get('guilds') or [])} serverov).")
        elif event_type == "GUILD_CREATE":
            gid = str(data.get("id", ""))
            if gid:
                old = self._guilds.get(gid) or {}
                self._guilds[gid] = {
                    "name": str(data.get("name", "")),
                    "member_count": int(data.get("member_count") or 0),
                    "roles": old.get("roles", []),
                    "channels": [
                        {"id": str(c.get("id", "")),
                         "name": str(c.get("name", ""))}
                        for c in data.get("channels") or []
                        if isinstance(c, dict)
                        and c.get("type") in (0, 5)]}
        elif event_type == "GUILD_MEMBER_ADD":
            user = data.get("user", {}) or {}
            user_id = str(user.get("id", ""))
            if not user_id or user.get("bot"):
                return
            values = self._welcome_values(data, user)
            role_id = str(settings.get("welcome_role_id", "")).strip()
            if role_id:
                self.add_role(str(data.get("guild_id", "")),
                              user_id, role_id)
            if settings.get("welcome_dm_enabled"):
                dm = render(translate_message(
                    str(settings.get("welcome_dm_message")
                        or "Vitaj na serveri {server}, {username}! 🌙"),
                    language), values)
                if dm:
                    self.send_dm(user_id, dm)
            if not settings.get("welcome_enabled", True):
                return
            channel_id = settings.get("welcome_channel_id", "")
            if settings.get("welcome_embed"):
                embed = build_welcome_embed(settings, values, language)
                sent = self.send_message(
                    channel_id, content=values["user"], embed=embed)
            else:
                text = render(translate_message(
                    settings.get(
                        "welcome_message",
                        "Vitaj na serveri, {user}! 🌙"), language),
                    values)
                if values["user"] not in text:
                    text = f"{values['user']} {text}".strip()
                sent = self.send_message(channel_id, content=text)
            if sent:
                self._log("[discord] uvítaný nový člen "
                          f"{user.get('username', '?')}.")
        elif event_type == "GUILD_MEMBER_REMOVE":
            if not settings.get("goodbye_enabled"):
                return
            user = data.get("user", {}) or {}
            if not user.get("id") or user.get("bot"):
                return
            values = self._welcome_values(data, user)
            text = render(translate_message(
                str(settings.get("goodbye_message")
                    or "{username} opustil server. 👋"), language),
                values)
            if text:
                self.send_message(
                    settings.get("goodbye_channel_id", "")
                    or settings.get("welcome_channel_id", ""),
                    content=text)
        elif event_type == "MESSAGE_CREATE":
            author = data.get("author", {}) or {}
            if author.get("bot"):
                return
            content = str(data.get("content", "") or "")
            channel_id = str(data.get("channel_id", ""))
            # Moderácia má prednosť pred príkazmi.
            if settings.get("moderation_enabled") and \
                    self._moderate(data, settings, language):
                return
            if not settings.get("commands_enabled", True):
                return
            allowed = {x.strip() for x in str(
                settings.get("commands_channel_ids", ""))
                .replace(";", ",").split(",") if x.strip()}
            if allowed and channel_id not in allowed:
                return
            reply = parse_command(
                content, settings.get("prefix", "!"),
                (self._config() or {}).get("commands", []),
                language=language)
            if not reply:
                return
            cooldown = max(0.0, float(
                settings.get("commands_cooldown_seconds", 3) or 0))
            key = (channel_id, str(author.get("id", "")))
            now = time.monotonic()
            if cooldown and now - self._command_cooldowns.get(
                    key, -1e18) < cooldown:
                return
            self._command_cooldowns[key] = now
            if settings.get("commands_mention_user", True):
                mention = f"<@{author.get('id', '')}>"
                if mention not in reply:
                    reply = f"{mention} {reply}".strip()
            if self.send_message(channel_id, content=reply) and \
                    settings.get("commands_delete_trigger"):
                self.delete_message(channel_id,
                                    str(data.get("id", "")))

    def _moderate(self, data: dict, settings: dict,
                  language: str) -> bool:
        """True = správa porušila pravidlá a bola zmazaná."""
        content = str(data.get("content", "") or "")
        lowered = content.casefold()
        words = [w.strip().casefold() for w in str(
            settings.get("moderation_banned_words", ""))
            .replace(";", ",").split(",") if w.strip()]
        hit = any(w in lowered for w in words)
        if not hit and settings.get("moderation_block_links"):
            hit = bool(re.search(r"https?://|www\.|discord\.gg/",
                                 lowered))
        if not hit:
            return False
        author = data.get("author", {}) or {}
        channel_id = str(data.get("channel_id", ""))
        self.delete_message(channel_id, str(data.get("id", "")))
        warning = render(translate_message(
            str(settings.get("moderation_warning")
                or "{user}, táto správa porušuje pravidlá servera."),
            language),
            {"user": f"<@{author.get('id', '')}>",
             "username": author.get("username", "")})
        if warning:
            self.send_message(channel_id, content=warning)
        self._log("[discord] moderácia: zmazaná správa od "
                  f"{author.get('username', '?')}.")
        return True

    def send_test(self, kind: str = "live") -> tuple[bool, str]:
        """Testovacia správa z dashboardu (live/uvítanie/rozlúčka)."""
        settings = self.settings()
        language = bot_language(self._config())
        config = self._config() or {}
        if kind == "welcome":
            channel_id = str(settings.get("welcome_channel_id", ""))
            values = {"user": "<@0>", "username": "TestUser",
                      "server": "", "member_count": ""}
            if settings.get("welcome_embed"):
                ok = self.send_message(
                    channel_id,
                    embed=build_welcome_embed(settings, values,
                                              language))
            else:
                text = render(translate_message(
                    str(settings.get("welcome_message")
                        or "Vitaj na serveri, {user}! 🌙"), language),
                    values)
                ok = self.send_message(channel_id, content=text)
            return ok, ("Testovacie uvítanie odoslané."
                        if ok else
                        "Testovacie uvítanie sa nepodarilo odoslať.")
        channel_id = str(settings.get("live_channel_id", ""))
        channel = str((config.get("platforms", {}).get("kick", {})
                       or {}).get("channel", "") or "tvoj-kanal")
        embed = build_live_embed(
            "kick", channel, title="Testovacie live oznámenie",
            url=channel_url("kick", channel),
            message=settings.get("live_message", ""),
            language=language, color=settings.get("live_color", ""),
            footer=settings.get("live_footer", ""))
        ping = settings.get("live_role_id", "") \
            if settings.get("live_ping_role") else ""
        ok = self.send_message(channel_id, embed=embed,
                               ping_role_id=str(ping or ""))
        return ok, ("Testovacia správa odoslaná do kanála oznámení."
                    if ok else
                    "Testovaciu správu sa nepodarilo odoslať.")

    # ------------------------------------------------------------ live
    def check_live(self, now: float | None = None) -> list[str]:
        """Skontroluje live stav kanálov používateľa a oznámi štart.

        Vracia zoznam platforiem, pre ktoré sa oznámenie poslalo.
        Volá sa pravidelne z časovej slučky bota (max raz za minútu).
        """
        settings = self.settings()
        if not self.enabled() or not settings.get("live_enabled", True):
            return []
        channel_id = str(settings.get("live_channel_id", "")).strip()
        if not channel_id.isdigit():
            return []
        now = time.monotonic() if now is None else now
        if now - self._last_live_check < 60:
            return []
        self._last_live_check = now
        config = self._config() or {}
        announced = []
        for platform in settings.get("live_platforms",
                                     ["kick", "twitch", "youtube"]):
            channel = str((config.get("platforms", {}).get(platform, {})
                           or {}).get("channel", "")).strip()
            if not channel:
                continue
            is_live, title = self._platform_live(platform, channel)
            if is_live is None:
                continue  # nepodarilo sa zistiť, stav nemeň
            if self._tracker.update(platform, is_live):
                cooldown = max(0.0, float(
                    settings.get("live_cooldown_minutes", 30)
                    or 0)) * 60
                if cooldown and now - self._last_live_announce.get(
                        platform, -1e18) < cooldown:
                    continue
                url = channel_url(platform, channel)
                embed = build_live_embed(
                    platform, channel, title=title, url=url,
                    message=settings.get("live_message", ""),
                    language=bot_language(config),
                    color=settings.get("live_color", ""),
                    footer=settings.get("live_footer", ""))
                ping = settings.get("live_role_id", "") \
                    if settings.get("live_ping_role") else ""
                if self.send_message(channel_id, embed=embed,
                                     ping_role_id=str(ping or "")):
                    self._last_live_announce[platform] = now
                    self._log(f"[discord] live oznámenie odoslané "
                              f"({platform}: {channel}).")
                    announced.append(platform)
        return announced

    def _platform_live(self, platform: str,
                       channel: str) -> tuple[bool | None, str]:
        """(je live alebo None ak sa nedá zistiť, názov streamu)."""
        try:
            if platform == "twitch":
                token, client_id = env("TWITCH_ACCESS_TOKEN"), \
                    env("TWITCH_CLIENT_ID")
                if not token or not client_id:
                    return None, ""
                status, data = self._http(
                    "GET", "https://api.twitch.tv/helix/streams"
                    f"?user_login={channel.lower()}",
                    token=token, headers={"Client-Id": client_id})
                if status != 200:
                    return None, ""
                items = data.get("data") or []
                return bool(items), str(items[0].get("title", "")) \
                    if items else ""
            if platform == "kick":
                token = env("KICK_ACCESS_TOKEN")
                if not token:
                    return None, ""
                status, data = self._http(
                    "GET", "https://api.kick.com/public/v1/channels"
                    f"?slug={channel.lower()}", token=token)
                if status != 200:
                    return None, ""
                items = data.get("data") or []
                if not items:
                    return None, ""
                stream = items[0].get("stream") or {}
                return bool(stream.get("is_live")), \
                    str(stream.get("session_title")
                        or items[0].get("stream_title", ""))
            if platform == "youtube":
                token = env("YOUTUBE_ACCESS_TOKEN")
                if not token:
                    return None, ""
                status, data = self._http(
                    "GET", "https://www.googleapis.com/youtube/v3/"
                    "liveBroadcasts?part=snippet"
                    "&broadcastStatus=active&broadcastType=all",
                    token=token)
                if status != 200:
                    return None, ""
                items = data.get("items") or []
                title = ""
                if items:
                    title = str((items[0].get("snippet") or {})
                                .get("title", ""))
                return bool(items), title
        except Exception:  # live kontrola nesmie zhodiť bota
            return None, ""
        return None, ""

    # ------------------------------------------------------------ gateway
    def run_forever(self) -> None:
        """Gateway slučka s reconnectom. Volaj vo vlákne."""
        from .adapters import _WebSocket
        while not self._stop.is_set():
            if not self.enabled():
                self._connected = False
                self._stop.wait(10)
                continue
            try:
                ws = _WebSocket(GATEWAY)
                # Krátky timeout, aby heartbeat odchádzal aj keď
                # Discord práve nič neposiela.
                ws.sock.settimeout(5)
                heartbeat_interval = 41.25
                sequence = None
                last_heartbeat = 0.0
                while not self._stop.is_set() and self.enabled():
                    try:
                        raw = ws.recv_text()
                    except (socket.timeout, TimeoutError):
                        raw = ""
                    if raw is None:
                        break
                    if not raw:
                        if time.monotonic() - last_heartbeat \
                                >= heartbeat_interval:
                            ws.send_text(json.dumps(
                                {"op": 1, "d": sequence}))
                            last_heartbeat = time.monotonic()
                        continue
                    payload = json.loads(raw)
                    if payload.get("s") is not None:
                        sequence = payload["s"]
                    op = payload.get("op")
                    if op == 10:  # Hello -> Identify + heartbeat
                        heartbeat_interval = (
                            payload.get("d", {}).get(
                                "heartbeat_interval", 41250) / 1000)
                        ws.send_text(json.dumps({
                            "op": 2, "d": {
                                "token": self.token,
                                "intents": INTENTS,
                                "properties": {
                                    "os": "windows",
                                    "browser": "N1GHT Bot",
                                    "device": "N1GHT Bot"}}}))
                        last_heartbeat = time.monotonic()
                    elif op == 0:
                        self.handle_event(payload.get("t", ""),
                                          payload.get("d", {}) or {})
                    elif op == 1:  # server žiada heartbeat hneď
                        ws.send_text(json.dumps(
                            {"op": 1, "d": sequence}))
                        last_heartbeat = time.monotonic()
                    elif op in (7, 9):  # reconnect / neplatná session
                        break
                    if time.monotonic() - last_heartbeat \
                            >= heartbeat_interval:
                        ws.send_text(json.dumps(
                            {"op": 1, "d": sequence}))
                        last_heartbeat = time.monotonic()
                ws.close()
            except Exception as exc:
                # Nikdy neloguj token; chyba gateway ho neobsahuje.
                self._error = str(exc)[:160]
                self._log(f"[discord] gateway chyba: {self._error} "
                          "– reconnect o 15 s.")
                self._stop.wait(15)
            finally:
                self._connected = False

    def stop(self) -> None:
        self._stop.set()
