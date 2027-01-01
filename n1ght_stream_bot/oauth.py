"""OAuth pripojenie platforiem + Kick webhooky + tunel.

Tok: v GUI klikneš „Pripojiť“, otvorí sa prehliadač a platforma ťa po
potvrdení vráti na /oauth/<platforma>. Ak je nastavená pevná verejná
(ngrok) doména, redirect ide cez ňu po HTTPS – Twitch totiž odmieta
http://127.0.0.1. Bez verejnej domény sa použije lokálna adresa.
Aplikácia potom vymení kód za access + refresh token. Tokeny sa
ukladajú len lokálne do .env a pred vypršaním sa samy obnovia cez
refresh token.
"""
from __future__ import annotations

import base64
import hashlib
import logging
import os
import re
import secrets
import shutil
import subprocess
import threading
import time
from pathlib import Path
from urllib.parse import urlencode, urlparse

from . import secrets_store
from .config import env
from .http_util import request_json

log = logging.getLogger("n1ght-stream-bot")

PORT = int(os.environ.get("N1GHT_DASHBOARD_PORT", "8765"))
REDIRECT_BASE = f"http://127.0.0.1:{PORT}"

KICK_SCOPES = ("user:read channel:read chat:write moderation:ban "
               "moderation:chat_message:manage events:subscribe")
TWITCH_SCOPES = ("user:bot user:read:chat user:write:chat "
                 "moderator:manage:chat_messages moderator:manage:banned_users "
                 "moderator:read:followers clips:edit")
YOUTUBE_SCOPES = "https://www.googleapis.com/auth/youtube.force-ssl"

KICK_EVENTS = ["chat.message.sent", "channel.followed",
               "channel.subscription.new", "channel.subscription.renewal",
               "channel.subscription.gifts", "kicks.gifted"]

# Rozbehnuté autorizácie:
# state -> (platforma, code_verifier, redirect_uri, čas)
# Redirect URI sa ukladá k state, aby výmena kódu použila presne tú istú
# adresu ako autorizácia, aj keby sa medzitým zmenilo nastavenie tunela.
_pending: dict[str, tuple[str, str, str, float]] = {}
_pending_lock = threading.Lock()

PLATFORMS = ("kick", "twitch", "youtube")


def public_base_url() -> str:
    """Pevná verejná HTTPS adresa tunela, alebo ''.

    Prednosť má ngrok statická doména zo Setupu – tá je známa ešte pred
    spustením tunela a po reštarte sa nemení, takže sa dá zapísať do
    developer konzol. Inak sa použije KICK_PUBLIC_URL, ale len ak je to
    HTTPS adresa s pevným hostiteľom; cloudflared quick tunnel
    (*.trycloudflare.com) sa mení pri každom spustení, preto sa na OAuth
    redirect nepoužíva.
    """
    domain = normalize_ngrok_domain(env("NGROK_STATIC_DOMAIN"))
    if domain:
        return f"https://{domain}"
    raw = env("KICK_PUBLIC_URL")
    if not raw:
        return ""
    parsed = urlparse(raw)
    if parsed.scheme != "https" or parsed.username or parsed.password:
        return ""
    if parsed.port not in (None, 443):
        return ""
    host = normalize_ngrok_domain(raw)
    if not host or host.endswith(".trycloudflare.com"):
        return ""
    return f"https://{host}"


def redirect_uri(platform: str) -> str:
    """Redirect URI, ktorú treba zapísať do developer konzoly platformy."""
    base = public_base_url()
    if base:
        return f"{base}/oauth/{platform}"
    if platform == "twitch":
        # Twitch odmieta http://127.0.0.1, ale literálne http://localhost
        # ako výnimku prijíma.
        return f"http://localhost:{PORT}/oauth/{platform}"
    return f"{REDIRECT_BASE}/oauth/{platform}"


def redirect_uris() -> dict[str, str]:
    return {platform: redirect_uri(platform) for platform in PLATFORMS}


def uses_public_redirect() -> bool:
    return bool(public_base_url())


def pkce_pair() -> tuple[str, str]:
    verifier = base64.urlsafe_b64encode(os.urandom(32)).rstrip(b"=").decode()
    challenge = base64.urlsafe_b64encode(
        hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    return verifier, challenge


def _remember(platform: str, verifier: str, uri: str) -> str:
    state = secrets.token_urlsafe(24)
    with _pending_lock:
        now = time.time()
        for old in [s for s, item in _pending.items()
                    if now - item[3] > 600]:
            del _pending[old]
        _pending[state] = (platform, verifier, uri, now)
    return state


def _take_pending(platform: str, state: str) -> tuple[str, str] | None:
    """Vráti (code_verifier, redirect_uri); state je jednorazový."""
    with _pending_lock:
        item = _pending.pop(state, None)
    if not item or item[0] != platform or time.time() - item[3] > 600:
        return None
    return item[1], item[2]


# ------------------------------------------------------------ authorize URL
def authorize_url(platform: str) -> tuple[str, str]:
    """Vráti (url, chyba). Chyba je ľudská správa pre GUI, ak chýba Client ID."""
    if platform not in PLATFORMS:
        return "", f"Neznáma platforma {platform}."
    client_id = env(f"{platform.upper()}_CLIENT_ID")
    if not client_id:
        label = {"kick": "Kick", "twitch": "Twitch",
                 "youtube": "YouTube (Google)"}[platform]
        return "", f"Najprv vyplň a ulož {label} Client ID a Client Secret."
    verifier, challenge = pkce_pair()
    uri = redirect_uri(platform)
    state = _remember(platform, verifier, uri)
    if platform == "kick":
        params = {"response_type": "code", "client_id": client_id,
                  "redirect_uri": uri, "scope": KICK_SCOPES,
                  "code_challenge": challenge, "code_challenge_method": "S256",
                  "state": state}
        return "https://id.kick.com/oauth/authorize?" + urlencode(params), ""
    if platform == "twitch":
        # Twitch podporuje PKCE (S256) aj pre dôverných klientov; verifier
        # sa pri výmene kódu posiela spolu s Client Secret.
        params = {"response_type": "code", "client_id": client_id,
                  "redirect_uri": uri, "scope": TWITCH_SCOPES,
                  "code_challenge": challenge, "code_challenge_method": "S256",
                  "state": state}
        return "https://id.twitch.tv/oauth2/authorize?" + urlencode(params), ""
    params = {"response_type": "code", "client_id": client_id,
              "redirect_uri": uri, "scope": YOUTUBE_SCOPES,
              "access_type": "offline", "prompt": "consent", "state": state}
    return "https://accounts.google.com/o/oauth2/v2/auth?" + urlencode(params), ""


# ------------------------------------------------------------ token exchange
_TOKEN_ENDPOINTS = {
    "kick": "https://id.kick.com/oauth/token",
    "twitch": "https://id.twitch.tv/oauth2/token",
    "youtube": "https://oauth2.googleapis.com/token",
}
_PREFIX = {"kick": "KICK", "twitch": "TWITCH", "youtube": "YOUTUBE"}


def _store_tokens(platform: str, data: dict) -> bool:
    access = data.get("access_token", "")
    if not access:
        return False
    prefix = _PREFIX[platform]
    values = {f"{prefix}_ACCESS_TOKEN": access}
    if data.get("refresh_token"):
        values[f"{prefix}_REFRESH_TOKEN"] = data["refresh_token"]
    try:
        expires_in = int(data.get("expires_in", 0) or 0)
    except (TypeError, ValueError):
        expires_in = 0
    # Bez expires_in zmaž starý čas vypršania – inak by token_watcher
    # podľa zastaraného času obnovoval token každú minútu donekonečna.
    values[f"{prefix}_TOKEN_EXPIRES_AT"] = (
        str(int(time.time()) + expires_in) if expires_in else "")
    # Scope nie je tajomstvo; uložený zoznam umožní diagnostike
    # (health.py) skontrolovať napr. clips:edit aj bez siete.
    scope = data.get("scope")
    if isinstance(scope, (list, tuple)):
        scope = " ".join(str(item) for item in scope)
    if scope:
        values[f"{prefix}_TOKEN_SCOPES"] = str(scope)
    secrets_store.save_values(values)
    return True


def exchange_code(platform: str, code: str, state: str) -> tuple[bool, str]:
    """Vymení autorizačný kód za tokeny. Vráti (ok, správa pre používateľa)."""
    pending = _take_pending(platform, state)
    if pending is None:
        return False, "Autorizácia vypršala alebo nesedí – skús Pripojiť znova."
    verifier, uri = pending
    prefix = _PREFIX[platform]
    form = {"grant_type": "authorization_code", "code": code,
            "client_id": env(f"{prefix}_CLIENT_ID"),
            "client_secret": env(f"{prefix}_CLIENT_SECRET"),
            # Presne tá istá redirect URI ako pri autorizácii, uložená
            # k state – nie nanovo odvodená z aktuálneho nastavenia.
            "redirect_uri": uri}
    if platform in ("kick", "twitch"):
        form["code_verifier"] = verifier
    status, data = request_json("POST", _TOKEN_ENDPOINTS[platform], form=form)
    if status != 200 or not _store_tokens(platform, data):
        return False, f"Výmena kódu zlyhala (HTTP {status}). Skontroluj Client ID/Secret a redirect URI v nastaveniach aplikácie."
    _set_refresh_state(platform, "ok",
                       f"{platform.capitalize()} je čerstvo pripojený.",
                       http_status=status, success=True)
    _after_connect(platform)
    return True, f"{platform.capitalize()} je pripojený. Tokeny sú uložené lokálne a budú sa samy obnovovať."


def _after_connect(platform: str) -> None:
    """Po pripojení doplní ID účtov, aby ich používateľ nemusel hľadať."""
    try:
        if platform == "kick":
            status, data = request_json(
                "GET", "https://api.kick.com/public/v1/users",
                token=env("KICK_ACCESS_TOKEN"))
            users = data.get("data") or []
            if status == 200 and users:
                # Pripojený účet môže byť bot účet (Bot) – jeho ID
                # NIE je broadcaster_user_id. Keby sa uložilo ako ID
                # kanála, odpovede by chodili do chatu bot účtu.
                connected_id = users[0].get("user_id") or users[0].get("id")
                values = {}
                if connected_id:
                    values["KICK_CONNECTED_USER_ID"] = str(connected_id)
                username = users[0].get("name") or users[0].get("username")
                if username:
                    values["KICK_CONNECTED_USERNAME"] = str(username)
                if values:
                    secrets_store.save_values(values)
            # ID kanála (streamer) zistíme podľa slugu z configu.
            from .config import load_config
            slug = str(load_config()["platforms"].get("kick", {})
                       .get("channel", "") or "").lower()
            status, data = request_json(
                "GET", "https://api.kick.com/public/v1/channels?"
                + urlencode({"slug": slug}),
                token=env("KICK_ACCESS_TOKEN"))
            channels = data.get("data") or []
            if status == 200 and channels and \
                    channels[0].get("broadcaster_user_id"):
                secrets_store.save_values(
                    {"KICK_BROADCASTER_USER_ID":
                     str(channels[0]["broadcaster_user_id"])})
            else:
                log.warning("ID Kick kanála %s sa nepodarilo zistiť "
                            "(HTTP %s) – doplní sa z prvého webhooku.",
                            slug, status)
        elif platform == "twitch":
            headers = {"Client-Id": env("TWITCH_CLIENT_ID")}
            # ID bota = vlastník tokenu (pripojený bot účet).
            status, data = request_json(
                "GET", "https://api.twitch.tv/helix/users",
                token=env("TWITCH_ACCESS_TOKEN"), headers=headers)
            users = data.get("data") or []
            if status == 200 and users:
                secrets_store.save_values({"TWITCH_BOT_USER_ID": str(users[0]["id"])})
            # ID kanála (streamer) podľa názvu z configu. Bez neho
            # EventSub slučka len čaká a príkazy nefungujú, hoci
            # dashboard tvrdí „pripojený“ – preto sa dopĺňa samo,
            # rovnako ako pri Kicku. Adaptér si ho vie doplniť aj
            # dodatočne (resolve_ids), toto je len rýchla cesta.
            from .config import load_config
            slug = str(load_config()["platforms"].get("twitch", {})
                       .get("channel", "") or "")
            slug = slug.strip().lstrip("@").lower()
            status, data = request_json(
                "GET", "https://api.twitch.tv/helix/users?"
                + urlencode({"login": slug}),
                token=env("TWITCH_ACCESS_TOKEN"), headers=headers)
            users = data.get("data") or []
            if status == 200 and users and users[0].get("id"):
                secrets_store.save_values(
                    {"TWITCH_BROADCASTER_ID": str(users[0]["id"])})
            else:
                log.warning("ID Twitch kanála %s sa nepodarilo zistiť "
                            "(HTTP %s) – adaptér to skúsi znova pri "
                            "štarte.", slug, status)
        elif platform == "youtube":
            status, data = request_json(
                "GET", "https://www.googleapis.com/youtube/v3/"
                "channels?part=id&mine=true",
                token=env("YOUTUBE_ACCESS_TOKEN"))
            items = data.get("items") or []
            if status == 200 and items and items[0].get("id"):
                secrets_store.save_values(
                    {"YOUTUBE_CHANNEL_ID": str(items[0]["id"])})
    except Exception as exc:  # doplnenie ID nesmie zhodiť pripojenie
        log.warning("Doplnenie ID po pripojení %s zlyhalo: %s", platform, exc)


# ------------------------------------------------- obnovenie tokenov
# Stav posledného refreshu pre dashboard/diagnostiku. Nikdy sem
# nepatrí hodnota tokenu – len výsledok, HTTP kód a čas. Keď refresh
# zlyhá (revoknutý refresh token, zmenený Client Secret…), dashboard
# má ukázať upozornenie „refresh zlyhal, pripoj platformu znova“
# namiesto tichého nefungovania príkazov (Twitch 401 v logu).
_REFRESH_RETRY_COOLDOWN = 60.0
_refresh_locks = {platform: threading.Lock() for platform in _PREFIX}
_refresh_state_lock = threading.Lock()
_refresh_state: dict[str, dict] = {}


def _set_refresh_state(platform: str, state: str, message: str,
                       http_status: int | None = None,
                       success: bool = False) -> None:
    now = time.time()
    with _refresh_state_lock:
        previous = _refresh_state.get(platform, {})
        _refresh_state[platform] = {
            "platform": platform,
            "state": state,                # ok | failed | never
            "failed": state == "failed",
            "message": message,
            "http_status": http_status,
            "last_attempt_at": now,
            "last_success_at": (now if success
                                else previous.get("last_success_at")),
            "has_refresh_token": bool(
                env(f"{_PREFIX[platform]}_REFRESH_TOKEN")),
        }


def refresh_status(platform: str | None = None) -> dict:
    """Stav automatického obnovenia tokenov (bez hodnôt tokenov).

    Bez argumentu vráti {platforma: stav} pre všetky platformy,
    s argumentom stav jednej. ``failed=True`` znamená, že dashboard
    má používateľa upozorniť, aby platformu znova pripojil v Setupe.
    """
    platforms = [platform] if platform else list(_PREFIX)
    result = {}
    for name in platforms:
        if name not in _PREFIX:
            result[name] = {"platform": name, "state": "unknown",
                            "failed": False,
                            "message": "Neznáma platforma.",
                            "http_status": None,
                            "last_attempt_at": None,
                            "last_success_at": None,
                            "has_refresh_token": False}
            continue
        with _refresh_state_lock:
            state = dict(_refresh_state.get(name, {}))
        if not state:
            state = {"platform": name, "state": "never", "failed": False,
                     "message": "Token sa zatiaľ nemusel obnovovať.",
                     "http_status": None, "last_attempt_at": None,
                     "last_success_at": None}
        state["has_refresh_token"] = bool(
            env(f"{_PREFIX[name]}_REFRESH_TOKEN"))
        result[name] = state
    return result[platform] if platform else result


def refresh_token(platform: str, force: bool = False) -> bool:
    """Obnoví access token cez refresh token a uloží nové tokeny.

    Zámok per platforma bráni súbežným refreshom (token_watcher +
    adaptér po 401): platformy refresh token pri použití rotujú,
    druhý súbežný pokus so starým tokenom by zlyhal a prepísal stav
    na „refresh zlyhal“, hoci prvý uspel. Po neúspechu sa ďalší
    pokus bez ``force`` odloží o minútu, aby adaptér pri každej
    správe nezahltil token endpoint.
    """
    if platform not in _PREFIX:
        return False
    prefix = _PREFIX[platform]
    label = platform.capitalize()
    with _refresh_locks[platform]:
        if not force:
            with _refresh_state_lock:
                last = dict(_refresh_state.get(platform, {}))
            if last.get("state") == "failed" and \
                    time.time() - (last.get("last_attempt_at") or 0) \
                    < _REFRESH_RETRY_COOLDOWN:
                return False
        refresh = env(f"{prefix}_REFRESH_TOKEN")
        if not refresh:
            _set_refresh_state(
                platform, "failed",
                f"Refresh {label} tokenu zlyhal: chýba refresh token. "
                f"Znova klikni Pripojiť {label} v Setupe.")
            return False
        if not env(f"{prefix}_CLIENT_ID") or \
                not env(f"{prefix}_CLIENT_SECRET"):
            _set_refresh_state(
                platform, "failed",
                f"Refresh {label} tokenu zlyhal: chýba Client ID alebo "
                f"Client Secret v Setupe. Doplň ich a znova klikni "
                f"Pripojiť {label}.")
            return False
        form = {"grant_type": "refresh_token", "refresh_token": refresh,
                "client_id": env(f"{prefix}_CLIENT_ID"),
                "client_secret": env(f"{prefix}_CLIENT_SECRET")}
        status, data = request_json("POST", _TOKEN_ENDPOINTS[platform],
                                    form=form)
        if status == 200 and _store_tokens(platform, data):
            _set_refresh_state(
                platform, "ok",
                f"Token {label} bol automaticky obnovený.",
                http_status=status, success=True)
            log.info("Token %s obnovený cez refresh token.", platform)
            return True
        _set_refresh_state(
            platform, "failed",
            f"Refresh {label} tokenu zlyhal (HTTP {status}). "
            f"Znova klikni Pripojiť {label} v Setupe a potvrď "
            f"oprávnenia; dovtedy príkazy na tejto platforme "
            f"nemusia fungovať.",
            http_status=status)
        log.warning("Obnovenie tokenu %s zlyhalo (HTTP %s).",
                    platform, status)
        return False


def refresh_if_stale(platform: str, failed_access_token: str) -> bool:
    """Refresh po HTTP 401 z adaptéra.

    Ak sa access token medzitým zmenil (iný thread už refreshol),
    vráti True bez ďalšieho volania – volajúci len zopakuje požiadavku
    s novým tokenom. Inak skúsi refresh cez refresh token.
    """
    if platform not in _PREFIX:
        return False
    current = env(f"{_PREFIX[platform]}_ACCESS_TOKEN")
    if current and failed_access_token and current != failed_access_token:
        return True
    return refresh_token(platform)


def ensure_fresh(platform: str, margin_seconds: int = 300) -> bool:
    """Ak access token čoskoro vyprší a máme refresh token, obnov ho.

    Vráti True, ak je token po kontrole použiteľný (nevyprší čoskoro
    alebo sa refresh podaril), inak False.
    """
    if platform not in _PREFIX:
        return False
    prefix = _PREFIX[platform]
    if not env(f"{prefix}_ACCESS_TOKEN"):
        # Access token chýba, ale refresh môže existovať (napr. po
        # ručnej úprave .env) – skús ho získať bez nového pripojenia.
        if env(f"{prefix}_REFRESH_TOKEN"):
            return refresh_token(platform)
        return False
    expires_at = env(f"{prefix}_TOKEN_EXPIRES_AT")
    if not expires_at.isdigit():
        return True  # čas vypršania nepoznáme, 401 rieši adaptér
    if int(expires_at) - time.time() < margin_seconds:
        return refresh_token(platform)
    return True


def token_watcher(stop: threading.Event) -> None:
    """Vlákno: každú minútu obnoví tokeny, ktoré čoskoro vypršia."""
    while not stop.wait(60):
        for platform in _PREFIX:
            try:
                ensure_fresh(platform)
            except Exception as exc:
                log.warning("Kontrola tokenu %s zlyhala: %s", platform, exc)


# ------------------------------------------------------------ Kick webhooky
def register_kick_webhooks() -> tuple[bool, str]:
    """Zaregistruje odber udalostí; samotnú webhook URL drží Kick aplikácia."""
    if not env("KICK_ACCESS_TOKEN"):
        return False, "Najprv pripoj Kick (tlačidlo Pripojiť Kick)."
    if not env("KICK_PUBLIC_URL"):
        return False, ("Chýba verejná HTTPS URL. Spusti tunel nižšie alebo vlož "
                       "vlastnú URL a ulož – bez nej Kick nevie, kam posielať správy.")
    status, data = request_json(
        "POST", "https://api.kick.com/public/v1/events/subscriptions",
        token=env("KICK_ACCESS_TOKEN"),
        body={"events": [{"name": name, "version": 1} for name in KICK_EVENTS],
              "method": "webhook"})
    if status in (200, 201, 204):
        created = [str(item.get("name", ""))
                   for item in (data.get("data") or [])
                   if isinstance(item, dict) and item.get("name")]
        detail = (f" Kick potvrdil odbery: {', '.join(created)}."
                  if created else "")
        return True, ("Webhooky zaregistrované." + detail +
                      " Nezabudni v Kick Developer "
                      "nastaveniach aplikácie zapnúť webhooky a nastaviť URL na "
                      f"{env('KICK_PUBLIC_URL').rstrip('/')}/webhook/kick")
    return False, f"Registrácia webhookov zlyhala (HTTP {status}). Skontroluj, či má aplikácia zapnuté webhooky a scope events:subscribe."


# --- overenie podpisu: RSA PKCS#1 v1.5 + SHA-256, len štandardná knižnica
_SHA256_DIGEST_INFO_PREFIX = bytes.fromhex("3031300d060960864801650304020105000420")
_public_key_cache: tuple[int, int] | None = None


def _read_der_length(data: bytes, pos: int) -> tuple[int, int]:
    first = data[pos]
    pos += 1
    if first < 0x80:
        return first, pos
    count = first & 0x7F
    return int.from_bytes(data[pos:pos + count], "big"), pos + count


def _read_der_tlv(data: bytes, pos: int) -> tuple[int, bytes, int]:
    tag = data[pos]
    length, pos = _read_der_length(data, pos + 1)
    return tag, data[pos:pos + length], pos + length


def parse_rsa_public_key(pem: str) -> tuple[int, int]:
    """Z PEM SubjectPublicKeyInfo vytiahne (modulus, exponent)."""
    body = "".join(line.strip() for line in pem.splitlines()
                   if line.strip() and "-----" not in line)
    der = base64.b64decode(body)
    _, spki, _ = _read_der_tlv(der, 0)          # SEQUENCE
    _, _alg, pos = _read_der_tlv(spki, 0)       # algorithm identifier
    _, bit_string, _ = _read_der_tlv(spki, pos)  # BIT STRING
    _, rsa_key, _ = _read_der_tlv(bit_string[1:], 0)  # SEQUENCE (preskoč unused-bits bajt)
    _, modulus, pos = _read_der_tlv(rsa_key, 0)
    _, exponent, _ = _read_der_tlv(rsa_key, pos)
    return int.from_bytes(modulus, "big"), int.from_bytes(exponent, "big")


def verify_rsa_sha256(public_key: tuple[int, int], message: bytes,
                      signature_b64: str) -> bool:
    modulus, exponent = public_key
    try:
        signature = base64.b64decode(signature_b64, validate=True)
    except (ValueError, TypeError):
        return False
    key_size = (modulus.bit_length() + 7) // 8
    if len(signature) != key_size:
        return False
    decrypted = pow(int.from_bytes(signature, "big"), exponent, modulus)
    block = decrypted.to_bytes(key_size, "big")
    digest_info = _SHA256_DIGEST_INFO_PREFIX + hashlib.sha256(message).digest()
    expected = (b"\x00\x01" + b"\xff" * (key_size - len(digest_info) - 3)
                + b"\x00" + digest_info)
    return secrets.compare_digest(block, expected)


def _kick_public_key() -> tuple[int, int] | None:
    global _public_key_cache
    if _public_key_cache:
        return _public_key_cache
    status, data = request_json("GET", "https://api.kick.com/public/v1/public-key")
    pem = ((data.get("data") or {}).get("public_key") or "")
    if status == 200 and pem:
        try:
            _public_key_cache = parse_rsa_public_key(pem)
        except Exception as exc:
            log.warning("Kick verejný kľúč sa nepodarilo spracovať: %s", exc)
    return _public_key_cache


def verify_kick_webhook(headers, raw_body: bytes) -> bool:
    """Overí Kick-Event-Signature nad „message_id.timestamp.body“.

    Dá sa vypnúť cez KICK_WEBHOOK_VERIFY=0 (len na ladenie tunela).
    """
    if env("KICK_WEBHOOK_VERIFY") == "0":
        return True
    signature = headers.get("Kick-Event-Signature", "")
    message_id = headers.get("Kick-Event-Message-Id", "")
    timestamp = headers.get("Kick-Event-Message-Timestamp", "")
    if not signature or not message_id or not timestamp:
        return False
    public_key = _kick_public_key()
    if not public_key:
        log.warning("Kick webhook: verejný kľúč nedostupný, udalosť odmietnutá.")
        return False
    signed = f"{message_id}.{timestamp}.".encode() + raw_body
    return verify_rsa_sha256(public_key, signed, signature)


# ------------------------------------------------------------ tunel
def normalize_ngrok_domain(value: str) -> str:
    """Z domény alebo celej URL vráti čistý hostname; neplatný vstup -> ''.

    Používateľ môže vložiť ``nieco.ngrok-free.app`` aj
    ``https://nieco.ngrok-free.app/webhook/kick`` – do ngrok --url patrí
    len hostname, cestu si Kick webhook URL pridá až zaň.
    """
    raw = (value or "").strip()
    if not raw or any(ch.isspace() for ch in raw):
        return ""
    parsed = urlparse(raw if "://" in raw else "//" + raw)
    host = (parsed.hostname or "").strip(".").lower()
    if not host or "." not in host or len(host) > 253:
        return ""
    labels = host.split(".")
    if any(not label or len(label) > 63 or
           not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?", label)
           for label in labels):
        return ""
    return host


class TunnelManager:
    """Spustí tunel pre Kick webhooky.

    Ak je v Setupe vyplnená ngrok statická doména, použije ngrok a verejná
    URL zostáva po reštarte rovnaká. Bez nej zostáva pôvodný cloudflared
    quick tunnel, ktorého URL sa pri každom spustení mení.
    """

    def __init__(self):
        self.process: subprocess.Popen | None = None
        self.url = ""
        self.error = ""
        self.provider = ""
        self.requested_domain = ""
        self._last_output: list[str] = []

    def status(self) -> dict:
        running = bool(self.process and self.process.poll() is None)
        ngrok_installed = self._find_binary("ngrok") is not None
        cloudflared_installed = self._find_binary("cloudflared") is not None
        configured_provider = ("ngrok" if env("NGROK_STATIC_DOMAIN")
                               else "cloudflared")
        return {"running": running, "url": self.url if running else "",
                "error": self.error, "provider": self.provider if running else "",
                "installed": (ngrok_installed
                              if configured_provider == "ngrok"
                              else cloudflared_installed),
                "ngrok_installed": ngrok_installed,
                "cloudflared_installed": cloudflared_installed}

    @staticmethod
    def _find_binary(name: str) -> str | None:
        found = shutil.which(name) or shutil.which(name + ".exe")
        if found:
            return found
        # Binárka vedľa aplikácie (bin/ngrok, bin/cloudflared) – na
        # serveri/VM bez inštalácie do systému.
        from .config import app_dir
        for candidate in (app_dir() / "bin" / name,
                          app_dir() / "bin" / f"{name}.exe"):
            if candidate.is_file():
                return str(candidate)
        if os.name != "nt":
            return None
        # winget/Microsoft Store a Scoop nemusia byť v PATH už bežiaceho
        # procesu, preto skontroluj aj bežné miesta inštalácie vo Windowse.
        candidates = []
        local_app_data = os.environ.get("LOCALAPPDATA", "")
        program_files = os.environ.get("ProgramFiles", "")
        user_profile = os.environ.get("USERPROFILE", "")
        if local_app_data:
            candidates += [
                Path(local_app_data) / "Microsoft" / "WindowsApps" / f"{name}.exe",
                Path(local_app_data) / name / f"{name}.exe",
            ]
        if program_files:
            candidates.append(Path(program_files) / name / f"{name}.exe")
        if user_profile:
            candidates.append(Path(user_profile) / "scoop" / "shims" / f"{name}.exe")
        for candidate in candidates:
            if candidate.is_file():
                return str(candidate)
        return None

    @staticmethod
    def _find() -> str | None:
        """Spätná kompatibilita: nájde cloudflared."""
        return TunnelManager._find_binary("cloudflared")

    def stop(self) -> None:
        """Zastaví tunel (pri vypnutí bota)."""
        self._stop_process()

    def _stop_process(self) -> None:
        process = self.process
        if process and process.poll() is None:
            process.terminate()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                process.kill()
                try:
                    process.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    pass
        if self.process is process:
            self.process = None
            self.url = ""
            self.provider = ""
            self.requested_domain = ""

    def start(self) -> tuple[bool, str]:
        raw_domain = env("NGROK_STATIC_DOMAIN")
        domain = normalize_ngrok_domain(raw_domain)
        if raw_domain and not domain:
            self.error = ("ngrok statická doména nie je platná. Vlož len "
                          "doménu z ngrok dashboardu, napr. "
                          "nieco.ngrok-free.app (bez cesty /webhook/kick).")
            return False, self.error
        provider = "ngrok" if domain else "cloudflared"

        if self.process and self.process.poll() is None:
            same_tunnel = (self.provider == provider and
                           (provider == "cloudflared" or
                            self.requested_domain == domain))
            if same_tunnel:
                if provider == "ngrok":
                    return True, (f"Tunel už beží na pevnej adrese {self.url}. "
                                  "Webhook URL sa po reštarte nemení.")
                return True, f"Tunel už beží: {self.url}"
            # Používateľ medzitým zmenil poskytovateľa/doménu v Setupe.
            self._stop_process()

        binary = self._find_binary(provider)
        if not binary:
            if provider == "ngrok":
                self.error = ("ngrok nie je nainštalovaný alebo ho aplikácia "
                              "nevie nájsť. Vo Windowse ho nainštaluj príkazom "
                              "`winget install ngrok -s msstore` (alebo z "
                              "ngrok.com/download/windows), reštartuj N1GHT Bot "
                              "a skús znova. Ak chceš zatiaľ cloudflared, "
                              "vymaž pole ngrok statická doména a ulož Setup.")
            else:
                self.error = ("cloudflared nie je nainštalovaný. Stiahni ho z "
                              "developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads "
                              "alebo vyplň ngrok statickú doménu a authtoken v Setupe.")
            return False, self.error

        authtoken = ""
        process_env = None
        expected_url = ""
        if provider == "ngrok":
            authtoken = env("NGROK_AUTHTOKEN")
            if not authtoken:
                self.error = ("Chýba ngrok authtoken. Skopíruj ho z "
                              "dashboard.ngrok.com (Your Authtoken), vlož ho "
                              "do Setupu a ulož. Nikdy ho neposielaj do chatu.")
                return False, self.error
            command = [binary, "http", f"--url={domain}", str(PORT),
                       "--log", "stdout"]
            # Authtoken ide len do prostredia ngrok procesu, nie do
            # argumentov príkazu, logov ani GUI.
            process_env = {**os.environ, "NGROK_AUTHTOKEN": authtoken}
            expected_url = f"https://{domain}"
        else:
            command = [binary, "tunnel", "--url", f"http://127.0.0.1:{PORT}"]

        self.error, self.url = "", ""
        self.provider = provider
        self.requested_domain = domain
        self._last_output = []
        try:
            # CREATE_NO_WINDOW: ngrok/cloudflared bez CMD okna,
            # bot beží skryto (pythonw / autostart po prihlásení).
            process = subprocess.Popen(
                command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, encoding="utf-8", errors="replace",
                env=process_env,
                creationflags=(subprocess.CREATE_NO_WINDOW
                               if os.name == "nt" else 0))
        except OSError as exc:
            self.provider = ""
            self.requested_domain = ""
            self.error = f"Tunel ({provider}) sa nepodarilo spustiť: {exc}"
            return False, self.error
        self.process = process
        threading.Thread(
            target=self._read_output,
            args=(process, provider, expected_url, authtoken),
            daemon=True).start()
        for _ in range(60):  # max ~30 s na pridelenie/overenie URL
            if self.url and process.poll() is None:
                values = {"KICK_PUBLIC_URL": self.url}
                if provider == "ngrok":
                    values["NGROK_STATIC_DOMAIN"] = domain
                secrets_store.save_values(values)
                if provider == "ngrok":
                    return True, (f"Tunel beží na pevnej adrese {self.url} – "
                                  f"webhook URL {self.url}/webhook/kick nastav "
                                  "v Kick Developer aplikácii len raz a potom "
                                  "klikni Zaregistrovať webhooky. Po reštarte "
                                  "bota sa tunel spustí sám, URL sa nezmení.")
                return True, (f"Tunel beží: {self.url} – túto URL nastav v Kick "
                              f"Developer aplikácii ako webhook URL + /webhook/kick "
                              "a potom klikni Zaregistrovať webhooky.")
            if process.poll() is not None:
                break
            time.sleep(0.5)

        detail = self._last_output[-1] if self._last_output else ""
        self._stop_process()
        if provider == "ngrok":
            self.error = ("ngrok tunel sa nepodarilo spustiť. Skontroluj, či "
                          "statická doména a authtoken patria k tomu istému "
                          "ngrok účtu a či už doménu nepoužíva iný ngrok "
                          "proces.")
            if detail:
                self.error += f" ngrok hlási: {detail}"
        else:
            self.error = "Tunel sa nepodarilo spustiť (URL neprišla). Skontroluj pripojenie a skús znova."
        return False, self.error

    def _read_output(self, process=None, provider=None, expected_url="",
                     secret="") -> None:
        process = process or self.process
        provider = provider or self.provider
        if not process or not process.stdout:
            return
        for line in process.stdout:
            clean = line.strip()
            if secret:
                clean = clean.replace(secret, "••••••")
            if clean and self.process is process:
                self._last_output = (self._last_output + [clean])[-8:]
            found = ""
            if provider == "ngrok":
                lower = clean.lower()
                if expected_url and expected_url in clean and (
                        "started tunnel" in lower or
                        f"url={expected_url}" in clean or
                        "forwarding" in lower):
                    found = expected_url
            else:
                match = re.search(r"https://[a-z0-9-]+\.trycloudflare\.com", clean)
                if match:
                    found = match.group(0)
            if found and self.process is process:
                self.url = found
