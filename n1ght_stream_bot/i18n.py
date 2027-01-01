"""Preklady (i18n): slovenčina, angličtina, čeština, nemčina,
poľština, maďarčina, španielčina a francúzština.

Kľúčom prekladu je slovenský zdrojový text (ako gettext msgid),
prípadne šablóna s pomenovanými zástupnými znakmi, napr.
``"@{user} má {points} bodov."``. Slovníky sú v balíčku
``locales`` – jeden súbor na jazyk (``locales/en.py``,
``locales/sk.py``). Nový jazyk sa pridá novým súborom
``locales/<kód>.py`` s ``TRANSLATIONS`` a záznamom v ``LANGUAGES``
nižšie, bez prepisovania kódu.

Chýbajúci preklad nikdy nerozbije appku: ``t()`` padá na
slovenský zdrojový text (a ten je zároveň kľúč).
"""
from __future__ import annotations

import re
from functools import lru_cache

# Slovníky sa importujú staticky, nie dynamicky cez import_module:
# PyInstaller dynamický import nevidí a slovník by v .exe chýbal,
# takže prepnutie jazyka by nič nespravilo (chyba 1.1.0-1.1.3).
# Nový jazyk: pridaj locales/<kód>.py, import nižšie, záznam
# do LANGUAGES a do _DICTIONARIES.
from .locales import cs as _cs
from .locales import es as _es
from .locales import fr as _fr
from .locales import de as _de
from .locales import en as _en
from .locales import hu as _hu
from .locales import pl as _pl

# Kód jazyka -> názov v jeho vlastnom jazyku (pre prepínač).
LANGUAGES: dict[str, str] = {
    "sk": "Slovenčina",
    "en": "English",
    "cs": "Čeština",
    "de": "Deutsch",
    "pl": "Polski",
    "hu": "Magyar",
    "es": "Español",
    "fr": "Français",
}

DEFAULT_LANGUAGE = "sk"

_DICTIONARIES = {
    "en": _en.TRANSLATIONS,
    "cs": _cs.TRANSLATIONS,
    "de": _de.TRANSLATIONS,
    "pl": _pl.TRANSLATIONS,
    "hu": _hu.TRANSLATIONS,
    "es": _es.TRANSLATIONS,
    "fr": _fr.TRANSLATIONS,
}


def normalize(language: object) -> str:
    """Platný kód jazyka; neznámy/prázdny = predvolená slovenčina."""
    code = str(language or "").strip().lower().replace("_", "-")
    code = code.split("-")[0]
    return code if code in LANGUAGES else DEFAULT_LANGUAGE


@lru_cache(maxsize=None)
def translations(language: str) -> dict[str, str]:
    """Slovník prekladov jazyka (kľúč = slovenský zdrojový text)."""
    code = normalize(language)
    if code == DEFAULT_LANGUAGE:
        return {}
    data = _DICTIONARIES.get(code, {})
    return dict(data) if isinstance(data, dict) else {}


def t(text: str, language: str = DEFAULT_LANGUAGE, **values) -> str:
    """Prelož slovenský text/šablónu do jazyka a dosaď hodnoty.

    Bez prekladu ostáva slovenský text. Dosadzovanie je bezpečné:
    chýbajúca hodnota nechá zástupný znak tak, ako je.
    """
    source = str(text)
    translated = translations(language).get(source, source)
    if not values:
        return translated

    def replace(match: re.Match) -> str:
        key = match.group(1)
        return str(values[key]) if key in values else match.group(0)

    return re.sub(r"\{([A-Za-z_][A-Za-z0-9_]*)\}", replace, translated)


_PLACEHOLDER = re.compile(r"\{[A-Za-z_][A-Za-z0-9_]*\}")


@lru_cache(maxsize=None)
def _patterns(language: str) -> tuple[tuple[re.Pattern, str], ...]:
    """Šablóny so zástupnými znakmi ako regex (pre hotové správy)."""
    out = []
    for source, translated in translations(language).items():
        if "{" not in source:
            continue
        # re.escape escapuje aj zátvorky zástupných znakov; oprav ich.
        regex = re.sub(r"\\\{[A-Za-z_][A-Za-z0-9_]*\\\}", r"(.+?)",
                       "^" + re.escape(source) + "$")
        out.append((re.compile(regex, re.DOTALL), translated))
    return tuple(out)


def translate_message(message: str,
                      language: str = DEFAULT_LANGUAGE) -> str:
    """Prelož hotovú správu (presná zhoda alebo šablóna s hodnotami).

    Používa sa na správy zo servera a predvolené texty z configu,
    ktoré používateľ nezmenil. Vlastné texty používateľa sa
    v slovníku nenájdu, takže ostanú nedotknuté.
    """
    text = str(message or "")
    if normalize(language) == DEFAULT_LANGUAGE or not text:
        return text
    exact = translations(language).get(text)
    if exact is not None:
        return exact
    for regex, translated in _patterns(language):
        match = regex.match(text)
        if match:
            values = iter(match.groups())
            return _PLACEHOLDER.sub(lambda _m: next(values, ""),
                                     translated)
    return text


def ui_language(config: dict | None) -> str:
    """Jazyk dashboardu z configu (app.language), predvolene SK."""
    app = (config or {}).get("app") or {}
    return normalize(app.get("language"))


def bot_language(config: dict | None) -> str:
    """Jazyk správ bota do chatu (app.bot_language).

    Predvolene „same“ = rovnaký ako jazyk appky; dá sa nastaviť
    aj samostatne (napr. dashboard po slovensky, chat po anglicky).
    """
    app = (config or {}).get("app") or {}
    choice = str(app.get("bot_language") or "same").strip().lower()
    if choice in ("", "same"):
        return ui_language(config)
    return normalize(choice)


def frontend_payload(config: dict | None) -> dict:
    """Dáta pre dashboard: zvolené jazyky + slovník pre UI."""
    language = ui_language(config)
    return {
        "language": language,
        "bot_language": str(((config or {}).get("app") or {})
                            .get("bot_language") or "same"),
        "languages": LANGUAGES,
        "dict": translations(language),
    }
