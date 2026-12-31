"""Import osobných nastavení zo starého priečinka bota.

Appka z GitHubu obsahuje všetky funkcie, ale osobné pripojenia
(Kick/Twitch tokeny v .env, config.json, body, heslo dashboardu,
ngrok doména) sú len v starom priečinku používateľa a do verejného
repozitára ísť nemôžu. Pri prvom spustení si ich appka vie
skopírovať zo starého priečinka, potom ho používateľ môže zmazať.
Kopírujú sa len známe dátové súbory, nič iné.
"""
from __future__ import annotations

import shutil
import time
from pathlib import Path

from .config import ROOT

DATA_FILES = [
    ".env",
    "config.json",
    "points.json",
    "giveaway-history.json",
    "shop-purchases.json",
    "welcomed-users.json",
    "outro-events.json",
]


def import_from(source: str, dest: Path | None = None) -> tuple[bool, str, list[str]]:
    """Skopíruje dátové súbory zo starého priečinka vedľa appky.

    Existujúce súbory v cieli sa pred prepísaním zálohujú do
    priečinka zaloha-pred-importom-<čas>. Vráti (ok, správa, skopírované).
    """
    dest = Path(dest) if dest is not None else ROOT
    source = (source or "").strip().strip('"')
    if not source:
        return False, "Zadaj cestu k starému priečinku bota.", []
    src = Path(source).expanduser()
    if not src.is_dir():
        return False, f"Priečinok {src} neexistuje. Skontroluj cestu.", []
    try:
        if src.resolve() == dest.resolve():
            return False, ("To je priečinok tejto appky, nie starý "
                           "priečinok. Vyber priečinok starého bota."), []
    except OSError:
        pass
    found = [name for name in DATA_FILES if (src / name).is_file()]
    if not found:
        return False, ("V tom priečinku som nenašiel žiadne nastavenia "
                       "(.env, config.json, points.json). "
                       "Vyber priečinok, kde bol starý bot."), []
    dest.mkdir(parents=True, exist_ok=True)
    existing = [name for name in found if (dest / name).exists()]
    if existing:
        backup = dest / f"zaloha-pred-importom-{int(time.time())}"
        backup.mkdir(parents=True, exist_ok=True)
        for name in existing:
            shutil.copy2(dest / name, backup / name)
    copied = []
    for name in found:
        shutil.copy2(src / name, dest / name)
        copied.append(name)
    return True, (
        f"Importované: {', '.join(copied)}. "
        "Teraz appku zavri a znova otvor, aby sa pripojenia načítali. "
        "Potom môžeš starý priečinok pokojne vymazať."), copied
