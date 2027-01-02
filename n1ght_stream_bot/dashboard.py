"""Aplikácia (GUI) – len štandardná knižnica.

Lokálne beží na http://127.0.0.1:8765 a otvára sa sama v prehliadači.
Prístup z tohto počítača heslo nepotrebuje; prístup cez tunel (mobil)
a v server režime vyžaduje prihlásenie heslom – pozri auth.py.
Obsahuje Setup obrazovku
(ID/tokeny, OAuth pripojenie, Kick webhooky a tunel), OAuth redirecty
/oauth/<platforma> a príjem Kick webhookov na /webhook/kick
s overením podpisu. Webhook a OAuth callbacky heslo nepotrebujú.
"""
from __future__ import annotations

import inspect
import json
import logging
import math
import os
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, unquote, urlparse

from . import (__version__, appearance, auth, desktop, extras, i18n,
               importer, oauth, patch_notes, platform_status, qr,
               secrets_store, updater)
from .bot import N1ghtStreamBot
from .config import (CONFIG_PATH, app_dir, env, load_config,
                     resource_dir, save_config, server_mode)

log = logging.getLogger("n1ght-stream-bot")
STATIC = resource_dir() / "static"

# Kľúče API odpovedí, ktorých text vidí používateľ a prekladá sa
# podľa jazyka appky. Dáta používateľa (config, logy, mená) sa
# neprekladajú – preto sa niektoré cesty z prekladu vynechávajú.
_TRANSLATE_KEYS = {"message", "error", "label", "description",
                   "detail", "state", "source"}
_NO_TRANSLATE_PATHS = {"/api/config", "/api/status", "/api/outro/state",
                       "/api/giveaway/battle-state",
                       "/api/sound-alerts/state",
                       "/api/socials/config", "/api/overview",
                       "/api/chat-feed", "/api/youtube-module"}


def _translate_payload(data, language: str):
    if language == i18n.DEFAULT_LANGUAGE:
        return data
    if isinstance(data, dict):
        return {key: (i18n.translate_message(value, language)
                      if key in _TRANSLATE_KEYS
                      and isinstance(value, str)
                      else _translate_payload(value, language))
                for key, value in data.items()}
    if isinstance(data, list):
        return [_translate_payload(item, language) for item in data]
    return data


# Témy a rozloženia definuje appearance.py (10 tém vrátane
# fialovej a červenej N1GHT, 5 rozložení vrátane kompaktného).
# Rozloženie je nezávislé od témy/farieb.
THEMES = appearance.THEMES
LAYOUTS = appearance.LAYOUTS
normalize_theme = appearance.normalize_theme
normalize_layout = appearance.normalize_layout


def _inject_i18n(html: bytes, config: dict | None = None) -> bytes:
    """Vlož jazyk + slovník do stránky (dashboard aj OBS widgety)."""
    marker = b"<!--N1GHT-I18N-->"
    if marker not in html:
        return html
    cfg = config or load_config()
    payload = json.dumps(i18n.frontend_payload(cfg),
                         ensure_ascii=False).replace("</", "<\\/")
    theme = normalize_theme((cfg.get("app") or {}).get("theme"))
    layout = normalize_layout((cfg.get("app") or {}).get("layout"))
    accent = str((cfg.get("app") or {}).get("accent_color") or "")
    accent_style = ""
    if re.fullmatch(r"#[0-9a-fA-F]{6}", accent):
        accent_style = (f"<style>:root{{--red:{accent};"
                        f"--accent2:{accent}}}</style>")
    background = appearance.background_from_config(cfg)
    bg_css = appearance.background_css(background)
    bg_style = f"<style>{bg_css}</style>" if bg_css else ""
    script = (f"<script>window.__N1GHT_I18N__={payload};"
              f"window.__N1GHT_THEME__={json.dumps(theme)};"
              f"window.__N1GHT_LAYOUT__={json.dumps(layout)};"
              f"window.__N1GHT_BACKGROUND__="
              f"{json.dumps(background)};</script>"
              f"{accent_style}{bg_style}").encode()
    html = html.replace(b'<html lang="sk">',
                        f'<html lang="sk" data-theme="{theme}" '
                        f'data-layout="{layout}">'.encode(), 1)
    return html.replace(marker, script, 1)


# Verejné cesty bez prihlásenia. /webhook/kick overuje RSA podpis,
# /oauth/* jednorazový state; zvyšok sú len statické PWA súbory
# a prihlasovacia stránka.
_PUBLIC_GET = {"/login", "/manifest.webmanifest", "/sw.js",
               "/icon-192.png", "/icon-512.png", "/icon-maskable-512.png",
               "/favicon.ico", "/logo.png"}
_PUBLIC_POST = {"/webhook/kick", "/api/login", "/api/setup-password"}
_STATIC_TYPES = {
    "/manifest.webmanifest": "application/manifest+json; charset=utf-8",
    "/sw.js": "text/javascript; charset=utf-8",
    "/icon-192.png": "image/png",
    "/icon-512.png": "image/png",
    "/icon-maskable-512.png": "image/png",
    "/favicon.ico": "image/png",
    "/logo.png": "image/png",
}


def _oauth_result_page(ok: bool, message: str) -> bytes:
    language = i18n.ui_language(load_config())
    color = "#22c55e" if ok else "#e11d48"
    title = i18n.t("Pripojené ✅" if ok else "Nepodarilo sa ❌", language)
    message = i18n.translate_message(message, language)
    back = i18n.t("O krok späť", language)
    home = i18n.t("Domov na hlavnú obrazovku", language)
    return f"""<!doctype html><html lang="{language}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>N1GHT Bot</title></head>
<body style="background:#0a0a0c;color:#f2f2f5;font-family:system-ui;text-align:center;padding:60px 20px">
<h1 style="color:{color}">{title}</h1><p>{message}</p>
<p style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:28px">
<a href="/#setup" style="background:#e11d48;color:#fff;text-decoration:none;font-weight:700;padding:13px 20px;border-radius:10px">\u2190 {back}</a>
<a href="/#prehlad" style="border:1px solid #2a2a33;color:#f2f2f5;text-decoration:none;font-weight:700;padding:13px 20px;border-radius:10px">\u2302 {home}</a>
</p>
</body></html>""".encode()


def _login_page(mode: str) -> bytes:
    language = i18n.ui_language(load_config())
    _ = lambda text: i18n.t(text, language)  # noqa: E731
    # mode: "setup" (server režim, setup kód), "login" (heslo existuje),
    # "no-password" (cez tunel, heslo ešte nie je nastavené – nastaviť
    # sa dá len lokálne na PC, inak by si ho mohol nastaviť ktokoľvek).
    if mode == "no-password":
        heading = _("Najprv nastav heslo")
        intro = _("Ovládanie z mobilu ešte nie je zapnuté. Na počítači "
                  "otvor dashboard, v kategórii 🔌 Setup / Pripojenie "
                  "nájdi 📱 Ovládanie z mobilu a nastav si heslo. "
                  "Potom načítaj QR kód znova a prihlás sa.")
        fields = ""
        endpoint = "/api/login"
        button = _("Rozumiem")
        payload = "{}"
    elif mode == "setup":
        heading = _("Vytvor si heslo")
        intro = _("Dashboard beží nonstop a je dostupný cez internet, "
                  "preto potrebuje heslo. Zadaj jednorazový setup kód, "
                  "ktorý ti dal Jozif, a zvol si vlastné heslo.")
        fields = f"""
<label>{_("Setup kód")}</label>
<input id="code" autocomplete="one-time-code" required>
<label>{_("Nové heslo (aspoň 8 znakov)")}</label>
<input id="password" type="password" autocomplete="new-password" required>
<label>{_("Heslo ešte raz")}</label>
<input id="password2" type="password" autocomplete="new-password" required>"""
        endpoint = "/api/setup-password"
        button = _("Nastaviť heslo a prihlásiť sa")
        payload = ("{code:code.value,password:password.value,"
                   "password2:password2.value}")
    else:
        heading = _("Prihlásenie")
        intro = _("Zadaj heslo dashboardu N1GHT Bot.")
        fields = f"""
<label>{_("Heslo")}</label>
<input id="password" type="password" autocomplete="current-password" required>"""
        endpoint = "/api/login"
        button = _("Prihlásiť sa")
        payload = "{password:password.value}"
    return f"""<!doctype html><html lang="{language}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0a0a0c">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="N1GHT Bot">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="icon" href="/icon-192.png">
<link rel="apple-touch-icon" href="/icon-192.png">
<title>N1GHT Bot – {heading}</title>
<style>
body{{margin:0;background:#0a0a0c;color:#f2f2f5;font-family:system-ui,Segoe UI,Arial,sans-serif;
display:flex;min-height:100vh;align-items:center;justify-content:center;padding:20px}}
.card{{background:#15151a;border:1px solid #2a2a33;border-radius:14px;padding:28px;max-width:380px;width:100%}}
h1{{margin:0 0 6px;font-size:26px;letter-spacing:1px}}h1 span{{color:#e11d48}}
p{{color:#9a9aa8;font-size:14px;line-height:1.5}}
label{{display:block;font-size:14px;margin:14px 0 4px;color:#9a9aa8}}
input{{width:100%;box-sizing:border-box;background:#0f0f13;color:#f2f2f5;
border:1px solid #2a2a33;border-radius:8px;padding:13px;font-size:16px}}
button{{width:100%;margin-top:20px;background:#e11d48;color:#fff;border:0;
border-radius:9px;padding:15px;cursor:pointer;font-weight:600;font-size:16px;min-height:52px}}
#msg{{color:#f59e0b;font-size:14px;min-height:20px}}
</style></head><body>
<form class="card" id="form">
<img src="/logo.png" alt="N1GHT logo" style="width:96px;height:96px;object-fit:contain">
<h1>N1GHT <span>Bot</span></h1>
<p>{intro}</p>
{fields}
<p id="msg"></p>
<button type="submit">{button}</button>
</form>
<script>
const $=id=>document.getElementById(id);
$('form').addEventListener('submit',async e=>{{
 e.preventDefault();$('msg').textContent='…';
 try{{
  const r=await fetch('{endpoint}',{{method:'POST',
   headers:{{'Content-Type':'application/json','X-N1GHT-Dashboard':'1'}},
   body:JSON.stringify({payload})}});
  const data=await r.json();
  if(r.ok) location.href='/'; else $('msg').textContent=data.error||{json.dumps(_('Nepodarilo sa.'), ensure_ascii=False)};
 }}catch(err){{$('msg').textContent={json.dumps(_('Server neodpovedá, skús znova.'), ensure_ascii=False)};}}
}});
</script></body></html>""".encode()


# Giveaway šance: predvolene podľa tieru suba (Tier 1/2/3), voliteľne
# rovnaká šanca pre všetkých. Nastavenie sa ukladá do configu do sekcie
# "giveaway" rovnakým vzorom ako aréna/zvuk do "giveaway_battle".
_DEFAULT_TIER_WEIGHTS = {"tier1": 1.2, "tier2": 1.4, "tier3": 1.6}


def _safe_float(value, default: float = 0.0) -> float:
    try:
        number = float(str(value).replace(",", "."))
    except (TypeError, ValueError):
        return default
    return number if math.isfinite(number) else default


def _tier_weights(raw) -> dict:
    """Váhy tierov z requestu/configu; chýbajúce/neplatné = predvolené."""
    raw = raw if isinstance(raw, dict) else {}
    weights = {}
    for key, default in _DEFAULT_TIER_WEIGHTS.items():
        value = _safe_float(raw.get(key), default)
        weights[key] = value if value > 0 else default
    return weights


def _chance_settings(data: dict) -> tuple[str, dict]:
    """(chance_mode, tier_weights) z requestu; zvládne aj starý sub_weight."""
    mode = str(data.get("chance_mode") or "").strip().lower()
    weights = _tier_weights(data.get("tier_weights"))
    if mode not in ("tier", "equal"):
        # Starý klient posielal len sub_weight (váha všetkých subov).
        if "sub_weight" in data:
            sub_weight = _safe_float(data.get("sub_weight"), 1.0)
            if sub_weight > 1:
                mode = "tier"
                if not isinstance(data.get("tier_weights"), dict):
                    weights = {key: sub_weight
                               for key in _DEFAULT_TIER_WEIGHTS}
            else:
                mode = "equal"
        else:
            mode = "tier"
    return mode, weights


def _fmt_weight(value: float) -> str:
    return f"{value:g}".replace(".", ",")


def _save_chance_settings(bot, mode: str, weights: dict) -> dict:
    """Uloží šance giveaway do configu (sekcia "giveaway")."""
    settings = {"chance_mode": mode, "tier_weights": dict(weights)}
    cfg = load_config()
    if not isinstance(cfg, dict):
        cfg = {}
    cfg["giveaway"] = settings
    save_config(cfg)
    if isinstance(getattr(bot, "config", None), dict):
        bot.config["giveaway"] = settings
    return settings


def _start_giveaway(giveaway, data: dict, mode: str, weights: dict):
    """Spustí giveaway; staršiemu backendu bez tierov pošle sub_weight."""
    kwargs = {
        "prize": data.get("prize", ""),
        "keyword": data.get("keyword", "!giveaway"),
        "duration_minutes": _safe_float(data.get("duration_minutes"), 0.0),
        "min_points": int(_safe_float(data.get("min_points"), 0.0)),
        "subs_only": bool(data.get("subs_only")),
        "confirm_entries": bool(data.get("confirm_entries", True)),
        "chance_mode": mode,
        "tier_weights": dict(weights),
        # Pre backend, ktorý tiery ešte nepozná: váha Tier 1 suba.
        "sub_weight": 1.0 if mode == "equal" else weights["tier1"],
    }
    try:
        params = inspect.signature(giveaway.start).parameters
    except (TypeError, ValueError):
        params = {}
    if params and not any(p.kind is inspect.Parameter.VAR_KEYWORD
                           for p in params.values()):
        kwargs = {k: v for k, v in kwargs.items() if k in params}
    return giveaway.start(**kwargs)


def mobile_url(bot=None) -> str:
    """Adresa dashboardu pre mobil (pevná ngrok doména, inak tunel)."""
    base = oauth.public_base_url()
    if not base and bot is not None:
        try:
            base = (bot.tunnel.status().get("url") or "").rstrip("/")
        except Exception:
            base = ""
    return f"{base}/" if base else ""


def _setup_status(bot=None) -> dict:
    """Stav Setupu pre GUI vrátane presných OAuth redirect URI."""
    status = secrets_store.setup_status()
    status["redirect_uris"] = oauth.redirect_uris()
    status["public_redirect"] = oauth.uses_public_redirect()
    status["server_mode"] = server_mode()
    status["password_set"] = auth.password_is_set()
    status["mobile_url"] = mobile_url(bot)
    return status


def _has_existing_data() -> bool:
    """Či vedľa appky existujú dáta z predchádzajúcej inštalácie.

    Rozlišuje čistú inštaláciu (okno „Čo je nové“ nevyskakuje) od
    aktualizácie zo staršej verzie, ktorá si videnú verziu ešte
    nepamätala.
    """
    root = app_dir()
    return (CONFIG_PATH.exists() or (root / ".env").exists()
            or (root / "points.json").exists())


def _patch_notes_state() -> dict:
    return patch_notes.state(load_config(),
                             has_existing_data=_has_existing_data())


def _platform_status(bot, status: dict) -> list[dict]:
    """Riadky stavu Kick/Twitch/YouTube/Discord/tunel pre GUI."""
    platforms = status.get("platforms") or {}
    return platform_status.build_platform_status(
        config=load_config(),
        adapter_statuses={name: (platforms.get(name) or {}).get(
            "adapter", "") for name in ("kick", "twitch", "youtube")},
        tokens={
            "kick": bool(env("KICK_ACCESS_TOKEN")),
            "twitch": bool(env("TWITCH_ACCESS_TOKEN")),
            "youtube": bool(env("YOUTUBE_ACCESS_TOKEN")),
            "discord": bool(env("DISCORD_BOT_TOKEN")),
        },
        discord_status=status.get("discord") or {},
        tunnel_status=status.get("tunnel") or {},
        ngrok_configured=bool(env("NGROK_STATIC_DOMAIN")
                              and env("NGROK_AUTHTOKEN")))


def make_handler(bot: N1ghtStreamBot):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        # ------------------------------------------------------ pomocníci
        def _send(self, code, body, content_type, extra_headers=None):
            self.send_response(code)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Cache-Control", "no-store")
            for key, value in (extra_headers or {}).items():
                self.send_header(key, value)
            self.end_headers()
            self.wfile.write(body)

        def _json(self, code, data, extra_headers=None):
            path = urlparse(self.path).path
            if path not in _NO_TRANSLATE_PATHS:
                data = _translate_payload(
                    data, i18n.ui_language(load_config()))
            self._send(code, json.dumps(data, ensure_ascii=False).encode(),
                       "application/json; charset=utf-8", extra_headers)

        def _is_local(self) -> bool:
            """Priamy prístup z tohto počítača (nie cez tunel).

            Tunel (ngrok/cloudflared) beží lokálne, takže aj požiadavky
            z internetu prichádzajú z 127.0.0.1 – odlíši ich hlavička
            X-Forwarded-For, ktorú tunel pridáva, a Host s verejnou
            doménou. Lokálny dashboard má Host 127.0.0.1/localhost.
            Host kontrola zároveň bráni DNS rebindingu cudzieho webu.
            """
            if self.client_address[0] not in ("127.0.0.1", "::1"):
                return False
            if self.headers.get("X-Forwarded-For"):
                return False
            host = (self.headers.get("Host") or "").strip().lower()
            if host.startswith("["):
                host = host.split("]", 1)[0] + "]"
            else:
                host = host.split(":", 1)[0]
            return host in ("127.0.0.1", "localhost", "[::1]", "")

        def _auth_required(self) -> bool:
            # Na PC bez hesla (pohodlie), cez tunel vždy s heslom.
            # V server režime heslo platí aj lokálne (ako doteraz).
            return server_mode() or not self._is_local()

        def _client_key(self) -> str:
            # Za tunelom je skutočná IP v X-Forwarded-For; berieme
            # poslednú hodnotu (tú dopísal tunel – prvú si vie
            # útočník podvrhnúť a obísť rate limit).
            if not self._is_local():
                forwarded = self.headers.get("X-Forwarded-For", "")
                if forwarded:
                    return forwarded.split(",")[-1].strip()
            return self.client_address[0]

        def _cookie_secure(self) -> bool:
            override = self.headers.get("X-Forwarded-Proto", "").lower()
            if override:
                return override == "https"
            return not self._is_local()

        def _authenticated(self) -> bool:
            if not self._auth_required():
                return True
            if not auth.password_is_set():
                return False
            cookies = auth.parse_cookies(self.headers.get("Cookie", ""))
            return auth.session_valid(cookies.get(auth.COOKIE_NAME, ""))

        def _require_auth(self, path: str) -> bool:
            """True = môže pokračovať; inak už odpovedal (401/redirect)."""
            if self._authenticated():
                return True
            if path.startswith("/api/"):
                self._json(401, {"error": "Prihlás sa prosím.",
                                 "login": "/login"})
            else:
                self._send(302, b"", "text/html; charset=utf-8",
                           {"Location": "/login"})
            return False

        def _session_headers(self) -> dict:
            return {"Set-Cookie": auth.cookie_header(
                auth.make_session_cookie(), secure=self._cookie_secure(),
                max_age=auth.SESSION_SECONDS)}

        # ------------------------------------------------------------ GET
        def do_GET(self):
            parsed = urlparse(self.path)
            path = parsed.path
            if path == "/login":
                if not self._auth_required() or \
                        (self._authenticated() and auth.password_is_set()):
                    self._send(302, b"", "text/html; charset=utf-8",
                               {"Location": "/"})
                else:
                    if auth.password_is_set():
                        mode = "login"
                    elif server_mode():
                        mode = "setup"
                    else:
                        mode = "no-password"
                    self._send(200, _login_page(mode),
                               "text/html; charset=utf-8")
                return
            if path in _STATIC_TYPES:
                name = "icon-192.png" if path == "/favicon.ico" \
                    else path.lstrip("/")
                file_path = STATIC / name
                if file_path.is_file():
                    self._send(200, file_path.read_bytes(),
                               _STATIC_TYPES[path])
                else:
                    self._json(404, {"error": "not found"})
                return
            if path.startswith("/oauth/"):
                self._handle_oauth_callback(path, parsed)
                return
            if path == "/outro":
                # OBS widget stránka (dáta idú cez /api/outro/state).
                self._send(200, _inject_i18n((STATIC / "outro.html").read_bytes()),
                           "text/html; charset=utf-8")
                return
            if path == "/api/outro/state":
                # Mená podporovateľov – len lokálne (OBS na tom istom
                # PC) alebo prihlásenému dashboardu, nie cez tunel.
                if self._is_local() or self._authenticated():
                    self._json(200, bot.outro.state())
                else:
                    self._json(403, {"error": "Outro widget funguje len "
                                              "lokálne na tomto počítači."})
                return
            if path == "/socials":
                # OBS widget stránka (nastavenie cez /api/socials/config).
                self._send(200, _inject_i18n((STATIC / "socials.html").read_bytes()),
                           "text/html; charset=utf-8")
                return
            if path == "/api/socials/config":
                # Len verejné údaje (siete, interval, handle), ale aj tak
                # len lokálne alebo prihlásenému dashboardu ako outro.
                if self._is_local() or self._authenticated():
                    cfg = load_config().get("socials_widget") or {}
                    self._json(200, {
                        "networks": cfg.get("networks") or [],
                        "interval_seconds": cfg.get("interval_seconds", 5),
                        "handle": cfg.get("handle") or "",
                    })
                else:
                    self._json(403, {"error": "Socials widget funguje len "
                                              "lokálne na tomto počítači."})
                return
            if path.startswith("/icons/") and path.endswith(".png"):
                # Ikony sietí pre socials widget (whitelist názvov).
                name = path.rsplit("/", 1)[-1]
                if name in {"kick.png", "twitch.png", "youtube.png",
                            "tiktok.png", "instagram.png", "discord.png"}:
                    file_path = STATIC / "icons" / name
                    if file_path.is_file():
                        self._send(200, file_path.read_bytes(), "image/png")
                        return
                self._json(404, {"error": "not found"})
                return
            if path == "/giveaway-battle":
                # OBS widget stránka (bez dát; tie idú cez battle-state).
                self._send(200, _inject_i18n((STATIC / "giveaway-battle.html").read_bytes()),
                           "text/html; charset=utf-8")
                return
            if path in ("/battle-sprites.js", "/battle-pixel.js"):
                # JS moduly battle widgetu (bez dát, ako /giveaway-battle).
                file_path = STATIC / path.lstrip("/")
                if file_path.is_file():
                    self._send(200, file_path.read_bytes(),
                               "application/javascript; charset=utf-8")
                else:
                    self._json(404, {"error": "not found"})
                return
            if path == "/api/giveaway/battle-state":
                # Scenár obsahuje výhercu, preto výhradne lokálne
                # (OBS na tom istom PC) – cez tunel sa nevydáva ani
                # prihlásenému mobilu, nech sa nedá prečítať vopred.
                if self._is_local():
                    settings = load_config().get("giveaway_battle") or {}
                    self._json(200, bot.interactive.giveaway.battle_state(
                        arena=settings.get("arena", "gladiator"),
                        sound=bool(settings.get("sound"))))
                else:
                    self._json(403, {"error": "Battle widget funguje len "
                                              "lokálne na tomto počítači."})
                return
            if path == "/sound-alerts":
                self._send(200, _inject_i18n((STATIC / "sound-alerts.html").read_bytes()),
                           "text/html; charset=utf-8")
                return
            if path == "/api/sound-alerts/state":
                if self._is_local():
                    query = parse_qs(parsed.query)
                    try:
                        after = int((query.get("after") or ["0"])[0])
                    except ValueError:
                        after = 0
                    self._json(200, bot.interactive.sound_alerts.state(after))
                else:
                    self._json(403, {"error": "Zvukové alerty fungujú "
                                              "len lokálne na tomto počítači."})
                return
            if path.startswith("/api/sound-alerts/file/"):
                # Vlastný zvukový súbor – len lokálne, názov sa hľadá
                # medzi súbormi v priečinku sounds (nie cesta z URL).
                if not self._is_local():
                    self._json(403, {"error": "Len lokálne."})
                    return
                from .sound_alerts import AUDIO_EXTENSIONS
                name = unquote(path.rsplit("/", 1)[-1])
                file_path = bot.interactive.sound_alerts.custom_file(name)
                if file_path is None:
                    self._json(404, {"error": "Zvuk sa nenašiel."})
                    return
                self._send(200, file_path.read_bytes(),
                           AUDIO_EXTENSIONS.get(
                               file_path.suffix.lower(), "audio/mpeg"))
                return
            if path == "/follower-goal":
                self._send(200, _inject_i18n((STATIC / "follower-goal.html").read_bytes()),
                           "text/html; charset=utf-8")
                return
            if path == "/api/follower-goal/state":
                if self._is_local() or self._authenticated():
                    self._json(200, bot.follower_goal.state())
                else:
                    self._json(403, {"error": "Follower widget funguje "
                                              "len lokálne na tomto počítači."})
                return
            if not self._require_auth(path):
                return
            if path in ("/", "/index.html"):
                self._send(200, _inject_i18n((STATIC / "index.html").read_bytes()),
                           "text/html; charset=utf-8")
            elif path == "/api/config":
                self._json(200, load_config())
            elif path == "/api/status":
                status = bot.status()
                status["tunnel"] = bot.tunnel.status()
                status["server_mode"] = server_mode()
                status["version"] = __version__
                status["mobile_url"] = mobile_url(bot)
                status["password_set"] = auth.password_is_set()
                status["platform_status"] = _platform_status(
                    bot, status)
                status["platform_summary"] = platform_status.summary(
                    status["platform_status"])
                self._json(200, status)
            elif path == "/api/setup":
                self._json(200, _setup_status(bot))
            elif path == "/api/youtube-module":
                module = getattr(bot, "youtube_module", None)
                self._json(200, {"ok": True, "youtube_module":
                                 module.status() if module else {}})
            elif path == "/api/patch-notes":
                self._json(200, _patch_notes_state())
            elif path == "/api/update":
                state = updater.status()
                state["autostart"] = desktop.autostart_enabled()
                app_cfg = load_config().get("app") or {}
                state["update_notifications"] = \
                    app_cfg.get("update_notifications", True) is not False
                state["minimize_to_tray"] = \
                    app_cfg.get("minimize_to_tray", True) is not False
                self._json(200, state)
            elif path == "/api/health":
                from . import health
                report = health.health_report(
                    config=load_config(), tunnel=bot.tunnel)
                twitch = report.get("twitch") or {}
                ngrok = report.get("ngrok") or {}
                discord = report.get("discord") or {}
                refresh = report.get("refresh") or {}
                checks = [
                    {"name": "Twitch token a povolenie na klipy",
                     "ok": bool(twitch.get("ok")),
                     "detail": twitch.get("message", ""),
                     "steps": twitch.get("steps") or []},
                    {"name": "ngrok tunel",
                     "ok": bool(ngrok.get("ok")),
                     "detail": ngrok.get("summary", ""),
                     "steps": [step for problem
                               in ngrok.get("problems") or []
                               for step in problem.get("steps") or []]},
                    {"name": "Discord modul (self-test bez tokenu)",
                     "ok": bool(discord.get("ok")),
                     "detail": discord.get("message", ""),
                     "steps": discord.get("live_test_steps") or []},
                ]
                status_now = bot.status()
                status_now["tunnel"] = bot.tunnel.status()
                for row in _platform_status(bot, status_now):
                    if row["id"] in ("kick", "youtube"):
                        checks.append({
                            "name": row["label"],
                            "ok": row["state"] == "connected",
                            "detail": row["detail"],
                            "steps": ([row["action_text"]]
                                      if row["action_text"] else [])})
                failed = [name for name, state in refresh.items()
                          if isinstance(state, dict)
                          and state.get("failed")]
                if failed:
                    checks.append({
                        "name": "Automatické obnovenie tokenov",
                        "ok": False,
                        "detail": ("Obnovenie tokenu zlyhalo pre: "
                                   + ", ".join(failed)
                                   + ". Pripoj platformu znova "
                                     "v Pripojení platforiem."),
                        "steps": []})
                self._json(200, {"ok": report.get("ok"),
                                 "checks": checks,
                                 "warnings": report.get("warnings")})
            elif path == "/api/analytics":
                from . import analytics
                try:
                    days = int((parse_qs(parsed.query).get("days")
                                or ["30"])[0])
                except ValueError:
                    days = 30
                self._json(200, analytics.summary(
                    days=max(1, min(365, days))))
            elif path == "/api/scheduler":
                from . import scheduler
                self._json(200, {"streams":
                                 scheduler.list_streams()})
            elif path == "/api/overview":
                from . import overview
                try:
                    days = int((parse_qs(parsed.query).get("days")
                                or ["30"])[0])
                except ValueError:
                    days = 30
                self._json(200, overview.build_overview(
                    bot, days=max(1, min(365, days))))
            elif path == "/api/chat-feed":
                query = parse_qs(parsed.query)
                try:
                    after = int((query.get("after") or ["0"])[0])
                except ValueError:
                    after = 0
                feed = getattr(bot, "chat_feed", None)
                if feed is None:
                    self._json(200, {"messages": [], "last_id": 0,
                                     "count": 0})
                else:
                    self._json(200, feed.messages(
                        after_id=after,
                        platform=(query.get("platform") or [""])[0]))
            elif path == "/api/backup/status":
                from . import backup
                self._json(200, backup.auto_backup_status(
                    load_config()))
            elif path.startswith("/api/background/file/"):
                # Lokálny obrázok pozadia – len prihlásenému/lokálne,
                # názov sa hľadá v priečinku backgrounds (nie cesta).
                name = unquote(path.rsplit("/", 1)[-1])
                found = appearance.background_file_path(name)
                if found is None:
                    self._json(404, {"error": "Obrázok pozadia sa "
                                              "nenašiel."})
                else:
                    file_path, content_type = found
                    self._send(200, file_path.read_bytes(),
                               content_type)
            elif path == "/api/support":
                cfg = load_config()
                self._json(200, {"ok": True,
                                 "support": extras.normalize_support(
                                     cfg.get("support")),
                                 "links": extras.support_links(cfg),
                                 "issues_url": extras.ISSUES_URL,
                                 "releases_url": extras.RELEASES_URL,
                                 "changelog_url": extras.CHANGELOG_URL})
            elif path == "/api/tiktok":
                self._json(200, {"ok": True,
                                 "tiktok": extras.tiktok_status(
                                     load_config())})
            elif path == "/api/sound-alerts/custom":
                from . import sound_alerts as _sa
                self._json(200, {"ok": True,
                                 "sounds": _sa.custom_sound_list()})
            elif path == "/api/feedback/export":
                if not self._is_local() and not server_mode():
                    self._json(403, {"error": "Export sa dá stiahnuť "
                                              "len lokálne na počítači."})
                else:
                    self._send(200, extras.feedback_export(),
                               "text/plain; charset=utf-8",
                               {"Content-Disposition":
                                "attachment; filename="
                                "n1ght-bot-hlasenie-chyby.txt"})
            elif path == "/api/backup/export":
                if not self._is_local() and not server_mode():
                    self._json(403, {"error": "Záloha sa dá stiahnuť "
                                              "len lokálne na počítači."})
                else:
                    from . import backup
                    self._send(200, backup.export_backup_bytes(),
                               "application/json; charset=utf-8",
                               {"Content-Disposition":
                                "attachment; filename="
                                + backup.backup_filename()})
            elif path == "/api/mobile/qr.svg":
                url = mobile_url(bot)
                if not url:
                    self._json(404, {"error": "Tunelová adresa nie je "
                                              "nastavená."})
                else:
                    self._send(200, qr.qr_svg(url).encode(),
                               "image/svg+xml; charset=utf-8")
            else:
                self._json(404, {"error": "not found"})

        def _handle_oauth_callback(self, path, parsed):
            platform = path.rsplit("/", 1)[-1]
            query = parse_qs(parsed.query)
            code = (query.get("code") or [""])[0]
            state = (query.get("state") or [""])[0]
            if not code:
                error = (query.get("error_description") or query.get("error")
                         or ["chýba autorizačný kód"])[0]
                self._send(400, _oauth_result_page(
                    False, f"Platforma vrátila chybu: {error}"),
                    "text/html; charset=utf-8")
                return
            ok, message = oauth.exchange_code(platform, code, state)
            if ok and bot.enable_platform(platform):
                message += (f" Platforma {platform} je zároveň zapnutá "
                            f"v kategórii 📊 Prehľad (sekcia Platformy).")
            bot.log(message)
            self._send(200 if ok else 400, _oauth_result_page(ok, message),
                       "text/html; charset=utf-8")

        # ----------------------------------------------------------- POST
        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            raw = self.rfile.read(length) if length else b"{}"
            path = urlparse(self.path).path
            if path == "/webhook/kick":
                self._handle_kick_webhook(raw)
                return
            try:
                data = json.loads(raw or b"{}")
            except ValueError:
                data = {}
            if path == "/api/login":
                self._handle_login(data)
                return
            if path == "/api/setup-password":
                self._handle_setup_password(data)
                return
            if not self._require_auth(path):
                return
            # CSRF: vlastná hlavička, ktorú cudzí web nevie poslať
            # (cookie je navyše SameSite=Lax). Platí aj lokálne.
            if self.headers.get("X-N1GHT-Dashboard") != "1":
                self._json(403, {"error": "Chýba bezpečnostná hlavička."})
                return
            local_only = (
                path in ("/api/setup", "/api/connect",
                         "/api/kick/register-webhooks",
                         "/api/kick/start-tunnel", "/api/widgets/settings",
                         "/api/test-command", "/api/update/apply",
                         "/api/discord/test", "/api/discord/refresh",
                         "/api/app/autostart", "/api/app/settings", "/api/import-settings",
                         "/api/background/upload",
                         "/api/notifications/test", "/api/test-stream",
                         "/api/backup/run-now",
                         "/api/youtube-module/settings",
                         "/api/youtube-module/check",
                         "/api/youtube-module/moderate",
                         "/api/youtube-module/delete", "/api/support/settings",
                         "/api/tiktok/settings",
                         "/api/sound-alerts/upload",
                         "/api/sound-alerts/delete")
                # V server režime je dashboard vzdialený zámerne a
                # Setup sa robí cez web – obmedzenie platí pre desktop.
                and not server_mode())
            if local_only and not self._is_local():
                self._json(403, {"error": "Toto sa dá nastaviť len "
                                          "lokálne na počítači."})
                return
            if path == "/api/language":
                cfg = load_config()
                app = cfg.setdefault("app", {})
                if not isinstance(app, dict):
                    app = {}
                    cfg["app"] = app
                if "language" in data:
                    app["language"] = i18n.normalize(data.get("language"))
                if "bot_language" in data:
                    choice = str(data.get("bot_language") or "same")
                    app["bot_language"] = (
                        "same" if choice.strip().lower() in ("", "same")
                        else i18n.normalize(choice))
                save_config(cfg)
                bot.reload_config()
                self._json(200, {"ok": True,
                                 **i18n.frontend_payload(cfg)})
            elif path == "/api/theme":
                cfg = load_config()
                app = cfg.setdefault("app", {})
                if not isinstance(app, dict):
                    app = {}
                    cfg["app"] = app
                app["theme"] = normalize_theme(data.get("theme"))
                save_config(cfg)
                bot.reload_config()
                self._json(200, {"ok": True, "theme": app["theme"]})
            elif path == "/api/layout":
                cfg = load_config()
                app = cfg.setdefault("app", {})
                if not isinstance(app, dict):
                    app = {}
                    cfg["app"] = app
                app["layout"] = normalize_layout(data.get("layout"))
                save_config(cfg)
                bot.reload_config()
                self._json(200, {"ok": True, "layout": app["layout"]})
            elif path == "/api/accent":
                color = str(data.get("accent_color") or "").strip()
                if color and not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
                    self._json(400, {"ok": False, "message":
                                     "Farba musí byť vo formáte #rrggbb."})
                    return
                cfg = load_config()
                app = cfg.setdefault("app", {})
                if not isinstance(app, dict):
                    app = {}
                    cfg["app"] = app
                app["accent_color"] = color
                save_config(cfg)
                bot.reload_config()
                self._json(200, {"ok": True, "accent_color": color,
                                 "message": ("Vlastná farba akcentu "
                                             "uložená." if color else
                                             "Vlastná farba zrušená, "
                                             "platí farba témy.")})
            elif path == "/api/logout":
                self._json(200, {"ok": True}, {"Set-Cookie":
                           auth.cookie_header("", secure=self._cookie_secure(),
                                              max_age=0)})
            elif path == "/api/change-password":
                self._handle_change_password(data)
            elif path == "/api/config":
                # Potvrdené patch notes nesmie prepísať starší config
                # načítaný v dashboarde pred potvrdením okna.
                stored = load_config()
                stored_app = stored.get("app") or {}
                data_app = data.setdefault("app", {})
                if isinstance(data_app, dict):
                    for key in ("language", "bot_language", "theme", "accent_color", "layout", "background"):
                        if key not in data_app and key in stored_app:
                            data_app[key] = stored_app[key]
                for section in ("desktop_notifications", "backup",
                                "youtube_module"):
                    if section not in data and section in stored:
                        data[section] = stored[section]
                stored_seen = patch_notes.seen_version(stored)
                if stored_seen and patch_notes.version_key(
                        patch_notes.seen_version(data)) < \
                        patch_notes.version_key(stored_seen):
                    patch_notes.acknowledge(data, current=stored_seen)
                save_config(data)
                bot.reload_config()
                self._json(200, {"ok": True})
            elif path == "/api/patch-notes/ack":
                cfg = patch_notes.acknowledge(load_config())
                save_config(cfg)
                bot.reload_config()
                self._json(200, {"ok": True,
                                 "seen_version": __version__})
            elif path == "/api/setup":
                values = {k: v for k, v in (data.get("values") or {}).items()
                          if isinstance(v, str) and v.strip()}
                for key in data.get("clear") or []:
                    values[key] = ""
                allowed = {key for key, _, _ in secrets_store.SETUP_FIELDS}
                values = {k: v for k, v in values.items() if k in allowed}
                secrets_store.save_values(values)
                bot.log("Setup uložený lokálne do .env.")
                self._json(200, {"ok": True, "setup": _setup_status(bot)})
            elif path == "/api/connect":
                platform = data.get("platform", "")
                if oauth.uses_public_redirect() and \
                        not bot.tunnel.status()["running"]:
                    # Callback ide cez verejnú tunelovú adresu; bez
                    # bežiaceho tunela by sa prehliadač nemal kam vrátiť.
                    self._json(400, {"url": "", "error": (
                        "Najprv klikni Spustiť tunel – OAuth redirect ide "
                        "cez verejnú tunelovú adresu a bez bežiaceho tunela "
                        "by sa pripojenie nemalo kam vrátiť.")})
                else:
                    url, error = oauth.authorize_url(platform)
                    self._json(200 if url else 400,
                               {"url": url, "error": error})
            elif path == "/api/kick/register-webhooks":
                ok, message = oauth.register_kick_webhooks()
                if ok and bot.enable_platform("kick"):
                    message += (" Platforma kick je zároveň zapnutá v kategórii "
                                "📊 Prehľad (bez toho bot príkazy ignoruje).")
                bot.log(message)
                self._json(200 if ok else 400, {"ok": ok, "message": message})
            elif path == "/api/kick/start-tunnel":
                ok, message = bot.tunnel.start()
                bot.log(message)
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "setup": _setup_status(bot)})
            elif path == "/api/tunnel/settings":
                ok, message = bot.set_tunnel_settings(
                    bool(data.get("autostart")))
                bot.log(message)
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "tunnel_autostart": bot.tunnel_autostart()})
            elif path == "/api/update/check":
                self._json(200, updater.check_for_update())
            elif path == "/api/update/apply":
                ok, message = updater.apply_update()
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message})
                if ok:
                    # Pomocný skript čaká na koniec tohto procesu,
                    # potom nahradí .exe a spustí novú verziu.
                    server = getattr(self, "server_ref", None) \
                        or self.server
                    threading.Timer(0.5, server.shutdown).start()
                    threading.Timer(0.6, desktop.close_window).start()
                    # Poistka: ak by vypínanie niekde viselo,
                    # proces po 15 s skončí natvrdo, inak pomocný
                    # skript nikdy nenahradí zamknuté .exe a nová
                    # verzia sa nezapne (hlásené 2.1.2027).
                    threading.Timer(15, os._exit, args=(0,)).start()
            elif path == "/api/app/settings":
                cfg = load_config()
                app_cfg = cfg.setdefault("app", {})
                if "update_notifications" in data:
                    app_cfg["update_notifications"] = bool(
                        data.get("update_notifications"))
                if "minimize_to_tray" in data:
                    app_cfg["minimize_to_tray"] = bool(
                        data.get("minimize_to_tray"))
                save_config(cfg)
                desktop.set_minimize_to_tray(
                    app_cfg.get("minimize_to_tray", True) is not False)
                self._json(200, {
                    "ok": True,
                    "message": "Nastavenia aplikácie uložené.",
                    "update_notifications":
                        app_cfg.get("update_notifications", True),
                    "minimize_to_tray":
                        app_cfg.get("minimize_to_tray", True)})
            elif path == "/api/app/autostart":
                ok, message = desktop.set_autostart(
                    bool(data.get("enabled")))
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "autostart": desktop.autostart_enabled()})
            elif path == "/api/import-settings":
                ok, message, copied = importer.import_from(
                    str(data.get("path", "")))
                if ok:
                    bot.log("Import nastavení zo starého priečinka: "
                            + ", ".join(copied))
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "copied": copied, "restart_needed": ok})
            elif path == "/api/shutdown":
                self._handle_shutdown()
            elif path == "/api/widgets/settings":
                ok, message = bot.set_widget_settings(
                    data.get("id", ""), bool(data.get("autostart")),
                    data.get("path", ""))
                bot.log(message)
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "widgets": bot.widgets.status()})
            elif path.startswith("/api/widgets/"):
                parts = path.strip("/").split("/")
                if len(parts) == 4 and parts[3] in ("start", "stop"):
                    action = getattr(bot.widgets, parts[3])
                    ok, message = action(parts[2])
                    bot.log(message)
                    self._json(200 if ok else 400,
                               {"ok": ok, "message": message,
                                "widgets": bot.widgets.status()})
                else:
                    self._json(404, {"error": "not found"})
            elif path.startswith("/api/giveaway/"):
                giveaway = bot.interactive.giveaway
                action = path.rsplit("/", 1)[-1]
                battle_info = None
                chance_settings = None
                if action == "start":
                    mode, weights = _chance_settings(data)
                    ok, message = _start_giveaway(
                        giveaway, data, mode, weights)
                    if "chance_mode" in data or "tier_weights" in data:
                        # Šance z dashboardu si zapamätaj aj na nabudúce
                        # (rovnaký vzor ako aréna/zvuk nižšie).
                        try:
                            chance_settings = _save_chance_settings(
                                bot, mode, weights)
                        except OSError as exc:
                            bot.log("Šance giveaway sa nepodarilo uložiť "
                                    f"do configu: {exc}")
                elif action == "stop":
                    ok, message = giveaway.stop()
                elif action == "draw":
                    ok, message = giveaway.draw()
                elif action == "redraw":
                    ok, message = giveaway.draw(redraw=True)
                elif action in ("battle", "battle-redraw"):
                    settings = load_config().get("giveaway_battle") or {}
                    ok, message, battle_info = giveaway.start_battle(
                        redraw=action == "battle-redraw",
                        arena=settings.get("arena", "gladiator"),
                        sound=bool(settings.get("sound")))
                elif action == "arena":
                    # Vzhľad arény + zvuk battle animácie; uloží sa do
                    # config.json a widget si ho prečíta pri ďalšej bitke.
                    from .giveaway import normalize_arena
                    arena = normalize_arena(data.get("arena"))
                    sound = bool(data.get("sound"))
                    cfg = load_config()
                    cfg["giveaway_battle"] = {"arena": arena, "sound": sound}
                    save_config(cfg)
                    if isinstance(getattr(bot, "config", None), dict):
                        bot.config["giveaway_battle"] = cfg["giveaway_battle"]
                    names = {"gladiator": "🏟️ Gladiátorská",
                             "night": "🌙 Nočná", "winter": "❄️ Zimná",
                             "lava": "🌋 Lávová"}
                    ok = True
                    message = (f"Aréna battle animácie: {names[arena]}, "
                               f"zvuk {'zapnutý' if sound else 'vypnutý'}.")
                elif action in ("chance", "chance-settings"):
                    # Šance pri losovaní (rovnaká / podľa tieru suba);
                    # uloží sa do configu ako aréna/zvuk, do chatu nejde.
                    mode, weights = _chance_settings(data)
                    try:
                        chance_settings = _save_chance_settings(
                            bot, mode, weights)
                    except OSError as exc:
                        ok, message = False, (
                            f"Šance giveaway sa nepodarilo uložiť: {exc}")
                    else:
                        ok = True
                        message = (
                            "Šance giveaway: rovnaká šanca pre všetkých."
                            if mode == "equal" else
                            "Šance giveaway podľa tieru suba: "
                            f"Tier 1 {_fmt_weight(weights['tier1'])}×, "
                            f"Tier 2 {_fmt_weight(weights['tier2'])}×, "
                            f"Tier 3 {_fmt_weight(weights['tier3'])}×.")
                elif action == "set-tier":
                    # Ručné nastavenie tieru účastníka z dashboardu.
                    try:
                        tier = int(data.get("tier"))
                    except (TypeError, ValueError):
                        tier = -1
                    platform = str(data.get("platform") or "")
                    user = str(data.get("user") or "")
                    if tier not in (0, 1, 2, 3):
                        ok, message = False, (
                            "Tier musí byť 0–3 (0 = bez tieru).")
                    elif callable(getattr(giveaway, "set_tier", None)):
                        ok, message = giveaway.set_tier(platform, user, tier)
                    elif callable(getattr(giveaway, "set_sub", None)):
                        # Backend tiery ešte nepozná – aspoň sub/nie sub,
                        # nech dashboard nespadne ani neklame.
                        ok, message = giveaway.set_sub(
                            platform, user, tier > 0)
                        if ok:
                            message += (" (Backend zatiaľ nepozná tiery, "
                                        "uložené len ako sub/nie sub.)")
                    else:
                        ok, message = False, (
                            "Nastavenie tieru nie je dostupné.")
                elif action == "toggle-sub":
                    ok, message = giveaway.set_sub(
                        str(data.get("platform") or ""),
                        str(data.get("user") or ""),
                        bool(data.get("sub")))
                else:
                    ok, message = False, "Neznáma akcia."
                if ok and action == "start" and not any(
                        bot.config["platforms"].get(name, {}).get("enabled")
                        for name in bot.adapters):
                    message += (" ⚠️ Pozor: žiadna platforma nie je zapnutá "
                                "(kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu "
                                "prihlásiť.")
                if ok and action in ("toggle-sub", "set-tier", "arena",
                                     "chance", "chance-settings"):
                    bot.log(message)  # len do logov, nie do chatu
                elif ok:
                    # Klasický draw/start/stop oznamuje hneď; pri battle
                    # ide hneď len ohlásenie bitky, výherca až po animácii.
                    bot.announce(message)
                    if isinstance(battle_info, dict) and \
                            battle_info.get("winner_message"):
                        # Oneskorenie nesmie byť kratšie než animácia:
                        # ber väčšie z duration/announce_delay + 1 s rezerva.
                        delay = max(
                            _safe_float(battle_info.get("duration"), 0.0),
                            _safe_float(battle_info.get("announce_delay"),
                                        0.0), 0.0) + 1
                        timer = threading.Timer(
                            delay, bot.announce,
                            args=(battle_info["winner_message"],))
                        timer.daemon = True
                        timer.start()
                        bot.log(f"Battle animácia spustená "
                                f"({delay - 1:.0f} s), výherca "
                                f"@{battle_info.get('winner', '?')} sa "
                                f"oznámi po nej.")
                else:
                    bot.log(message)
                payload = {"ok": ok, "message": message,
                           "giveaway": giveaway.status()}
                if action == "arena":
                    payload["giveaway_battle"] = (
                        load_config().get("giveaway_battle") or {})
                if chance_settings is not None:
                    payload["giveaway_settings"] = chance_settings
                self._json(200 if ok else 400, payload)
            elif path.startswith("/api/outro/"):
                action = path.rsplit("/", 1)[-1]
                if action == "play":
                    ok, message = bot.outro.play()
                elif action == "reset":
                    ok, message = bot.outro.reset()
                elif action == "add":
                    ok, message = bot.outro.add_manual(
                        data.get("user", ""), data.get("action", "thanks"),
                        data.get("detail", ""))
                else:
                    ok, message = False, "Neznáma akcia."
                bot.log(message)
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "outro": bot.outro.status()})
            elif path == "/api/shop/done":
                try:
                    purchase_id = int(data.get("id"))
                except (TypeError, ValueError):
                    purchase_id = -1
                ok = bot.interactive.shop.mark_done(purchase_id)
                message = ("Nákup označený ako vybavený." if ok
                           else "Nákup sa nenašiel.")
                bot.log(message)
                self._json(200 if ok else 404,
                           {"ok": ok, "message": message,
                            "shop_purchases":
                                bot.interactive.shop.purchases()})
            elif path == "/api/discord/refresh":
                # Servery/kanály pre výber v dashboarde (REST dotaz).
                self._json(200, {"ok": True,
                                 "discord": bot.discord.refresh_guilds()})
            elif path == "/api/discord/test":
                kind = str(data.get("kind", "")).strip().lower()
                if kind in ("live", "welcome"):
                    # Test podľa aktuálnych nastavení (embed, farba,
                    # ping roly) – najprv ulož nastavenia.
                    ok, message = bot.discord.send_test(kind)
                    if not ok:
                        message = ("Test zlyhal – skontroluj token, "
                                   "ID kanála a oprávnenia bota "
                                   "(pozri Logy).")
                else:
                    channel_id = str(data.get("channel_id", "")).strip()
                    ok = bot.discord.send_message(
                        channel_id,
                        content="🌙 Test z N1GHT Bot appky – Discord "
                                "modul funguje!")
                    message = ("Testovacia správa odoslaná na Discord."
                               if ok else
                               "Test zlyhal – skontroluj token, ID "
                               "kanála a oprávnenia bota "
                               "(pozri Logy).")
                bot.log(message)
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "discord": bot.discord.status()})
            elif path == "/api/sound-alerts/test":
                name = str(data.get("name", "fanfara")).strip().lower()
                settings = bot.config.get("sound_alerts", {})
                ok, reason = bot.interactive.sound_alerts.try_enqueue(
                    name, "dashboard", "dashboard",
                    {**settings, "cooldown_seconds": 0,
                     "user_cooldown_seconds": 0})
                message = (f"Zvuk {name} zaradený do widgetu."
                           if ok else f"Zvuk sa nepodarilo zaradiť: {reason}")
                bot.log(message)
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message})
            elif path == "/api/scheduler":
                from . import scheduler
                action = str(data.get("action") or "add")
                try:
                    if action == "remove":
                        ok = scheduler.remove_stream(
                            str(data.get("id") or ""))
                        message = ("Stream zmazaný z plánovača."
                                   if ok else "Stream sa nenašiel.")
                    else:
                        settings = load_config().get("scheduler") or {}
                        stream = scheduler.add_stream(
                            str(data.get("title") or ""),
                            str(data.get("when") or ""),
                            offsets=settings.get(
                                "announce_offsets_minutes") or [60, 15],
                            message=settings.get("message") or "")
                        ok = True
                        message = (f"Stream „{stream['title']}“ "
                                   f"naplánovaný na "
                                   f"{stream['starts_at'][:16].replace('T', ' ')}.")
                except ValueError as exc:
                    ok, message = False, str(exc)
                bot.log(message)
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "streams": scheduler.list_streams()})
            elif path == "/api/backup/import":
                if not self._is_local() and not server_mode():
                    self._json(403, {"ok": False, "message":
                                     "Záloha sa dá obnoviť len "
                                     "lokálne na počítači."})
                else:
                    from . import backup
                    from .config import ROOT
                    report = backup.import_backup(ROOT, data)
                    ok = bool(report.get("ok", report.get("imported")))
                    message = report.get("message") or (
                        "Záloha obnovená: "
                        + ", ".join(report.get("imported") or [])
                        + ". Zavri a znova otvor appku, aby sa "
                          "obnovené body a nastavenia načítali."
                        if ok else "Obnova zálohy zlyhala: "
                        + str(report.get("error") or ""))
                    if ok:
                        bot.reload_config()
                    bot.log(message)
                    self._json(200 if ok else 400,
                               {"ok": ok, "message": message,
                                "report": report})
            elif path == "/api/demo":
                from . import health
                kind = str(data.get("kind") or "")
                cfg = load_config()
                if kind == "sound":
                    result = health.demo_sound_alert(
                        bot.interactive.sound_alerts)
                elif kind == "follower-goal":
                    result = health.demo_follower_goal(cfg)
                elif kind == "follow-shoutout":
                    result = health.demo_follow_shoutout(cfg)
                elif kind == "loyalty":
                    result = health.demo_loyalty(cfg)
                elif kind == "discord":
                    result = health.discord_self_test(config=cfg)
                    result.setdefault(
                        "message",
                        "Discord modul prešiel self-testom bez "
                        "reálneho tokenu. Živý test: vlož vlastný "
                        "bot token v kategórii Discord a pošli "
                        "testovaciu správu."
                        if result.get("ok") else
                        "Discord modul self-testom neprešiel, "
                        "pozri Logy.")
                else:
                    result = {"ok": False,
                              "message": "Neznámy demo test."}
                bot.log(result.get("message", "Demo test."))
                self._json(200 if result.get("ok") else 400, result)
            elif path == "/api/background":
                background = appearance.normalize_background(data)
                if str(data.get("type") or "").lower() == "image" \
                        and background["type"] != "image":
                    self._json(400, {"ok": False, "message":
                                     "Obrázok pozadia musí byť "
                                     "https URL bez tokenu (bez "
                                     "otázníka v adrese) alebo "
                                     "nahraný lokálny súbor."})
                    return
                cfg = load_config()
                app = cfg.setdefault("app", {})
                if not isinstance(app, dict):
                    app = {}
                    cfg["app"] = app
                app["background"] = background
                save_config(cfg)
                bot.reload_config()
                self._json(200, {"ok": True, "background": background,
                                 "message": "Pozadie aplikácie "
                                            "uložené."})
            elif path == "/api/background/upload":
                ok, message, name = appearance.save_background_image(
                    str(data.get("data_base64") or ""),
                    str(data.get("filename") or ""))
                if not ok:
                    self._json(400, {"ok": False, "message": message})
                    return
                cfg = load_config()
                app = cfg.setdefault("app", {})
                if not isinstance(app, dict):
                    app = {}
                    cfg["app"] = app
                background = appearance.normalize_background(
                    {**(app.get("background") or {}), "type": "image",
                     "image_file": name, "image_url": ""})
                app["background"] = background
                save_config(cfg)
                bot.reload_config()
                self._json(200, {"ok": True, "background": background,
                                 "message": message})
            elif path == "/api/chat-feed/clear":
                feed = getattr(bot, "chat_feed", None)
                count = feed.clear() if feed is not None else 0
                self._json(200, {"ok": True, "cleared": count,
                                 "message": "Prehľad chatu vymazaný."})
            elif path == "/api/notifications/settings":
                cfg = load_config()
                current = cfg.get("desktop_notifications") or {}
                if not isinstance(current, dict):
                    current = {}
                for key in ("enabled", "follow", "sub", "raid"):
                    if key in data:
                        current[key] = bool(data.get(key))
                cfg["desktop_notifications"] = current
                save_config(cfg)
                bot.reload_config()
                self._json(200, {"ok": True,
                                 "desktop_notifications": current,
                                 "message": "Nastavenie notifikácií "
                                            "uložené."})
            elif path == "/api/notifications/test":
                from .desktop_notifications import DesktopNotifier
                notifier = getattr(bot, "desktop_notifications", None)
                if notifier is None:
                    notifier = DesktopNotifier(on_log=bot.log)
                result = notifier.test(load_config())
                bot.log(result.get("message", "Test notifikácie."))
                self._json(200, {"ok": bool(result.get("ok")),
                                 **result})
            elif path == "/api/backup/auto":
                from . import backup
                cfg = load_config()
                current = cfg.get("backup") or {}
                if not isinstance(current, dict):
                    current = {}
                if "auto_weekly" in data:
                    current["auto_weekly"] = bool(
                        data.get("auto_weekly"))
                if "keep" in data:
                    current["keep"] = backup.auto_backup_settings(
                        {"backup": {"keep": data.get("keep")}})["keep"]
                cfg["backup"] = current
                save_config(cfg)
                bot.reload_config()
                self._json(200, {"ok": True,
                                 **backup.auto_backup_status(cfg),
                                 "message": "Nastavenie automatickej "
                                            "zálohy uložené."})
            elif path == "/api/backup/run-now":
                from . import backup
                cfg = load_config()
                try:
                    report = backup.run_auto_backup(
                        config=cfg, force=True)
                except OSError as exc:
                    self._json(400, {"ok": False,
                                     "message": "Zálohu sa "
                                                "nepodarilo uložiť: "
                                                + str(exc)})
                    return
                if report.get("created"):
                    settings = cfg.setdefault("backup", {})
                    if isinstance(settings, dict):
                        settings["last_auto_backup"] = \
                            report["created_at"]
                    save_config(cfg)
                    bot.reload_config()
                message = ("Záloha uložená do priečinka backups: "
                           + str(report.get("file", "")))
                bot.log(message)
                self._json(200, {"ok": True, "report": report,
                                 **backup.auto_backup_status(cfg),
                                 "message": message})
            elif path == "/api/test-stream":
                from . import test_stream
                result = test_stream.simulate(
                    str(data.get("kind") or ""), bot=bot,
                    config=load_config())
                bot.log(result.get("message", "Testovací režim."))
                self._json(200 if result.get("ok") else 400, result)
            elif path == "/api/youtube-module/settings":
                from .youtube_module import settings_from_config
                cfg = load_config()
                current = cfg.get("youtube_module") or {}
                if not isinstance(current, dict):
                    current = {}
                for key in ("enabled", "notify_new_comments",
                            "notify_new_videos", "auto_moderation",
                            "block_links"):
                    if key in data:
                        current[key] = bool(data.get(key))
                for key in ("check_interval_minutes", "max_videos",
                            "auto_action", "banned_words"):
                    if key in data:
                        current[key] = data.get(key)
                cfg["youtube_module"] = settings_from_config(
                    {"youtube_module": current})
                save_config(cfg)
                bot.reload_config()
                message = "Nastavenie YouTube modulu uložené."
                bot.log(message)
                self._json(200, {"ok": True, "message": message,
                                 "youtube_module":
                                 bot.youtube_module.status()})
            elif path == "/api/youtube-module/check":
                result = bot.youtube_module.check_now(manual=True)
                self._json(200 if result.get("ok") else 400, result)
            elif path == "/api/youtube-module/moderate":
                ok, message = bot.youtube_module.moderate(
                    str(data.get("id") or ""),
                    str(data.get("action") or ""),
                    ban_author=bool(data.get("ban_author")))
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "youtube_module":
                            bot.youtube_module.status()})
            elif path == "/api/youtube-module/delete":
                ok, message = bot.youtube_module.delete_comment(
                    str(data.get("id") or ""))
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "youtube_module":
                            bot.youtube_module.status()})
            elif path == "/api/support/settings":
                support = extras.normalize_support(data)
                if data.get("enabled") and not support["enabled"]:
                    self._json(400, {"ok": False, "message":
                                     "Vyplň platný https odkaz na "
                                     "Ko-fi alebo Patreon."})
                    return
                cfg = load_config(); cfg["support"] = support
                save_config(cfg); bot.reload_config()
                self._json(200, {"ok": True, "support": support,
                                 "links": extras.support_links(cfg),
                                 "message": "Nastavenie podpory uložené."})
            elif path == "/api/tiktok/settings":
                tiktok = extras.normalize_tiktok(data)
                if data.get("username") and not tiktok["username"]:
                    self._json(400, {"ok": False, "message":
                                     "TikTok meno môže mať len písmená, "
                                     "čísla, bodku a podčiarkovník."})
                    return
                cfg = load_config(); cfg["tiktok"] = tiktok
                cfg.setdefault("platforms", {})["tiktok"] = {
                    "enabled": tiktok["enabled"],
                    "channel": tiktok["username"]}
                save_config(cfg); bot.reload_config()
                self._json(200, {"ok": True,
                                 "tiktok": extras.tiktok_status(cfg),
                                 "message": "TikTok nastavenie uložené."})
            elif path == "/api/sound-alerts/upload":
                import base64 as _b64
                from . import sound_alerts as _sa
                try:
                    raw = _b64.b64decode(
                        str(data.get("data_base64") or ""),
                        validate=True)
                except Exception:
                    raw = b""
                ok, message, name = _sa.save_custom_sound(
                    str(data.get("filename") or ""), raw)
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message, "name": name,
                            "sounds": _sa.custom_sound_list()})
            elif path == "/api/sound-alerts/delete":
                from . import sound_alerts as _sa
                ok, message = _sa.delete_custom_sound(
                    str(data.get("name") or ""))
                self._json(200 if ok else 400,
                           {"ok": ok, "message": message,
                            "sounds": _sa.custom_sound_list()})
            elif path == "/api/test-command":
                from .engine import ChatMessage
                bot.handle_message(ChatMessage(
                    platform=data.get("platform", "kick"),
                    user=data.get("user", "test"),
                    text=data.get("text", "!discord")))
                self._json(200, {"ok": True})
            else:
                self._json(404, {"error": "not found"})

        # ------------------------------------------------- vypnutie
        def _handle_shutdown(self):
            """Vypnutie bota zo stop-windows.bat (len lokálne).

            Cez tunel (ngrok) dashboard vidí aj internet, preto
            vypnutie povolíme len priamemu lokálnemu volaniu:
            loopback IP a žiadna X-Forwarded-For hlavička (tú
            pridáva ngrok/reverse proxy, lokálny skript nie).
            """
            if not self._is_local():
                self._json(403, {"error": "Vypnutie je povolené len "
                                          "lokálne z tohto počítača."})
                return
            bot.log("Vypínam aplikáciu.")
            self._json(200, {"ok": True,
                             "message": "Aplikácia sa vypína."})
            server = getattr(self, "server_ref", None) or self.server
            threading.Timer(0.3, server.shutdown).start()
            threading.Timer(0.4, desktop.close_window).start()
            # Poistka: vypnutie nesmie visieť tak, že pomôže len
            # Správca úloh (hlásené 2.1.2027).
            threading.Timer(12, os._exit, args=(0,)).start()

        # ------------------------------------------------- prihlasovanie
        def _handle_login(self, data):
            if not auth.password_is_set():
                self._json(400, {"error": "Heslo ešte nie je nastavené."})
                return
            key = self._client_key()
            locked = auth.login_locked(key)
            if locked:
                self._json(429, {"error": (
                    f"Príliš veľa zlých pokusov. Skús znova o {locked} s.")})
                return
            if auth.check_password(str(data.get("password", ""))):
                auth.record_success(key)
                bot.log("Prihlásenie do dashboardu.")
                self._json(200, {"ok": True}, self._session_headers())
            else:
                auth.record_failure(key)
                bot.log("Neúspešný pokus o prihlásenie do dashboardu.")
                self._json(401, {"error": "Nesprávne heslo."})

        def _handle_setup_password(self, data):
            if auth.password_is_set():
                self._json(400, {"error": "Heslo už je nastavené, prihlás sa."})
                return
            if not server_mode():
                self._json(400, {"error": (
                    "Vytvorenie hesla je dostupné len v server režime.")})
                return
            key = self._client_key()
            locked = auth.login_locked(key)
            if locked:
                self._json(429, {"error": (
                    f"Príliš veľa zlých pokusov. Skús znova o {locked} s.")})
                return
            if not auth.check_setup_code(str(data.get("code", ""))):
                auth.record_failure(key)
                self._json(401, {"error": "Nesprávny setup kód."})
                return
            password = str(data.get("password", ""))
            if password != str(data.get("password2", "")):
                self._json(400, {"error": "Heslá sa nezhodujú."})
                return
            ok, message = auth.set_password(password)
            if not ok:
                self._json(400, {"error": message})
                return
            auth.record_success(key)
            bot.log("Heslo dashboardu vytvorené cez setup kód.")
            self._json(200, {"ok": True, "message": message},
                       self._session_headers())

        def _handle_change_password(self, data):
            # Lokálne na PC súčasné heslo netreba (fyzický prístup
            # k PC = plná kontrola aj nad .env; zároveň je to cesta,
            # ako si heslo prvýkrát nastaviť pre mobil a ako ho
            # obnoviť, keď ho zabudneš). Vzdialene je povinné.
            if auth.password_is_set() and not self._is_local() \
                    and not auth.check_password(
                        str(data.get("current", ""))):
                self._json(401, {"error": "Súčasné heslo nesedí."})
                return
            password = str(data.get("password", ""))
            if password != str(data.get("password2", "")):
                self._json(400, {"error": "Nové heslá sa nezhodujú."})
                return
            ok, message = auth.set_password(password)
            if not ok:
                self._json(400, {"error": message})
                return
            bot.log("Heslo dashboardu zmenené.")
            # Nová session pre tento prehliadač; ostatné prestanú platiť.
            self._json(200, {"ok": True, "message": message},
                       self._session_headers())

        # -------------------------------------------------------- webhook
        def _handle_kick_webhook(self, raw):
            event_type = self.headers.get("Kick-Event-Type", "")
            if not oauth.verify_kick_webhook(self.headers, raw):
                # Aj do dashboard logov, nielen do konzoly – inak sa
                # odmietnutý podpis nedá odlíšiť od chýbajúceho webhooku.
                bot.log(f"[kick] webhook {event_type or '?'} odmietnutý: "
                        f"neplatný podpis.")
                self._json(401, {"error": "invalid signature"})
                return
            try:
                data = json.loads(raw or b"{}")
            except ValueError:
                data = {}
            if event_type == "chat.message.sent":
                sender = (data.get("sender") or {}).get("username", "?")
                bot.log(f"[kick] webhook prijatý: chat správa od "
                        f"@{sender}: {str(data.get('content', ''))[:80]}")
            else:
                bot.log(f"[kick] webhook prijatý: {event_type or '?'}")
            try:
                bot.adapters["kick"].handle_webhook(event_type, data)
            except Exception as exc:  # chyba handlera nesmie byť tichá
                bot.log(f"[kick] spracovanie webhooku {event_type} "
                        f"zlyhalo: {exc}")
                self._json(500, {"error": "handler failed"})
                return
            self._json(200, {"ok": True})

    return Handler


class _Server(ThreadingHTTPServer):
    daemon_threads = True  # vypnutie nečaká na visiace spojenia


def serve(bot: N1ghtStreamBot, host: str = "127.0.0.1", port: int = 8765) -> None:
    handler = make_handler(bot)
    server = _Server((host, port), handler)
    handler.server_ref = server
    print(f"N1GHT Bot aplikácia: http://{host}:{port}  (Ctrl+C = koniec)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


def serve_in_thread(bot: N1ghtStreamBot, host: str = "127.0.0.1",
                    port: int = 8765) -> _Server:
    """Dashboard vo vlákne – hlavné vlákno patrí oknu appky."""
    handler = make_handler(bot)
    server = _Server((host, port), handler)
    handler.server_ref = server
    threading.Thread(target=server.serve_forever,
                     name="dashboard", daemon=True).start()
    return server
