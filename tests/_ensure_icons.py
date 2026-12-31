"""Ikony nie sú v repozitári (binárky), generuje ich CI.

Testy, ktoré ikony potrebujú, si ich pred behom vygenerujú,
aby prešli aj v čistom klone bez kroku Ikony vo workflow.
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def ensure_icons() -> None:
    needed = [ROOT / "static" / "icon-192.png",
              ROOT / "static" / "icons" / "kick.png"]
    if all(p.is_file() for p in needed):
        return
    spec = importlib.util.spec_from_file_location(
        "make_icons", ROOT / "tools" / "make_icons.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main()
