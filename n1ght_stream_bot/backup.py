"""Záloha a obnova nastavení jedným súborom (export/import).

Záloha je jeden JSON súbor s obsahom známych dátových súborov vedľa
appky: config.json (nastavenia vrátane vlastných príkazov a časovaných
správ), points.json (body), shop-purchases.json, giveaway-history.json,
welcomed-users.json, outro-events.json, stream-schedule.json
(plánované streamy) a analytics-events.jsonl (štatistiky).

Tokeny a tajomstvá sa NIKDY neexportujú: .env nie je súčasťou zálohy
a z config.json sa navyše odstránia kľúče, ktoré vyzerajú ako token /
heslo / API kľúč (keby tam omylom boli). Záloha to má výslovne uvedené
v poli "note" a "contains_tokens": false. Po importe na novom PC preto
treba platformy znova pripojiť v Setupe.

Import je opatrný: prijíma len známe názvy súborov (ochrana proti path
traversal – "../.env", absolútne cesty a neznáme súbory sa odmietnu),
validuje typ obsahu každého súboru a pred prepísaním existujúceho
súboru ho skopíruje na "<názov>.bak".

API pre dashboard:
    export_backup(base_dir=None) -> dict          # hotová záloha
    export_backup_bytes(base_dir=None) -> bytes   # na stiahnutie
    backup_filename(now=None) -> str              # navrhovaný názov
    import_backup(base_dir, data) -> dict         # report importu
        data môže byť bytes / str (obsah súboru) alebo už načítaný dict.
"""
from __future__ import annotations

import copy
import json
import shutil
import threading
from datetime import datetime
from pathlib import Path

from .config import ROOT

BACKUP_FORMAT = "n1ght-bot-backup"
BACKUP_VERSION = 1
MAX_IMPORT_BYTES = 50 * 1024 * 1024  # 50 MB strop pre nahraný súbor

NOTE = ("Záloha neobsahuje tokeny ani súbor .env. Po obnove na novom "
        "počítači treba platformy znova pripojiť v Setupe.")

# Známé dátové súbory a očakávaný typ ich obsahu. Čokoľvek iné sa
# neexportuje ani neimportuje. analytics-events.jsonl sa v zálohe
# ukladá ako zoznam udalostí (dictov), pri importe sa zapíše späť
# ako JSONL (jeden JSON na riadok).
BACKUP_FILES: dict[str, tuple[type, ...]] = {
    "config.json": (dict,),
    "points.json": (dict,),
    "shop-purchases.json": (list,),
    "giveaway-history.json": (list,),
    "welcomed-users.json": (dict, list),
    "outro-events.json": (list, dict),
    "stream-schedule.json": (dict,),
    "analytics-events.jsonl": (list,),
}

_lock = threading.Lock()


def _is_secret_key(key: str) -> bool:
    """Kľúč vyzerá ako token/heslo/API kľúč? (len názov, nie hodnota)

    Zámerne úzke pravidlá, aby sa neodstraňovali bežné prepínače ako
    "discord_webhook_enabled" či "discord_webhook" (bool v configu).
    """
    norm = str(key).lower().replace("-", "").replace("_", "")
    if norm in ("webhookurl", "apikey", "authtoken", "privatekey"):
        return True
    if any(part in norm for part in
           ("apikey", "authtoken", "privatekey", "credential", "secret")):
        return True
    return norm.endswith(("token", "password", "passwd"))


def _strip_secrets(value, path: str, stripped: list[str]):
    """Rekurzívne odstráni tajné kľúče z dictu; vráti kópiu."""
    if isinstance(value, dict):
        out = {}
        for key, item in value.items():
            key_path = f"{path}.{key}" if path else str(key)
            if _is_secret_key(str(key)):
                stripped.append(key_path)
                continue
            out[key] = _strip_secrets(item, key_path, stripped)
        return out
    if isinstance(value, list):
        return [_strip_secrets(item, path, stripped) for item in value]
    return copy.deepcopy(value)


def backup_filename(now: datetime | None = None) -> str:
    """Navrhovaný názov súboru zálohy na stiahnutie."""
    now = now or datetime.now()
    return f"n1ght-bot-zaloha-{now:%Y%m%d-%H%M%S}.json"


def export_backup(base_dir: Path | str | None = None) -> dict:
    """Zostaví zálohu zo známych súborov v base_dir (predvolene vedľa appky).

    Chýbajúce súbory sa preskočia, poškodené (neplatný JSON / zlý typ)
    sa uvedú v "skipped" aj s dôvodom. .env sa nikdy nečíta.
    """
    base = Path(base_dir) if base_dir is not None else ROOT
    files: dict[str, object] = {}
    skipped: list[dict] = []
    stripped: list[str] = []
    for name, types in BACKUP_FILES.items():
        path = base / name
        if not path.is_file():
            continue
        try:
            if name.endswith(".jsonl"):
                content: object = [
                    json.loads(line)
                    for line in path.read_text(encoding="utf-8").splitlines()
                    if line.strip()]
            else:
                content = json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, OSError) as exc:
            skipped.append({"file": name,
                            "reason": f"nepodarilo sa načítať: {exc}"})
            continue
        if not isinstance(content, types):
            skipped.append({"file": name,
                            "reason": "neočakávaný typ obsahu"})
            continue
        if name == "config.json":
            content = _strip_secrets(content, "", stripped)
        files[name] = content
    return {
        "format": BACKUP_FORMAT,
        "version": BACKUP_VERSION,
        "app": "N1GHT Bot",
        "created_at": datetime.now().astimezone().isoformat(
            timespec="seconds"),
        "contains_tokens": False,
        "note": NOTE,
        "files": files,
        "skipped": skipped,
        "stripped_secret_keys": stripped,
    }


def export_backup_bytes(base_dir: Path | str | None = None) -> bytes:
    """Záloha ako bytes (UTF-8 JSON) – priamo na stiahnutie z dashboardu."""
    return json.dumps(export_backup(base_dir), ensure_ascii=False,
                      indent=2).encode("utf-8")


def _validate_content(name: str, content) -> str | None:
    """None ak je obsah v poriadku, inak dôvod odmietnutia."""
    types = BACKUP_FILES[name]
    if not isinstance(content, types):
        expected = " alebo ".join(t.__name__ for t in types)
        return f"očakáva sa {expected}"
    if name == "points.json":
        for key, value in content.items():
            if not isinstance(key, str) or not isinstance(
                    value, (int, float)) or isinstance(value, bool):
                return "body musia byť čísla podľa používateľa"
    if name == "analytics-events.jsonl":
        if not all(isinstance(item, dict) for item in content):
            return "udalosti musia byť objekty"
    try:
        json.dumps(content, ensure_ascii=False)
    except (TypeError, ValueError):
        return "obsah sa nedá zapísať ako JSON"
    return None


def import_backup(base_dir: Path | str | None, data) -> dict:
    """Obnoví zálohu do base_dir. Vráti report pre dashboard:

    {"ok": bool,                # aspoň jeden súbor importovaný
     "complete": bool,          # nič nebolo odmietnuté
     "imported": [názvy],
     "rejected": [{"file": názov, "reason": dôvod}],
     "backups": ["config.json.bak", ...],   # zálohy prepísaných
     "stripped_secret_keys": [...],
     "contains_tokens": False, "note": NOTE,
     "error": str | None}       # fatálna chyba (nič sa nezapísalo)

    Platné súbory sa importujú aj vtedy, keď iné položky zálohy boli
    odmietnuté (neznámy/traversal názov, zlý typ) – tie sú v "rejected".
    """
    base = Path(base_dir) if base_dir is not None else ROOT
    report: dict = {
        "ok": False, "complete": False, "imported": [], "rejected": [],
        "backups": [], "stripped_secret_keys": [],
        "contains_tokens": False, "note": NOTE, "error": None,
    }

    if isinstance(data, (bytes, bytearray)):
        if len(data) > MAX_IMPORT_BYTES:
            report["error"] = "Súbor zálohy je príliš veľký."
            return report
        try:
            data = bytes(data).decode("utf-8")
        except UnicodeDecodeError:
            report["error"] = "Súbor zálohy nie je platný text (UTF-8)."
            return report
    if isinstance(data, str):
        if len(data.encode("utf-8", "ignore")) > MAX_IMPORT_BYTES:
            report["error"] = "Súbor zálohy je príliš veľký."
            return report
        try:
            data = json.loads(data)
        except ValueError:
            report["error"] = "Súbor zálohy nie je platný JSON."
            return report
    if not isinstance(data, dict) or data.get("format") != BACKUP_FORMAT:
        report["error"] = ("Toto nie je záloha N1GHT Bota "
                           "(chýba označenie formátu).")
        return report
    version = data.get("version")
    if not isinstance(version, int) or version < 1 \
            or version > BACKUP_VERSION:
        report["error"] = f"Nepodporovaná verzia zálohy: {version!r}."
        return report
    files = data.get("files")
    if not isinstance(files, dict) or not files:
        report["error"] = "Záloha neobsahuje žiadne súbory."
        return report

    # Najprv všetko zvaliduj, až potom zapisuj.
    accepted: dict[str, object] = {}
    for name, content in files.items():
        # Len presné známe názvy – tým padá aj path traversal
        # ("../.env", "/etc/passwd", "sub/config.json", ".env", ...).
        if name not in BACKUP_FILES:
            report["rejected"].append(
                {"file": str(name), "reason": "neznámy súbor"})
            continue
        reason = _validate_content(name, content)
        if reason:
            report["rejected"].append({"file": name, "reason": reason})
            continue
        if name == "config.json":
            # Ani podvrhnutá záloha nesmie do configu dostať tokeny.
            content = _strip_secrets(
                content, "", report["stripped_secret_keys"])
        accepted[name] = content

    if not accepted:
        report["error"] = "V zálohe nebol žiadny použiteľný súbor."
        return report

    with _lock:
        base.mkdir(parents=True, exist_ok=True)
        for name, content in accepted.items():
            dest = base / name
            if dest.is_file():
                bak = base / (name + ".bak")
                shutil.copy2(dest, bak)
                report["backups"].append(bak.name)
            if name.endswith(".jsonl"):
                text = "".join(
                    json.dumps(item, ensure_ascii=False) + "\n"
                    for item in content)
            else:
                text = json.dumps(content, ensure_ascii=False, indent=2)
            tmp = dest.with_suffix(dest.suffix + ".tmp")
            tmp.write_text(text, encoding="utf-8")
            tmp.replace(dest)
            report["imported"].append(name)

    report["ok"] = bool(report["imported"])
    report["complete"] = not report["rejected"]
    return report


# -------------------------------------------------- automatická záloha
AUTO_BACKUP_PREFIX = "n1ght-bot-auto-zaloha-"
AUTO_BACKUP_INTERVAL_DAYS = 7
DEFAULT_AUTO_KEEP = 8


def auto_backup_settings(config: dict | None) -> dict:
    raw = (config or {}).get("backup") or {}
    if not isinstance(raw, dict):
        raw = {}
    try:
        keep = int(raw.get("keep", DEFAULT_AUTO_KEEP))
    except (TypeError, ValueError):
        keep = DEFAULT_AUTO_KEEP
    return {
        "auto_weekly": raw.get("auto_weekly", True) is not False,
        "keep": max(1, min(52, keep)),
        "last_auto_backup": str(raw.get("last_auto_backup") or ""),
    }


def auto_backups_dir(base_dir: Path | str | None = None) -> Path:
    base = Path(base_dir) if base_dir is not None else ROOT
    return base / "backups"


def list_auto_backups(base_dir: Path | str | None = None) -> list[Path]:
    """Automatické zálohy od najnovšej (len vlastné súbory appky)."""
    folder = auto_backups_dir(base_dir)
    if not folder.is_dir():
        return []
    files = [p for p in folder.glob(AUTO_BACKUP_PREFIX + "*.json")
             if p.is_file()]
    return sorted(files, key=lambda p: p.name, reverse=True)


def _parse_moment(value) -> datetime | None:
    if isinstance(value, datetime):
        return value
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


def last_auto_backup_at(config: dict | None = None,
                        base_dir: Path | str | None = None
                        ) -> datetime | None:
    """Kedy bola posledná automatická záloha (config alebo súbor)."""
    settings = auto_backup_settings(config)
    moment = _parse_moment(settings["last_auto_backup"])
    if moment is not None:
        return moment
    files = list_auto_backups(base_dir)
    if not files:
        return None
    # Názov: n1ght-bot-auto-zaloha-20270101-120000.json
    stamp = files[0].stem[len(AUTO_BACKUP_PREFIX):]
    try:
        return datetime.strptime(stamp, "%Y%m%d-%H%M%S").astimezone()
    except ValueError:
        return datetime.fromtimestamp(
            files[0].stat().st_mtime).astimezone()


def auto_backup_due(config: dict | None = None,
                    base_dir: Path | str | None = None,
                    now: datetime | None = None) -> bool:
    settings = auto_backup_settings(config)
    if not settings["auto_weekly"]:
        return False
    now = now or datetime.now().astimezone()
    last = last_auto_backup_at(config, base_dir)
    if last is None:
        return True
    if last.tzinfo is None:
        last = last.replace(tzinfo=now.tzinfo)
    return (now - last).days >= AUTO_BACKUP_INTERVAL_DAYS


def run_auto_backup(base_dir: Path | str | None = None,
                    config: dict | None = None,
                    now: datetime | None = None,
                    force: bool = False) -> dict:
    """Vytvorí automatickú zálohu do priečinka backups + rotácia.

    Rovnaký obsah ako ručná záloha (bez tokenov a .env). Rotácia
    maže len staré automatické zálohy appky, ručné súbory v
    priečinku necháva. Vráti report pre dashboard/log.
    """
    settings = auto_backup_settings(config)
    now = now or datetime.now().astimezone()
    if not force and not auto_backup_due(config, base_dir, now):
        return {"ok": True, "created": False,
                "reason": "ešte nie je čas (raz za týždeň)"
                if settings["auto_weekly"] else "vypnuté",
                "removed": []}
    folder = auto_backups_dir(base_dir)
    folder.mkdir(parents=True, exist_ok=True)
    name = f"{AUTO_BACKUP_PREFIX}{now:%Y%m%d-%H%M%S}.json"
    dest = folder / name
    if dest.exists():  # dve zálohy v tej istej sekunde
        name = f"{AUTO_BACKUP_PREFIX}{now:%Y%m%d-%H%M%S}-2.json"
        dest = folder / name
    tmp = folder / (name + ".tmp")
    tmp.write_bytes(export_backup_bytes(base_dir))
    tmp.replace(dest)
    removed = []
    for old in list_auto_backups(base_dir)[settings["keep"]:]:
        try:
            old.unlink()
            removed.append(old.name)
        except OSError:
            pass
    return {"ok": True, "created": True, "file": name,
            "path": str(dest), "removed": removed,
            "created_at": now.isoformat(timespec="seconds"),
            "keep": settings["keep"]}


def auto_backup_status(config: dict | None = None,
                       base_dir: Path | str | None = None) -> dict:
    settings = auto_backup_settings(config)
    last = last_auto_backup_at(config, base_dir)
    files = list_auto_backups(base_dir)
    return {
        **settings,
        "last_auto_backup": (last.isoformat(timespec="seconds")
                             if last else ""),
        "backups": [p.name for p in files],
        "count": len(files),
        "folder": "backups",
    }
