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
import threading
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


def _tray_labels() -> tuple[str, str]:
    """Popisky tray menu presne podľa Ladislava (2.1.2027):
    hore „N1GHT Bot“ (klik = otvoriť appku), pod tým „Vypnúť“.
    Názov appky sa neprekladá, Vypnúť áno."""
    try:
        from . import i18n
        from .config import load_config
        lang = (load_config().get("app") or {}).get("language", "sk")
        return "N1GHT Bot", i18n.t("Vypnúť", lang)
    except Exception:
        return "N1GHT Bot", "Vypnúť"


def _win32_signatures():
    """Nastav ctypes podpisy Win32 funkcií (64-bit handle).

    Bez argtypes/restype ctypes vracia handle ako 32-bit int a
    oreže ho – HINSTANCE exe (0x140000000) sa zmení na 0 a HWND/
    HMENU/HICON sa pri odovzdaní späť môžu poškodiť. Tray ikona
    sa potom síce ukáže, ale pravý klik nemusí otvoriť menu
    s položkami N1GHT Bot / Vypnúť (hlásené 2.1.2027).
    """
    import ctypes
    from ctypes import wintypes
    user32, shell32 = ctypes.windll.user32, ctypes.windll.shell32
    kernel32 = ctypes.windll.kernel32
    vp = ctypes.c_void_p
    kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
    kernel32.GetModuleHandleW.restype = vp
    user32.RegisterClassW.argtypes = [vp]
    user32.RegisterClassW.restype = wintypes.ATOM
    user32.RegisterWindowMessageW.argtypes = [wintypes.LPCWSTR]
    user32.RegisterWindowMessageW.restype = wintypes.UINT
    user32.CreateWindowExW.argtypes = [
        wintypes.DWORD, wintypes.LPCWSTR, wintypes.LPCWSTR,
        wintypes.DWORD, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, vp, vp, vp, vp]
    user32.CreateWindowExW.restype = vp
    user32.DestroyWindow.argtypes = [vp]
    user32.DestroyWindow.restype = wintypes.BOOL
    user32.DefWindowProcW.argtypes = [vp, wintypes.UINT,
                                      wintypes.WPARAM,
                                      wintypes.LPARAM]
    user32.DefWindowProcW.restype = ctypes.c_ssize_t
    user32.PostMessageW.argtypes = [vp, wintypes.UINT,
                                    wintypes.WPARAM,
                                    wintypes.LPARAM]
    user32.PostMessageW.restype = wintypes.BOOL
    user32.SendMessageW.argtypes = [vp, wintypes.UINT,
                                    wintypes.WPARAM,
                                    wintypes.LPARAM]
    user32.SendMessageW.restype = ctypes.c_ssize_t
    user32.GetMessageW.argtypes = [vp, vp, wintypes.UINT,
                                   wintypes.UINT]
    user32.GetMessageW.restype = wintypes.BOOL
    user32.TranslateMessage.argtypes = [vp]
    user32.DispatchMessageW.argtypes = [vp]
    user32.DispatchMessageW.restype = ctypes.c_ssize_t
    user32.PostQuitMessage.argtypes = [ctypes.c_int]
    user32.CreatePopupMenu.argtypes = []
    user32.CreatePopupMenu.restype = vp
    user32.AppendMenuW.argtypes = [vp, wintypes.UINT,
                                   ctypes.c_size_t,
                                   wintypes.LPCWSTR]
    user32.AppendMenuW.restype = wintypes.BOOL
    user32.SetMenuDefaultItem.argtypes = [vp, wintypes.UINT,
                                          wintypes.UINT]
    user32.SetMenuDefaultItem.restype = wintypes.BOOL
    user32.TrackPopupMenu.argtypes = [
        vp, wintypes.UINT, ctypes.c_int, ctypes.c_int,
        ctypes.c_int, vp, vp]
    user32.TrackPopupMenu.restype = wintypes.BOOL
    user32.DestroyMenu.argtypes = [vp]
    user32.DestroyMenu.restype = wintypes.BOOL
    user32.GetCursorPos.argtypes = [vp]
    user32.GetCursorPos.restype = wintypes.BOOL
    user32.SetForegroundWindow.argtypes = [vp]
    user32.SetForegroundWindow.restype = wintypes.BOOL
    user32.LoadImageW.argtypes = [vp, wintypes.LPCWSTR,
                                  wintypes.UINT, ctypes.c_int,
                                  ctypes.c_int, wintypes.UINT]
    user32.LoadImageW.restype = vp
    user32.LoadIconW.argtypes = [vp, vp]
    user32.LoadIconW.restype = vp
    user32.DestroyIcon.argtypes = [vp]
    user32.DestroyIcon.restype = wintypes.BOOL
    shell32.ExtractIconW.argtypes = [vp, wintypes.LPCWSTR,
                                     wintypes.UINT]
    shell32.ExtractIconW.restype = vp
    shell32.Shell_NotifyIconW.argtypes = [wintypes.DWORD, vp]
    shell32.Shell_NotifyIconW.restype = wintypes.BOOL
    return user32, shell32, kernel32


class _NativeTray:
    """Tray ikona pri hodinách cez Win32 (ctypes, bez pystray).

    pystray sa v CI builde neinštaluje, takže v exe nikdy nebola
    a X len minimalizovalo okno na lištu bez možnosti ukončenia
    (hlásené 2.1.2027). Natívne Shell_NotifyIcon nepotrebuje
    žiadnu externú knižnicu, funguje v každom builde.
    """

    _WM_TRAY = 0x0400 + 20          # WM_APP + 20
    _WM_COMMAND = 0x0111
    _WM_DESTROY = 0x0002
    _WM_CLOSE = 0x0010
    _WM_LBUTTONUP = 0x0202
    _WM_LBUTTONDBLCLK = 0x0203
    _WM_RBUTTONUP = 0x0205
    _WM_CONTEXTMENU = 0x007B
    _NIM_ADD, _NIM_DELETE = 0, 2
    _NIF_MESSAGE, _NIF_ICON, _NIF_TIP = 0x01, 0x02, 0x04
    _ID_OPEN, _ID_QUIT = 1001, 1002

    def __init__(self, on_open, on_quit):
        self._on_open = on_open
        self._on_quit = on_quit
        self._hwnd = None
        self._hicon = None
        self._own_icon = False
        self._thread = None
        self._ready = threading.Event()
        self._ok = False
        self._wndproc_ref = None
        self._taskbar_created = 0
        self._last_menu_at = 0.0

    # -- Win32 štruktúry -------------------------------------------
    def _structs(self, ctypes, wintypes):
        class NOTIFYICONDATAW(ctypes.Structure):
            _fields_ = [
                ("cbSize", wintypes.DWORD),
                ("hWnd", wintypes.HWND),
                ("uID", wintypes.UINT),
                ("uFlags", wintypes.UINT),
                ("uCallbackMessage", wintypes.UINT),
                ("hIcon", wintypes.HICON),
                ("szTip", wintypes.WCHAR * 128),
                ("dwState", wintypes.DWORD),
                ("dwStateMask", wintypes.DWORD),
                ("szInfo", wintypes.WCHAR * 256),
                ("uTimeout", wintypes.UINT),
                ("szInfoTitle", wintypes.WCHAR * 64),
                ("dwInfoFlags", wintypes.DWORD),
                ("guidItem", ctypes.c_byte * 16),
                ("hBalloonIcon", wintypes.HICON),
            ]
        return NOTIFYICONDATAW

    def _load_icon(self, ctypes, wintypes):
        user32, shell32, _kernel32 = _win32_signatures()
        # Ikona priamo z exe (naše logo), inak .ico vedľa appky.
        if getattr(sys, "frozen", False):
            icon = shell32.ExtractIconW(None, sys.executable, 0)
            if icon and int(icon) > 1:
                self._own_icon = True
                return icon
        candidates = []
        meipass = getattr(sys, "_MEIPASS", None)
        if meipass:
            candidates.append(Path(meipass) / "n1ght-bot.ico")
        candidates.append(Path(sys.executable).resolve().parent
                          / "n1ght-bot.ico")
        candidates.append(Path(__file__).resolve().parent.parent
                          / "n1ght-bot.ico")
        for candidate in candidates:
            if candidate.is_file():
                icon = user32.LoadImageW(
                    None, str(candidate), 1, 32, 32, 0x0010)
                if icon:
                    self._own_icon = True
                    return icon
        # IDI_APPLICATION ako posledná záchrana.
        return user32.LoadIconW(None, 32512)

    def _notify(self, action) -> bool:
        import ctypes
        from ctypes import wintypes
        nid_type = self._structs(ctypes, wintypes)
        nid = nid_type()
        nid.cbSize = ctypes.sizeof(nid_type)
        nid.hWnd = self._hwnd
        nid.uID = 1
        nid.uFlags = self._NIF_MESSAGE | self._NIF_ICON | self._NIF_TIP
        nid.uCallbackMessage = self._WM_TRAY
        nid.hIcon = self._hicon
        nid.szTip = "N1GHT Bot"
        _user32, shell32, _kernel32 = _win32_signatures()
        return bool(shell32.Shell_NotifyIconW(
            action, ctypes.byref(nid)))

    def _show_menu(self):
        import ctypes
        from ctypes import wintypes
        # Jeden pravý klik vie prísť ako RBUTTONUP aj
        # WM_CONTEXTMENU – menu ukáž len raz, inak sa po výbere
        # položky otvorí znova a vyzerá, že Vypnúť nefunguje.
        now = time.monotonic()
        if now - self._last_menu_at < 0.4:
            return
        self._last_menu_at = now
        user32, _shell32, _kernel32 = _win32_signatures()
        open_label, quit_label = _tray_labels()
        menu = user32.CreatePopupMenu()
        if not menu:
            log.error("Tray menu sa nepodarilo vytvoriť.")
            return
        # Presne dve položky pod sebou: N1GHT Bot, pod tým Vypnúť.
        user32.AppendMenuW(menu, 0, self._ID_OPEN, open_label)
        user32.AppendMenuW(menu, 0, self._ID_QUIT, quit_label)
        user32.SetMenuDefaultItem(menu, self._ID_OPEN, 0)
        point = wintypes.POINT()
        user32.GetCursorPos(ctypes.byref(point))
        # Vlastník menu musí byť foreground okno, inak Windows
        # menu hneď zavrie / kliky na položky nedoručí.
        user32.SetForegroundWindow(self._hwnd)
        log.info("Tray menu: %s / %s.", open_label, quit_label)
        # TPM_RIGHTBUTTON | TPM_RETURNCMD
        cmd = user32.TrackPopupMenu(
            menu, 0x0002 | 0x0100, point.x, point.y, 0,
            self._hwnd, None)
        user32.PostMessageW(self._hwnd, 0, 0, 0)
        user32.DestroyMenu(menu)
        if cmd == self._ID_OPEN:
            self._safe(self._on_open)
        elif cmd == self._ID_QUIT:
            self._safe(self._on_quit)

    @staticmethod
    def _safe(callback):
        try:
            callback()
        except Exception:
            log.exception("Tray akcia zlyhala.")

    def _run(self):
        import ctypes
        from ctypes import wintypes
        user32, _shell32, kernel32 = _win32_signatures()
        lresult = ctypes.c_ssize_t
        wndproc_type = ctypes.WINFUNCTYPE(
            lresult, wintypes.HWND, wintypes.UINT,
            wintypes.WPARAM, wintypes.LPARAM)

        def wndproc(hwnd, msg, wparam, lparam):
            if msg == self._WM_TRAY:
                event = lparam & 0xFFFF
                if event in (self._WM_LBUTTONUP,
                             self._WM_LBUTTONDBLCLK):
                    self._safe(self._on_open)
                elif event in (self._WM_RBUTTONUP,
                               self._WM_CONTEXTMENU):
                    self._show_menu()
                return 0
            if self._taskbar_created and \
                    msg == self._taskbar_created:
                self._notify(self._NIM_ADD)
                return 0
            if msg == self._WM_CLOSE:
                self._notify(self._NIM_DELETE)
                user32.DestroyWindow(hwnd)
                return 0
            if msg == self._WM_DESTROY:
                user32.PostQuitMessage(0)
                return 0
            return user32.DefWindowProcW(hwnd, msg, wparam, lparam)

        self._wndproc_ref = wndproc_type(wndproc)

        class WNDCLASSW(ctypes.Structure):
            _fields_ = [
                ("style", wintypes.UINT),
                ("lpfnWndProc", wndproc_type),
                ("cbClsExtra", ctypes.c_int),
                ("cbWndExtra", ctypes.c_int),
                ("hInstance", wintypes.HINSTANCE),
                ("hIcon", wintypes.HICON),
                ("hCursor", wintypes.HANDLE),
                ("hbrBackground", wintypes.HANDLE),
                ("lpszMenuName", wintypes.LPCWSTR),
                ("lpszClassName", wintypes.LPCWSTR),
            ]

        try:
            hinstance = kernel32.GetModuleHandleW(None)
            class_name = "N1GHTBotTrayWindow"
            wc = WNDCLASSW()
            wc.lpfnWndProc = self._wndproc_ref
            wc.hInstance = hinstance
            wc.lpszClassName = class_name
            if not user32.RegisterClassW(ctypes.byref(wc)):
                # Trieda už môže existovať z predchádzajúceho tray.
                pass
            self._taskbar_created = user32.RegisterWindowMessageW(
                "TaskbarCreated")
            # WS_EX_TOOLWINDOW | WS_POPUP: skryté okno, ktoré vie
            # byť vlastníkom tray menu a foreground oknom.
            self._hwnd = user32.CreateWindowExW(
                0x00000080, class_name, "N1GHT Bot", 0x80000000,
                0, 0, 0, 0, None, None, hinstance, None)
            if not self._hwnd:
                raise OSError("CreateWindowExW zlyhalo")
            self._hicon = self._load_icon(ctypes, wintypes)
            self._ok = self._notify(self._NIM_ADD)
            if not self._ok:
                raise OSError("Shell_NotifyIconW zlyhalo")
            log.info("Tray ikona pri hodinách je aktívna.")
        except Exception:
            log.exception("Natívna tray ikona sa nepodarila.")
            self._ok = False
        finally:
            self._ready.set()
        if not self._ok:
            return
        msg = wintypes.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            user32.TranslateMessage(ctypes.byref(msg))
            user32.DispatchMessageW(ctypes.byref(msg))
        if self._own_icon and self._hicon:
            user32.DestroyIcon(self._hicon)

    def start(self) -> bool:
        if os.name != "nt":
            return False
        self._thread = threading.Thread(
            target=self._run, name="n1ght-tray", daemon=True)
        self._thread.start()
        self._ready.wait(timeout=5)
        return self._ok

    def stop(self) -> None:
        if self._hwnd:
            try:
                user32, _shell32, _kernel32 = _win32_signatures()
                user32.PostMessageW(
                    self._hwnd, self._WM_CLOSE, 0, 0)
            except Exception:
                pass
            self._hwnd = None


def start_tray(on_open, on_quit) -> bool:
    """Tray ikona pri hodinách: klik otvorí, pravý klik menu
    Otvoriť / Ukončiť. Natívne cez Win32, bez externej knižnice."""
    global _tray_icon
    if _tray_icon is not None:
        return True
    tray = _NativeTray(on_open, on_quit)
    if tray.start():
        _tray_icon = tray
        return True
    # Záloha pre vývojové prostredie s pystray.
    try:
        import pystray
        from PIL import Image
        icon_path = _icon_path()
        image = Image.open(icon_path) if icon_path else \
            Image.new("RGBA", (64, 64), (225, 29, 72, 255))
        open_label, quit_label = _tray_labels()
        _tray_icon = pystray.Icon(
            "N1GHT Bot", image, "N1GHT Bot",
            menu=pystray.Menu(
                pystray.MenuItem(open_label,
                                 lambda icon, item: on_open(),
                                 default=True),
                pystray.MenuItem(quit_label,
                                 lambda icon, item: on_quit())))
        _tray_icon.run_detached()
        return True
    except ImportError:
        log.info("Tray ikona nie je dostupná (nie Windows).")
        _tray_icon = None
        return False
    except Exception:
        log.exception("Tray ikona sa nepodarila.")
        _tray_icon = None
        return False


def stop_tray() -> None:
    global _tray_icon
    tray, _tray_icon = _tray_icon, None
    if tray is None:
        return
    try:
        tray.stop()
    except Exception:
        pass


def _start_tray(window) -> bool:
    """Tray pre okno appky. Bez nej X okno normálne zavrie,
    aby používateľ nezostal bez appky aj bez tray ikony."""
    def _open():
        try:
            window.restore()
        except Exception:
            pass
        window.show()

    def _quit():
        global _intentional_quit
        _intentional_quit = True
        stop_tray()
        window.destroy()

    return start_tray(_open, _quit)


_window_icon_handles: list = []


def _load_window_icons():
    """Malá a veľká ikona okna z pribalenej ICO / exe."""
    user32, shell32, _kernel32 = _win32_signatures()
    candidates = []
    try:
        from . import installer
        bundled = installer.bundled_icon_path()
        if bundled:
            candidates.append(bundled)
    except Exception:
        pass
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        candidates.append(Path(meipass) / "n1ght-bot.ico")
    candidates.append(Path(__file__).resolve().parent.parent
                      / "n1ght-bot.ico")
    small = big = None
    for candidate in candidates:
        if candidate.is_file():
            # IMAGE_ICON=1, LR_LOADFROMFILE=0x10
            small = user32.LoadImageW(None, str(candidate), 1,
                                      16, 16, 0x0010)
            big = user32.LoadImageW(None, str(candidate), 1,
                                    48, 48, 0x0010)
            if small or big:
                break
    if not small and getattr(sys, "frozen", False):
        icon = shell32.ExtractIconW(None, sys.executable, 0)
        if icon and int(icon) > 1:
            small = big = icon
    handles = [h for h in (small, big) if h]
    _window_icon_handles.extend(handles)
    return small, big


def _apply_window_icon_once() -> bool:
    """Nastav ikonu natívneho okna (taskbar bežiacej appky).

    Okno pywebview nemá icon parameter (v 1.1.0 okno zabil), takže
    taskbar si berie ikonu z exe cez Windows cache a po aktualizácii
    môže ukazovať starú. WM_SETICON + trieda okna ju nastavia
    priamo, bez cache.
    """
    if os.name != "nt":
        return False
    import ctypes
    from ctypes import wintypes
    user32, _shell32, _kernel32 = _win32_signatures()
    user32.IsWindowVisible.argtypes = [ctypes.c_void_p]
    user32.IsWindowVisible.restype = wintypes.BOOL
    user32.GetWindowThreadProcessId.argtypes = [
        ctypes.c_void_p, ctypes.POINTER(wintypes.DWORD)]
    user32.GetWindowThreadProcessId.restype = wintypes.DWORD
    user32.GetWindowTextLengthW.argtypes = [ctypes.c_void_p]
    user32.GetWindowTextLengthW.restype = ctypes.c_int
    user32.GetWindowTextW.argtypes = [ctypes.c_void_p,
                                      wintypes.LPWSTR,
                                      ctypes.c_int]
    user32.GetWindowTextW.restype = ctypes.c_int
    user32.EnumWindows.argtypes = [ctypes.c_void_p,
                                   wintypes.LPARAM]
    user32.EnumWindows.restype = wintypes.BOOL
    user32.SetClassLongPtrW.argtypes = [ctypes.c_void_p,
                                        ctypes.c_int,
                                        ctypes.c_ssize_t]
    user32.SetClassLongPtrW.restype = ctypes.c_ssize_t
    found: list[int] = []
    pid = os.getpid()

    enum_proc = ctypes.WINFUNCTYPE(
        wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def _enum(hwnd, _lparam):
        if not user32.IsWindowVisible(hwnd):
            return True
        owner = wintypes.DWORD()
        user32.GetWindowThreadProcessId(hwnd, ctypes.byref(owner))
        if owner.value != pid:
            return True
        length = user32.GetWindowTextLengthW(hwnd)
        if length <= 0:
            return True
        buffer = ctypes.create_unicode_buffer(length + 1)
        user32.GetWindowTextW(hwnd, buffer, length + 1)
        if buffer.value == "N1GHT Bot":
            found.append(hwnd)
            return False
        return True

    callback = enum_proc(_enum)
    user32.EnumWindows(callback, 0)
    if not found:
        return False
    small, big = _load_window_icons()
    if not small and not big:
        return False
    hwnd = found[0]
    # WM_SETICON=0x0080, ICON_SMALL=0, ICON_BIG=1;
    # GCLP_HICON=-14, GCLP_HICONSM=-34.
    if small:
        user32.SendMessageW(hwnd, 0x0080, 0, small)
        user32.SetClassLongPtrW(hwnd, -34, small)
    if big:
        user32.SendMessageW(hwnd, 0x0080, 1, big)
        user32.SetClassLongPtrW(hwnd, -14, big)
    log.info("Ikona okna a taskbaru nastavená priamo cez Win32.")
    return True


def _apply_window_icon() -> None:
    """Skúšaj nastaviť ikonu okna, kým HWND nevznikne (max ~10 s)."""
    if os.name != "nt":
        return

    def _worker():
        for _ in range(50):
            try:
                if _apply_window_icon_once():
                    return
            except Exception:
                log.exception("Ikonu okna sa nepodarilo nastaviť.")
                return
            time.sleep(0.2)

    threading.Thread(target=_worker, name="n1ght-window-icon",
                     daemon=True).start()


def open_window(url: str, minimize_to_tray: bool = True,
                start_tray_icon: bool = True) -> bool:
    ok, _intentional = open_window_ex(
        url, minimize_to_tray, start_tray_icon=start_tray_icon)
    return ok


def open_window_ex(url: str, minimize_to_tray: bool = True,
                   start_tray_icon: bool = True):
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
        # Tray ikona pri hodinách hneď od štartu, nie až po X –
        # používateľ ju tam hľadá a vie z nej appku otvoriť aj
        # ukončiť. Keď sa nepodarí, X appku normálne ukončí
        # (nesmie ostať bežať bez okna aj bez tray ikony).
        # Druhé spustenie appky (dashboard už beží) tray ikonu
        # nerobí – inak sú pri hodinách dve ikony a pravý klik
        # na starú kópiu neukazuje aktuálne menu.
        tray_ok = _start_tray(window) if start_tray_icon else False
        _apply_window_icon()
        if not tray_ok:
            log.warning("Tray ikona nie je dostupná, X appku "
                        "ukončí.")

        def _on_closing():
            # X = schovať do tray a nechať bota bežať na pozadí,
            # ak je to zapnuté v Nastaveniach a tray naozaj beží.
            # Inak X appku ukončí – žiadna pasca na lište, z
            # ktorej sa nedá vypnúť inak než cez Správcu úloh
            # (hlásené 2.1.2027).
            global _intentional_quit
            if start_tray_icon and _minimize_enabled() \
                    and _start_tray(window):
                log.info("Okno schované do tray, bot beží "
                         "na pozadí.")
                window.hide()
                return False
            _intentional_quit = True
            stop_tray()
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
        stop_tray()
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
    stop_tray()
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


_APPROVED_KEY = (r"Software\Microsoft\Windows\CurrentVersion"
                 r"\Explorer\StartupApproved\Run")


def _autostart_command() -> str:
    if getattr(sys, "frozen", False):
        return f'"{Path(sys.executable).resolve()}" --no-browser'
    pythonw = Path(sys.executable).with_name("pythonw.exe")
    exe = pythonw if pythonw.exists() else Path(sys.executable)
    main = Path(__file__).resolve().parent.parent / "main.py"
    return f'"{exe}" "{main}" --no-browser'


def _run_value() -> str | None:
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            _RUN_KEY) as key:
            value, _ = winreg.QueryValueEx(key, _RUN_NAME)
        return str(value) if value else None
    except OSError:
        return None


def _startup_approved() -> bool:
    """False, ak autostart vypol Správca úloh (StartupApproved).

    Run kľúč vtedy existuje, ale Windows appku po prihlásení
    nespustí – prepínač v appke by klamal, že je zapnutý.
    """
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            _APPROVED_KEY) as key:
            value, _ = winreg.QueryValueEx(key, _RUN_NAME)
        # Prvý bajt: 2 = povolené, 3 = zakázané v Správcovi úloh.
        return not value or value[0] != 3
    except OSError:
        return True


def _command_target_exists(command: str) -> bool:
    target = command.strip()
    if target.startswith('"'):
        end = target.find('"', 1)
        target = target[1:end] if end > 0 else target.strip('"')
    else:
        target = target.split(" ")[0]
    return bool(target) and Path(target).exists()


def autostart_enabled() -> bool:
    if os.name != "nt":
        return False
    value = _run_value()
    return bool(value) and _command_target_exists(value) \
        and _startup_approved()


def _save_autostart_config(enabled: bool) -> None:
    try:
        from .config import load_config, save_config
        cfg = load_config()
        cfg.setdefault("app", {})["autostart"] = bool(enabled)
        save_config(cfg)
    except Exception:
        log.exception("Autostart sa nepodarilo uložiť do configu.")


def _write_autostart(enabled: bool) -> None:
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
    if enabled:
        # Zruš prípadný zákaz zo Správcu úloh, prepínač v appke
        # je rozhodnutie používateľa.
        try:
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER,
                                  _APPROVED_KEY) as key:
                winreg.SetValueEx(
                    key, _RUN_NAME, 0, winreg.REG_BINARY,
                    bytes([2]) + bytes(11))
        except OSError:
            pass


def set_autostart(enabled: bool) -> tuple[bool, str]:
    """Zapne/vypne štart appky po prihlásení do Windows (HKCU Run)."""
    if os.name != "nt":
        return False, "Autostart je dostupný len vo Windowse."
    try:
        _write_autostart(bool(enabled))
    except OSError as exc:
        return False, f"Autostart sa nepodarilo nastaviť: {exc}"
    _save_autostart_config(bool(enabled))
    log.info("Autostart po prihlásení: %s (%s).",
             "zapnutý" if enabled else "vypnutý",
             _autostart_command() if enabled else "-")
    return True, ("Appka sa spustí sama po prihlásení do Windows "
                  "a ukáže sa ikona pri hodinách."
                  if enabled else
                  "Autostart po prihlásení je vypnutý.")


def heal_autostart() -> None:
    """Oprav autostart pri každom štarte appky.

    Keď používateľ exe presunie alebo prepíše novou verziou na
    inom mieste, Run kľúč ukazuje na starú cestu a Windows po
    prihlásení nespustí nič (hlásené 2.1.2027). Ak je autostart
    zapnutý v configu alebo Run kľúč existuje, prepíš ho na
    aktuálnu cestu exe.
    """
    if os.name != "nt":
        return
    try:
        from .config import load_config
        wanted = (load_config().get("app") or {}).get("autostart")
    except Exception:
        wanted = None
    value = _run_value()
    if wanted is False:
        return
    if wanted is not True and not value:
        return
    command = _autostart_command()
    if value != command or not _startup_approved():
        try:
            _write_autostart(True)
            log.info("Autostart opravený na aktuálnu cestu: %s",
                     command)
        except OSError:
            log.exception("Autostart sa nepodarilo opraviť.")
    if wanted is None:
        _save_autostart_config(True)
