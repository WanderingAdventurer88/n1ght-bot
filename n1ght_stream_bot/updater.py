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
import uuid
from pathlib import Path

from . import __version__
from .config import app_dir, load_config

log = logging.getLogger("n1ght-stream-bot")

REPO = "WanderingAdventurer88/n1ght-bot"
API_LATEST = f"https://api.github.com/repos/{REPO}/releases/latest"
ASSET_NAME = "N1GHT-Bot.exe"
# Záloha, keď GitHub API zlyhá (rate limit / offline API):
# latest/download vždy presmeruje na asset najnovšieho releasu,
# bez API a bez tokenu. Aktualizácia tak nesmie potichu
# nerobiť nič len preto, že API neodpovedalo (hlásené 2.1.2027).
LATEST_DOWNLOAD = (f"https://github.com/{REPO}/releases/latest/"
                   f"download/{ASSET_NAME}")
LATEST_CHECKSUM = LATEST_DOWNLOAD + ".sha256"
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
    "last_error": None,
    "progress": "",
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


def _is_windows_exe(path: Path) -> bool:
    """Stiahnutý súbor musí byť naozaj Windows exe (MZ hlavička
    a rozumná veľkosť), nie HTML chybová stránka GitHubu."""
    try:
        if path.stat().st_size < 1024 * 1024:
            return False
        with open(path, "rb") as fh:
            return fh.read(2) == b"MZ"
    except OSError:
        return False


def _smoke_test_new_exe(path: Path, attempts: int = 3) -> tuple[bool, str]:
    """Spustí stiahnuté exe v režime --smoke-test ešte pred výmenou.

    PyInstaller onefile sa pri štarte rozbaľuje do dočasného
    priečinka _MEI a odtiaľ načítava python312.dll. Keď rozbalenie
    zlyhá (antivírus, zamknutý/zaseknutý Temp, neúplná extrakcia),
    bootloader ukáže „Failed to load Python DLL ... _MEI...\\
    python312.dll“ a appka sa nezapne (hlásené 2.1.2027 po
    aktualizácii na 1.7.6). Smoke test to odhalí ešte kým stará
    verzia beží: nová sa vymení, až keď na tomto PC naozaj
    naštartuje. Pri zlyhaní sa skúša znova, extrakcia do nového
    _MEI priečinka často na druhý pokus prejde.
    """
    runtime_dir = path.parent / "runtime"
    try:
        runtime_dir.mkdir(exist_ok=True)
    except OSError:
        runtime_dir = path.parent
    env = dict(os.environ)
    # Rozbaľovanie mimo systémového Temp: ten môže čistiť iný
    # program alebo antivírus práve počas extrakcie DLL.
    env["TMP"] = str(runtime_dir)
    env["TEMP"] = str(runtime_dir)
    last_detail = ""
    for attempt in range(1, attempts + 1):
        try:
            result = subprocess.run(
                [str(path), "--smoke-test"],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                timeout=90,
                env=env,
                creationflags=getattr(
                    subprocess, "CREATE_NO_WINDOW", 0))
            output = (result.stdout or b"").decode(
                "utf-8", "replace").strip()
            if result.returncode == 0 and "smoke OK" in output:
                log.info("Smoke test novej verzie OK "
                         "(pokus %s): %s", attempt, output)
                return True, output
            last_detail = (f"kód {result.returncode}"
                           + (f": {output}" if output else ""))
        except subprocess.TimeoutExpired:
            # Chybové okno bootloadera (Failed to load Python
            # DLL) čaká na OK donekonečna; timeout proces
            # ukončí a ďalší pokus rozbalí do nového _MEI.
            last_detail = "nová verzia sa zasekla pri štarte"
        except OSError as exc:
            last_detail = str(exc)
        log.warning("Smoke test novej verzie zlyhal "
                    "(pokus %s/%s): %s",
                    attempt, attempts, last_detail)
        if attempt < attempts:
            time.sleep(3)
    return False, last_detail


def _powershell_path() -> str:
    system_root = os.environ.get("SystemRoot", r"C:\Windows")
    candidate = (Path(system_root) / "System32" /
                 "WindowsPowerShell" / "v1.0" / "powershell.exe")
    return str(candidate) if candidate.is_file() else "powershell"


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
param([int]$PidToWait, [string]$NewExe, [string]$TargetExe,
      [int]$Port = 8765, [string]$Marker = '')
$ErrorActionPreference = 'Continue'
$logFile = Join-Path (Split-Path $NewExe) 'update.log'
function Log($msg) { try { Add-Content -Path $logFile -Value ((Get-Date -Format o) + ' ' + $msg) } catch {} }
function Get-AppProcesses {
    @(Get-Process -ErrorAction SilentlyContinue | Where-Object {
        try { $_.Path -eq $TargetExe } catch { $false } })
}
function Test-PortListening {
    try {
        $client = New-Object Net.Sockets.TcpClient
        $async = $client.BeginConnect('127.0.0.1', $Port, $null, $null)
        $ok = $async.AsyncWaitHandle.WaitOne(300)
        if ($ok) { $client.EndConnect($async) }
        $client.Close()
        return $ok
    } catch { return $false }
}
Log "Update helper started $Marker, waiting for pid $PidToWait"
try { Wait-Process -Id $PidToWait -Timeout 60 -ErrorAction Stop } catch { Log "Wait-Process: $($_.Exception.Message)" }
# PyInstaller onefile: rodicovsky bootloader, proces okna aj tray
# mozu bezat dalej a drzat .exe zamknute, aj ked hlavny proces
# skoncil. Najprv cakaj, kym skoncia samy...
$deadline = (Get-Date).AddSeconds(30)
while ((Get-Date) -lt $deadline) {
    $running = Get-AppProcesses
    if ($running.Count -eq 0) { break }
    Log "Waiting for $($running.Count) app process(es) to exit"
    Start-Sleep -Milliseconds 500
}
# ...a ak nieco zo starej appky stale bezi (zaseknuty proces okna,
# tray alebo hlavny proces), ukonci to. Inak kopirovanie cez
# zamknute .exe vzdy zlyha a appka sa nezapne s novou verziou
# (hlasene 2.1.2027: aktualizuje sa, vypne sa a uz sa nezapne).
$running = Get-AppProcesses
foreach ($proc in $running) {
    Log "Force-stopping leftover app process $($proc.Id)"
    try { Stop-Process -Id $proc.Id -Force -ErrorAction Stop } catch { Log "Stop-Process $($proc.Id): $($_.Exception.Message)" }
}
$deadline = (Get-Date).AddSeconds(15)
while ((Get-Date) -lt $deadline) {
    if ((Get-AppProcesses).Count -eq 0) { break }
    Start-Sleep -Milliseconds 500
}
Start-Sleep -Milliseconds 500
# Vymena premenovanim: stare .exe sa premenuje na .bak a nove sa
# presunie na jeho miesto. Premenovanie funguje aj keby subor este
# niekto drzal, na rozdiel od kopirovania cez zamknute .exe.
$backup = "$TargetExe.bak"
$swapped = $false
for ($i = 1; $i -le 30 -and -not $swapped; $i++) {
    try {
        if ((Test-Path $backup) -and (Test-Path $TargetExe)) {
            Remove-Item $backup -Force -ErrorAction Stop
        }
        if (Test-Path $TargetExe) {
            Move-Item $TargetExe $backup -Force -ErrorAction Stop
        }
        Move-Item $NewExe $TargetExe -Force -ErrorAction Stop
        $swapped = $true
        Log "New exe in place on attempt $i"
    } catch {
        Log "Swap attempt $i failed: $($_.Exception.Message)"
        Start-Sleep -Seconds 1
    }
}
if (-not $swapped) {
    Log "Swap failed, restoring backup"
    try {
        if (-not (Test-Path $TargetExe) -and (Test-Path $backup)) {
            Move-Item $backup $TargetExe -Force -ErrorAction Stop
        }
    } catch { Log "Restore failed: $($_.Exception.Message)" }
}
# Pockaj, kym sa uvolni port dashboardu, inak nova kopia uvidi
# port obsadeny, vyhlasi sa za druhu instanciu a hned skonci.
$deadline = (Get-Date).AddSeconds(15)
while ((Get-Date) -lt $deadline -and (Test-PortListening)) {
    Log "Waiting for port $Port to free up"
    Start-Sleep -Milliseconds 500
}
# Rozbalovanie onefile exe mimo systemoveho Temp: Temp moze
# cistit iny program/antivirus prave pocas extrakcie a bootloader
# potom nenacita python312.dll z _MEI priecinka (hlasene
# 2.1.2027: Failed to load Python DLL ...\_MEI...\python312.dll).
$runtimeDir = Join-Path (Split-Path $NewExe) 'runtime'
try { New-Item -ItemType Directory -Force -Path $runtimeDir | Out-Null } catch {}
$env:TMP = $runtimeDir
$env:TEMP = $runtimeDir
# Chvila po vymene exe, nech antivirus stihne preskenovat novy
# subor skor, nez sa z neho zacne rozbalovat.
Start-Sleep -Seconds 2
function Start-AppAndWait {
    param([int]$WaitSeconds = 45)
    try {
        Start-Process -FilePath $TargetExe -ArgumentList '--no-install' -WorkingDirectory (Split-Path $TargetExe)
        Log "App relaunched"
    } catch {
        Log "Relaunch failed: $($_.Exception.Message)"
        return $false
    }
    $deadline = (Get-Date).AddSeconds($WaitSeconds)
    while ((Get-Date) -lt $deadline) {
        if (Test-PortListening) { return $true }
        Start-Sleep -Milliseconds 500
    }
    return (Test-PortListening)
}
function Stop-AppProcesses {
    foreach ($proc in (Get-AppProcesses)) {
        Log "Force-stopping stuck app process $($proc.Id)"
        try { Stop-Process -Id $proc.Id -Force -ErrorAction Stop } catch { Log "Stop-Process $($proc.Id): $($_.Exception.Message)" }
    }
    $deadline = (Get-Date).AddSeconds(15)
    while ((Get-Date) -lt $deadline) {
        if ((Get-AppProcesses).Count -eq 0) { break }
        Start-Sleep -Milliseconds 500
    }
}
$relaunched = $false
$restoredBackup = $false
for ($attempt = 1; $attempt -le 3 -and -not $relaunched; $attempt++) {
    Log "Relaunch attempt $attempt of 3"
    $relaunched = Start-AppAndWait -WaitSeconds 45
    if (-not $relaunched) {
        # Proces moze visiet na chybovom okne bootloadera
        # (Failed to load Python DLL) a dashboard nikdy
        # nenabehne. Nechaj ho bezat a dalsi pokus by len
        # pridal druhu kopiu a druhe chybove okno; namiesto
        # toho ho ukonci a skus cisty start s novou extrakciou.
        Log "Relaunch attempt $attempt did not come up on port $Port, stopping stuck processes before retry"
        Stop-AppProcesses
        Start-Sleep -Seconds 2
    }
}
if (-not $relaunched -and $swapped -and (Test-Path $backup)) {
    # Nova verzia na tomto PC opakovane nestartuje: vrat zalohu,
    # nech pouzivatel nezostane bez appky, a zapni staru verziu.
    Log "New version failed to start, restoring backup exe"
    Stop-AppProcesses
    try {
        $failed = "$TargetExe.failed"
        if (Test-Path $failed) { Remove-Item $failed -Force -ErrorAction Stop }
        if (Test-Path $TargetExe) { Move-Item $TargetExe $failed -Force -ErrorAction Stop }
        Move-Item $backup $TargetExe -Force -ErrorAction Stop
        Log "Backup exe restored, relaunching previous version"
        $relaunched = Start-AppAndWait -WaitSeconds 45
        $restoredBackup = $relaunched
        if ($relaunched) { Log "Previous version is running again after failed update" }
    } catch {
        Log "Restore after failed relaunch failed: $($_.Exception.Message)"
    }
}
if ($restoredBackup) {
    Log "Update finished $Marker, WARNING: new version did not start, previous version restored and running"
} elseif ($relaunched) {
    Log "Update finished $Marker, new version is running"
} else {
    Log "Update finished $Marker, WARNING: app did not come up, start it manually"
}
"""


def apply_update() -> tuple[bool, str]:
    """Stiahne a overí novú verziu, naplánuje nahradenie .exe.

    Volajúci (dashboard) po úspechu vypne appku; pomocný skript
    počká na koniec procesu, nahradí .exe a spustí novú verziu.
    Každé zlyhanie vráti konkrétnu hlášku – klik na Aktualizovať
    nesmie vyzerať, že sa nič nestalo (hlásené 2.1.2027).
    """
    if not getattr(sys, "frozen", False):
        return False, ("Aktualizácia jedným kliknutím funguje len "
                       "v nainštalovanej appke (N1GHT-Bot.exe). "
                       "Stiahni najnovšiu verziu z GitHubu a "
                       "prepíš ňou exe v priečinku bota.")
    with _lock:
        if _state["applying"]:
            return False, "Aktualizácia už prebieha."
        _state["applying"] = True
        _state["last_error"] = None
        _state["progress"] = "Kontrolujem najnovšiu verziu…"

    def fail(message: str) -> tuple[bool, str]:
        with _lock:
            _state["last_error"] = message
            _state["progress"] = ""
        log.error("Aktualizácia zlyhala: %s", message)
        return False, message

    try:
        release = _release_cache
        if not release or not is_newer(release["version"]):
            check_for_update()
            release = _release_cache
        asset_url = None
        checksum_url = None
        version_label = None
        if release and release.get("asset_url") \
                and is_newer(release["version"]):
            asset_url = release["asset_url"]
            checksum_url = release.get("checksum_url")
            version_label = release["version"]
        elif release and release.get("version") \
                and not is_newer(release["version"]):
            # API odpovedalo a novšia verzia naozaj nie je.
            return fail(
                f"Máš najnovšiu verziu {__version__}, "
                "aktualizácia nie je dostupná.")
        else:
            # API zlyhalo (rate limit/offline) – skús priame
            # stiahnutie najnovšieho releasu bez API.
            log.warning("GitHub API nedostupné, skúšam priame "
                        "stiahnutie najnovšieho releasu.")
            asset_url = LATEST_DOWNLOAD
            checksum_url = LATEST_CHECKSUM
            version_label = "najnovšia"
        target_exe = Path(sys.executable).resolve()
        tmp_dir = app_dir() / ".update"
        tmp_dir.mkdir(exist_ok=True)
        new_exe = tmp_dir / ASSET_NAME
        with _lock:
            _state["progress"] = (
                f"Sťahujem aktualizáciu {version_label}…")
        log.info("Sťahujem aktualizáciu %s z %s…",
                 version_label, asset_url)
        try:
            actual = _download(asset_url, new_exe)
        except Exception as exc:
            return fail(
                f"Aktualizácia zlyhala pri sťahovaní: {exc}. "
                "Skontroluj internet a skús znova, stará "
                "verzia beží ďalej.")
        if not _is_windows_exe(new_exe):
            new_exe.unlink(missing_ok=True)
            return fail(
                "Aktualizácia zlyhala: stiahnutý súbor nie je "
                "platná appka. Stará verzia beží ďalej.")
        expected = None
        try:
            expected = _expected_checksum(
                {"digest": (release or {}).get("digest"),
                 "checksum_url": checksum_url})
        except Exception:
            log.exception("Checksum sa nepodarilo stiahnuť.")
        if expected and actual.lower() != expected:
            new_exe.unlink(missing_ok=True)
            return fail(
                "Stiahnutý súbor nesedí s checksumom, "
                "aktualizáciu som zrušil. Stará verzia "
                "beží ďalej.")
        if release and release.get("asset_size") and \
                new_exe.stat().st_size != release["asset_size"]:
            new_exe.unlink(missing_ok=True)
            return fail(
                "Stiahnutý súbor nemá očakávanú veľkosť, "
                "aktualizáciu som zrušil. Stará verzia "
                "beží ďalej.")
        with _lock:
            _state["progress"] = "Overujem, že nová verzia naštartuje…"
        smoke_ok, smoke_detail = _smoke_test_new_exe(new_exe)
        if not smoke_ok:
            return fail(
                "Aktualizáciu som zrušil: stiahnutá nová verzia "
                f"na tomto PC nenaštartovala ({smoke_detail}). "
                "Stará verzia beží ďalej. Skontroluj, či "
                "antivírus nedal N1GHT-Bot.exe do karantény, "
                "a skús aktualizáciu znova, prípadne stiahni "
                "exe ručne z GitHubu a prepíš ním exe "
                "v priečinku bota.")
        script = tmp_dir / "apply-update.ps1"
        # utf-8-sig: PowerShell 5.1 bez BOM číta skript ako ANSI.
        script.write_text(_PS_APPLY, encoding="utf-8-sig")
        # Handshake: appka sa smie vypnúť, až keď pomocný skript
        # naozaj beží a zapísal svoju značku do update.log. Inak
        # sa appka vypla, skript nikdy nenabehol a nová verzia
        # sa nezapla (hlásené 2.1.2027).
        marker = uuid.uuid4().hex
        log_file = tmp_dir / "update.log"
        port = os.environ.get("N1GHT_DASHBOARD_PORT", "8765")
        with _lock:
            _state["progress"] = "Spúšťam inštaláciu aktualizácie…"
        try:
            subprocess.Popen(
                [_powershell_path(), "-NoProfile",
                 "-ExecutionPolicy", "Bypass", "-File",
                 str(script),
                 "-PidToWait", str(os.getpid()),
                 "-NewExe", str(new_exe),
                 "-TargetExe", str(target_exe),
                 "-Port", str(port),
                 "-Marker", marker],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                # CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP.
                # DETACHED_PROCESS sa s CREATE_NO_WINDOW
                # nekombinuje a helper nemusel nabehnúť.
                creationflags=getattr(
                    subprocess, "CREATE_NO_WINDOW", 0)
                | getattr(subprocess,
                          "CREATE_NEW_PROCESS_GROUP", 0),
                close_fds=True)
        except OSError as exc:
            return fail(
                f"Aktualizácia zlyhala: pomocný skript sa "
                f"nepodarilo spustiť ({exc}). Stará verzia "
                "beží ďalej.")
        deadline = time.monotonic() + 15
        helper_running = False
        while time.monotonic() < deadline:
            try:
                if marker in log_file.read_text(
                        encoding="utf-8", errors="replace"):
                    helper_running = True
                    break
            except OSError:
                pass
            time.sleep(0.25)
        if not helper_running:
            return fail(
                "Aktualizácia zlyhala: pomocný skript "
                "nenabehol (detail v .update/update.log). "
                "Stará verzia beží ďalej.")
        with _lock:
            _state["progress"] = "Reštartujem appku…"
        log.info("Aktualizácia %s stiahnutá a overená, "
                 "appka sa reštartuje.", version_label)
        return True, (f"Aktualizácia {version_label} je "
                      "stiahnutá. Appka sa teraz reštartuje.")
    except Exception as exc:
        log.exception("Aktualizácia zlyhala")
        return fail(f"Aktualizácia zlyhala: {exc}. "
                    "Stará verzia beží ďalej.")
    finally:
        with _lock:
            _state["applying"] = False
