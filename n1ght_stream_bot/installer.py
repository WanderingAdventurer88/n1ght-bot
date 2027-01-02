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

import os
import shutil
import subprocess
import sys
from pathlib import Path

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


def _shortcut_ps(target: Path, link: Path) -> str:
    return (
        "$s=(New-Object -ComObject WScript.Shell)."
        f"CreateShortcut('{link}');"
        f"$s.TargetPath='{target}';"
        f"$s.WorkingDirectory='{target.parent}';"
        f"$s.IconLocation='{target},0';$s.Save()")


def create_shortcuts(target: Path) -> list[Path]:
    made: list[Path] = []
    home = Path.home()
    places = [home / "Desktop",
              home / "AppData" / "Roaming" / "Microsoft" / "Windows" /
              "Start Menu" / "Programs"]
    for folder in places:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            link = folder / f"{APP_NAME}.lnk"
            subprocess.run(
                ["powershell", "-NoProfile", "-Command",
                 _shortcut_ps(target, link)],
                check=True, capture_output=True, timeout=30)
            made.append(link)
        except Exception:
            pass
    return made


def write_uninstaller(folder: Path) -> Path:
    bat = folder / "Odinštalovať N1GHT Bot.bat"
    bat.write_text(
        "@echo off\r\n"
        "echo Odinstalovanie N1GHT Bot...\r\n"
        "taskkill /IM N1GHT-Bot.exe /F >nul 2>&1\r\n"
        'del "%USERPROFILE%\\Desktop\\N1GHT Bot.lnk" >nul 2>&1\r\n'
        'del "%APPDATA%\\Microsoft\\Windows\\Start Menu\\Programs\\'
        'N1GHT Bot.lnk" >nul 2>&1\r\n'
        'reg delete "HKCU\\Software\\Microsoft\\Windows\\'
        'CurrentVersion\\Uninstall\\N1GHTBot" /f >nul 2>&1\r\n'
        "echo Hotovo. Priecinok s nastaveniami mozes zmazat rucne.\r\n"
        "pause\r\n", encoding="utf-8")
    return bat


def register_uninstall(folder: Path, version: str) -> None:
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
            "DisplayIcon": str(folder / EXE_NAME),
            "UninstallString": str(folder /
                                   "Odinštalovať N1GHT Bot.bat"),
        }
        for name, value in values.items():
            winreg.SetValueEx(key, name, 0, winreg.REG_SZ, value)
        winreg.CloseKey(key)
    except Exception:
        pass


def install_to(folder: Path, version: str = "") -> Path:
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
    write_uninstaller(folder)
    create_shortcuts(target)
    register_uninstall(folder, version)
    return target


def ask_and_install(version: str = "") -> bool:
    """Dialóg výberu priečinka. True = nainštalované a spustené."""
    try:
        import tkinter as tk
        from tkinter import filedialog, messagebox
    except Exception:
        return False
    root = tk.Tk()
    root.withdraw()
    proceed = messagebox.askyesno(
        "Inštalácia N1GHT Bot",
        "Vitaj v N1GHT Bot!\n\nChceš appku nainštalovať? "
        "Vyberieš si disk a priečinok (napríklad C alebo D), "
        "vytvorí sa priečinok N1GHT Bot a ikonka na ploche.\n\n"
        "Nie = spustiť len portable, bez inštalácie.")
    if not proceed:
        root.destroy()
        return False
    chosen = filedialog.askdirectory(
        title="Kam nainštalovať N1GHT Bot? Vyber disk/priečinok",
        initialdir=str(default_install_dir().parent))
    root.destroy()
    if not chosen:
        return False
    try:
        target = install_to(Path(chosen), version)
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
