"""Desktopová appka: natívne okno okolo dashboardu + autostart.

Okno robí pywebview (WebView2 na Windowse). Ak pywebview chýba
alebo okno zlyhá, dashboard sa otvorí v prehliadači ako doteraz –
bot beží tak či tak na http://127.0.0.1:8765 (OBS widgety a
mobilné ovládanie cez tunel tým nie sú dotknuté).
"""
from __future__ import annotations

import logging
import os
import subprocess
import sys
import time
from pathlib import Path

log = logging.getLogger("n1ght-stream-bot")

_RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
_RUN_NAME = "N1GHT Bot"
_minimize_to_tray = True
_tray_icon = None
_intentional_quit = False
_window_child = None
_parent_closing = False
# Exit kódy dcérskeho procesu okna (main.py --window).
WINDOW_EXIT_QUIT = 10
WINDOW_EXIT_FAILED = 3
# Ak sa GUI slučka vráti skôr, okno sa reálne neotvorilo (napr.
# zlyhal WebView2) – nesmie to vyzerať ako normálne zavretie.
_MIN_WINDOW_SECONDS = 8.0


def set_minimize_to_tray(enabled: bool) -> None:
    global _minimize_to_tray
    _minimize_to_tray = bool(enabled)


def _minimize_enabled() -> bool:
    """Aktuálne nastavenie z configu – okno beží v dcérskom
    procese, zmena v dashboarde sa tak prejaví hneď."""
    try:
        from .config import load_config
        app_cfg = load_config().get("app") or {}
        if "minimize_to_tray" in app_cfg:
            return app_cfg.get("minimize_to_tray") is not False
    except Exception:
        pass
    return _minimize_to_tray


def _start_tray(window) -> bool:
    """Tray ikona (pystray): Otvoriť / Ukončiť. Bez nej sa okno
    pri X normálne zavrie, aby používateľ nezostal bez appky."""
    global _tray_icon
    if _tray_icon is not None:
        return True
    try:
        import pystray
        from PIL import Image
        icon_path = _icon_path()
        image = Image.open(icon_path) if icon_path else \
            Image.new("RGBA", (64, 64), (225, 29, 72, 255))

        def _open(icon, item):
            window.show()

        def _quit(icon, item):
            global _intentional_quit
            _intentional_quit = True
            icon.stop()
            window.destroy()

        _tray_icon = pystray.Icon(
            "N1GHT Bot", image, "N1GHT Bot",
            menu=pystray.Menu(
                pystray.MenuItem("Otvoriť N1GHT Bot", _open,
                                 default=True),
                pystray.MenuItem("Ukončiť", _quit)))
        _tray_icon.run_detached()
        return True
    except Exception:
        log.exception("Tray ikona sa nepodarila, X okno zavrie.")
        _tray_icon = None
        return False


def open_window(url: str, minimize_to_tray: bool = True) -> bool:
    ok, _intentional = open_window_ex(url, minimize_to_tray)
    return ok


def open_window_ex(url: str, minimize_to_tray: bool = True):
    """Otvorí dashboard v natívnom okne; blokuje do zavretia.

    Vráti (True, True), ak používateľ okno/appku úmyselne
    zavrel, inak (False, False) a volajúci otvorí prehliadač.
    Beží v dcérskom procese (run_window_process), takže ani
    natívny pád WebView2 nezabije server a bota.
    """
    try:
        import webview
    except ImportError:
        log.info("pywebview chýba, dashboard otvorím v prehliadači.")
        return False, False
    global _intentional_quit
    _intentional_quit = False
    set_minimize_to_tray(minimize_to_tray)
    try:
        log.info("Otváram natívne okno appky (%s).", url)
        window = webview.create_window(
            "N1GHT Bot", url, width=1280, height=860,
            min_size=(900, 600), background_color="#0a0a0c")
        def _on_closing():
            # X = minimalizovať do tray a nechať bota bežať na
            # pozadí, ak je to zapnuté v Nastaveniach aplikácie.
            # Ak tray zlyhá, okno necháme otvorené – appka nesmie
            # potichu zmiznúť bez okna aj bez tray ikony.
            global _intentional_quit
            if _minimize_enabled():
                if _start_tray(window):
                    log.info("Okno minimalizované do tray, bot "
                             "beží na pozadí.")
                    window.hide()
                    return False
                # Tray v exe nemusí byť (pystray sa v CI
                # neinštaluje) – minimalizuj na lištu, bot
                # beží ďalej a okno sa dá obnoviť z lišty.
                log.info("Tray ikona nie je dostupná, okno "
                         "minimalizujem na lištu, bot beží "
                         "na pozadí.")
                try:
                    window.minimize()
                except Exception:
                    log.exception("Minimalizácia okna zlyhala.")
                return False
            _intentional_quit = True
            return True

        try:
            window.events.closing += _on_closing
        except Exception:
            log.exception("Nepodarilo sa naviazať zavretie okna.")
        # Presne ako vo fungujúcej 1.0.0: žiadny icon parameter
        # (prišiel v 1.1.0 a okno sa odvtedy na Windowse
        # neotvorilo, proces skončil bez chyby v logu).
        # Ikona exe aj tray zostáva naše logo.
        started = time.monotonic()
        webview.start()
        elapsed = time.monotonic() - started
        log.info("Natívne okno skončilo po %.1f s (úmyselné "
                 "ukončenie: %s).", elapsed, _intentional_quit)
        if elapsed < _MIN_WINDOW_SECONDS and not _intentional_quit:
            log.error("Natívne okno sa zavrelo hneď po štarte, "
                      "dashboard otvorím v prehliadači a bot "
                      "zostáva bežať.")
            return False, False
        return True, _intentional_quit
    except Exception:
        log.exception("Natívne okno zlyhalo, skúsim prehliadač.")
        return False, False


def _icon_path() -> Path | None:
    candidates = []
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        candidates.append(Path(meipass) / "static" / "icon-512.png")
    candidates.append(Path(__file__).resolve().parent.parent
                      / "static" / "icon-512.png")
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def _window_command(url: str, minimize_to_tray: bool) -> list:
    args = ["--window", url,
            "--tray" if minimize_to_tray else "--no-tray"]
    if getattr(sys, "frozen", False):
        return [sys.executable, *args]
    main = Path(__file__).resolve().parent.parent / "main.py"
    return [sys.executable, str(main), *args]


def run_window_process(url: str, minimize_to_tray: bool = True) -> str:
    """Okno v dcérskom procese; server a bot bežia v tomto.

    Vráti "quit" (používateľ appku zavrel / ukončil z tray /
    aktualizácia), alebo "failed" (okno zlyhalo či spadlo –
    volajúci otvorí dashboard v prehliadači a bot beží ďalej).
    Natívny pád WebView2 tak zabije len okno, nie celú appku.
    """
    global _window_child, _parent_closing
    _parent_closing = False
    try:
        _window_child = subprocess.Popen(
            _window_command(url, minimize_to_tray),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL)
    except OSError:
        log.exception("Proces okna sa nepodarilo spustiť.")
        return "failed"
    started = time.monotonic()
    code = _window_child.wait()
    elapsed = time.monotonic() - started
    _window_child = None
    log.info("Proces okna skončil po %.1f s (kód %s).",
             elapsed, code)
    if _parent_closing or code == WINDOW_EXIT_QUIT:
        return "quit"
    log.error("Natívne okno zlyhalo (kód %s po %.1f s), "
              "dashboard otvorím v prehliadači a bot zostáva "
              "bežať.", code, elapsed)
    return "failed"


def close_window() -> None:
    """Zavrie natívne okno (po aktualizácii / vypnutí bota)."""
    global _intentional_quit, _parent_closing
    _intentional_quit = True
    _parent_closing = True
    child = _window_child
    if child is not None and child.poll() is None:
        try:
            child.terminate()
        except OSError:
            pass
    try:
        import webview
        for window in list(webview.windows):
            window.destroy()
    except Exception:
        pass


def _autostart_command() -> str:
    if getattr(sys, "frozen", False):
        return f'"{Path(sys.executable).resolve()}" --no-browser'
    pythonw = Path(sys.executable).with_name("pythonw.exe")
    exe = pythonw if pythonw.exists() else Path(sys.executable)
    main = Path(__file__).resolve().parent.parent / "main.py"
    return f'"{exe}" "{main}" --no-browser'


def autostart_enabled() -> bool:
    if os.name != "nt":
        return False
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, _RUN_KEY) as key:
            value, _ = winreg.QueryValueEx(key, _RUN_NAME)
        return bool(value)
    except OSError:
        return False


def set_autostart(enabled: bool) -> tuple[bool, str]:
    """Zapne/vypne štart appky po prihlásení do Windows (HKCU Run)."""
    if os.name != "nt":
        return False, "Autostart je dostupný len vo Windowse."
    try:
        import winreg
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER,
                              _RUN_KEY) as key:
            if enabled:
                winreg.SetValueEx(key, _RUN_NAME, 0, winreg.REG_SZ,
                                  _autostart_command())
            else:
                try:
                    winreg.DeleteValue(key, _RUN_NAME)
                except FileNotFoundError:
                    pass
    except OSError as exc:
        return False, f"Autostart sa nepodarilo nastaviť: {exc}"
    return True, ("Appka sa spustí sama po prihlásení do Windows."
                  if enabled else
                  "Autostart po prihlásení je vypnutý.")
