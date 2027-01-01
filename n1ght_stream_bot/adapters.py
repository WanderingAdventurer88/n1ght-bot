"""Adaptéry oficiálnych API: Kick, Twitch (EventSub WS), YouTube.

Všetky tajomstvá sa čítajú z env premenných (pozri README / .env.example).
Bez tokenov adaptér beží v režime „nenakonfigurované“ a nič neposiela.
"""
from __future__ import annotations

import base64
import hashlib
import json
import logging
import os
import re
import socket
import ssl
import struct
import threading
import time
from urllib.parse import urlencode, urlparse

from .config import env
from .engine import ChatMessage
from .http_util import request_json
from .oauth import refresh_if_stale, refresh_status

log = logging.getLogger("n1ght-stream-bot")

# Explicitný tier suba v texte odznaku ("Tier 2", "tier-3" …).
_TIER_TEXT_RE = re.compile(r"(?<![a-z0-9])tier[\s\-_:]*([123])(?![0-9])",
                           re.IGNORECASE)
_SUB_BADGE_HINTS = ("subscriber", "sub", "founder", "member", "sponsor")


def _tier_role(badge: dict, *texts) -> str | None:
    """Rola "tierN" len ak odznak tier reálne nesie, inak None.

    Platformy tier suba v chat odznakoch neposielajú: Twitch badge
    id/info je verzia odznaku / počet mesiacov subu, Kick badge count
    je počet mesiacov a text je len "Subscriber", YouTube posiela len
    príznak člena. Čísla mesiacov sa preto nikdy neberú ako tier –
    rozpozná sa len explicitný text "tier N" alebo prípadné budúce
    pole tier pri sub odznaku. Bez toho je sub Tier 1 a vyšší tier
    sa nastavuje ručne v dashboarde (giveaway set_tier).
    """
    for text in texts:
        match = _TIER_TEXT_RE.search(str(text or ""))
        if match:
            return f"tier{match.group(1)}"
    if isinstance(badge, dict) and "tier" in badge:
        badge_text = " ".join(str(text or "").lower() for text in texts)
        if any(hint in badge_text for hint in _SUB_BADGE_HINTS):
            try:
                tier = int(badge["tier"])
            except (TypeError, ValueError):
                tier = 0
            if 1 <= tier <= 3:
                return f"tier{tier}"
    return None


_TOKEN_ENV = {"kick": "KICK_ACCESS_TOKEN",
              "twitch": "TWITCH_ACCESS_TOKEN",
              "youtube": "YOUTUBE_ACCESS_TOKEN"}


def _api_request(platform: str, method: str, url: str,
                 headers: dict | None = None,
                 body: dict | None = None) -> tuple[int, dict]:
    """API volanie s automatickým refreshom tokenu po HTTP 401.

    Access tokeny vypršia aj mimo plánovaného refreshu (revoknutie,
    zmena hesla, scope…) a bez tohto opakovania by príkazy ticho
    zlyhávali s 401 Invalid OAuth token až do reštartu. Po 401 sa
    token raz obnoví cez refresh token (oauth.refresh_if_stale,
    nové tokeny sa uložia cez secrets_store) a požiadavka sa raz
    zopakuje. Keď refresh zlyhá, pôvodná 401 odpoveď sa vráti
    volajúcemu a stav „refresh zlyhal“ vidno v statuse adaptéra
    aj v oauth.refresh_status() pre dashboard upozornenie.
    """
    kwargs: dict = {}
    if headers is not None:
        kwargs["headers"] = headers
    if body is not None:
        kwargs["body"] = body
    token = env(_TOKEN_ENV[platform])
    status, data = request_json(method, url, token=token, **kwargs)
    if status == 401 and token and refresh_if_stale(platform, token):
        status, data = request_json(
            method, url,
            token=env(_TOKEN_ENV[platform]) or token, **kwargs)
    return status, data


def _refresh_failed_hint(platform: str) -> str:
    """Upozornenie do statusu, keď automatický refresh tokenu zlyhal."""
    if refresh_status(platform).get("failed"):
        label = platform.capitalize()
        return (f"refresh {label} tokenu zlyhal – znova klikni "
                f"Pripojiť {label} v Setupe")
    return ""


# ---------------------------------------------------------------- Kick
class KickAdapter:
    """Kick: odosielanie cez POST api.kick.com/public/v1/chat,
    príjem cez webhooky (chat.message.sent, channel.followed,
    channel.subscription.new/renewal/gifts). Webhook potrebuje verejnú HTTPS URL."""

    API = "https://api.kick.com/public/v1"

    def __init__(self, on_message, on_event, on_log=None, channel_slug=None):
        self.on_message, self.on_event = on_message, on_event
        self.on_log = on_log            # log do dashboardu (bot.log)
        self.channel_slug = channel_slug  # callable -> slug kanála z configu
        self._resolved_broadcaster_id = ""

    def _log(self, text: str) -> None:
        if self.on_log:
            self.on_log(text)
        else:
            log.info(text)

    @property
    def token(self) -> str:  # číta sa vždy čerstvo (OAuth/refresh ho mení)
        return env("KICK_ACCESS_TOKEN")

    @property
    def broadcaster_id(self) -> str:
        return env("KICK_BROADCASTER_USER_ID")

    def _slug(self) -> str:
        slug = ""
        if callable(self.channel_slug):
            slug = str(self.channel_slug() or "")
        return (slug or env("KICK_CHANNEL_SLUG") or "").strip().lower()

    def resolve_broadcaster_id(self) -> str:
        """ID kanála, do ktorého sa posiela (streamer), nie ID bot účtu.

        POZOR na zámenu: po pripojení bot účtu (Bot) nesmie byť
        broadcaster_user_id ID bota – správa by skončila v chate bot
        účtu a v streame by nebola vidieť, hoci API vráti 200/is_sent.
        Preto ID vždy overíme podľa slugu kanála z configu a výsledok
        si pamätáme; webhook navyše nesie autoritatívne broadcaster ID.
        """
        if self._resolved_broadcaster_id:
            return self._resolved_broadcaster_id
        slug = self._slug()
        if self.token and slug:
            status, data = _api_request(
                "kick", "GET",
                f"{self.API}/channels?{urlencode({'slug': slug})}")
            for item in data.get("data") or []:
                if isinstance(item, dict) and item.get("broadcaster_user_id"):
                    resolved = str(item["broadcaster_user_id"])
                    if resolved != self.broadcaster_id:
                        self._log(f"[kick] ID kanála {slug} opravené na "
                                  f"{resolved} (predtým uložené "
                                  f"{self.broadcaster_id or 'nič'} – to bolo "
                                  f"pravdepodobne ID bot účtu, správy chodili "
                                  f"do jeho chatu).")
                        try:
                            from . import secrets_store
                            secrets_store.save_values(
                                {"KICK_BROADCASTER_USER_ID": resolved})
                        except Exception:  # uloženie nesmie zhodiť odoslanie
                            pass
                    self._resolved_broadcaster_id = resolved
                    return resolved
            self._log(f"[kick] ID kanála {slug} sa nepodarilo overiť cez "
                      f"API (HTTP {status}: {data.get('message', '')}); "
                      f"použijem uložené ID {self.broadcaster_id or '–'}.")
        return self.broadcaster_id

    @property
    def status(self) -> str:
        hint = _refresh_failed_hint("kick")
        if hint:
            return hint
        if not self.token:
            return "nepripojený – vyplň Setup a klikni Pripojiť Kick"
        if not env("KICK_PUBLIC_URL"):
            return "pripojený, ale chýba verejná URL pre webhooky (Setup)"
        return "pripravený"

    def send(self, text: str) -> bool:
        if not self.token:
            self._log("[kick] správa neodoslaná – chýba token (pripoj Kick v Setup).")
            return False
        # type="user": správa ide ako pripojený účet (bot účet Bot)
        # do chatu kanála broadcaster_user_id (streamer). type="bot"
        # broadcaster_user_id ignoruje a posiela do kanála naviazaného
        # na token/aplikáciu – preto ho nepoužívame.
        broadcaster_id = self.resolve_broadcaster_id()
        if not broadcaster_id.isdigit():
            self._log("[kick] správa neodoslaná – nepoznám ID kanála "
                      f"{self._slug()} (broadcaster_user_id). Skontroluj "
                      "názov kanála v kategórii 📊 Prehľad (sekcia Platformy) a pripojenie Kicku.")
            return False
        body = {"content": text, "type": "user",
                "broadcaster_user_id": int(broadcaster_id)}
        status, data = _api_request("kick", "POST", f"{self.API}/chat",
                                    body=body)
        payload = data.get("data") if isinstance(data.get("data"), dict) else {}
        is_sent = payload.get("is_sent")
        if status in (200, 201, 204) and is_sent is not False:
            self._log(f"[kick] odoslanie správy: HTTP {status}, "
                      f"is_sent={is_sent}, message_id={payload.get('message_id', '–')}, "
                      f"type=user, broadcaster_user_id={broadcaster_id} "
                      f"(kanál {self._slug()}).")
            return True
        detail = str(data.get("message") or json.dumps(data, ensure_ascii=False))[:300]
        self._log(f"[kick] odoslanie správy ZLYHALO: HTTP {status}, "
                  f"is_sent={is_sent}, broadcaster_user_id={broadcaster_id}, "
                  f"odpoveď Kick API: {detail}")
        return False

    def delete_message(self, message_id: str) -> bool:
        if not self.token or not message_id:
            return False
        broadcaster_id = self.resolve_broadcaster_id()
        query = (f"?broadcaster_user_id={broadcaster_id}"
                 if broadcaster_id.isdigit() else "")
        status, data = _api_request(
            "kick", "DELETE", f"{self.API}/chat/{message_id}{query}")
        if status not in (200, 204):
            self._log(f"[kick] zmazanie správy zlyhalo: HTTP {status}, "
                      f"odpoveď Kick API: {str(data.get('message', ''))[:200]}")
        return status in (200, 204)

    def timeout(self, user_id: str, seconds: int, reason: str = "") -> bool:
        # Kick moderácia cez API: ban endpoint s duration (minúty)
        broadcaster_id = self.resolve_broadcaster_id()
        if not self.token or not user_id or not broadcaster_id.isdigit():
            return False
        status, _ = _api_request("kick", "POST", f"{self.API}/moderation/bans", body={
            "broadcaster_user_id": int(broadcaster_id), "user_id": int(user_id),
            "duration": max(1, seconds // 60), "reason": reason})
        return status in (200, 201, 204)

    def handle_webhook(self, event_type: str, payload: dict) -> None:
        """Spracovanie webhook udalosti (volá webhook server v main)."""
        # Webhook nesie ID kanála, z ktorého udalosť prišla – to je
        # autoritatívne broadcaster_user_id pre odpovede (nie ID bota).
        broadcaster = payload.get("broadcaster") or {}
        webhook_id = str(broadcaster.get("user_id") or "")
        if webhook_id.isdigit() and webhook_id != self._resolved_broadcaster_id:
            if webhook_id != self.broadcaster_id:
                self._log(f"[kick] ID kanála z webhooku: {webhook_id} "
                          f"(uložené bolo {self.broadcaster_id or 'nič'}) – "
                          f"opravujem, odpovede pôjdu do tohto kanála.")
                try:
                    from . import secrets_store
                    secrets_store.save_values(
                        {"KICK_BROADCASTER_USER_ID": webhook_id})
                except Exception:
                    pass
            self._resolved_broadcaster_id = webhook_id
        if event_type == "chat.message.sent":
            sender = payload.get("sender", {})
            roles = []
            identity = sender.get("identity", {}) or {}
            for badge in identity.get("badges", []) or []:
                if not isinstance(badge, dict):
                    continue
                roles.append(str(badge.get("type", "")))
                # Kick badge: type + text ("Subscriber") + count
                # (mesiace subu) – tier v ňom nie je; tier rolu
                # pridaj len z explicitného textu/pola, nie z count.
                tier_role = _tier_role(badge, badge.get("type"),
                                       badge.get("text"))
                if tier_role and tier_role not in roles:
                    roles.append(tier_role)
            if sender.get("is_anonymous"):
                return
            self.on_message(ChatMessage(
                platform="kick", user=sender.get("username", "?"),
                text=payload.get("content", ""), roles=roles,
                message_id=str(payload.get("message_id", ""))))
        elif event_type in ("channel.followed", "channel.subscription.new",
                            "channel.subscription.renewal", "channel.subscription.gifts",
                            "kicks.gifted",
                            # Kick oficiálny raid/host webhook nemá;
                            # ak by ho niekedy pridal, shoutout
                            # zafunguje bez ďalšej zmeny.
                            "channel.raid", "channel.hosted",
                            "livestream.hosted", "stream.hosted"):
            self.on_event("kick", event_type, payload)



from .oauth import pkce_pair  # noqa: E402,F401  (spätná kompatibilita)


# ---------------------------------------------------------------- Twitch
def _connect_socket(hostname: str, port: int) -> socket.socket:
    """TCP spojenie – priamo, alebo cez HTTP CONNECT proxy z prostredia.

    Na serveri/VM bez priameho egressu (len HTTPS_PROXY) by priame
    spojenie na Twitch EventSub zlyhalo; cez proxy funguje rovnako
    ako na PC. NO_PROXY hosty idú priamo.
    """
    proxy = (os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
             or os.environ.get("HTTP_PROXY") or os.environ.get("http_proxy")
             or "").strip()
    no_proxy = (os.environ.get("NO_PROXY") or os.environ.get("no_proxy")
                or "").lower()
    if proxy and hostname.lower() not in no_proxy:
        parsed = urlparse(proxy if "://" in proxy else "//" + proxy)
        if parsed.hostname:
            sock = socket.create_connection(
                (parsed.hostname, parsed.port or 3128), timeout=20)
            lines = [f"CONNECT {hostname}:{port} HTTP/1.1",
                     f"Host: {hostname}:{port}"]
            if parsed.username:
                credentials = base64.b64encode(
                    f"{parsed.username}:{parsed.password or ''}"
                    .encode()).decode()
                lines.append(f"Proxy-Authorization: Basic {credentials}")
            sock.sendall(("\r\n".join(lines) + "\r\n\r\n").encode())
            response = b""
            while b"\r\n\r\n" not in response:
                chunk = sock.recv(4096)
                if not chunk:
                    sock.close()
                    raise ConnectionError("Proxy spojenie uzavrela")
                response += chunk
            if b" 200" not in response.split(b"\r\n")[0]:
                sock.close()
                raise ConnectionError(
                    "Proxy odmietla CONNECT na Twitch EventSub")
            return sock
    return socket.create_connection((hostname, port), timeout=20)


class _WebSocket:
    """Minimálny WS klient (text rámce) pre Twitch EventSub – len stdlib."""

    def __init__(self, url: str):
        parsed = urlparse(url)
        self.sock = _connect_socket(parsed.hostname, parsed.port or 443)
        if parsed.scheme == "wss":
            self.sock = ssl.create_default_context().wrap_socket(self.sock, server_hostname=parsed.hostname)
        key = base64.b64encode(os.urandom(16)).decode()
        path = parsed.path or "/"
        self.sock.sendall((
            f"GET {path} HTTP/1.1\r\nHost: {parsed.hostname}\r\nUpgrade: websocket\r\n"
            f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        response = b""
        while b"\r\n\r\n" not in response:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise ConnectionError("WS handshake zlyhal")
            response += chunk
        if b"101" not in response.split(b"\r\n")[0]:
            raise ConnectionError("WS handshake odmietnutý")
        self._buffer = response.split(b"\r\n\r\n", 1)[1]

    def _read_exact(self, n: int) -> bytes:
        while len(self._buffer) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise ConnectionError("WS uzavreté")
            self._buffer += chunk
        out, self._buffer = self._buffer[:n], self._buffer[n:]
        return out

    def recv_text(self) -> str | None:
        fragments = b""
        while True:
            head = self._read_exact(2)
            fin, opcode = bool(head[0] & 0x80), head[0] & 0x0F
            masked_len = head[1] & 0x7F
            if masked_len == 126:
                length = struct.unpack(">H", self._read_exact(2))[0]
            elif masked_len == 127:
                length = struct.unpack(">Q", self._read_exact(8))[0]
            else:
                length = masked_len
            if head[1] & 0x80:
                mask = self._read_exact(4)
                payload = bytes(b ^ mask[i % 4] for i, b in enumerate(self._read_exact(length)))
            else:
                payload = self._read_exact(length)
            if opcode == 9:      # ping -> pong
                self._send_frame(0xA, payload)
                continue
            if opcode == 8:
                return None
            if opcode in (1, 2):  # text/binary, možno fragmentovaný
                fragments = payload
            elif opcode == 0:     # continuation fragment
                fragments += payload
            else:
                continue
            if fin:
                return fragments.decode("utf-8", "replace")

    def _send_frame(self, opcode: int, payload: bytes) -> None:
        mask = os.urandom(4)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        length = len(payload)
        header = bytes([0x80 | opcode])
        if length < 126:
            header += bytes([0x80 | length])
        elif length < 65536:
            header += bytes([0x80 | 126]) + struct.pack(">H", length)
        else:
            header += bytes([0x80 | 127]) + struct.pack(">Q", length)
        self.sock.sendall(header + mask + masked)

    def send_text(self, text: str) -> None:
        self._send_frame(0x1, text.encode("utf-8"))

    def close(self) -> None:
        try:
            self.sock.close()
        except OSError:
            pass


class TwitchAdapter:
    """Twitch: EventSub WebSocket (channel.chat.message) + Helix odosielanie.

    Potrebuje bot účet so scope user:bot / user:read:chat /
    user:write:chat / moderator:manage:chat_messages /
    moderator:manage:banned_users / moderator:read:followers.
    Bot musí byť moderátor kanála (alebo kanál autorizuje aplikáciu
    so scope channel:bot), inak Twitch odber chatu odmietne.
    ID kanála (TWITCH_BROADCASTER_ID) aj ID bota sa dopĺňajú samy:
    kanál podľa názvu z configu, bot podľa vlastníka tokenu. Bez nich
    EventSub slučka len čaká a príkazy nefungujú – preto sa každé
    čakanie aj odmietnutie odberu píše do Logov dashboardu.
    """

    HELIX = "https://api.twitch.tv/helix"

    def __init__(self, on_message, on_event, on_log=None, channel_slug=None):
        self.on_message, self.on_event = on_message, on_event
        self.on_log = on_log            # log do dashboardu (bot.log)
        self.channel_slug = channel_slug  # callable -> názov kanála z configu
        self._connected = False
        self._chat_subscribed = False
        self._ids_resolved = False
        self._waiting_reason = ""
        self._stop = threading.Event()

    def _log(self, text: str) -> None:
        if self.on_log:
            self.on_log(text)
        else:
            log.info(text)

    @property
    def token(self) -> str:
        return env("TWITCH_ACCESS_TOKEN")

    @property
    def client_id(self) -> str:
        return env("TWITCH_CLIENT_ID")

    @property
    def broadcaster_id(self) -> str:
        return env("TWITCH_BROADCASTER_ID")

    @property
    def bot_id(self) -> str:
        return env("TWITCH_BOT_USER_ID")

    def _slug(self) -> str:
        slug = ""
        if callable(self.channel_slug):
            slug = str(self.channel_slug() or "")
        return (slug or "").strip().lstrip("@").lower()

    @property
    def status(self) -> str:
        hint = _refresh_failed_hint("twitch")
        if hint and not (self._connected and self._chat_subscribed):
            return hint
        if self._connected and self._chat_subscribed:
            return "pripojený (EventSub, chat beží)"
        if self._connected:
            return ("pripojený (EventSub), ale odber chatu zlyhal – "
                    "pozri Logy")
        if self.token and self.client_id:
            if not self.broadcaster_id or not self.bot_id:
                return ("pripojený, dopĺňam ID kanála/bota – ak to trvá, "
                        "pozri Logy")
            return "pripravený"
        return "nepripojený – vyplň Setup a klikni Pripojiť Twitch"

    def _headers(self) -> dict:
        return {"Client-Id": self.client_id}

    def resolve_ids(self) -> bool:
        """Doplní/opraví ID bota a ID kanála cez Helix. Vráti True,
        ak sú obe známe. Beží raz za beh (a znova, kým sa nepodarí),
        takže funguje aj pre inštalácie pripojené pred touto opravou,
        kde TWITCH_BROADCASTER_ID zostalo prázdne."""
        if self._ids_resolved and self.broadcaster_id and self.bot_id:
            return True
        if not self.token or not self.client_id:
            return False
        values: dict[str, str] = {}
        # ID bota = vlastník tokenu (pripojený bot účet).
        status, data = _api_request("twitch", "GET", f"{self.HELIX}/users",
                                    headers=self._headers())
        users = data.get("data") or []
        if status == 200 and users and users[0].get("id"):
            bot_id = str(users[0]["id"])
            if bot_id != self.bot_id:
                values["TWITCH_BOT_USER_ID"] = bot_id
                self._log(f"[twitch] ID bot účtu doplnené: {bot_id} "
                          f"({users[0].get('login', '?')}).")
        else:
            self._log(f"[twitch] ID bot účtu sa nepodarilo zistiť "
                      f"(HTTP {status}: {str(data.get('message', ''))[:200]}). "
                      f"Skús znova Pripojiť Twitch v Setupe.")
        # ID kanála podľa názvu z configu (streamer), nie podľa bota.
        slug = self._slug()
        status, data = _api_request(
            "twitch", "GET",
            f"{self.HELIX}/users?{urlencode({'login': slug})}",
            headers=self._headers())
        users = data.get("data") or []
        if status == 200 and users and users[0].get("id"):
            broadcaster_id = str(users[0]["id"])
            if broadcaster_id != self.broadcaster_id:
                values["TWITCH_BROADCASTER_ID"] = broadcaster_id
                self._log(f"[twitch] ID kanála {slug} doplnené: "
                          f"{broadcaster_id} (predtým uložené "
                          f"{self.broadcaster_id or 'nič'}).")
        else:
            self._log(f"[twitch] ID kanála {slug} sa nepodarilo zistiť "
                      f"(HTTP {status}: {str(data.get('message', ''))[:200]}). "
                      f"Skontroluj názov Twitch kanála v kategórii "
                      f"📊 Prehľad (sekcia Platformy).")
        if values:
            try:
                from . import secrets_store
                secrets_store.save_values(values)
            except Exception:  # uloženie nesmie zhodiť adaptér
                pass
        self._ids_resolved = bool(self.broadcaster_id and self.bot_id)
        return self._ids_resolved

    def send(self, text: str) -> bool:
        if not self.token:
            self._log("[twitch] správa neodoslaná – chýba token "
                      "(pripoj Twitch v Setupe).")
            return False
        self.resolve_ids()
        if not self.broadcaster_id or not self.bot_id:
            self._log("[twitch] správa neodoslaná – nepoznám ID kanála "
                      f"{self._slug()} alebo ID bota. Pozri Logy vyššie.")
            return False
        status, data = _api_request(
            "twitch", "POST", f"{self.HELIX}/chat/messages",
            headers=self._headers(), body={
                "broadcaster_id": self.broadcaster_id,
                "sender_id": self.bot_id, "message": text})
        item = (data.get("data") or [{}])[0] if isinstance(
            data.get("data"), list) else {}
        is_sent = item.get("is_sent")
        if status == 200 and is_sent is not False:
            self._log(f"[twitch] odoslanie správy: HTTP {status}, "
                      f"is_sent={is_sent}, "
                      f"message_id={item.get('message_id', '–')} "
                      f"(kanál {self._slug()}).")
            return True
        drop = item.get("drop_reason") or {}
        detail = (drop.get("message") or data.get("message")
                  or json.dumps(data, ensure_ascii=False))[:300]
        self._log(f"[twitch] odoslanie správy ZLYHALO: HTTP {status}, "
                  f"is_sent={is_sent}, odpoveď Twitch API: {detail}")
        return False

    def delete_message(self, message_id: str) -> bool:
        if not self.token or not message_id:
            return False
        self.resolve_ids()
        url = (f"{self.HELIX}/moderation/chat?broadcaster_id={self.broadcaster_id}"
               f"&moderator_id={self.bot_id}&message_id={message_id}")
        status, data = _api_request("twitch", "DELETE", url,
                                    headers=self._headers())
        if status != 204:
            self._log(f"[twitch] zmazanie správy zlyhalo: HTTP {status}, "
                      f"{str(data.get('message', ''))[:200]}")
        return status == 204

    def timeout(self, user_id: str, seconds: int, reason: str = "") -> bool:
        if not self.token or not user_id:
            return False
        self.resolve_ids()
        url = f"{self.HELIX}/moderation/bans?broadcaster_id={self.broadcaster_id}&moderator_id={self.bot_id}"
        status, data = _api_request(
            "twitch", "POST", url, headers=self._headers(),
            body={"data": {"user_id": user_id, "duration": seconds,
                           "reason": reason}})
        if status != 200:
            self._log(f"[twitch] timeout zlyhal: HTTP {status}, "
                      f"{str(data.get('message', ''))[:200]}")
        return status == 200

    def _handle_notification(self, meta: dict, payload: dict) -> None:
        event = payload.get("event", {})
        if meta.get("subscription_type") == "channel.chat.message":
            # Vlastné správy bota ignoruj – inak by si mohol sám
            # spúšťať príkazy/moderáciu a počítať sa do časovačov.
            if str(event.get("chatter_user_id", "")) == self.bot_id and \
                    self.bot_id:
                return
            badges = []
            for badge in event.get("badges", []) or []:
                if not isinstance(badge, dict):
                    continue
                badges.append(str(badge.get("set_id", "")))
                # Twitch badge id/info je verzia odznaku / počet
                # mesiacov subu, nie tier suba (tier 1000/2000/3000
                # chat správa nenesie) – tier rolu pridaj len
                # z explicitného textu/pola, nikdy z id/info čísla.
                tier_role = _tier_role(badge, badge.get("set_id"),
                                       badge.get("info"))
                if tier_role and tier_role not in badges:
                    badges.append(tier_role)
            self.on_message(ChatMessage(
                platform="twitch",
                user=event.get("chatter_user_name", "?"),
                text=event.get("message", {}).get("text", ""),
                roles=badges, message_id=event.get("message_id", ""),
                user_id=str(event.get("chatter_user_id", ""))))
        else:
            self.on_event("twitch", meta.get("subscription_type", ""), event)

    def run_forever(self) -> None:
        """EventSub WS slučka s reconnectom. Volaj vo vlákne."""
        while not self._stop.is_set():
            if not self.token or not self.client_id:
                self._wait("[twitch] čakám na pripojenie v Setupe "
                           "(chýba token/Client ID).")
                continue
            if not self.resolve_ids():
                self._wait("[twitch] čakám na ID kanála/bota – bez nich "
                           "EventSub chat nebeží a príkazy nefungujú. "
                           "Dôvod je v Logoch vyššie.")
                continue
            self._waiting_reason = ""
            try:
                ws = _WebSocket("wss://eventsub.wss.twitch.tv/ws")
                while not self._stop.is_set():
                    raw = ws.recv_text()
                    if raw is None:
                        break
                    data = json.loads(raw)
                    meta, payload = data.get("metadata", {}), data.get("payload", {})
                    message_type = meta.get("message_type")
                    if message_type == "session_welcome":
                        session_id = payload["session"]["id"]
                        self._chat_subscribed = self._subscribe(session_id)
                        self._connected = True
                        if self._chat_subscribed:
                            self._log(f"[twitch] EventSub pripojený, chat "
                                      f"kanála {self._slug()} beží – "
                                      f"príkazy ako !discord majú fungovať.")
                    elif message_type == "notification":
                        self._handle_notification(meta, payload)
                    elif message_type == "session_reconnect":
                        self._log("[twitch] EventSub žiada reconnect – "
                                  "prepájam sa.")
                        break
                    elif message_type == "revocation":
                        sub = payload.get("subscription", {})
                        self._log(f"[twitch] odber {sub.get('type', '?')} "
                                  f"bol zrušený ({sub.get('status', '?')}). "
                                  f"Ak ide o chat, skús znova Pripojiť "
                                  f"Twitch a skontroluj moderátora bota.")
                        if sub.get("type") == "channel.chat.message":
                            self._chat_subscribed = False
                    # session_keepalive netreba riešiť
                ws.close()
            except Exception as exc:  # reconnect, nikdy nepadaj
                self._log(f"[twitch] EventSub chyba: {exc} – reconnect "
                          f"o 10 s.")
                self._stop.wait(10)
            finally:
                self._connected = False
                self._chat_subscribed = False

    def _wait(self, reason: str) -> None:
        # Dôvod čakania zaloguj len raz, kým sa nezmení – inak by
        # každých 15 s zaspamoval Logy a skutočná chyba by zapadla.
        if reason != self._waiting_reason:
            self._waiting_reason = reason
            self._log(reason)
        self._stop.wait(15)

    def _subscribe(self, session_id: str) -> bool:
        """Zaregistruje EventSub odbery. Vráti True, ak beží odber
        chatu (channel.chat.message) – bez neho príkazy nefungujú.
        Každé odmietnutie sa zaloguje vrátane odpovede Twitch API."""
        chat_ok = False
        for sub_type, version, condition, critical in [
            ("channel.chat.message", "1",
             {"broadcaster_user_id": self.broadcaster_id,
              "user_id": self.bot_id}, True),
            ("channel.follow", "2",
             {"broadcaster_user_id": self.broadcaster_id,
              "moderator_user_id": self.bot_id}, False),
            ("channel.subscribe", "1",
             {"broadcaster_user_id": self.broadcaster_id}, False),
            # Prichádzajúci raid – shoutout v chate. Bez extra scope.
            ("channel.raid", "1",
             {"to_broadcaster_user_id": self.broadcaster_id}, False),
        ]:
            status, data = _api_request(
                "twitch", "POST", f"{self.HELIX}/eventsub/subscriptions",
                headers=self._headers(), body={
                    "type": sub_type, "version": version,
                    "condition": condition,
                    "transport": {"method": "websocket",
                                  "session_id": session_id}})
            if status in (200, 201, 202):
                self._log(f"[twitch] EventSub odber {sub_type} "
                          f"zaregistrovaný (HTTP {status}).")
                if critical:
                    chat_ok = True
            elif critical:
                self._log(
                    f"[twitch] EventSub odber chatu ZLYHAL: HTTP {status}, "
                    f"odpoveď Twitch API: "
                    f"{str(data.get('message', ''))[:300]}. Príkazy "
                    f"nebudú fungovať. Skontroluj: bot je moderátor "
                    f"kanála {self._slug()} (alebo kanál autorizoval "
                    f"aplikáciu), pripojenie v Setupe je ako bot účet "
                    f"a má scope user:read:chat – pri pochybnostiach "
                    f"klikni znova Pripojiť Twitch.")
            else:
                self._log(
                    f"[twitch] voliteľný EventSub odber {sub_type} "
                    f"neprešiel: HTTP {status}, "
                    f"{str(data.get('message', ''))[:200]}. Chat a "
                    f"príkazy tým nie sú dotknuté.")
        return chat_ok

    def stop(self) -> None:
        self._stop.set()


# ---------------------------------------------------------------- YouTube
class YouTubeAdapter:
    """YouTube live chat: liveChatMessages.list (polling) + insert.
    Kvóta: list aj insert stoja ~5 jednotiek, denný limit 10 000 –
    pri pollingu každých 10 s je to zhruba 5,5 h live denne. Preto adaptívny interval."""

    API = "https://www.googleapis.com/youtube/v3"

    def __init__(self, on_message, on_event, on_log=None):
        self.on_message, self.on_event = on_message, on_event
        self.on_log = on_log
        self.quota_used = 0
        self._stop = threading.Event()
        self._seen_ids: set[str] = set()

    def _log(self, text: str) -> None:
        if self.on_log:
            self.on_log(text)
        else:
            log.info(text)

    @property
    def token(self) -> str:
        return env("YOUTUBE_ACCESS_TOKEN")

    @property
    def live_chat_id(self) -> str:
        return env("YOUTUBE_LIVE_CHAT_ID")

    @live_chat_id.setter
    def live_chat_id(self, value: str) -> None:
        from . import secrets_store
        secrets_store.save_values({"YOUTUBE_LIVE_CHAT_ID": value})

    @property
    def status(self) -> str:
        hint = _refresh_failed_hint("youtube")
        if hint:
            return hint
        if not self.token:
            return "nepripojený – vyplň Setup a klikni Pripojiť YouTube"
        if not self.live_chat_id:
            return "pripojený, čaká na livestream (liveChatId nájde sám)"
        return "pripravený (live chat beží)"

    def find_live_chat_id(self) -> str:
        """Nájde liveChatId aktívneho vysielania cez liveBroadcasts.list."""
        status, data = _api_request(
            "youtube", "GET",
            f"{self.API}/liveBroadcasts?part=snippet&broadcastStatus=active&broadcastType=all")
        self.quota_used += 1
        if status != 200:
            return ""
        for item in data.get("items", []):
            chat_id = (item.get("snippet") or {}).get("liveChatId", "")
            if chat_id:
                return chat_id
        return ""

    def send(self, text: str) -> bool:
        if not self.token or not self.live_chat_id:
            self._log("[youtube] správa neodoslaná – chýba token "
                      "alebo nebeží livestream.")
            return False
        status, _ = _api_request("youtube", "POST", f"{self.API}/liveChat/messages?part=snippet",
                                 body={"snippet": {
                                     "liveChatId": self.live_chat_id, "type": "textMessageEvent",
                                     "textMessageDetails": {"messageText": text}}})
        self.quota_used += 5
        return status in (200, 201)

    def delete_message(self, message_id: str) -> bool:
        if not self.token or not message_id:
            return False
        status, _ = _api_request("youtube", "DELETE", f"{self.API}/liveChat/messages?id={message_id}")
        self.quota_used += 50
        return status == 204

    def timeout(self, user_id: str, seconds: int, reason: str = "") -> bool:
        # YouTube: liveChat/bans insert (dočasný ban max 300 s)
        if not self.token or not user_id or not self.live_chat_id:
            return False
        status, _ = _api_request("youtube", "POST", f"{self.API}/liveChat/bans?part=snippet", body={
            "snippet": {"liveChatId": self.live_chat_id, "type": "temporary",
                        "banDurationSeconds": min(seconds, 300),
                        "bannedUserDetails": {"channelId": user_id}}})
        self.quota_used += 50
        return status in (200, 201)

    def run_forever(self) -> None:
        page_token = ""
        first_poll = True
        while not self._stop.is_set():
            if not self.token:
                self._stop.wait(15)  # čaká na pripojenie v Setup obrazovke
                continue
            if not self.live_chat_id:
                found = self.find_live_chat_id()
                if found:
                    self.live_chat_id = found
                    page_token = ""
                    first_poll = True
                    self._seen_ids = set()
                    self._log("[youtube] livestream nájdený, "
                              "live chat beží – príkazy majú fungovať.")
                else:
                    self._stop.wait(60)  # stream ešte nebeží
                    continue
            url = (f"{self.API}/liveChat/messages?liveChatId={self.live_chat_id}"
                   f"&part=snippet,authorDetails&maxResults=200")
            if page_token:
                url += f"&pageToken={page_token}"
            status, data = _api_request("youtube", "GET", url)
            self.quota_used += 5
            if status != 200:
                if status in (403, 404):  # chat skončil / stream sa reštartoval
                    self.live_chat_id = ""
                    page_token = ""
                    first_poll = True
                    self._log(f"[youtube] live chat nedostupný "
                              f"(HTTP {status}) – čakám na livestream. "
                              "Ak stream beží, skontroluj pripojenie "
                              "YouTube v Setupe a kvótu API.")
                self._stop.wait(30)
                continue
            items = data.get("items", [])
            if first_poll:
                # Prvý dotaz vráti históriu chatu – príkazy z nej sa
                # nesmú vykonať znova, len si zapamätaj page token.
                first_poll = False
                self._seen_ids = {str(i.get("id", "")) for i in items}
                items = []
            for item in items:
                if str(item.get("id", "")) in self._seen_ids:
                    continue
                self._seen_ids.add(str(item.get("id", "")))
                snippet, author = item.get("snippet", {}), item.get("authorDetails", {})
                # Vlastné správy (kanál streamera/bota) ignoruj.
                own_channel = env("YOUTUBE_CHANNEL_ID")
                if own_channel and author.get("channelId") == own_channel:
                    continue
                msg_type = snippet.get("type", "textMessageEvent")
                if msg_type in ("newSponsorEvent", "superChatEvent",
                                "superStickerEvent"):
                    self.on_event("youtube", msg_type, {
                        "subscriber": {"username": author.get(
                            "displayName", "?")},
                        "follower": {"username": author.get(
                            "displayName", "?")}})
                    continue
                if msg_type != "textMessageEvent":
                    continue
                roles = []
                if author.get("isChatOwner"):
                    roles.append("owner")
                if author.get("isChatModerator"):
                    roles.append("moderator")
                if author.get("isChatSponsor"):
                    # YouTube posiela len príznak člena, úroveň
                    # členstva (tier) v authorDetails nie je –
                    # člen je pre giveaway Tier 1, vyšší tier len
                    # ručne v dashboarde.
                    roles.append("member")
                self.on_message(ChatMessage(
                    platform="youtube", user=author.get("displayName", "?"),
                    text=snippet.get("displayMessage", ""), roles=roles,
                    message_id=item.get("id", ""),
                    user_id=str(author.get("channelId", ""))))
            if len(self._seen_ids) > 5000:
                self._seen_ids = set(list(self._seen_ids)[-2000:])
            page_token = data.get("nextPageToken", page_token)
            # rešpektuj pollingIntervalMillis od API (kvóta)
            wait = max(5, int(data.get("pollingIntervalMillis", 10000)) / 1000)
            self._stop.wait(wait)

    def stop(self) -> None:
        self._stop.set()
