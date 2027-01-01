"""Desktopová appka: natívne okno okolo dashboardu + autostart.

Okno robí pywebview (WebView2 na Windowse). Ak pywebview chýba
alebo okno zlyhá, dashboard sa otvorí v prehliadači ako doteraz –
bot beží tak či tak na http://127.0.0.1:8765 (OBS widgety a
mobilné ovládanie cez tunel tým nie sú dotknuté).
"""
from __future__ import annotations

import logging
import os
import sys
from pathlib import Path

log = logging.getLogger("n1ght-stream-bot")

_RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
_RUN_NAME = "N1GHT Bot"
_minimize_to_tray = True
_tray_icon = None


def set_minimize_to_tray(enabled: bool) -> None:
    global _minimize_to_tray
    _minimize_to_tray = bool(enabled)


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
    """Otvorí dashboard v natívnom okne; blokuje do zavretia.

    Vráti True, ak okno bežalo (a používateľ ho zavrel), inak
    False a volajúci otvorí prehliadač.
    """
    try:
        import webview
    except ImportError:
        log.info("pywebview chýba, dashboard otvorím v prehliadači.")
        return False
    set_minimize_to_tray(minimize_to_tray)
    try:
        window = webview.create_window(
            "N1GHT Bot", url, width=1280, height=860,
            min_size=(900, 600), background_color="#0a0a0c")
        def _on_closing():
            # X = minimalizovať do tray a nechať bota bežať na
            # pozadí, ak je to zapnuté v Nastaveniach aplikácie.
            if _minimize_to_tray and _start_tray(window):
                window.hide()
                return False
            return True

        try:
            window.events.closing += _on_closing
        except Exception:
            pass
        # Ikona okna = naše N1GHT logo (static/icon-512.png,
        # v exe balíku cez PyInstaller datas).
        icon = _icon_path()
        try:
            webview.start(icon=str(icon)) if icon else webview.start()
        except TypeError:
            webview.start()
        return True
    except Exception:
        log.exception("Natívne okno zlyhalo, skúsim prehliadač.")
        return False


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


def close_window() -> None:
    """Zavrie natívne okno (po aktualizácii, aby proces skončil)."""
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
