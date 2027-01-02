"""Windows inštalátor zabudovaný v N1GHT-Bot.exe.

Stiahnutý exe je zároveň inštalátor aj portable verzia:
- ``N1GHT-Bot.exe --install`` (alebo prvé spustenie zo Stiahnutých
  súborov / plochy bez nastavení vedľa exe) sa opýta, kam appku
  nainštalovať (disk C, D, ...), vytvorí priečinok ``N1GHT Bot``,
  skopíruje tam exe, vytvorí zástupcu na ploche a v ponuke Štart
  a zapíše odinštalovanie do Windows (Aplikácie a funkcie).
- Nastavenia, tokeny a body žijú vedľa nainštalovaného exe v tom
  istom priečinku, takže aktualizátor exe prepíše na mieste a
  o nič neprídeš. Portable použitie (exe v vlastnom priečinku
  s nastaveniami) funguje ďalej bez inštalácie.
"""
from __future__ import annotations

import json
import logging
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

log = logging.getLogger("n1ght-stream-bot")

APP_NAME = "N1GHT Bot"
EXE_NAME = "N1GHT-Bot.exe"
MARKER = ".n1ght-installed"


def is_frozen() -> bool:
    return bool(getattr(sys, "frozen", False))


def exe_path() -> Path:
    return Path(sys.executable).resolve()


def default_install_dir() -> Path:
    local = os.environ.get("LOCALAPPDATA")
    if local:
        return Path(local) / "Programs" / APP_NAME
    return Path.home() / APP_NAME


def looks_like_fresh_download(path: Path) -> bool:
    """True, ak exe beží zo Stiahnutých/plochy a vedľa nie sú nastavenia."""
    if (path.parent / MARKER).exists():
        return False
    if (path.parent / "config.json").exists() or \
            (path.parent / ".env").exists():
        return False
    parent = path.parent.name.lower()
    return parent in {"downloads", "stiahnuté súbory", "desktop",
                      "plocha", "temp", "tmp"}


def should_offer_install(argv: list[str]) -> bool:
    if "--install" in argv:
        return is_frozen() and os.name == "nt"
    if "--no-install" in argv or "--server" in argv or \
            "--window" in argv or "--no-browser" in argv:
        return False
    return is_frozen() and os.name == "nt" and \
        looks_like_fresh_download(exe_path())


def bundled_icon_path() -> Path | None:
    """ICO pribalená v exe (PyInstaller datas), v zdrojákoch v koreni."""
    candidates = []
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        candidates.append(Path(meipass) / "n1ght-bot.ico")
    candidates.append(Path(__file__).resolve().parent.parent
                      / "n1ght-bot.ico")
    candidates.append(exe_path().parent / "n1ght-bot.ico")
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def versioned_icon_name(version: str) -> str:
    safe = re.sub(r"[^0-9A-Za-z._-]+", "-", str(version or "current"))
    return f"n1ght-bot-{safe.strip('.-') or 'current'}.ico"


def ensure_versioned_icon(folder: Path, version: str) -> Path | None:
    """Skopíruje aktuálnu ICO pod názvom s verziou vedľa exe.

    Windows si ikonu zástupcu cachuje podľa cesty a indexu. Keď
    zástupca ukazuje na ``N1GHT-Bot.exe,0`` a exe sa prepíše novou
    verziou na tom istom mieste, plocha aj pripnutý taskbar môžu
    donekonečna ukazovať starú ikonu (hlásené 2.1.2027). Nová
    cesta ``n1ght-bot-1.7.4.ico`` cache obíde bez mazania celej
    icon cache a bez reštartu Prieskumníka.
    """
    source = bundled_icon_path()
    if source is None:
        return None
    folder = Path(folder)
    destination = folder / versioned_icon_name(version)
    try:
        folder.mkdir(parents=True, exist_ok=True)
        if source.resolve() != destination.resolve():
            # Rovnaká verzia = rovnaká ikona; prepísanie len keď
            # chýba alebo sa líši veľkosť (poškodená kópia).
            if not destination.is_file() or \
                    destination.stat().st_size != source.stat().st_size:
                shutil.copy2(source, destination)
        return destination
    except OSError:
        log.exception("Verziovanú ikonu sa nepodarilo uložiť do %s.",
                      folder)
        return None


def _shortcut_folders_ps() -> str:
    # Známe priečinky cez Windows, nie natvrdo %USERPROFILE%\Desktop:
    # plocha môže byť presmerovaná do OneDrive a zástupca vytvorený
    # v starom priečinku používateľ vôbec nevidí.
    return (
        "$desktop=[Environment]::GetFolderPath('Desktop');"
        "$programs=[Environment]::GetFolderPath('Programs');"
        "$pinned=Join-Path $env:APPDATA "
        "'Microsoft\\Internet Explorer\\Quick Launch\\User Pinned\\TaskBar';"
    )


def _set_shortcut_ps(link_expr: str) -> str:
    return (
        f"$s=$shell.CreateShortcut({link_expr});"
        "$s.TargetPath=$env:N1GHT_SHORTCUT_TARGET;"
        "$s.WorkingDirectory=[IO.Path]::GetDirectoryName("
        "$env:N1GHT_SHORTCUT_TARGET);"
        "$s.IconLocation=$env:N1GHT_SHORTCUT_ICON + ',0';"
        "$s.Description='N1GHT Bot';"
        "$s.Save();"
        "Write-Output $s.FullName;"
    )


def _run_shortcut_ps(script: str, target: Path,
                     icon: Path) -> list[Path]:
    env = dict(os.environ)
    env["N1GHT_SHORTCUT_TARGET"] = str(target)
    env["N1GHT_SHORTCUT_ICON"] = str(icon)
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive",
             "-Command", script],
            check=True, capture_output=True, text=True,
            timeout=30, env=env)
    except Exception:
        log.exception("Zástupcov N1GHT Bot sa nepodarilo obnoviť.")
        return []
    return [Path(line.strip()) for line in result.stdout.splitlines()
            if line.strip()]


def _notify_shell(paths: list[Path]) -> None:
    """Povedz Prieskumníkovi, nech ikony prekreslí hneď."""
    if os.name != "nt":
        return
    try:
        import ctypes
        shell32 = ctypes.windll.shell32
        # SHCNE_UPDATEITEM + SHCNF_PATHW pre každý zástupca,
        # SHCNE_ASSOCCHANGED pre taskbar/Štart.
        for path in paths:
            shell32.SHChangeNotify(0x00002000, 0x0005,
                                   ctypes.c_wchar_p(str(path)), None)
        shell32.SHChangeNotify(0x08000000, 0x0000, None, None)
    except Exception:
        log.exception("Oznámenie Prieskumníkovi o ikonách zlyhalo.")


def create_shortcuts(target: Path, icon: Path | None = None) -> list[Path]:
    """Zástupcovia na ploche a v Štarte s verziovanou ikonou."""
    target = Path(target)
    icon = Path(icon) if icon else target
    script = (
        "$ErrorActionPreference='Stop';"
        "$shell=New-Object -ComObject WScript.Shell;"
        + _shortcut_folders_ps()
        + "foreach($folder in @($desktop,$programs)){"
          "if(-not $folder){continue};"
          "New-Item -ItemType Directory -Force -Path $folder | Out-Null;"
          "$link=Join-Path $folder 'N1GHT Bot.lnk';"
        + _set_shortcut_ps("$link")
        + "}"
    )
    made = _run_shortcut_ps(script, target, icon)
    _notify_shell(made)
    return made


def refresh_shortcuts(target: Path, icon: Path) -> list[Path]:
    """Obnov existujúcich zástupcov vrátane pripnutého taskbaru.

    Aktualizácia prepíše exe na mieste, ale zástupca na ploche,
    v Štarte a najmä pripnutý odkaz v taskbare sú samostatné .lnk
    súbory – samy sa neobnovia a Windows pri nich drží starú ikonu
    aj starú cieľovú cestu. Obnovia sa len odkazy N1GHT Bot (podľa
    názvu alebo cieľového exe), žiadny nový zástupca sa nevytvára,
    takže portable používateľovi, ktorý si ikonu zmazal, sa
    nevráti.
    """
    target, icon = Path(target), Path(icon)
    script = (
        "$ErrorActionPreference='SilentlyContinue';"
        "$shell=New-Object -ComObject WScript.Shell;"
        + _shortcut_folders_ps()
        + "foreach($folder in @($desktop,$programs,$pinned)){"
          "if(-not $folder -or -not (Test-Path -LiteralPath $folder))"
          "{continue};"
          "foreach($file in Get-ChildItem -LiteralPath $folder "
          "-Filter '*.lnk' -File){"
          "$old=$shell.CreateShortcut($file.FullName);"
          "$targetName=[IO.Path]::GetFileName($old.TargetPath);"
          "if($file.BaseName -ne 'N1GHT Bot' -and "
          "$targetName -ne 'N1GHT-Bot.exe'){continue};"
          "$link=$file.FullName;"
        + _set_shortcut_ps("$link")
        + "}}"
    )
    refreshed = _run_shortcut_ps(script, target, icon)
    if refreshed:
        log.info("Ikona obnovená v zástupcoch: %s",
                 ", ".join(str(p) for p in refreshed))
    _notify_shell(refreshed)
    return refreshed


def refresh_shortcut_icons(version: str) -> list[Path]:
    """Pri štarte appky: verziovaná ikona + obnova zástupcov.

    Beží len v zabalenom exe na Windowse. Ikona sa uloží vedľa exe
    (alebo do dátového priečinka, keď je priečinok exe len na
    čítanie, napr. MSIX), zástupcovia sa prepíšu na ňu a na
    aktuálnu cestu exe.
    """
    if os.name != "nt" or not is_frozen():
        return []
    target = exe_path()
    icon = ensure_versioned_icon(target.parent, version)
    if icon is None:
        try:
            from .config import app_dir
            icon = ensure_versioned_icon(app_dir(), version)
        except Exception:
            log.exception("Ikonu sa nepodarilo uložiť ani do dát.")
    if icon is None:
        # Bez ICO aspoň oprav cieľové cesty zástupcov na exe.
        icon = target
    return refresh_shortcuts(target, icon)


def write_uninstaller(folder: Path) -> Path:
    bat = folder / "Odinštalovať N1GHT Bot.bat"
    bat.write_text(
        "@echo off\r\n"
        "echo Odinstalovanie N1GHT Bot...\r\n"
        "taskkill /IM N1GHT-Bot.exe /F >nul 2>&1\r\n"
        'del "%USERPROFILE%\\Desktop\\N1GHT Bot.lnk" >nul 2>&1\r\n'
        'del "%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\'
        'N1GHT Bot.lnk" >nul 2>&1\r\n'
        'del "%APPDATA%\\Microsoft\\Internet Explorer\\Quick Launch\\'
        'User Pinned\\TaskBar\\N1GHT Bot.lnk" >nul 2>&1\r\n'
        'reg delete "HKCU\\Software\\Microsoft\\Windows\\'
        'CurrentVersion\\Uninstall\\N1GHTBot" /f >nul 2>&1\r\n'
        "echo Hotovo. Priecinok s nastaveniami mozes zmazat rucne.\r\n"
        "pause\r\n", encoding="utf-8")
    return bat


def register_uninstall(folder: Path, version: str,
                       icon: Path | None = None) -> None:
    try:
        import winreg
        key = winreg.CreateKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Uninstall"
            r"\N1GHTBot")
        values = {
            "DisplayName": APP_NAME,
            "DisplayVersion": version,
            "Publisher": APP_NAME,
            "InstallLocation": str(folder),
            "DisplayIcon": str(icon or folder / EXE_NAME),
            "UninstallString": str(folder /
                                   "Odinštalovať N1GHT Bot.bat"),
        }
        for name, value in values.items():
            winreg.SetValueEx(key, name, 0, winreg.REG_SZ, value)
        winreg.CloseKey(key)
    except Exception:
        pass


# Jazyky inštalátora: angličtina prvá a predvolená, s vlajkami.
# Čerstvo stiahnutá appka štartuje v angličtine, tu si používateľ
# pri inštalácii vyberie svoj jazyk.
INSTALL_LANGUAGES: tuple[tuple[str, str], ...] = (
    ("en", "🇬🇧 English"),
    ("sk", "🇸🇰 Slovenčina"),
    ("cs", "🇨🇿 Čeština"),
    ("de", "🇩🇪 Deutsch"),
    ("pl", "🇵🇱 Polski"),
    ("hu", "🇭🇺 Magyar"),
    ("es", "🇪🇸 Español"),
    ("fr", "🇫🇷 Français"),
)


def write_language_choice(folder: Path, language: str) -> None:
    """Ulož zvolený jazyk do config.json v priečinku appky.

    Existujúci config sa len doplní o app.language, ostatné
    nastavenia a tokeny sa nedotýkajú.
    """
    codes = {code for code, _ in INSTALL_LANGUAGES}
    language = language if language in codes else "en"
    path = Path(folder) / "config.json"
    data: dict = {}
    try:
        loaded = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(loaded, dict):
            data = loaded
    except (OSError, ValueError):
        data = {}
    app = data.get("app")
    if not isinstance(app, dict):
        app = {}
        data["app"] = app
    app["language"] = language
    try:
        path.write_text(json.dumps(data, ensure_ascii=False,
                                   indent=2), encoding="utf-8")
    except OSError:
        log.exception("Jazyk %s sa nepodarilo uložiť do %s.",
                      language, path)


def ask_language() -> str:
    """Okno výberu jazyka s vlajkami, angličtina prvá/predvolená."""
    try:
        import tkinter as tk
    except Exception:
        return "en"
    root = tk.Tk()
    root.title("N1GHT Bot – Language / Jazyk")
    root.resizable(False, False)
    choice = tk.StringVar(value="en")
    tk.Label(root, text="Choose your language / Vyber si jazyk",
             font=("Segoe UI", 12, "bold")).pack(
                 padx=24, pady=(18, 10))
    for code, label in INSTALL_LANGUAGES:
        tk.Radiobutton(root, text=label, value=code,
                       variable=choice, font=("Segoe UI", 12),
                       anchor="w").pack(fill="x", padx=36, pady=2)
    tk.Button(root, text="OK", width=16,
              command=root.destroy).pack(padx=24, pady=16)
    root.mainloop()
    return choice.get() or "en"


def install_to(folder: Path, version: str = "",
               language: str = "en") -> Path:
    """Nainštaluje exe do priečinka, vráti cestu k nainštalovanému exe."""
    folder = Path(folder)
    if folder.name != APP_NAME:
        folder = folder / APP_NAME
    folder.mkdir(parents=True, exist_ok=True)
    # Jedna inštalácia: všetky priečinky appky (Spotify widget,
    # zvuky, pozadia, zálohy, logy) vzniknú rovno v priečinku bota.
    for name in ("spotify-widget", "sounds", "backgrounds",
                 "backups", "logs"):
        (folder / name).mkdir(parents=True, exist_ok=True)
    target = folder / EXE_NAME
    source = exe_path()
    if source != target.resolve():
        shutil.copy2(source, target)
    (folder / MARKER).write_text(version, encoding="utf-8")
    write_language_choice(folder, language)
    write_uninstaller(folder)
    # Verziovaná ICO vedľa exe: zástupcovia na ploche, v Štarte aj
    # pripnutý taskbar dostanú novú cestu ikony, takže Windows
    # nemôže držať starú ikonu z cache (hlásené 2.1.2027).
    icon = ensure_versioned_icon(folder, version) or target
    create_shortcuts(target, icon)
    refresh_shortcuts(target, icon)
    register_uninstall(folder, version, icon)
    return target


def ask_and_install(version: str = "") -> bool:
    """Dialóg výberu priečinka. True = nainštalované a spustené."""
    try:
        import tkinter as tk
        from tkinter import filedialog, messagebox
    except Exception:
        return False
    language = ask_language()
    root = tk.Tk()
    root.withdraw()
    if language == "sk":
        title = "Inštalácia N1GHT Bot"
        text = ("Vitaj v N1GHT Bot!\n\nChceš appku nainštalovať? "
                "Vyberieš si disk a priečinok (napríklad C alebo D), "
                "vytvorí sa priečinok N1GHT Bot a ikonka na ploche.\n\n"
                "Nie = spustiť len portable, bez inštalácie.")
        folder_title = "Kam nainštalovať N1GHT Bot? Vyber disk/priečinok"
    else:
        title = "Install N1GHT Bot"
        text = ("Welcome to N1GHT Bot!\n\nDo you want to install "
                "the app? You choose a drive and folder (for "
                "example C or D), a N1GHT Bot folder and a desktop "
                "icon will be created.\n\n"
                "No = run portable only, without installing.")
        folder_title = "Where to install N1GHT Bot? Choose a drive/folder"
    proceed = messagebox.askyesno(title, text)
    if not proceed:
        # Portable: jazyk si appka zapamätá vedľa exe.
        write_language_choice(exe_path().parent, language)
        root.destroy()
        return False
    chosen = filedialog.askdirectory(
        title=folder_title,
        initialdir=str(default_install_dir().parent))
    root.destroy()
    if not chosen:
        return False
    try:
        target = install_to(Path(chosen), version, language)
    except OSError as exc:
        root2 = tk.Tk(); root2.withdraw()
        messagebox.showerror(
            "Inštalácia N1GHT Bot",
            f"Inštalácia zlyhala: {exc}\nSkús iný priečinok, "
            "napríklad na disku D alebo v Dokumentoch.")
        root2.destroy()
        return False
    subprocess.Popen([str(target), "--no-install"],
                     cwd=str(target.parent))
    return True
