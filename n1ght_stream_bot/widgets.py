"""Widgety spúšťané spolu s botom (Spotify now-playing).

Od verzie 1.7.0 je Spotify widget zabudovaný priamo v appke
(n1ght_stream_bot.spotify_widget) a beží v jej vlákne – jedna
inštalácia, netreba Python ani samostatný priečinok. Nastavenie
žije v priečinku bota v spotify-widget/config.json; staré
nastavenie zo samostatného priečinka sa pri prvom spustení
automaticky prenesie, aby pripojenie ostalo funkčné.

Pravidlá:
- Priečinok spotify-widget vznikne v priečinku bota sám.
- Ak na porte už beží starý externý widget, bot druhú kópiu
  nespustí – len ho sleduje a po jeho vypnutí spustí zabudovaný.
- Pri vypnutí bota sa widget ukončí spolu s ním.
"""
from __future__ import annotations

import atexit
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
from collections import deque
from pathlib import Path

from .config import app_dir, ensure_app_folders

WIDGET_DEFINITIONS: dict[str, dict] = {
    "spotify": {
        "name": "Spotify widget",
        "icon": "🎵",
        "script": "server.py",
        "dir_names": ["spotify-widget", "spotify widget",
                      "Spotify widget", "spotify_widget"],
        "port": 8888,
        "probe_path": "/api/status",
        # Odpoveď /api/status Spotify widgetu; podľa nej spoznáme, že
        # na porte beží práve tento widget a nie niečo iné.
        "probe_keys": ("connected", "has_credentials"),
        "url": "http://127.0.0.1:8888/",
        "setup_url": "http://127.0.0.1:8888/setup",
        "description": ("Now playing pre OBS – Browser Source "
                        "http://127.0.0.1:8888/ (520×140)."),
    },
}

# Podproces widgetu nedostáva tajomstvá bota (tokeny platforiem sú
# v prostredí bota) – len premenné potrebné na beh Pythonu vo Windowse.
_CHILD_ENV_KEYS = (
    "PATH", "PATHEXT", "SystemRoot", "WINDIR", "COMSPEC", "TEMP", "TMP",
    "USERPROFILE", "APPDATA", "LOCALAPPDATA", "HOME", "LANG", "LC_ALL",
    "NUMBER_OF_PROCESSORS", "PROCESSOR_ARCHITECTURE",
)


def _normalize_dir_name(name: str) -> str:
    """„spotify widget“ / „spotify-widget“ / „Spotify_Widget“ → rovnaké."""
    return "".join(ch for ch in name.lower() if ch.isalnum())


# Ako hlboko pod kandidátnym priečinkom sa hľadá server.py.
# Rozbalený zip často vytvorí dvojitý priečinok
# (spotify-widget/spotify-widget/server.py) – bez rekurzie widget
# hlásil „nenašiel sa“, hoci na disku bol.
MAX_SEARCH_DEPTH = 3
_SKIP_DIRS = {"__pycache__", "node_modules", ".venv", "venv", ".git"}


def find_script_dir(root: Path, script: str,
                    dir_names: list[str] | None = None,
                    max_depth: int = MAX_SEARCH_DEPTH) -> Path | None:
    """Priečinok obsahujúci ``script`` v ``root`` alebo vnorený pod ním.

    Hľadá do ``max_depth`` úrovní pod rootom (root/server.py je
    hĺbka 0). Pri viacerých nálezoch vyhráva najplytší, potom
    priečinok s názvom widgetu, potom ten s config.json (skutočný
    priečinok widgetu, nie náhodný server.py). Symlinky sa
    nenasledujú, skryté a pomocné priečinky sa preskakujú.
    """
    root = Path(root)
    if (root / script).is_file():
        return root
    if not root.is_dir():
        return None
    wanted = {_normalize_dir_name(name) for name in (dir_names or [])}
    found: list[tuple[int, int, int, str, Path]] = []
    # BFS po úrovniach, aby poradie nezáviselo od poradia na disku.
    level = [root]
    for depth in range(1, max_depth + 1):
        next_level: list[Path] = []
        for parent in level:
            try:
                children = sorted(parent.iterdir(),
                                  key=lambda p: p.name.lower())
            except OSError:
                continue
            for child in children:
                if child.is_symlink() or not child.is_dir():
                    continue
                if child.name.startswith(".") or \
                        child.name.lower() in _SKIP_DIRS:
                    continue
                next_level.append(child)
                if (child / script).is_file():
                    found.append((
                        depth,
                        0 if _normalize_dir_name(child.name) in wanted
                        else 1,
                        0 if (child / "config.json").is_file() else 1,
                        str(child).lower(), child))
        level = next_level
        if not level:
            break
    if not found:
        return None
    found.sort(key=lambda item: item[:4])
    return found[0][4]


class _WidgetState:
    def __init__(self):
        self.process: subprocess.Popen | None = None
        self.bundled_server = None      # zabudovaný Spotify server
        self.bundled_thread = None
        self.desired = False          # má bežať (autostart alebo ručne)
        self.ready = False            # odpovedá na porte
        self.restarts = 0
        self.started_at = 0.0
        self.last_error = ""
        self.supervisor: threading.Thread | None = None
        self.output: deque[str] = deque(maxlen=20)
        self._probe_cache: tuple[float, bool] = (0.0, False)


class WidgetManager:
    def __init__(self, on_log, settings_provider, definitions=None,
                 base_dir: Path | None = None, python_executable: str | None = None,
                 restart_delay: float = 3.0, max_restarts: int = 5,
                 stable_seconds: float = 60.0, adopt_poll: float = 5.0,
                 register_atexit: bool = True, enabled: bool = True):
        # V server režime (nonstop bot na VM/serveri) sú widgety vypnuté:
        # Spotify widget patrí na PC pri OBS, na serveri by nemal zmysel.
        self.enabled = enabled
        self._log = on_log
        self._settings_provider = settings_provider
        self.definitions = definitions or WIDGET_DEFINITIONS
        self.base_dir = Path(base_dir) if base_dir else app_dir()
        self._python_executable = python_executable
        self.restart_delay = restart_delay
        self.max_restarts = max_restarts
        self.stable_seconds = stable_seconds
        self.adopt_poll = adopt_poll
        self._states = {wid: _WidgetState() for wid in self.definitions}
        self._lock = threading.Lock()
        ensure_app_folders(self.base_dir)
        self._migrate_spotify_config()
        if register_atexit:
            atexit.register(self.stop_all)

    # ------------------------------------------------------------ nastavenia
    def settings(self, widget_id: str) -> dict:
        try:
            all_settings = self._settings_provider() or {}
        except Exception:
            all_settings = {}
        return all_settings.get(widget_id, {}) or {}

    def bundled_dir(self) -> Path:
        return self.base_dir / "spotify-widget"

    def _migrate_spotify_config(self) -> None:
        """Prenesie staré Spotify nastavenie do priečinka bota.

        Hľadá config.json s pripojením v nastavenej ceste a vo
        vedľajších priečinkoch spotify-widget (aj vnorených).
        Kopíruje len keď v priečinku bota ešte žiadne nie je;
        hodnoty sa nikdy nelogujú.
        """
        target = self.bundled_dir() / "config.json"
        try:
            if target.is_file() and target.stat().st_size > 2:
                return
        except OSError:
            return
        candidates: list[Path] = []
        custom = str(self.settings("spotify").get("path", "")).strip()
        roots = []
        if custom:
            roots.append(Path(custom).expanduser())
        for name in self.definitions["spotify"]["dir_names"]:
            roots.append(self.base_dir.parent / name)
            roots.append(self.base_dir / name)
        for root in roots:
            found = find_script_dir(
                root, "server.py",
                self.definitions["spotify"]["dir_names"])
            for folder in (found, root):
                if folder is not None:
                    candidates.append(Path(folder) / "config.json")
        for candidate in candidates:
            try:
                if candidate.resolve() == target.resolve():
                    continue
                data = json.loads(
                    candidate.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if isinstance(data, dict) and (
                    data.get("refresh_token")
                    or data.get("client_id")):
                try:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(candidate, target)
                    self._log(
                        "Spotify widget: nastavenie prenesené do "
                        "priečinka bota (spotify-widget), "
                        "pripojenie ostáva funkčné.")
                except OSError:
                    pass
                return

    def _bundled_running(self, widget_id: str) -> bool:
        state = self._states[widget_id]
        return bool(state.bundled_server is not None
                    and state.bundled_thread is not None
                    and state.bundled_thread.is_alive())

    def _start_bundled(self, widget_id: str) -> tuple[bool, str]:
        """Spustí zabudovaný Spotify widget vo vlákne appky."""
        from . import spotify_widget
        state = self._states[widget_id]
        if self._bundled_running(widget_id):
            return True, "Spotify widget už beží (zabudovaný v appke)."
        ensure_app_folders(self.base_dir)
        self._migrate_spotify_config()
        config = self.bundled_dir() / "config.json"
        try:
            port = int(self.definitions[widget_id].get("port", 8888))
            server, thread = spotify_widget.serve_in_thread(
                port=port, config=str(config))
        except OSError as exc:
            state.last_error = (
                f"Spotify widget sa nepodarilo spustiť: {exc}")
            return False, state.last_error
        state.bundled_server, state.bundled_thread = server, thread
        state.ready = True
        state.started_at = time.monotonic()
        state._probe_cache = (0.0, False)
        return True, ("Spotify widget beží (zabudovaný v appke) na "
                      f"http://127.0.0.1:{port}/")

    def _stop_bundled(self, widget_id: str) -> bool:
        state = self._states[widget_id]
        server = state.bundled_server
        state.bundled_server = None
        state.bundled_thread = None
        if server is None:
            return False
        try:
            server.shutdown()
            server.server_close()
        except Exception:
            pass
        return True

    def find_dir(self, widget_id: str) -> Path | None:
        """Priečinok widgetu: vlastná cesta z dashboardu, inak automaticky.

        Vo všetkých kandidátoch sa ``server.py`` hľadá aj vo
        vnorených priečinkoch (do MAX_SEARCH_DEPTH úrovní) – typicky
        po rozbalení zipu vznikne spotify-widget/spotify-widget/
        server.py a nastavená cesta ukazuje na vonkajší priečinok.
        Priame nálezy majú prednosť pred vnorenými.
        """
        if widget_id == "spotify":
            # Zabudovaný widget: priečinok je vždy v priečinku bota.
            ensure_app_folders(self.base_dir)
            return self.bundled_dir()
        definition = self.definitions[widget_id]
        script = definition["script"]
        dir_names = definition["dir_names"]
        custom = str(self.settings(widget_id).get("path", "")).strip()
        if custom:
            path = Path(custom).expanduser()
            if path.is_file() and path.name == script:
                return path.parent
            found = find_script_dir(path, script, dir_names)
            if found is not None:
                return found
            # Neplatná vlastná cesta (napr. priečinok sa presunul)
            # nesmie widget úplne zablokovať – skús automatické
            # hľadanie, akoby cesta nastavená nebola.
        candidates: list[Path] = []
        for name in dir_names:
            candidates.append(self.base_dir.parent / name)   # vedľa bota
            candidates.append(self.base_dir / name)          # vnútri bota
        # Sken súrodencov aj obsahu bota: názov priečinka sa môže líšiť
        # medzerou/pomlčkou/veľkosťou písmen („spotify widget“,
        # „Spotify Widget“…), porovnávame normalizovane.
        wanted = {_normalize_dir_name(name) for name in dir_names}
        for parent in (self.base_dir.parent, self.base_dir):
            try:
                children = sorted(parent.iterdir())
            except OSError:
                continue
            for child in children:
                if child.is_dir() and \
                        _normalize_dir_name(child.name) in wanted:
                    candidates.append(child)
        candidates.append(self.base_dir)                     # rozbalené do bota
        # Najprv priame nálezy vo všetkých kandidátoch, až potom
        # vnorené – inak by vnorená kópia v prvom kandidátovi
        # vyhrala nad správnym priamym priečinkom v ďalšom.
        for candidate in candidates:
            if (candidate / script).is_file():
                return candidate
        # Vnorené hľadanie len v priečinkoch widgetu, nie v celom
        # priečinku bota (posledný kandidát) – tam by sa mohol
        # nájsť cudzí server.py.
        for candidate in candidates[:-1]:
            found = find_script_dir(candidate, script, dir_names)
            if found is not None:
                return found
        return None

    def _not_found_message(self, widget_id: str) -> str:
        definition = self.definitions[widget_id]
        script = definition["script"]
        custom = str(self.settings(widget_id).get("path", "")).strip()
        expected = (f"Vnútri má byť súbor {script} (napr. "
                    f"{definition['dir_names'][0]}\\{script}); "
                    f"hľadal som aj vo vnorených priečinkoch do "
                    f"{MAX_SEARCH_DEPTH} úrovní, takže dvojitý "
                    f"priečinok po rozbalení zipu nevadí.")
        if custom:
            return (f"{definition['name']}: v nastavenej ceste "
                    f"„{custom}“ sa {script} nenašiel. {expected} "
                    f"Skontroluj, či cesta ukazuje na priečinok "
                    f"widgetu (alebo jeho nadradený priečinok), "
                    f"a oprav ju v dashboarde v kategórii 🧩 Widgety. "
                    f"Ak widget nemáš stiahnutý, stiahni ho a rozbaľ "
                    f"vedľa priečinka bota.")
        names = " / ".join(definition["dir_names"])
        return (f"{definition['name']} sa nenašiel – priečinok {names} "
                f"má byť vedľa priečinka bota. {expected} Alebo "
                f"nastav cestu k priečinku widgetu v dashboarde "
                f"v kategórii 🧩 Widgety.")

    # ------------------------------------------------------------ detekcia
    def _probe(self, widget_id: str, use_cache: bool = True) -> bool:
        """Beží na porte widgetu naozaj tento widget?"""
        definition = self.definitions[widget_id]
        state = self._states[widget_id]
        now = time.monotonic()
        cached_at, cached = state._probe_cache
        if use_cache and now - cached_at < 2.0:
            return cached
        ok = False
        url = f"http://127.0.0.1:{definition['port']}{definition['probe_path']}"
        try:
            with urllib.request.urlopen(url, timeout=0.5) as response:
                data = json.loads(response.read().decode("utf-8"))
            ok = isinstance(data, dict) and all(
                key in data for key in definition["probe_keys"])
        except Exception:
            ok = False
        state._probe_cache = (now, ok)
        return ok

    def _our_process_running(self, widget_id: str) -> bool:
        process = self._states[widget_id].process
        return bool(process and process.poll() is None)

    # ------------------------------------------------------------ stav
    DISABLED_DETAIL = ("Widgety sú v server režime vypnuté – Spotify "
                       "widget beží na tvojom PC pri OBS a spúšťa ho "
                       "lokálna aplikácia bota.")

    def status(self) -> dict:
        result = {}
        for widget_id, definition in self.definitions.items():
            state = self._states[widget_id]
            settings = self.settings(widget_id)
            found_dir = self.find_dir(widget_id)
            if not self.enabled:
                status = "disabled"
                detail = self.DISABLED_DETAIL
            elif self._bundled_running(widget_id):
                status = "running"
                detail = (f"beží (zabudovaný v appke) na "
                          f"{definition['url']}")
            elif self._our_process_running(widget_id):
                status = "running"
                detail = (f"beží (spustený botom) na {definition['url']}"
                          if state.ready else "spúšťa sa…")
            elif self._probe(widget_id):
                status = "external"
                detail = (f"beží na {definition['url']} (spustený mimo bota – "
                          f"bot druhú kópiu nespustí)")
            elif found_dir is None:
                status = "not_found"
                detail = self._not_found_message(widget_id)
            else:
                status = "stopped"
                detail = state.last_error or "nebeží"
            result[widget_id] = {
                "name": definition["name"],
                "icon": definition["icon"],
                "description": definition["description"],
                "url": definition["url"],
                "setup_url": definition.get("setup_url", ""),
                "state": status,
                "detail": detail,
                "autostart": bool(settings.get("autostart")),
                "path": str(settings.get("path", "")),
                "found_dir": str(found_dir) if found_dir else "",
                "bundled": widget_id == "spotify",
            }
        return result

    # ------------------------------------------------------------ spustenie
    def _python(self) -> str | None:
        if self._python_executable:
            return self._python_executable
        if not getattr(sys, "frozen", False):
            # Vo Windowse preferuj pythonw.exe (bez konzolového okna),
            # aby widget neotváral vlastné CMD okno.
            exe = Path(sys.executable)
            if os.name == "nt" and exe.name.lower() == "python.exe":
                pythonw = exe.with_name("pythonw.exe")
                if pythonw.is_file():
                    return str(pythonw)
            return sys.executable
        # Zabalený N1GHT-Bot.exe nevie spustiť server.py – treba Python z PATH.
        return shutil.which("pythonw") or shutil.which("python") \
            or shutil.which("py") or shutil.which("python3")

    def _child_env(self) -> dict:
        env = {key: os.environ[key] for key in _CHILD_ENV_KEYS
               if key in os.environ}
        env["PYTHONUNBUFFERED"] = "1"
        env["PYTHONIOENCODING"] = "utf-8"
        # Bot widget spúšťa na pozadí – nemá sám otvárať prehliadač.
        env["N1GHT_WIDGET_NO_BROWSER"] = "1"
        return env

    def _spawn(self, widget_id: str) -> tuple[bool, str]:
        """Spustí podproces widgetu. Volajúci drží zámok alebo supervisor."""
        definition = self.definitions[widget_id]
        state = self._states[widget_id]
        if self._our_process_running(widget_id):
            return True, f"{definition['name']} už beží (spustený botom)."
        widget_dir = self.find_dir(widget_id)
        if widget_dir is None:
            state.last_error = self._not_found_message(widget_id)
            return False, state.last_error
        python = self._python()
        if not python:
            state.last_error = (
                f"{definition['name']}: nenašiel sa Python na spustenie "
                f"widgetu. Nainštaluj Python 3 z python.org a zaškrtni "
                f"„Add python.exe to PATH“.")
            return False, state.last_error
        try:
            # CREATE_NO_WINDOW: žiadne CMD okno (bot beží skryto cez
            # pythonw). Widget ukončuje bot pri svojom vypnutí
            # (stop_all), prípadne stop-windows.bat cez strom procesov.
            creationflags = (subprocess.CREATE_NO_WINDOW
                             if os.name == "nt" else 0)
            process = subprocess.Popen(
                [python, str(widget_dir / definition["script"])],
                cwd=str(widget_dir), env=self._child_env(),
                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT, text=True, encoding="utf-8",
                errors="replace", creationflags=creationflags)
        except OSError as exc:
            state.last_error = f"{definition['name']} sa nepodarilo spustiť: {exc}"
            return False, state.last_error
        state.process = process
        state.ready = False
        state.started_at = time.monotonic()
        state._probe_cache = (0.0, False)
        if not state.desired:
            # Medzitým prišlo zastavenie – nenechaj widget bežať osamote.
            state.process = None
            self._terminate(process)
            return False, f"{definition['name']} zastavený."
        threading.Thread(target=self._read_output,
                         args=(widget_id, process), daemon=True,
                         name=f"widget-{widget_id}-output").start()
        return True, (f"{definition['name']} spustený z {widget_dir} – "
                      f"{definition['url']}")

    def _read_output(self, widget_id: str, process: subprocess.Popen) -> None:
        state = self._states[widget_id]
        try:
            for line in process.stdout:
                line = line.rstrip()
                if line:
                    state.output.append(line)
                    self._log(f"[{widget_id}-widget] {line}")
        except (OSError, ValueError):
            pass

    def start(self, widget_id: str) -> tuple[bool, str]:
        if widget_id not in self.definitions:
            return False, "Neznámy widget."
        if not self.enabled:
            return False, self.DISABLED_DETAIL
        definition = self.definitions[widget_id]
        state = self._states[widget_id]
        with self._lock:
            if self._bundled_running(widget_id):
                state.desired = True
                return True, (f"{definition['name']} už beží "
                              f"(zabudovaný v appke).")
            if self._our_process_running(widget_id):
                state.desired = True
                return True, f"{definition['name']} už beží (spustený botom)."
            if self.find_dir(widget_id) is None:
                # Ani externý beh nemá zmysel strážiť bez priečinka –
                # po jeho páde by nebolo čo spustiť.
                if self._probe(widget_id, use_cache=False):
                    state.desired = True
                    self._ensure_supervisor(widget_id)
                    return True, (f"{definition['name']} už beží (spustený "
                                  f"mimo bota), bot ho nechá tak a sleduje.")
                state.last_error = self._not_found_message(widget_id)
                return False, state.last_error
            state.desired = True
            state.restarts = 0
            state.last_error = ""
            if self._probe(widget_id, use_cache=False):
                self._ensure_supervisor(widget_id)
                return True, (f"{definition['name']} už beží (spustený mimo "
                              f"bota), bot druhú kópiu nespustí a len ho sleduje.")
            if widget_id == "spotify":
                ok, message = self._start_bundled(widget_id)
            else:
                ok, message = self._spawn(widget_id)
            if not ok:
                state.desired = False
                return False, message
            self._ensure_supervisor(widget_id)
            return True, message

    def stop(self, widget_id: str) -> tuple[bool, str]:
        if widget_id not in self.definitions:
            return False, "Neznámy widget."
        definition = self.definitions[widget_id]
        state = self._states[widget_id]
        with self._lock:
            was_desired = state.desired
            state.desired = False
            process = state.process
            state.process = None
            state.ready = False
        if self._stop_bundled(widget_id):
            state._probe_cache = (0.0, False)
            return True, f"{definition['name']} zastavený."
        if process and process.poll() is None:
            self._terminate(process)
            state._probe_cache = (0.0, False)
            return True, f"{definition['name']} zastavený."
        if self._probe(widget_id, use_cache=False):
            return True, (f"{definition['name']} beží mimo bota – bot ho už "
                          f"nebude sledovať ani reštartovať. Zastavíš ho "
                          f"zatvorením jeho okna.")
        if was_desired:
            return True, f"{definition['name']} zastavený."
        return True, f"{definition['name']} nebeží."

    @staticmethod
    def _terminate(process: subprocess.Popen) -> None:
        process.terminate()
        try:
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()
            try:
                process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                pass

    def start_autostart(self) -> None:
        """Pri štarte bota spustí widgety so zapnutým autostartom."""
        if not self.enabled:
            return
        for widget_id in self.definitions:
            if self.settings(widget_id).get("autostart"):
                ok, message = self.start(widget_id)
                self._log(message if ok else
                          f"Autostart widgetu: {message}")

    def stop_all(self) -> None:
        for widget_id in self.definitions:
            state = self._states[widget_id]
            state.desired = False
            process = state.process
            state.process = None
            state.ready = False
            self._stop_bundled(widget_id)
            if process and process.poll() is None:
                self._terminate(process)
            state._probe_cache = (0.0, False)

    # ------------------------------------------------------------ dohľad
    def _ensure_supervisor(self, widget_id: str) -> None:
        state = self._states[widget_id]
        if state.supervisor and state.supervisor.is_alive():
            return
        thread = threading.Thread(target=self._supervise, args=(widget_id,),
                                  daemon=True, name=f"widget-{widget_id}")
        state.supervisor = thread
        thread.start()

    def _supervise(self, widget_id: str) -> None:
        definition = self.definitions[widget_id]
        state = self._states[widget_id]
        while state.desired:
            if self._bundled_running(widget_id):
                time.sleep(self.adopt_poll)
                continue
            process = state.process
            if process is None:
                # Widget beží mimo bota (adoptovaný) – čakaj, či nespadne.
                if self._probe(widget_id, use_cache=False):
                    state.ready = True
                    time.sleep(self.adopt_poll)
                    continue
                state.ready = False
                if not state.desired:
                    break
                self._log(f"{definition['name']} prestal bežať, "
                          f"bot ho spúšťa znova.")
                with self._lock:
                    ok, message = (self._start_bundled(widget_id)
                                   if widget_id == "spotify"
                                   else self._spawn(widget_id))
                if not ok:
                    self._log(message)
                    state.desired = False
                    break
                continue
            self._wait_ready(widget_id, process)
            return_code = process.wait()
            with self._lock:
                if state.process is process:
                    state.process = None
            state.ready = False
            state._probe_cache = (0.0, False)
            if not state.desired:
                break  # úmyselné zastavenie
            uptime = time.monotonic() - state.started_at
            if uptime >= self.stable_seconds:
                state.restarts = 0
            state.restarts += 1
            tail = " | ".join(list(state.output)[-3:])
            if state.restarts > self.max_restarts:
                state.last_error = (
                    f"{definition['name']} opakovane padá (kód {return_code}), "
                    f"bot ho už neskúša reštartovať. Pozri logy vyššie.")
                self._log(state.last_error)
                state.desired = False
                break
            self._log(f"{definition['name']} skončil (kód {return_code})"
                      + (f": {tail}" if tail else "")
                      + f" – reštart {state.restarts}/{self.max_restarts} "
                        f"o {self.restart_delay:g} s.")
            # Medzitým mohol widget niekto spustiť ručne – nespúšťaj druhý.
            deadline = time.monotonic() + self.restart_delay
            while state.desired and time.monotonic() < deadline:
                time.sleep(0.2)
            if not state.desired:
                break
            if self._probe(widget_id, use_cache=False):
                continue  # beží mimo bota, adoptuj ho
            with self._lock:
                ok, message = (self._start_bundled(widget_id)
                               if widget_id == "spotify"
                               else self._spawn(widget_id))
            if not ok:
                self._log(message)
                state.desired = False
                break

    def _wait_ready(self, widget_id: str, process: subprocess.Popen) -> None:
        definition = self.definitions[widget_id]
        state = self._states[widget_id]
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline and process.poll() is None:
            if self._probe(widget_id, use_cache=False):
                if not state.ready:
                    state.ready = True
                    self._log(f"{definition['name']} beží na "
                              f"{definition['url']}")
                return
            time.sleep(0.3)
