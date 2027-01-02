#!/usr/bin/env python3
"""N1GHT Spotify Now Playing widget pre OBS – zabudovaný v appke.

Od verzie 1.7.0 je Spotify widget súčasťou jednej inštalácie
N1GHT Bot: beží vo vlákne appky (netreba Python ani samostatný
priečinok) a nastavenie žije v priečinku bota v
spotify-widget/config.json. Staré nastavenie zo samostatného
priečinka sa pri prvom spustení prenesie (pozri widgets.py).

Lokálny server (len Python stdlib):
- /            -> widget stránka pre OBS Browser Source
- /setup       -> nastavenie (Client ID/Secret, Pripojiť Spotify)
- /callback    -> Spotify OAuth callback
- /api/now     -> JSON s aktuálne hranou pesničkou (pre widget)
- /api/status  -> JSON so stavom nastavenia (pre setup stránku)
- /api/save    -> POST uloženie Client ID/Secret
- /login       -> presmerovanie na Spotify autorizáciu

Tokeny sa ukladajú len lokálne do config.json vedľa tohto súboru.
Nikdy sa nevypisujú do logov.
"""
import base64
import json
import os
import secrets
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
PORT = 8888
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Predvolene vedľa modulu; appka nastaví priečinok bota cez
# set_config_path() pred spustením servera.
CONFIG_PATH = os.path.join(BASE_DIR, "spotify-widget", "config.json")


def set_config_path(path):
    global CONFIG_PATH
    CONFIG_PATH = str(path)
    folder = os.path.dirname(CONFIG_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    return CONFIG_PATH


def config_path():
    return CONFIG_PATH
REDIRECT_URI = f"http://{HOST}:{PORT}/callback"
SCOPES = "user-read-currently-playing user-read-playback-state"

_lock = threading.Lock()
_oauth_state = None
_token_cache = {"access_token": None, "expires_at": 0}
# Cache poslednej odpovede Spotify: viacero OBS zdrojov / kariet v prehliadači
# tak neposiela viac požiadaviek, než treba, a pri 429 sa čaká podľa
# Retry-After namiesto ďalšieho búchania na API.
_now_lock = threading.Lock()
_now_cache = {"data": None, "fetched_at": 0.0, "retry_until": 0.0}
NOW_CACHE_SECONDS = 0.7


def load_config():
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_config(cfg):
    folder = os.path.dirname(CONFIG_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    tmp = CONFIG_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
    os.replace(tmp, CONFIG_PATH)
    try:
        os.chmod(CONFIG_PATH, 0o600)
    except OSError:
        pass


def http_json(url, data=None, headers=None, method=None):
    status, payload, _headers = http_json_headers(url, data=data, headers=headers, method=method)
    return status, payload


def http_json_headers(url, data=None, headers=None, method=None):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            body = resp.read()
            if resp.status == 204 or not body:
                return resp.status, None, resp.headers
            return resp.status, json.loads(body.decode("utf-8")), resp.headers
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode("utf-8")), e.headers
        except Exception:
            return e.code, None, e.headers
    except (urllib.error.URLError, OSError, ValueError):
        return 0, None, {}


def basic_auth_header(client_id, client_secret):
    raw = f"{client_id}:{client_secret}".encode("utf-8")
    return "Basic " + base64.b64encode(raw).decode("ascii")


def get_access_token():
    """Vráti platný access token (z cache alebo cez refresh token), inak None."""
    with _lock:
        if _token_cache["access_token"] and time.time() < _token_cache["expires_at"] - 30:
            return _token_cache["access_token"]
        cfg = load_config()
        client_id = cfg.get("client_id")
        client_secret = cfg.get("client_secret")
        refresh = cfg.get("refresh_token")
        if not (client_id and client_secret and refresh):
            return None
        data = urllib.parse.urlencode({
            "grant_type": "refresh_token",
            "refresh_token": refresh,
        }).encode("utf-8")
        status, payload = http_json(
            "https://accounts.spotify.com/api/token",
            data=data,
            headers={
                "Authorization": basic_auth_header(client_id, client_secret),
                "Content-Type": "application/x-www-form-urlencoded",
            },
            method="POST",
        )
        if status != 200 or not payload or "access_token" not in payload:
            return None
        _token_cache["access_token"] = payload["access_token"]
        _token_cache["expires_at"] = time.time() + int(payload.get("expires_in", 3600))
        # Spotify môže vrátiť nový refresh token – uložiť
        if payload.get("refresh_token"):
            cfg["refresh_token"] = payload["refresh_token"]
            save_config(cfg)
        return _token_cache["access_token"]


def _cached_now(extra=None):
    """Posledná známa odpoveď s posunutým progressom, inak None."""
    data = _now_cache["data"]
    if not data:
        return None
    out = dict(data)
    age_ms = int((time.monotonic() - _now_cache["fetched_at"]) * 1000)
    if out.get("playing") and out.get("duration_ms"):
        out["progress_ms"] = min(out.get("progress_ms", 0) + age_ms, out["duration_ms"])
    if extra:
        out.update(extra)
    return out


def now_playing():
    # Zámok držíme počas celej požiadavky: súbežné volania (viacero OBS
    # zdrojov) sa tak zlúčia do jednej požiadavky na Spotify.
    with _now_lock:
        now = time.monotonic()
        if _now_cache["data"] and now - _now_cache["fetched_at"] < NOW_CACHE_SECONDS:
            return _cached_now()
        if now < _now_cache["retry_until"]:
            retry_ms = int((_now_cache["retry_until"] - now) * 1000)
            return _cached_now({"retry_after_ms": retry_ms}) or {
                "connected": True, "playing": False, "retry_after_ms": retry_ms}
        result = _fetch_now_playing()
        if result is not None:
            _now_cache["data"] = result
            _now_cache["fetched_at"] = time.monotonic()
            return dict(result)
        # 429 alebo iná chyba: nechaj posledný známy stav, nech widget
        # nebliká, a povedz klientovi, kedy sa má ozvať znova.
        retry_ms = max(1000, int((_now_cache["retry_until"] - time.monotonic()) * 1000))
        return _cached_now({"retry_after_ms": retry_ms}) or {
            "connected": True, "playing": False, "retry_after_ms": retry_ms}


def _fetch_now_playing():
    """Jedna požiadavka na Spotify. None = chyba/429 (rieši volajúci)."""
    token = get_access_token()
    if not token:
        return {"connected": False, "playing": False}
    status, payload, headers = http_json_headers(
        "https://api.spotify.com/v1/me/player/currently-playing",
        headers={"Authorization": f"Bearer {token}"},
    )
    if status == 429:
        # Spotify počíta limit v 30-sekundovom okne a v Retry-After povie,
        # koľko čakať. Bez hlavičky čakáme 5 s, najviac minútu.
        try:
            wait = float(headers.get("Retry-After") or 5)
        except (TypeError, ValueError):
            wait = 5
        _now_cache["retry_until"] = time.monotonic() + min(max(wait, 1), 60)
        return None
    if status == 204 or not payload:
        return {"connected": True, "playing": False}
    if status == 401:
        with _lock:
            _token_cache["access_token"] = None
            _token_cache["expires_at"] = 0
        return {"connected": True, "playing": False}
    if status != 200:
        _now_cache["retry_until"] = time.monotonic() + 3
        return None
    item = payload.get("item") or {}
    artists = ", ".join(a.get("name", "") for a in item.get("artists", []))
    images = (item.get("album") or {}).get("images") or []
    cover = images[0]["url"] if images else None
    return {
        "connected": True,
        "playing": bool(payload.get("is_playing")),
        "title": item.get("name", ""),
        "artist": artists,
        "album": (item.get("album") or {}).get("name", ""),
        "cover": cover,
        "progress_ms": payload.get("progress_ms") or 0,
        "duration_ms": item.get("duration_ms") or 0,
        "track_id": item.get("id"),
    }


WIDGET_HTML = """<!DOCTYPE html>
<html lang="sk">
<head>
<meta charset="utf-8">
<title>N1GHT Spotify Widget</title>
<style>
  * { margin:0; padding:0; box-sizing:border-box; }
  html, body { background: transparent; overflow: hidden; font-family: 'Segoe UI', Arial, sans-serif; }
  #wrap { transform-origin: top left; padding: 10px; }
  #card {
    width: 500px; height: 120px;
    display: flex; align-items: center; gap: 16px;
    background: linear-gradient(135deg, rgba(10,10,12,.94), rgba(24,6,10,.94));
    border: 1px solid rgba(220,25,45,.55);
    border-radius: 16px;
    padding: 14px 18px 14px 14px;
    box-shadow: 0 0 24px rgba(220,25,45,.35), inset 0 0 40px rgba(220,25,45,.06);
    opacity: 0; transform: translateY(14px);
    transition: opacity .35s ease, transform .35s ease;
    position: relative;
  }
  #card.show { opacity: 1; transform: translateY(0); }
  #card::before {
    content: ''; position: absolute; left: 0; top: 14px; bottom: 14px; width: 4px;
    background: linear-gradient(#ff2a44, #8f0f22); border-radius: 4px;
    box-shadow: 0 0 12px rgba(255,42,68,.9);
  }
  #cover {
    width: 92px; height: 92px; border-radius: 10px; object-fit: cover; flex: none;
    box-shadow: 0 4px 16px rgba(0,0,0,.6);
    transition: opacity .4s ease;
  }
  #meta { flex: 1; min-width: 0; }
  #label {
    color: #ff2a44; font-size: 11px; font-weight: 700; letter-spacing: 2.5px;
    text-transform: uppercase; margin-bottom: 4px; display:flex; align-items:center; gap:7px;
  }
  .eq { display:inline-flex; gap:2px; align-items:flex-end; height:11px; }
  .eq span { width:3px; background:#ff2a44; border-radius:2px; animation: eq 0.9s ease-in-out infinite; }
  .eq span:nth-child(1){ height:60%; animation-delay:0s; }
  .eq span:nth-child(2){ height:100%; animation-delay:.25s; }
  .eq span:nth-child(3){ height:45%; animation-delay:.5s; }
  @keyframes eq { 0%,100%{ transform:scaleY(.4);} 50%{ transform:scaleY(1);} }
  #title {
    color: #fff; font-size: 21px; font-weight: 700; line-height: 1.15;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }
  #artist {
    color: rgba(255,255,255,.72); font-size: 15px; margin-top: 2px;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }
  #bar-wrap { margin-top: 10px; height: 5px; background: rgba(255,255,255,.14); border-radius: 3px; overflow: hidden; }
  #bar { height: 100%; width: 0%; background: linear-gradient(90deg,#8f0f22,#ff2a44); border-radius: 3px; box-shadow: 0 0 8px rgba(255,42,68,.8); }
  #times { display:flex; justify-content:space-between; color: rgba(255,255,255,.5); font-size: 11px; margin-top: 4px; }
</style>
</head>
<body>
<div id="wrap">
  <div id="card">
    <img id="cover" alt="">
    <div id="meta">
      <div id="label"><span class="eq"><span></span><span></span><span></span></span> Teraz hrá</div>
      <div id="title"></div>
      <div id="artist"></div>
      <div id="bar-wrap"><div id="bar"></div></div>
      <div id="times"><span id="t-cur">0:00</span><span id="t-end">0:00</span></div>
    </div>
  </div>
</div>
<script>
  const params = new URLSearchParams(location.search);
  const scale = parseFloat(params.get('scale') || '1') || 1;
  document.getElementById('wrap').style.transform = 'scale(' + scale + ')';

  const card = document.getElementById('card');
  const cover = document.getElementById('cover');
  const titleEl = document.getElementById('title');
  const artistEl = document.getElementById('artist');
  const bar = document.getElementById('bar');
  const tCur = document.getElementById('t-cur');
  const tEnd = document.getElementById('t-end');

  let current = null;      // posledné dáta zo servera
  let fetchedAt = 0;       // kedy prišli
  let shownTrack = null;
  let justChanged = false; // práve sa zmenila skladba / stav prehrávania

  function fmt(ms) {
    const s = Math.max(0, Math.floor(ms / 1000));
    return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0');
  }

  async function poll() {
    try {
      const r = await fetch('/api/now', { cache: 'no-store' });
      const next = await r.json();
      if (!current || next.playing !== current.playing || next.track_id !== current.track_id) {
        justChanged = true;
      }
      current = next;
      fetchedAt = Date.now();
    } catch (e) { /* server nedostupný – nechaj posledný stav */ }
    render();
    setTimeout(poll, nextDelay());
  }

  // Adaptívne opytovanie: počas hrania každú sekundu (prepnutie/pauza sa
  // ukáže do ~1 s), pri konci skladby a hneď po zmene častejšie, keď nič
  // nehrá pomalšie. Pri 429 server povie, koľko čakať (Retry-After).
  function nextDelay() {
    if (current && current.retry_after_ms) {
      return Math.min(Math.max(current.retry_after_ms, 1000), 60000);
    }
    if (!current || !current.playing) return 1500;
    const remaining = current.duration_ms - (current.progress_ms + (Date.now() - fetchedAt));
    if (remaining <= 6000) return 500;
    if (justChanged) { justChanged = false; return 600; }
    return 1000;
  }

  function render() {
    if (!current || !current.playing) {
      card.classList.remove('show');
      shownTrack = null;
      return;
    }
    if (shownTrack !== current.track_id) {
      shownTrack = current.track_id;
      titleEl.textContent = current.title || '';
      artistEl.textContent = current.artist || '';
      if (current.cover) { cover.style.opacity = 0; cover.src = current.cover; cover.onload = () => cover.style.opacity = 1; }
      tEnd.textContent = fmt(current.duration_ms);
    }
    card.classList.add('show');
    tick();
  }

  function tick() {
    if (!current || !current.playing) return;
    const elapsed = Date.now() - fetchedAt;
    const pos = Math.min(current.progress_ms + elapsed, current.duration_ms);
    const pct = current.duration_ms ? (pos / current.duration_ms * 100) : 0;
    bar.style.width = pct + '%';
    tCur.textContent = fmt(pos);
  }

  setInterval(tick, 250);
  poll();
</script>
</body>
</html>
"""

SETUP_HTML = """<!DOCTYPE html>
<html lang="sk">
<head>
<meta charset="utf-8">
<title>N1GHT Spotify Widget – nastavenie</title>
<style>
  body { background:#0a0a0c; color:#eee; font-family:'Segoe UI', Arial, sans-serif; margin:0; padding:40px 20px; }
  .box { max-width:560px; margin:0 auto; background:#121014; border:1px solid rgba(220,25,45,.5);
         border-radius:16px; padding:28px; box-shadow:0 0 30px rgba(220,25,45,.25); }
  h1 { font-size:22px; margin:0 0 6px; } h1 span { color:#ff2a44; }
  p { color:rgba(255,255,255,.75); line-height:1.5; font-size:14px; }
  label { display:block; font-size:13px; color:rgba(255,255,255,.7); margin:16px 0 6px; }
  input { width:100%; box-sizing:border-box; background:#0a0a0c; border:1px solid #333; border-radius:8px;
          color:#fff; padding:11px 12px; font-size:14px; }
  input:focus { outline:none; border-color:#ff2a44; }
  button, a.btn { display:inline-block; margin-top:18px; background:linear-gradient(135deg,#ff2a44,#8f0f22);
    color:#fff; border:none; border-radius:10px; padding:12px 20px; font-size:15px; font-weight:700;
    cursor:pointer; text-decoration:none; }
  button.secondary { background:#222; border:1px solid #444; }
  #status { margin-top:18px; padding:12px 14px; border-radius:10px; font-size:14px; display:none; }
  .ok { background:rgba(30,160,70,.15); border:1px solid rgba(30,160,70,.6); }
  .warn { background:rgba(220,150,25,.12); border:1px solid rgba(220,150,25,.6); }
  code { background:#000; padding:2px 7px; border-radius:5px; color:#ff8095; }
  ol { color:rgba(255,255,255,.8); font-size:14px; line-height:1.7; padding-left:20px; }
</style>
</head>
<body>
<div class="box">
  <h1>N1GHT <span>Spotify Widget</span> – nastavenie</h1>
  <div id="status"></div>
  <p>Najprv si vytvor aplikáciu na
     <a href="https://developer.spotify.com/dashboard" target="_blank" style="color:#ff8095">developer.spotify.com/dashboard</a>:</p>
  <ol>
    <li>Create app – názov napr. <b>N1GHT Widget</b></li>
    <li>Redirect URI: <code>http://127.0.0.1:8888/callback</code></li>
    <li>Zaškrtni <b>Web API</b> a ulož</li>
    <li>V Settings aplikácie nájdeš <b>Client ID</b> a <b>Client Secret</b></li>
  </ol>
  <label>Client ID</label>
  <input id="cid" autocomplete="off" placeholder="Client ID zo Spotify">
  <label>Client Secret</label>
  <input id="secret" type="password" autocomplete="off" placeholder="Client Secret zo Spotify">
  <button onclick="save()">Uložiť</button>
  <a class="btn" href="/login">Pripojiť Spotify</a>
  <p style="margin-top:22px">Do OBS pridaj <b>Browser Source</b> s URL
     <code>http://127.0.0.1:8888/</code>, šírka <b>520</b>, výška <b>140</b>.
     Veľkosť vieš meniť parametrom, napr. <code>?scale=1.5</code>.</p>
</div>
<script>
  const statusEl = document.getElementById('status');
  function showStatus(text, cls) { statusEl.textContent = text; statusEl.className = cls; statusEl.style.display = 'block'; }
  async function refresh() {
    try {
      const r = await fetch('/api/status'); const s = await r.json();
      if (s.connected) showStatus('✅ Spotify je pripojené. Widget v OBS ukáže pesničku, keď niečo hrá.', 'ok');
      else if (s.has_credentials) showStatus('Client ID/Secret sú uložené. Klikni na „Pripojiť Spotify“ a autorizuj.', 'warn');
      else showStatus('Zatiaľ nie je nič nastavené – vyplň Client ID a Client Secret.', 'warn');
      if (s.client_id) document.getElementById('cid').value = s.client_id;
    } catch (e) {}
  }
  async function save() {
    const body = { client_id: document.getElementById('cid').value.trim(),
                   client_secret: document.getElementById('secret').value.trim() };
    const r = await fetch('/api/save', { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(body) });
    if (r.ok) { showStatus('Uložené. Teraz klikni na „Pripojiť Spotify“.', 'ok'); }
    else { showStatus('Uloženie zlyhalo – skontroluj údaje.', 'warn'); }
  }
  refresh();
</script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass  # ticho – žiadne logy s údajmi

    def send_html(self, html, code=200):
        body = html.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_json(self, obj, code=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        if path in ("/", "/widget"):
            self.send_html(WIDGET_HTML)
        elif path == "/setup":
            self.send_html(SETUP_HTML)
        elif path == "/api/now":
            self.send_json(now_playing())
        elif path == "/api/status":
            cfg = load_config()
            self.send_json({
                "has_credentials": bool(cfg.get("client_id") and cfg.get("client_secret")),
                "connected": bool(cfg.get("refresh_token")),
                "client_id": cfg.get("client_id", ""),
            })
        elif path == "/login":
            self.handle_login()
        elif path == "/callback":
            self.handle_callback(urllib.parse.parse_qs(parsed.query))
        else:
            self.send_html("<h1>404</h1>", 404)

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/save":
            length = int(self.headers.get("Content-Length") or 0)
            try:
                data = json.loads(self.rfile.read(length).decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                self.send_json({"ok": False}, 400)
                return
            cfg = load_config()
            if data.get("client_id"):
                cfg["client_id"] = data["client_id"].strip()
            if data.get("client_secret"):
                cfg["client_secret"] = data["client_secret"].strip()
            save_config(cfg)
            self.send_json({"ok": True})
        else:
            self.send_json({"ok": False}, 404)

    def handle_login(self):
        global _oauth_state
        cfg = load_config()
        if not cfg.get("client_id"):
            self.send_response(302)
            self.send_header("Location", "/setup")
            self.end_headers()
            return
        _oauth_state = secrets.token_urlsafe(16)
        params = urllib.parse.urlencode({
            "client_id": cfg["client_id"],
            "response_type": "code",
            "redirect_uri": REDIRECT_URI,
            "scope": SCOPES,
            "state": _oauth_state,
        })
        self.send_response(302)
        self.send_header("Location", "https://accounts.spotify.com/authorize?" + params)
        self.end_headers()

    def handle_callback(self, query):
        global _oauth_state
        code = (query.get("code") or [None])[0]
        state = (query.get("state") or [None])[0]
        if not code or not state or state != _oauth_state:
            self.send_html("<h1>Autorizácia zlyhala</h1><p><a href='/setup'>Skúsiť znova</a></p>", 400)
            return
        _oauth_state = None
        cfg = load_config()
        data = urllib.parse.urlencode({
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": REDIRECT_URI,
        }).encode("utf-8")
        status, payload = http_json(
            "https://accounts.spotify.com/api/token",
            data=data,
            headers={
                "Authorization": basic_auth_header(cfg.get("client_id", ""), cfg.get("client_secret", "")),
                "Content-Type": "application/x-www-form-urlencoded",
            },
            method="POST",
        )
        if status != 200 or not payload or "refresh_token" not in payload:
            self.send_html("<h1>Autorizácia zlyhala</h1><p>Skontroluj Client ID/Secret a redirect URI. "
                           "<a href='/setup'>Späť na nastavenie</a></p>", 400)
            return
        cfg["refresh_token"] = payload["refresh_token"]
        save_config(cfg)
        with _lock:
            _token_cache["access_token"] = payload.get("access_token")
            _token_cache["expires_at"] = time.time() + int(payload.get("expires_in", 3600))
        self.send_html(
            "<!DOCTYPE html><html lang='sk'><head><meta charset='utf-8'><title>Hotovo</title></head>"
            "<body style='background:#0a0a0c;color:#eee;font-family:Segoe UI,Arial,sans-serif;text-align:center;padding-top:80px'>"
            "<h1>✅ Spotify je pripojené</h1>"
            "<p>Widget v OBS teraz ukáže pesničku, keď niečo hrá. Túto kartu môžeš zavrieť.</p>"
            "</body></html>"
        )


def create_server(host=HOST, port=PORT, config=None):
    """Vytvorí HTTP server widgetu (ešte nebeží)."""
    if config:
        set_config_path(config)
    return ThreadingHTTPServer((host, port), Handler)


def serve_in_thread(host=HOST, port=PORT, config=None):
    """Spustí widget vo vlákne appky; vráti (server, vlákno)."""
    server = create_server(host, port, config)
    thread = threading.Thread(target=server.serve_forever,
                              kwargs={"poll_interval": 0.2},
                              daemon=True, name="spotify-widget")
    thread.start()
    return server, thread


def status():
    cfg = load_config()
    return {"has_credentials": bool(
                cfg.get("client_id") and cfg.get("client_secret")),
            "connected": bool(cfg.get("refresh_token")),
            "config_path": CONFIG_PATH}


def main():
    server = create_server()
    print(f"N1GHT Spotify Widget beží na http://{HOST}:{PORT}/")
    print(f"Nastavenie: http://{HOST}:{PORT}/setup")
    print("Zastavenie: Ctrl+C")
    cfg = load_config()
    if not cfg.get("refresh_token") \
            and not os.environ.get("N1GHT_WIDGET_NO_BROWSER"):
        threading.Timer(1.0, lambda: webbrowser.open(f"http://{HOST}:{PORT}/setup")).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Koniec.")


if __name__ == "__main__":
    main()
