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
# Embed Links, Read Message History
INVITE_PERMISSIONS = 1024 | 2048 | 16384 | 65536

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


def build_live_embed(platform: str, channel: str, title: str = "",
                     url: str = "", message: str = "",
                     language: str = "sk") -> dict:
    label = PLATFORM_LABELS.get(platform, platform)
    # Preklad pred dosadením zástupných znakov: nezmenená
    # predvolená správa sa preloží, vlastná ostane nedotknutá.
    headline = render(translate_message(message, language),
                      {"channel": channel, "platform": label,
                       "url": url, "title": title}) \
        or t("🔴 {channel} je práve live na {platform}!", language,
             channel=channel, platform=label)
    embed = {"title": headline,
             "color": PLATFORM_COLORS.get(platform, 0xE11D48),
             "footer": {"text": "N1GHT Bot"}}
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
                 "channels": guild.get("channels", [])}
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
            entry = self._guilds.setdefault(gid, {"name": "", "channels": []})
            entry["name"] = str(guild.get("name", ""))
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
                    if isinstance(c, dict) and c.get("type") == 0]
        return self.status()

    # ------------------------------------------------------------ udalosti
    def handle_event(self, event_type: str, data: dict) -> None:
        settings = self.settings()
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
                self._guilds[gid] = {
                    "name": str(data.get("name", "")),
                    "channels": [
                        {"id": str(c.get("id", "")),
                         "name": str(c.get("name", ""))}
                        for c in data.get("channels") or []
                        if isinstance(c, dict) and c.get("type") == 0]}
        elif event_type == "GUILD_MEMBER_ADD":
            if not settings.get("welcome_enabled", True):
                return
            user = data.get("user", {}) or {}
            user_id = str(user.get("id", ""))
            if not user_id or user.get("bot"):
                return
            mention = f"<@{user_id}>"
            text = render(translate_message(
                settings.get(
                    "welcome_message", "Vitaj na serveri, {user}! 🌙"),
                bot_language(self._config())),
                {"user": mention,
                 "username": user.get("username", "")})
            if mention not in text:
                text = f"{mention} {text}".strip()
            if self.send_message(settings.get("welcome_channel_id", ""),
                                 content=text):
                self._log("[discord] uvítaný nový člen "
                          f"{user.get('username', '?')}.")
        elif event_type == "MESSAGE_CREATE":
            if not settings.get("commands_enabled", True):
                return
            author = data.get("author", {}) or {}
            if author.get("bot"):
                return
            reply = parse_command(
                data.get("content", ""), settings.get("prefix", "!"),
                (self._config() or {}).get("commands", []),
                language=bot_language(self._config()))
            if reply:
                self.send_message(str(data.get("channel_id", "")),
                                  content=reply)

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
                url = channel_url(platform, channel)
                embed = build_live_embed(
                    platform, channel, title=title, url=url,
                    message=settings.get("live_message", ""),
                    language=bot_language(config))
                ping = settings.get("live_role_id", "") \
                    if settings.get("live_ping_role") else ""
                if self.send_message(channel_id, embed=embed,
                                     ping_role_id=str(ping or "")):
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
