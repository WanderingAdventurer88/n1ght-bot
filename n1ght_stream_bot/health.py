"""Diagnostika a demo/test režim pre dashboard (verzia 1.3.0).

Čo tu je:
- ``twitch_token_health`` – stav Twitch tokenu (platnosť cez
  oficiálny validate endpoint, scope vrátane ``clips:edit``)
  + presný postup opätovného pripojenia po 401.
- ``ngrok_diagnostics`` – prečo sa ngrok tunel nespustil: binárka,
  prítomnosť authtokenu/domény, port a iný ngrok proces.
- ``discord_self_test`` – test Discord modulu bez reálneho tokenu
  (validácia formátu + mock gateway/API udalosti) + postup na
  živý test s vlastným botom používateľa.
- ``demo_*`` – testovacie udalosti bez streamu: zvukový alert,
  follower goal, follow shoutout a loyalty body.

Pravidlá: žiadna funkcia nevracia ani neloguje hodnotu tokenu,
authtokenu ani ngrok domény (len bool prítomnosti). Všetky
výstupy sú JSON-serializovateľné dict-y so slovenskými správami
a štruktúrovanými krokmi (``steps``), aby ich dashboard vedel
zobraziť bez ďalšieho spracovania. Funkcie s HTTP volaním
(``twitch_token_health``) sú určené na vyvolanie na požiadanie
(tlačidlo v dashboarde), nie na častý polling.
"""
from __future__ import annotations

import base64
import copy
import os
import re
import socket
import subprocess
import tempfile
import time
import unicodedata
from pathlib import Path

from . import oauth
from .config import env, load_config
from .discord_module import (DiscordModule, LiveTracker, build_live_embed,
                             invite_url, parse_command)
from .engine import ChatMessage
from .features import InteractiveEngine, PointsStore, ShopStore
from .follower_goal import FollowerGoal
from .greetings import CommunityGreeter
from .http_util import request_json
from .sound_alerts import SoundAlertManager

TWITCH_VALIDATE_URL = "https://id.twitch.tv/oauth2/validate"


def _config_or_default(config: dict | None) -> dict:
    return copy.deepcopy(config) if config is not None else load_config()


# ------------------------------------------------------------ Twitch
def twitch_reconnect_steps() -> list[str]:
    """Presný postup opätovného pripojenia Twitchu (po 401/scope)."""
    return [
        "V dashboarde otvor kategóriu 🔌 Setup a skontroluj, že sú "
        "vyplnené Twitch Client ID a Client Secret (z dev.twitch.tv "
        "→ Console → tvoja aplikácia). Tokeny ani secret nikdy "
        "neposielaj do chatu.",
        f"V tej istej Twitch aplikácii skontroluj OAuth Redirect URL "
        f"– musí tam byť presne: {oauth.redirect_uri('twitch')}",
        "V prehliadači sa prihlás ako BOT účet (nie ako streamer), "
        "ak bot beží pod samostatným účtom.",
        "V Setupe klikni „Pripojiť Twitch“ a na stránke Twitchu "
        "potvrď všetky oprávnenia – vrátane clips:edit, bez ktorého "
        "nefunguje !clip. Starý token toto oprávnenie nemá, preto "
        "je nové pripojenie nutné aj keď chat predtým fungoval.",
        "Po návrate do dashboardu skontroluj, že Twitch svieti ako "
        "pripojený; bot účet musí byť zároveň moderátor tvojho "
        "kanála (na streame /mod <meno_bota>).",
        "Otestuj v chate príkaz !discord a počas streamu !clip. "
        "Ak stále vidíš 401, pozri Logy a zopakuj pripojenie – "
        "najčastejšie nesedí redirect URL alebo si bol prihlásený "
        "pod iným účtom.",
    ]


def twitch_token_health(http=None, now: float | None = None,
                        validate: bool = True) -> dict:
    """Stav Twitch tokenu: platnosť, scope (clips:edit) a čo s tým.

    Platnosť overuje cez GET id.twitch.tv/oauth2/validate
    (Authorization: OAuth <token>); hodnota tokenu sa nikam
    nevracia. Bez siete (``validate=False`` alebo nedostupné API)
    sa použije uložený zoznam scope z posledného pripojenia/
    refreshu a ``valid`` je None (neznáme), nie False.
    """
    http = http or request_json
    now = time.time() if now is None else now
    required = oauth.TWITCH_SCOPES.split()
    access_set = bool(env("TWITCH_ACCESS_TOKEN"))
    refresh = oauth.refresh_status("twitch")
    expires_at_raw = env("TWITCH_TOKEN_EXPIRES_AT")
    expires_at = int(expires_at_raw) if expires_at_raw.isdigit() else None
    expires_in = (expires_at - int(now)) if expires_at else None
    stored_scopes = env("TWITCH_TOKEN_SCOPES").split()
    scopes: list[str] | None = stored_scopes or None
    valid: bool | None = None
    login = ""
    http_status: int | None = None

    if access_set and validate:
        status, data = http(
            "GET", TWITCH_VALIDATE_URL,
            headers={"Authorization":
                     f"OAuth {env('TWITCH_ACCESS_TOKEN')}"})
        http_status = status
        if status == 200:
            valid = True
            login = str(data.get("login", ""))
            if isinstance(data.get("scopes"), list):
                scopes = [str(scope) for scope in data["scopes"]]
            if isinstance(data.get("expires_in"), int):
                expires_in = data["expires_in"]
                expires_at = int(now) + expires_in
        elif status in (400, 401):
            valid = False
        # Iný status (0 = sieť, 5xx) = nevieme, netvrdíme neplatnosť.

    has_clips_edit = ("clips:edit" in scopes) if scopes is not None else None
    missing_scopes = ([scope for scope in required if scope not in scopes]
                      if scopes is not None else [])
    needs_reconnect = False
    if not access_set:
        status = "missing"
        valid = False
        has_clips_edit = False
        missing_scopes = list(required)
        needs_reconnect = True
        message = ("Twitch nie je pripojený (chýba access token). "
                   "Pripoj ho v Setupe podľa krokov nižšie.")
    elif valid is False:
        status = "invalid"
        needs_reconnect = True
        message = ("Twitch token je neplatný (401 Invalid OAuth "
                   "token) – vypršal, bol revoknutý alebo patrí inej "
                   "aplikácii. Automatický refresh to nespraví, "
                   "treba znova Pripojiť Twitch v Setupe.")
    elif missing_scopes:
        status = "missing_scope"
        needs_reconnect = True
        message = ("Twitch token je platný, ale chýbajú mu "
                   "oprávnenia: " + ", ".join(missing_scopes) + ". "
                   + ("Bez clips:edit nefunguje !clip. "
                      if "clips:edit" in missing_scopes else "")
                   + "Znova klikni Pripojiť Twitch v Setupe a potvrď "
                     "všetky oprávnenia.")
    elif valid is None:
        status = "unknown"
        message = ("Platnosť Twitch tokenu sa nepodarilo overiť "
                   "(sieť/Twitch API nedostupné). Skús diagnostiku "
                   "znova; ak príkazy v chate fungujú, token je "
                   "pravdepodobne v poriadku.")
    elif expires_in is not None and expires_in <= 300:
        status = "expiring"
        if refresh.get("has_refresh_token"):
            message = ("Twitch token čoskoro vyprší, bot ho "
                       "automaticky obnoví cez refresh token – "
                       "nič netreba robiť.")
        else:
            needs_reconnect = True
            message = ("Twitch token čoskoro vyprší a chýba refresh "
                       "token na automatické obnovenie. Znova klikni "
                       "Pripojiť Twitch v Setupe.")
    else:
        status = "ok"
        message = ("Twitch token je platný"
                   + (f" (účet {login})" if login else "")
                   + " a má všetky oprávnenia vrátane clips:edit.")
    if refresh.get("failed") and status == "ok":
        # Token ešte platí, ale ďalší refresh zlyhá – upozorni včas.
        status = "refresh_failed"
        needs_reconnect = True
        message = ("Twitch token ešte platí, ale automatické "
                   "obnovenie (refresh) zlyhalo. Znova klikni "
                   "Pripojiť Twitch v Setupe, inak po vypršaní "
                   "príkazy prestanú fungovať.")
    return {
        "platform": "twitch",
        "status": status,
        "ok": status in ("ok", "expiring"),
        "valid": valid,
        "login": login,
        "http_status": http_status,
        "client_id_set": bool(env("TWITCH_CLIENT_ID")),
        "client_secret_set": bool(env("TWITCH_CLIENT_SECRET")),
        "access_token_set": access_set,
        "refresh_token_set": bool(env("TWITCH_REFRESH_TOKEN")),
        "expires_at": expires_at,
        "expires_in_seconds": expires_in,
        "scopes": scopes or [],
        "required_scopes": required,
        "missing_scopes": missing_scopes,
        "has_clips_edit": has_clips_edit,
        "needs_reconnect": needs_reconnect,
        "refresh": refresh,
        "message": message,
        "steps": twitch_reconnect_steps() if needs_reconnect else [],
        "reconnect_steps": twitch_reconnect_steps(),
        "redirect_uri": oauth.redirect_uri("twitch"),
    }


# ------------------------------------------------------------ ngrok
def _port_listening(port: int, host: str = "127.0.0.1") -> bool:
    """Počúva niečo na porte dashboardu? (ngrok tam presmerováva)"""
    try:
        with socket.create_connection((host, int(port)), timeout=0.5):
            return True
    except OSError:
        return False


def _ngrok_process_running(exclude_pid: int | None = None) -> bool | None:
    """Beží iný ngrok proces (mimo tunela tejto appky)? None = neviem."""
    try:
        if os.name == "nt":
            result = subprocess.run(
                ["tasklist", "/FI", "IMAGENAME eq ngrok.exe",
                 "/FO", "CSV", "/NH"],
                capture_output=True, text=True, timeout=5)
            pids = [int(match) for match in
                    re.findall(r'"ngrok\.exe","(\d+)"', result.stdout)]
        else:
            result = subprocess.run(["pgrep", "-x", "ngrok"],
                                    capture_output=True, text=True,
                                    timeout=5)
            pids = [int(line) for line in result.stdout.split()
                    if line.isdigit()]
    except (OSError, subprocess.TimeoutExpired):
        return None
    return any(pid != exclude_pid for pid in pids)


def explain_ngrok_error(text: str) -> dict | None:
    """Známe ngrok chyby preložené do zrozumiteľnej správy + krokov."""
    lower = str(text or "").lower()
    if not lower:
        return None
    if "authtoken" in lower or "authentication" in lower or \
            "invalid token" in lower:
        return {
            "code": "ngrok_authtoken_rejected",
            "message": ("ngrok odmietol authtoken. Najčastejšie "
                        "doména a authtoken nepatria k tomu istému "
                        "ngrok účtu, alebo je authtoken skopírovaný "
                        "neúplne."),
            "steps": [
                "Prihlás sa na dashboard.ngrok.com pod účtom, ku "
                "ktorému patrí statická doména.",
                "V sekcii Your Authtoken skopíruj celý authtoken "
                "a vlož ho znova do Setupu (nikdy ho neposielaj "
                "do chatu) a ulož.",
                "Znova spusti tunel v Setupe.",
            ]}
    if "already online" in lower or "already in use" in lower or \
            "endpoint" in lower and "online" in lower:
        return {
            "code": "ngrok_domain_in_use",
            "message": ("Statickú doménu už používa iný bežiaci ngrok "
                        "proces (napr. ručne spustený ngrok alebo "
                        "druhá kópia appky), preto druhý tunel na "
                        "tej istej doméne nevznikne."),
            "steps": [
                "Zatvor ostatné ngrok okná/procesy (Správca úloh → "
                "ngrok.exe → Ukončiť úlohu), nechaj bežať len "
                "N1GHT Bot.",
                "Znova spusti tunel v Setupe.",
            ]}
    if "bind" in lower or "address already" in lower or \
            "listen" in lower and "failed" in lower:
        return {
            "code": "ngrok_bind_failed",
            "message": ("ngrok sa nevedel naviazať na lokálny port – "
                        "port dashboardu zrejme blokuje iný program "
                        "alebo firewall/antivírus."),
            "steps": [
                "Reštartuj N1GHT Bot a skús tunel znova.",
                "Ak to trvá, skontroluj, či port dashboardu "
                "nepoužíva iná aplikácia, a povoľ N1GHT Bot vo "
                "firewalle/antivíruse.",
            ]}
    if "dns" in lower or "no such host" in lower or \
            "connection refused" in lower or "i/o timeout" in lower:
        return {
            "code": "ngrok_network",
            "message": ("ngrok sa nevedel spojiť so servermi ngroku "
                        "– problém je pravdepodobne v internetovom "
                        "pripojení alebo firewalle."),
            "steps": [
                "Skontroluj internet a skús tunel spustiť znova.",
                "Ak máš VPN/firewall, povoľ v ňom ngrok a N1GHT Bot.",
            ]}
    return None


def _redact(text: str) -> str:
    """Z textu odstráni hodnoty authtokenu a domény (nikdy ich nevracaj)."""
    out = str(text or "")
    for key in ("NGROK_AUTHTOKEN", "NGROK_STATIC_DOMAIN"):
        value = env(key)
        if value:
            out = out.replace(value, "••••••")
            normalized = oauth.normalize_ngrok_domain(value)
            if normalized:
                out = out.replace(normalized, "••••••")
    return out


def ngrok_diagnostics(tunnel=None, port: int | None = None,
                      find_binary=None, port_probe=None,
                      process_probe=None) -> dict:
    """Diagnostika ngrok tunela: binárka, údaje, port, iný proces.

    Authtoken a doména sa vracajú len ako bool prítomnosti/platnosti,
    nikdy ako hodnoty. ``tunnel`` je oauth.TunnelManager z bota
    (ak je k dispozícii) – jeho bežiaci proces sa nepočíta ako
    „iný ngrok proces“ a jeho posledná chyba sa preloží.
    """
    port = oauth.PORT if port is None else int(port)
    find_binary = find_binary or oauth.TunnelManager._find_binary
    port_probe = port_probe or _port_listening
    process_probe = process_probe or _ngrok_process_running
    binary = find_binary("ngrok")
    domain_set = bool(env("NGROK_STATIC_DOMAIN"))
    domain_valid = bool(oauth.normalize_ngrok_domain(
        env("NGROK_STATIC_DOMAIN"))) if domain_set else False
    authtoken_set = bool(env("NGROK_AUTHTOKEN"))

    tunnel_running = False
    tunnel_provider = ""
    tunnel_error = ""
    own_pid = None
    if tunnel is not None:
        status = tunnel.status()
        tunnel_running = bool(status.get("running"))
        tunnel_provider = str(status.get("provider", ""))
        tunnel_error = _redact(str(status.get("error", "")))
        process = getattr(tunnel, "process", None)
        if tunnel_running and process is not None:
            own_pid = getattr(process, "pid", None)
    listening = bool(port_probe(port))
    other_process = process_probe(own_pid)

    problems: list[dict] = []

    def add(code: str, severity: str, message: str,
            steps: list[str] | None = None) -> None:
        problems.append({"code": code, "severity": severity,
                         "message": message, "steps": steps or []})

    if not domain_set:
        add("ngrok_domain_missing", "warning",
            "ngrok statická doména nie je vyplnená, takže sa "
            "nepoužije ngrok, ale cloudflared quick tunnel, ktorého "
            "URL sa pri každom spustení mení (webhook URL treba "
            "potom vždy prepísať).",
            ["Ak chceš pevnú URL, vytvor si na dashboard.ngrok.com "
             "bezplatnú statickú doménu a vlož ju do Setupu spolu "
             "s authtokenom z toho istého účtu a ulož."])
    elif not domain_valid:
        add("ngrok_domain_invalid", "error",
            "ngrok statická doména v Setupe nie je platná doména.",
            ["Vlož len doménu z ngrok dashboardu, napr. "
             "nieco.ngrok-free.app – bez https:// a bez cesty "
             "/webhook/kick – a ulož Setup."])
    if domain_set and domain_valid and not authtoken_set:
        add("ngrok_authtoken_missing", "error",
            "Chýba ngrok authtoken, bez neho ngrok tunel nespustí.",
            ["Na dashboard.ngrok.com skopíruj Your Authtoken "
             "(z účtu, ku ktorému patrí doména), vlož ho do Setupu "
             "a ulož. Nikdy ho neposielaj do chatu.",
             "Znova spusti tunel v Setupe."])
    if authtoken_set and not domain_set:
        add("ngrok_domain_missing_with_authtoken", "warning",
            "Authtoken je vyplnený, ale chýba statická doména – "
            "ngrok sa bez nej nepoužije.",
            ["Doplň statickú doménu z toho istého ngrok účtu "
             "do Setupu a ulož."])
    if not binary:
        add("ngrok_binary_missing",
            "error" if domain_valid else "warning",
            "ngrok nie je nainštalovaný alebo ho aplikácia nevie "
            "nájsť (nie je v PATH ani vedľa appky).",
            ["Vo Windowse nainštaluj ngrok príkazom "
             "`winget install ngrok -s msstore` (alebo z "
             "ngrok.com/download/windows).",
             "Reštartuj N1GHT Bot (aby videl nové PATH) a znova "
             "spusti tunel v Setupe."])
    if not listening:
        add("dashboard_port_not_listening", "warning",
            f"Na porte {port} (dashboard) nič nepočúva. Tunel by "
            "nemal kam presmerovať požiadavky – bot/dashboard "
            "zrejme práve nebeží, alebo port blokuje "
            "firewall/antivírus.",
            ["Spusti N1GHT Bot a skontroluj, že dashboard na "
             f"http://127.0.0.1:{port} odpovedá.",
             "Ak dashboard beží, ale diagnostika port nevidí, "
             "povoľ N1GHT Bot vo firewalle/antivíruse."])
    if other_process and not tunnel_running:
        add("ngrok_other_process", "warning",
            "Beží iný ngrok proces mimo tejto aplikácie. Ak "
            "používa tú istú statickú doménu, tunel z appky sa "
            "na nej nespustí.",
            ["Zatvor ostatné ngrok okná/procesy (Správca úloh → "
             "ngrok.exe), alebo ich nechaj, ak tunel zámerne "
             "beží mimo appky – potom v appke tunel nespúšťaj."])
    if tunnel_error and not tunnel_running:
        explained = explain_ngrok_error(tunnel_error)
        if explained:
            add(explained["code"], "error",
                explained["message"] + f" (ngrok hlásil: "
                f"{tunnel_error[:200]})",
                explained["steps"])
        else:
            add("ngrok_start_failed", "error",
                "Posledný pokus o spustenie tunela zlyhal: "
                + tunnel_error[:300],
                ["Skontroluj, či statická doména a authtoken "
                 "patria k tomu istému ngrok účtu.",
                 "Zatvor iný bežiaci ngrok proces a znova spusti "
                 "tunel v Setupe."])
    if tunnel_running:
        add("ngrok_running", "info",
            f"Tunel beží ({tunnel_provider or 'ngrok'}) a verejná "
            "URL sa po reštarte nemení.")

    errors = [p for p in problems if p["severity"] == "error"]
    warnings = [p for p in problems if p["severity"] == "warning"]
    overall = "error" if errors else "warning" if warnings else "ok"
    if errors:
        summary = errors[0]["message"]
    elif warnings:
        summary = warnings[0]["message"]
    elif tunnel_running:
        summary = "ngrok tunel beží, všetko vyzerá v poriadku."
    else:
        summary = ("ngrok je nastavený správne (binárka, doména aj "
                   "authtoken sú k dispozícii), tunel stačí spustiť "
                   "v Setupe.")
    steps: list[str] = []
    for problem in problems:
        for step in problem["steps"]:
            if step not in steps:
                steps.append(step)
    return {
        "status": overall,
        "ok": not errors,
        "summary": summary,
        "binary_found": bool(binary),
        "binary_path": binary or "",
        "domain_set": domain_set,
        "domain_valid": domain_valid,
        "authtoken_set": authtoken_set,
        "port": port,
        "port_listening": listening,
        "other_ngrok_process": other_process,
        "tunnel_running": tunnel_running,
        "tunnel_provider": tunnel_provider,
        "tunnel_error": tunnel_error,
        "problems": problems,
        "steps": steps,
    }


# ------------------------------------------------------------ Discord
_TOKEN_PART_RE = re.compile(r"^[A-Za-z0-9_-]+$")


def validate_discord_token_format(token: str | None = None) -> dict:
    """Len formát Discord bot tokenu, bez siete a bez vrátenia hodnoty.

    Bot token má 3 časti oddelené bodkami a prvá časť je base64
    ID bot používateľa (snowflake). Vracia len bool-y – token sa
    nikam nevypisuje.
    """
    value = env("DISCORD_BOT_TOKEN") if token is None else str(token or "")
    value = value.strip()
    parts = value.split(".") if value else []
    first_is_snowflake = False
    if len(parts) == 3 and all(_TOKEN_PART_RE.match(part)
                               for part in parts):
        try:
            padded = parts[0] + "=" * (-len(parts[0]) % 4)
            decoded = base64.urlsafe_b64decode(padded).decode()
            first_is_snowflake = decoded.isdigit() and \
                17 <= len(decoded) <= 20
        except (ValueError, UnicodeDecodeError):
            first_is_snowflake = False
    format_ok = bool(len(parts) == 3 and first_is_snowflake
                     and len(parts[1]) >= 4 and len(parts[2]) >= 20)
    if not value:
        message = "Discord bot token nie je vložený."
    elif format_ok:
        message = ("Formát tokenu vyzerá správne (3 časti, prvá je "
                   "ID bota). Či ho Discord prijme, ukáže až živý "
                   "test s tvojím botom.")
    else:
        message = ("Token nemá formát Discord bot tokenu (3 časti "
                   "oddelené bodkami). Skopíroval si možno Client "
                   "Secret alebo Application ID namiesto bot tokenu "
                   "z Bot sekcie aplikácie.")
    return {"present": bool(value), "format_ok": format_ok,
            "parts": len(parts),
            "first_part_is_snowflake": first_is_snowflake,
            "message": message}


def discord_live_test_steps() -> list[str]:
    """Postup živého testu Discord modulu s vlastným botom používateľa."""
    return [
        "Na discord.com/developers/applications vytvor vlastnú "
        "aplikáciu (alebo použij svoju existujúcu) a v sekcii Bot "
        "klikni Reset Token a skopíruj bot token. Nikdy ho "
        "neposielaj do chatu.",
        "V tej istej Bot sekcii zapni „Server Members Intent“ "
        "a „Message Content Intent“ – bez nich modul neuvidí "
        "príchody členov ani obsah príkazov.",
        "Token vlož v dashboarde do Setupu (Discord bot token), "
        "Application ID do poľa Discord Application ID a ulož. "
        "Token zostáva len lokálne v .env tejto appky.",
        "V kategórii Discord modul zapni, invite linkom z "
        "dashboardu pozvi bota na SVOJ server a nastav ID kanálov "
        "pre uvítanie a live oznámenia (Discord: Nastavenia → "
        "Rozšírené → Režim vývojára, potom pravý klik na kanál → "
        "Kopírovať ID kanála).",
        "Test: v kanáli napíš !ping – bot má odpovedať Pong. "
        "Uvítanie otestuj druhým účtom alebo kamarátom, live "
        "oznámenie spustením krátkeho testovacieho streamu.",
        "Modul používa len tento tvoj vlastný bot token a tvoj "
        "server. Samostatný existujúci Discord bot a server mimo "
        "tejto aplikácie sa tým nijako nemení a modul sa ho "
        "nedotýka – beží len keď beží táto appka na tvojom PC.",
    ]


class _MockDiscordModule(DiscordModule):
    """DiscordModule s falošným tokenom len pre self-test."""

    @property
    def token(self) -> str:  # type: ignore[override]
        return "mock-token-pre-self-test"


def discord_self_test(token: str | None = None,
                      config: dict | None = None) -> dict:
    """Self-test Discord modulu bez reálneho tokenu a bez siete.

    Overí formát nastaveného tokenu (len bool) a na mock gateway/
    API udalostiach prejde READY, načítanie servera, uvítanie,
    !ping príkaz, live embed a invite link. Reálny token sa
    nepoužije ani keď je vložený.
    """
    cfg = _config_or_default(config)
    token_format = validate_discord_token_format(token)
    mock_config = {
        "discord": {"enabled": True, "welcome_enabled": True,
                    "welcome_channel_id": "111111111111111111",
                    "welcome_message": "Vitaj na serveri, {user}! 🌙",
                    "live_enabled": True,
                    "live_channel_id": "111111111111111111",
                    "commands_enabled": True, "prefix": "!"},
        "commands": [{"name": "discord",
                      "response": "Pridaj sa na náš Discord!",
                      "enabled": True}],
        "platforms": {"twitch": {"channel": "demo"}},
    }
    sent: list[dict] = []

    def fake_http(method, url, headers=None, body=None, **_kwargs):
        sent.append({"method": method, "url": url, "body": body or {}})
        return 200, {"id": "1"}

    module = _MockDiscordModule(lambda: mock_config, http=fake_http)
    checks: list[dict] = []

    def check(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    check("formát tokenu",
          token_format["format_ok"] or not token_format["present"],
          token_format["message"])
    module.handle_event("READY", {
        "user": {"username": "MockBot", "id": "123456789012345678"},
        "guilds": [{"id": "999999999999999999"}]})
    check("gateway READY", module._connected
          and module._bot_user == "MockBot",
          "Mock READY udalosť modul spracoval ako pripojenie bota.")
    module.handle_event("GUILD_CREATE", {
        "id": "999999999999999999", "name": "Mock server",
        "channels": [{"id": "111111111111111111", "name": "vitajte",
                      "type": 0},
                     {"id": "222222222222222222", "name": "hlas",
                      "type": 2}]})
    guilds = module.status()["guilds"]
    check("načítanie servera a kanálov",
          bool(guilds) and len(guilds[0]["channels"]) == 1,
          "Textové kanály sa načítajú, hlasové sa preskočia.")
    before = len(sent)
    module.handle_event("GUILD_MEMBER_ADD", {
        "user": {"id": "333333333333333333", "username": "NovyClen",
                 "bot": False}})
    welcome = sent[-1]["body"].get("content", "") if len(sent) > before \
        else ""
    check("uvítanie nového člena",
          "<@333333333333333333>" in welcome,
          "Mock príchod člena vyrobil uvítaciu správu s @označením.")
    before = len(sent)
    module.handle_event("MESSAGE_CREATE", {
        "content": "!ping", "channel_id": "111111111111111111",
        "author": {"id": "333333333333333333", "username": "NovyClen",
                   "bot": False}})
    reply = sent[-1]["body"].get("content", "") if len(sent) > before \
        else ""
    check("príkaz !ping", "Pong" in reply,
          "Mock správa !ping dostala odpoveď.")
    custom = parse_command("!discord", "!", mock_config["commands"])
    check("vlastný príkaz", bool(custom),
          "Vlastné príkazy zo stream bota odpovedajú aj v Discorde.")
    tracker = LiveTracker()
    tracker.update("twitch", False)
    embed = build_live_embed("twitch", "demo", title="Test stream",
                             url="https://twitch.tv/demo")
    check("live oznámenie (embed)",
          tracker.update("twitch", True)
          and "demo" in embed.get("title", ""),
          "Prechod offline → live vyrobí embed, oznámi sa raz.")
    url = invite_url("123456789012345678")
    check("invite link", "client_id=123456789012345678" in url
          and "scope=bot" in url,
          "Invite link pre vlastného bota sa skladá správne.")
    before = len(sent)
    check("ochrana pred zlým kanálom",
          not module.send_message("nie-je-id", content="test")
          and len(sent) == before,
          "Správa do neplatného kanála sa ani nepokúsi odoslať.")
    return {
        "ok": all(item["ok"] for item in checks),
        "configured": {
            "token_set": token_format["present"],
            "token_format_ok": token_format["format_ok"],
            "client_id_set": bool(env("DISCORD_CLIENT_ID")),
            "enabled": bool((cfg.get("discord", {}) or {})
                            .get("enabled")),
        },
        "token_format": token_format,
        "checks": checks,
        "message": ("Discord modul prešiel mock self-testom bez "
                    "reálneho tokenu. Živý test s tvojím vlastným "
                    "botom sprav podľa krokov nižšie."),
        "live_test_steps": discord_live_test_steps(),
        "note": ("Self-test nepoužil žiadny reálny token a nič "
                 "neposlal na Discord. Modul beží len s vlastným "
                 "bot tokenom používateľa na jeho serveri; "
                 "samostatného existujúceho Discord bota/servera "
                 "mimo tejto aplikácie sa nedotýka."),
    }


# ------------------------------------------------------------ demo
def demo_sound_alert(sound_alerts: SoundAlertManager | None = None,
                     name: str = "fanfara", user: str = "DemoDivák",
                     platform: str = "demo",
                     settings: dict | None = None) -> dict:
    """Zaradí testovací zvukový alert bez streamu a bez strhnutia bodov.

    Keď dashboard odovzdá skutočný ``bot.interactive.sound_alerts``,
    zvuk sa prehrá v OBS widgete /sound-alerts (ak je pridaný ako
    Browser Source). Cooldowny sa pre demo obídu a po zaradení sa
    vrátia do pôvodného stavu, aby demo neblokovalo reálne zvuky.
    Bez managera ide len o náhľad (``preview_only``).
    """
    manager = sound_alerts or SoundAlertManager()
    preview_only = sound_alerts is None
    demo_settings = {**(settings or {}), "cooldown_seconds": 0,
                     "user_cooldown_seconds": 0}
    demo_settings.setdefault("volume", 0.8)
    # Snapshot cooldownov skutočného managera (rovnaký balík, preto
    # prístup k internému stavu) – demo ich nesmie posunúť.
    with manager._lock:
        previous_global = manager._last_global
        previous_users = dict(manager._last_user)
    ok, reason = manager.try_enqueue(name, user, platform,
                                     demo_settings)
    with manager._lock:
        manager._last_global = previous_global
        manager._last_user = previous_users
    event = None
    if ok:
        events = manager.state()["events"]
        event = events[-1] if events else None
    return {
        "ok": ok, "kind": "sound_alert", "demo": True,
        "preview_only": preview_only,
        "name": name, "user": user, "platform": platform,
        "event": event,
        "available": sorted(manager.available()),
        "message": (f"Testovací zvuk „{name}“ je vo fronte pre "
                    "OBS widget /sound-alerts. Body sa nikomu "
                    "nestrhli." if ok else
                    f"Testovací zvuk sa nepodarilo zaradiť: {reason}."),
        "detail": ("Ak zvuk nepočuť, skontroluj, či máš v OBS "
                   "Browser Source http://127.0.0.1:8765/sound-alerts "
                   "a či v ňom nie je vypnutý zvuk zdroja."),
    }


def demo_follower_goal(config: dict | None = None,
                       current: int | None = None,
                       goal: int | None = None) -> dict:
    """Demo stav follower goal widgetu bez API a bez streamu.

    Vráti rovnaký tvar ako FollowerGoal.state(), takže ho dashboard
    vie zobraziť ako náhľad widgetu. Reálne nastavenie ani počet
    followerov sa nemení.
    """
    cfg = _config_or_default(config)
    settings = dict(cfg.get("follower_goal", {}) or {})
    goal_value = max(1, int(goal or settings.get("goal", 100) or 100))
    if current is None:
        current = max(0, goal_value - max(1, goal_value // 4))
    settings.update({"enabled": True, "goal": goal_value,
                     "manual_current": max(0, int(current)),
                     "use_api": False})
    cfg["follower_goal"] = settings
    state = FollowerGoal(lambda: cfg).state()
    return {
        "ok": True, "kind": "follower_goal", "demo": True,
        "state": state,
        "message": (f"Demo follower goal: {state['current']}/"
                    f"{state['goal']} ({state['percent']} %). "
                    "Reálny počet followerov sa nezmenil."),
        "detail": ("Náhľad má rovnaký tvar ako živý widget "
                   "/follower-goal; v OBS sa zobrazí až skutočný "
                   "stav z API/ručného počtu."),
    }


def demo_follow_shoutout(config: dict | None = None,
                         platform: str = "twitch",
                         user: str = "DemoDivák") -> dict:
    """Vyrobí text follow shoutoutu z demo udalosti, nič neposiela.

    Používa čerstvý greeter s nulovými cooldownmi, takže demo
    nespotrebuje cooldown reálneho follow shoutoutu.
    """
    cfg = _config_or_default(config)
    platform = str(platform or "twitch").lower()
    settings = {**(cfg.get("shoutout", {}) or {}),
                "follow_enabled": True, "cooldown_seconds": 0,
                "user_cooldown_seconds": 0}
    ascii_user = unicodedata.normalize("NFKD", user).encode(
        "ascii", "ignore").decode()
    login = re.sub(r"[^a-z0-9_]", "", ascii_user.lower()) \
        or "demodivak"
    payloads = {
        "twitch": ("channel.follow",
                   {"user_login": login, "user_name": user}),
        "kick": ("channel.followed",
                 {"follower": {"username": user, "slug": login}}),
        "youtube": ("channel.follow", {"username": user}),
    }
    event_type, payload = payloads.get(platform, payloads["twitch"])
    with tempfile.TemporaryDirectory() as tmp:
        greeter = CommunityGreeter(
            welcomed_path=Path(tmp) / "welcomed.json",
            config_provider=lambda: cfg)
        text = greeter.follow_shoutout(platform, event_type, payload,
                                       settings)
    return {
        "ok": bool(text), "kind": "follow_shoutout", "demo": True,
        "platform": platform, "user": user, "text": text or "",
        "message": text or "Follow shoutout sa nepodarilo vyrobiť.",
        "detail": ("Text sa nikam neposlal – je to presne správa, "
                   "ktorú by bot poslal do chatu pri reálnom "
                   "followe. Cooldown reálneho shoutoutu zostal "
                   "nedotknutý."),
    }


def demo_loyalty(config: dict | None = None, user: str = "DemoDivák",
                 platform: str = "twitch",
                 balance: int | None = None) -> dict:
    """Demo loyalty: aktivita v chate → body → úroveň, bez streamu.

    Beží nad dočasným úložiskom bodov, takže reálne body divákov
    sa nemenia. ``balance`` nastaví východiskový demo zostatok
    (napr. tesne pod ďalšou úrovňou).
    """
    cfg = _config_or_default(config)
    platform = str(platform or "twitch").lower()
    loyalty = dict(cfg.get("loyalty", {}) or {})
    loyalty["enabled"] = True
    platforms = list(loyalty.get("platforms",
                                 ["kick", "twitch", "youtube"]))
    if platform not in platforms:
        platforms.append(platform)
    loyalty["platforms"] = platforms
    cfg["loyalty"] = loyalty
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        points = PointsStore(path=tmp_path / "points.json")
        engine = InteractiveEngine(
            cfg, points=points,
            shop=ShopStore(path=tmp_path / "shop.json"),
            sound_alerts=SoundAlertManager(sounds_dir=tmp_path))
        before = points.balance(platform, user)
        if balance is not None:
            before = points.add(platform, user,
                                max(0, int(balance)) - before)
        now = time.monotonic()
        engine.note_activity(
            ChatMessage(platform=platform, user=user,
                        text="demo správa"), now=now)
        # Posuň posledné pripísanie do minulosti, aby interval
        # loyalty práve uplynul – rovnako ako po intervale streamu.
        engine._loyalty_last_award = now - 10 ** 6
        awarded_viewers = engine.poll_loyalty(now=now)
        after = points.balance(platform, user)
        level = engine.level_for(after)
    return {
        "ok": awarded_viewers >= 1 and after > before,
        "kind": "loyalty", "demo": True,
        "platform": platform, "user": user,
        "points_before": before,
        "points_awarded": after - before,
        "points_after": after,
        "level": level,
        "message": (f"Demo loyalty: @{user} dostal "
                    f"{after - before} bodov za aktivitu "
                    f"({before} → {after}), úroveň "
                    f"{level['name']}."),
        "detail": ("Body sa zapísali len do dočasného demo "
                   "úložiska – reálne body divákov sa nezmenili."),
    }


def demo_events(config: dict | None = None,
                sound_alerts: SoundAlertManager | None = None,
                platform: str = "twitch",
                user: str = "DemoDivák") -> dict:
    """Všetky demo udalosti naraz (zvuk, follower goal, follow, loyalty)."""
    cfg = _config_or_default(config)
    events = {
        "sound_alert": demo_sound_alert(sound_alerts, user=user),
        "follower_goal": demo_follower_goal(cfg),
        "follow_shoutout": demo_follow_shoutout(cfg, platform, user),
        "loyalty": demo_loyalty(cfg, user=user, platform=platform),
    }
    return {"ok": all(event["ok"] for event in events.values()),
            "demo": True, "events": events}


def health_report(config: dict | None = None, tunnel=None,
                  http=None) -> dict:
    """Súhrnná diagnostika pre dashboard (na požiadanie, nie polling).

    Obsahuje Twitch token, ngrok a Discord mock self-test. Demo
    udalosti sú samostatne v ``demo_events`` – tie majú vedľajší
    účinok (zvuk vo fronte), preto sa nespúšťajú automaticky.
    """
    cfg = _config_or_default(config)
    twitch = twitch_token_health(http=http)
    ngrok = ngrok_diagnostics(tunnel=tunnel)
    discord = discord_self_test(config=cfg)
    warnings = []
    if twitch["needs_reconnect"]:
        warnings.append(twitch["message"])
    if not ngrok["ok"]:
        warnings.append(ngrok["summary"])
    if not discord["ok"]:
        warnings.append("Discord modul neprešiel mock self-testom.")
    return {
        "ok": not warnings,
        "warnings": warnings,
        "twitch": twitch,
        "ngrok": ngrok,
        "discord": discord,
        "refresh": oauth.refresh_status(),
    }
