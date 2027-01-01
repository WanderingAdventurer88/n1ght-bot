"""Aktualizácie cez GitHub Releases.

Appka po štarte (a raz denne) skontroluje najnovší release
repozitára. Ak je novšia verzia, dashboard ukáže banner
„Dostupná aktualizácia X“ s tlačidlom Aktualizovať. Po kliknutí
sa stiahne N1GHT-Bot.exe z releasu, overí sa SHA-256 checksum
(z assetu .sha256 alebo z digestu, ktorý posiela GitHub API),
a pomocný PowerShell skript po vypnutí appky nahradí .exe
a spustí novú verziu. Dáta (.env, config.json, points.json…)
sú vedľa .exe a aktualizácia sa ich nedotýka. Pri zlyhaní
ostáva stará verzia funkčná (záloha .bak).
"""
from __future__ import annotations

import hashlib
import json
import logging
import os
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

from . import __version__
from .config import app_dir, load_config

log = logging.getLogger("n1ght-stream-bot")

REPO = "WanderingAdventurer88/n1ght-bot"
API_LATEST = f"https://api.github.com/repos/{REPO}/releases/latest"
ASSET_NAME = "N1GHT-Bot.exe"
CHECK_INTERVAL_SECONDS = 24 * 3600

_state: dict = {
    "current": __version__,
    "latest": None,
    "update_available": False,
    "release_url": None,
    "notes": "",
    "checked_at": None,
    "error": None,
    "applying": False,
}
_lock = threading.Lock()
_release_cache: dict | None = None


LEGACY_VERSIONS = {
    "2026.12.31.1": (0, 9, 0),
    "2026.12.31.2": (1, 0, 0),
    # Prechodové tagy: stará appka 1.0.0 (2026.12.31.2) porovnávala
    # dátumovo, preto releasy 1.1.0-1.1.2 niesli staré tagy, hoci
    # appka vnútri už mala sémantickú verziu. Každý taký tag tu
    # musí byť namapovaný, inak by sa porovnal ako (2026, 12, 31, x)
    # a appka by si vlastný release ponúkala ako aktualizáciu
    # donekonečna (slučka v 1.1.2 s tagom v2026.12.31.6).
    # Od 1.1.3 idú releasy už normálnymi tagmi v1.1.3, v1.1.4 atď.
    "2026.12.31.3": (1, 1, 0),
    "2026.12.31.4": (1, 1, 1),
    "2026.12.31.5": (1, 1, 2),
    "2026.12.31.6": (1, 1, 2),
}


def parse_version(text: str) -> tuple[int, ...]:
    """'v1.1.0' -> (1, 1, 0); staré dátumové verzie sa mapujú
    na sémantické, nečíselné časti = 0."""
    text = (text or "").strip().lstrip("vV")
    if text in LEGACY_VERSIONS:
        return LEGACY_VERSIONS[text]
    parts = []
    for chunk in text.split("."):
        digits = "".join(c for c in chunk if c.isdigit())
        parts.append(int(digits) if digits else 0)
    return tuple(parts) or (0,)


def display_version(text: str) -> str:
    """Verzia na zobrazenie: prechodový tag ukáž ako sémantickú
    verziu appky vnútri (2026.12.31.6 -> 1.1.2), nie dátum."""
    text = (text or "").strip().lstrip("vV")
    legacy = LEGACY_VERSIONS.get(text)
    if legacy:
        return ".".join(str(part) for part in legacy)
    return text


def is_newer(latest: str, current: str = __version__) -> bool:
    a, b = parse_version(latest), parse_version(current)
    size = max(len(a), len(b))
    a += (0,) * (size - len(a))
    b += (0,) * (size - len(b))
    return a > b


def _fetch_json(url: str, timeout: float = 15) -> dict:
    request = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": f"N1GHT-Bot/{__version__}",
    })
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def parse_release(data: dict) -> dict:
    """Z GitHub release JSON vytiahne verziu a asset .exe."""
    tag = data.get("tag_name") or ""
    assets = {a.get("name"): a for a in data.get("assets") or []}
    exe = assets.get(ASSET_NAME) or {}
    checksum = assets.get(ASSET_NAME + ".sha256") or {}
    digest = exe.get("digest") or ""
    return {
        "version": display_version(tag),
        "tag": tag,
        "url": data.get("html_url"),
        "notes": (data.get("body") or "")[:2000],
        "asset_url": exe.get("browser_download_url"),
        "asset_size": exe.get("size"),
        "checksum_url": checksum.get("browser_download_url"),
        "digest": digest.split(":", 1)[1] if ":" in digest else None,
    }


def check_for_update(fetch=None) -> dict:
    """Skontroluje GitHub; výsledok uloží do stavu pre dashboard.

    Pri MSIX inštalácii z Microsoft Store aktualizácie rieši Store,
    vlastná aktualizácia sa neponúka.
    """
    from .config import is_msix_install
    if is_msix_install():
        with _lock:
            _state.update({"update_available": False,
                           "error": None,
                           "checked_at": time.time()})
        return status()
    global _release_cache
    fetch = fetch or _fetch_json
    try:
        release = parse_release(fetch(API_LATEST))
    except Exception as exc:  # offline / GitHub nedostupný
        with _lock:
            _state["error"] = f"Kontrola aktualizácií zlyhala: {exc}"
            _state["checked_at"] = time.time()
        log.info("Kontrola aktualizácií zlyhala: %s", exc)
        return status()
    with _lock:
        _release_cache = release
        _state.update({
            "latest": release["version"],
            "update_available": bool(
                release["asset_url"]
                and is_newer(release["version"])),
            "release_url": release["url"],
            "notes": release["notes"],
            "checked_at": time.time(),
            "error": None,
        })
    if _state["update_available"]:
        log.info("Dostupná aktualizácia %s (aktuálna %s).",
                 release["version"], __version__)
    return status()


def status() -> dict:
    with _lock:
        return dict(_state)


def notifications_enabled() -> bool:
    app = load_config().get("app") or {}
    return app.get("update_notifications", True) is not False


def start_background_checks() -> None:
    """Kontrola po štarte a potom raz denne (daemon vlákno).

    Ak sú upozornenia na aktualizáciu vypnuté v Nastaveniach
    aplikácie, automatická kontrola sa preskočí (ručná kontrola
    tlačidlom v Setupe funguje stále).
    """
    def loop() -> None:
        while True:
            if notifications_enabled():
                check_for_update()
            time.sleep(CHECK_INTERVAL_SECONDS)
    threading.Thread(target=loop, name="update-check",
                     daemon=True).start()


def _download(url: str, target: Path, timeout: float = 300) -> str:
    """Stiahne súbor a vráti jeho SHA-256."""
    request = urllib.request.Request(
        url, headers={"User-Agent": f"N1GHT-Bot/{__version__}"})
    digest = hashlib.sha256()
    with urllib.request.urlopen(request, timeout=timeout) as response, \
            open(target, "wb") as out:
        while True:
            chunk = response.read(1024 * 256)
            if not chunk:
                break
            digest.update(chunk)
            out.write(chunk)
    return digest.hexdigest()


def _expected_checksum(release: dict) -> str | None:
    if release.get("digest"):
        return release["digest"].lower()
    if release.get("checksum_url"):
        request = urllib.request.Request(
            release["checksum_url"],
            headers={"User-Agent": f"N1GHT-Bot/{__version__}"})
        with urllib.request.urlopen(request, timeout=30) as response:
            text = response.read().decode("utf-8", "replace")
        for token in text.split():
            token = token.strip().lower()
            if len(token) == 64 and all(
                    c in "0123456789abcdef" for c in token):
                return token
    return None


_PS_APPLY = r"""
param([int]$PidToWait, [string]$NewExe, [string]$TargetExe)
$ErrorActionPreference = 'Continue'
$logFile = Join-Path (Split-Path $NewExe) 'update.log'
function Log($msg) { try { Add-Content -Path $logFile -Value ((Get-Date -Format o) + ' ' + $msg) } catch {} }
Log "Update helper started, waiting for pid $PidToWait"
try { Wait-Process -Id $PidToWait -Timeout 60 -ErrorAction Stop } catch { Log "Wait-Process: $($_.Exception.Message)" }
# PyInstaller onefile: rodicovsky bootloader este moze drzat .exe
# zamknute a port dashboardu moze byt este obsadeny. Cakaj, kym
# nebezi ziadny proces z cieloveho .exe, az potom kopiruj.
$deadline = (Get-Date).AddSeconds(90)
while ((Get-Date) -lt $deadline) {
    $running = @(Get-Process -ErrorAction SilentlyContinue | Where-Object { try { $_.Path -eq $TargetExe } catch { $false } })
    if ($running.Count -eq 0) { break }
    Log "Waiting for $($running.Count) app process(es) to exit"
    Start-Sleep -Milliseconds 500
}
Start-Sleep -Milliseconds 500
$backup = "$TargetExe.bak"
$copied = $false
for ($i = 1; $i -le 60 -and -not $copied; $i++) {
    try {
        if (Test-Path $backup) { Remove-Item $backup -Force -ErrorAction Stop }
        Copy-Item $TargetExe $backup -Force -ErrorAction Stop
        Copy-Item $NewExe $TargetExe -Force -ErrorAction Stop
        $copied = $true
        Log "New exe copied on attempt $i"
    } catch {
        Log "Copy attempt $i failed: $($_.Exception.Message)"
        Start-Sleep -Seconds 1
    }
}
if (-not $copied) {
    Log "Copy failed, restoring backup"
    try { if (Test-Path $backup) { Copy-Item $backup $TargetExe -Force } } catch { Log "Restore failed: $($_.Exception.Message)" }
}
try {
    Start-Process -FilePath $TargetExe -WorkingDirectory (Split-Path $TargetExe)
    Log "App relaunched"
} catch { Log "Relaunch failed: $($_.Exception.Message)" }
"""


def apply_update() -> tuple[bool, str]:
    """Stiahne a overí novú verziu, naplánuje nahradenie .exe.

    Volajúci (dashboard) po úspechu vypne appku; pomocný skript
    počká na koniec procesu, nahradí .exe a spustí novú verziu.
    """
    if not getattr(sys, "frozen", False):
        return False, ("Aktualizácia jedným kliknutím funguje len "
                       "v nainštalovanej appke (N1GHT-Bot.exe).")
    with _lock:
        if _state["applying"]:
            return False, "Aktualizácia už prebieha."
        _state["applying"] = True
    try:
        release = _release_cache
        if not release or not is_newer(release["version"]):
            check_for_update()
            release = _release_cache
        if not release or not release.get("asset_url") \
                or not is_newer(release["version"]):
            return False, "Žiadna novšia verzia nie je dostupná."
        target_exe = Path(sys.executable).resolve()
        tmp_dir = app_dir() / ".update"
        tmp_dir.mkdir(exist_ok=True)
        new_exe = tmp_dir / ASSET_NAME
        log.info("Sťahujem aktualizáciu %s…", release["version"])
        actual = _download(release["asset_url"], new_exe)
        expected = _expected_checksum(release)
        if expected and actual.lower() != expected:
            new_exe.unlink(missing_ok=True)
            return False, ("Stiahnutý súbor nesedí s checksumom, "
                           "aktualizáciu som zrušil. Stará verzia "
                           "beží ďalej.")
        script = tmp_dir / "apply-update.ps1"
        script.write_text(_PS_APPLY, encoding="utf-8")
        subprocess.Popen(
            ["powershell", "-NoProfile", "-ExecutionPolicy",
             "Bypass", "-File", str(script),
             "-PidToWait", str(os.getpid()),
             "-NewExe", str(new_exe),
             "-TargetExe", str(target_exe)],
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)
            | getattr(subprocess, "DETACHED_PROCESS", 0),
            close_fds=True)
        log.info("Aktualizácia %s stiahnutá a overená, "
                 "appka sa reštartuje.", release["version"])
        return True, (f"Aktualizácia {release['version']} je "
                      "stiahnutá. Appka sa teraz reštartuje.")
    except Exception as exc:
        log.exception("Aktualizácia zlyhala")
        return False, (f"Aktualizácia zlyhala: {exc}. "
                       "Stará verzia beží ďalej.")
    finally:
        with _lock:
            _state["applying"] = False
