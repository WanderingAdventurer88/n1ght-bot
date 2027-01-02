"""Patch notes: jediný zdroj pravdy pre okno „Čo je nové“ aj README.

Pri novej verzii stačí pridať záznam na začiatok PATCH_NOTES
(najnovšia verzia prvá) a do README vložiť výstup render_markdown().
Kategórie bez bodov sa v okne ani v README nezobrazujú.
Do patch notes patria len nové/zmenené veci, žiadne tajné príkazy
ani osobné údaje.
"""
from __future__ import annotations

from . import __version__, i18n

# Poradie a popisky kategórií v okne aj v README.
CATEGORIES: tuple[tuple[str, str], ...] = (
    ("added", "✨ Pridané"),
    ("fixed", "🛠️ Opravené"),
    ("changed", "🔄 Zmenené"),
    ("removed", "🗑️ Odstránené"),
)

PATCH_NOTES: list[dict] = [
    {
        "version": "1.7.7",
        "added": [],
        "fixed": [
            "Aktualizácia: stiahnutá nová verzia sa pred výmenou overí smoke testom, či na tomto PC naozaj naštartuje, rozbaľuje sa mimo systémového Temp a keď štart novej verzie zlyhá (napríklad Failed to load Python DLL), pomocník skúsi čistý štart znova a nakoniec vráti a zapne predchádzajúcu verziu, aby si nezostal bez appky.",
            "Horná lišta je čistejšia: text o ovládaní pre Kick, Twitch a YouTube aj výber témy z nej zmizli (téma sa nastavuje v Nastaveniach) a jazyk s vlajkami je vpravo. Angličtina je prvý a predvolený jazyk čerstvo stiahnutej appky a pri inštalácii si jazyk vyberieš.",
        ],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.7.6",
        "added": [
            "Navigačné šípky hore v aplikácii: o krok späť, o krok dopredu a domov na hlavnú obrazovku Prehľad. Fungujú aj po návrate z prihlasovania na Twitch a ostatné platformy.",
        ],
        "fixed": [],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.7.5",
        "added": [],
        "fixed": [
            "Tray menu pri hodinách: pravý klik naozaj ukáže N1GHT Bot na otvorenie a pod tým Vypnúť. Opravené Win32 handle na 64-bit Windowse, duplicitné tray ikony z druhého spustenia a chýbajúca ikona pri záložnom otvorení v prehliadači.",
            "Aktualizácia aplikácie už nerobí potichu nič: keď GitHub API zlyhá, stiahne najnovšiu verziu priamo, overí, že stiahnutý súbor je platná appka, a každú chybu ukáže priamo v banneri aktualizácie.",
        ],
        "changed": [
            "Patch notes okno: najnovšie novinky sú dole pri tlačidle Rozumiem a okno sa otvorí odscrollované dole, netreba scrollovať hore.",
        ],
        "removed": [],
    },
    {
        "version": "1.7.4",
        "added": [],
        "fixed": [
            "Ikona na ploche, v Štarte a v pripnutom taskbare sa po aktualizácii obnoví sama na nové N1GHT logo bez pozadia, vrátane zástupcov zo starších verzií.",
        ],
        "changed": [
            "Tray menu pri hodinách: pravý klik ukáže N1GHT Bot na otvorenie a pod tým Vypnúť.",
        ],
        "removed": [],
    },
    {
        "version": "1.7.3",
        "added": [],
        "fixed": [],
        "changed": [
            "Ikona aplikácie je čisto N1GHT logo bez pozadia: priehľadná v exe, tray pri hodinách, okne aj dashboarde.",
        ],
        "removed": [],
    },
    {
        "version": "1.7.2",
        "added": [
            "Tlačidlo Ukončiť aplikáciu v Nastaveniach, appku vieš vypnúť aj odtiaľ.",
        ],
        "fixed": [
            "Tray ikona pri hodinách naozaj funguje: je viditeľná od štartu appky, klik ju otvorí a pravý klik má Otvoriť a Ukončiť. X okno schová do tray a bot beží na pozadí, už sa nestane, že appka ostane na lište a vypnúť ide len cez Správcu úloh.",
            "Autostart po prihlásení do Windows: appka si pri štarte sama opraví cestu v registri, ak si exe presunul alebo aktualizoval, a po zapnutí PC sa ukáže ikona pri hodinách, z ktorej appku otvoríš aj ukončíš.",
        ],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.7.1",
        "added": [],
        "fixed": [
            "Aktualizácia jedným kliknutím: appka sa už nevypne skôr, než pomocný skript naozaj beží, zvyškové procesy starej appky sa ukončia, exe sa vymení premenovaním a nová verzia sa sama znova zapne a overí.",
        ],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.7.0",
        "added": [
            "Discord časť detailnejšia: výber kanálov a rolí zo zoznamov, uvítanie ako embed s farbou, DM a automatická rola, rozlúčka pri odchode, live embed s farbou, pätičkou a cooldownom, príkazy s cooldownom a povolenými kanálmi a moderácia Discordu.",
            "Analytika prehľadnejšia: obdobia 7, 30 a 90 dní, porovnanie s predchádzajúcim obdobím, aktivita podľa hodiny a dňa v týždni, platformy a rebríčky.",
            "Logy v jazyku nastavenom v appke, s vyhľadávaním, filtrom a kopírovaním.",
            "Všetko v jednej inštalácii: Spotify widget je zabudovaný v appke a jeho nastavenie žije v priečinku bota, staré nastavenie sa prenesie samo.",
        ],
        "fixed": [],
        "changed": [
            "Poďakovanie pri followe už nedáva odkaz na kanál followera, len poďakuje.",
            "Prehľad je čistejší: hlavné čísla a jeden graf, detail je v Analytike a prázdne sekcie sa nezobrazujú.",
        ],
        "removed": [],
    },
    {
        "version": "1.6.0",
        "added": [
            "Dobrovoľná podpora v Nastaveniach: vlastný Ko-fi alebo Patreon odkaz, predvolene vypnuté a bez účtu.",
            "Spätná väzba priamo z appky: odkaz na GitHub issues a export logu bez tokenov a hesiel.",
            "Novinky a changelog verejne na GitHube, odkazy v Nastaveniach.",
            "TikTok príprava v Pripojení platforiem: nastavenie účtu a odkazy. TikTok nemá oficiálne live-chat API pre botov, skutočné pripojenie treba otestovať naživo.",
            "Štatistiky YouTube videí v Prehľade: odberatelia, zobrazenia a posledné videá po pripojení YouTube.",
            "Vlastné zvuky a alerty: nahranie a zmazanie vlastného zvuku priamo z dashboardu.",
            "Automatický klip pri raide na Twitchi, predvolene vypnutý, treba otestovať naživo.",
            "Kontrolný zoznam pri PC v Pripojení platforiem: YouTube, Twitch a ngrok, Discord, Spotify a mobilná aplikácia.",
        ],
        "fixed": [],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.5.0",
        "added": [
            "Inštalátor: stiahnutý N1GHT-Bot.exe sa pri prvom spustení opýta, kam appku nainštalovať (disk C, D a podobne), vytvorí priečinok N1GHT Bot, ikonku na ploche a v ponuke Štart a odinštalovanie vo Windows. Portable verzia funguje ďalej, nastavenia zostávajú vedľa exe a aktualizácie jedným kliknutím.",
        ],
        "fixed": [],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.4.0",
        "added": [
            "Plnohodnotný Prehľad: sumár streamov a štatistiky s kartami a grafmi followerov, správ, príkazov, bodov a giveaway. Čo je nové nájdeš teraz v Nastaveniach.",
            "Stav platforiem poriadne: Kick, Twitch, YouTube, Discord a tunel so stavom, čo treba spraviť a tlačidlami na pripojenie a diagnostiku.",
            "YouTube modul: kontrola nových komentárov a videí, moderovanie spamu a upozornenia. Strike a copyright nároky YouTube API neposkytuje, detail je v YouTube Studio.",
            "Chat Kick a Twitch v jednom okne v appke, s označením platformy a filtrom.",
            "Kompaktné rozloženie pre malý monitor, vlastné pozadie aplikácie a dve nové témy Fialová a Červená N1GHT.",
            "Klávesové skratky na rýchle akcie a notifikácie do Windows pri followe, sube a raide.",
            "Automatická záloha nastavení každý týždeň do priečinka backups, bez tokenov a hesiel.",
            "Testovací stream režim: follow, sub, raid, chat, giveaway, anketa aj zvuk bez živého streamu, nič sa neposiela do reálneho chatu.",
            "Dva nové jazyky: španielčina a francúzština pre dashboard aj správy bota do chatu, vrátane kvízu.",
        ],
        "fixed": [],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.3.0",
        "added": [
            "Diagnostika pripojenia v Pripojení platforiem: "
            "kontrola Twitch tokenu a povolenia na klipy, "
            "ngrok tunela, Spotify widgetu a Discord modulu "
            "s presným postupom opravy.",
            "Testovací režim bez streamu: zvukové alerty, "
            "follower goal, follow shoutout, loyalty úrovne "
            "a Discord modul sa dajú vyskúšať z dashboardu.",
            "Záloha a obnova nastavení jedným kliknutím "
            "v Nastaveniach (bez tokenov a hesiel).",
            "Nová kategória Analytika: diváci, followeri, "
            "najaktívnejší v chate a najpoužívanejšie príkazy.",
            "Dva nové jazyky: poľština a maďarčina pre "
            "dashboard aj správy bota do chatu.",
            "Vlastná farba akcentu podľa tvojho kanála "
            "v Nastaveniach, popri ôsmich témach vzhľadu.",
            "Mobilné rýchle akcie v Prehľade: giveaway, "
            "anketa a zvuky veľkými tlačidlami.",
            "Plánovač streamov: oznámenia pred streamom "
            "do chatu a Discord modulu.",
            "Naše N1GHT logo v hlavičke, bočnom paneli, "
            "prihlasovacej stránke a ikonách aplikácie "
            "vo všetkých rozloženiach a témach.",
            "Štyri rozloženia aplikácie v Nastaveniach: "
            "Moderný sidebar, Stream kokpit, Minimalistický "
            "a Gaming widgety. Rozloženie sa kombinuje "
            "s každou témou a farbami vrátane svetlých.",
        ],
        "fixed": [
            "Automatické obnovenie Twitch a Kick tokenov "
            "s jasným upozornením v dashboarde, keď obnova "
            "zlyhá a treba sa pripojiť znova.",
            "Spotify widget sa nájde aj vo vnorenom "
            "priečinku, server.py už nemusí byť priamo "
            "v nastavenej ceste.",
        ],
        "changed": [
            "Shoutouty a uvítania: minimálny počet divákov "
            "raidu, cooldown na raidera a stíšenie "
            "individuálnych uvítaní po raide.",
        ],
        "removed": [],
    },
    {
        "version": "1.2.0",
        "added": [
            "Nová kategória Nastavenia: jazyk, téma vzhľadu, "
            "nastavenia aplikácie, ovládanie z mobilu a heslo "
            "dashboardu sú teraz prehľadne na jednom mieste. "
            "V Pripojení platforiem ostalo len pripojenie "
            "Kicku, Twitchu, YouTube a tunela.",
            "Dva nové jazyky: čeština a nemčina pre dashboard "
            "aj správy bota do chatu, popri slovenčine "
            "a angličtine.",
            "Štyri nové témy vzhľadu: Modrý oceán, Lesná zelená, "
            "Západ slnka a Retro béžová.",
        ],
        "fixed": [
            "Prepínanie jazyka: angličtina sa už naozaj prepne. "
            "Slovník prekladov chýbal v zabalenej appke, takže "
            "prepnutie do angličtiny nič nespravilo.",
        ],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.1.3",
        "added": [],
        "fixed": [
            "Aktualizácia appky: appka si už neponúka vlastnú verziu "
            "ako aktualizáciu donekonečna. Prechodové vydania "
            "1.1.0 až 1.1.2 sa správne porovnávajú so sémantickými "
            "verziami a od tejto verzie idú aktualizácie normálne.",
        ],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.1.2",
        "added": [],
        "fixed": [
            "Štart appky na Windowse: okno appky teraz beží "
            "oddelene od bota, takže ak sa okno nepodarí "
            "otvoriť, dashboard sa otvorí v prehliadači "
            "a bot zostáva bežať.",
        ],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.1.1",
        "added": [],
        "fixed": [
            "Aktualizácia appky: pomocný skript teraz počká, kým "
            "sa stará appka úplne vypne, až potom nahradí súbor "
            "a novú verziu sám znova spustí.",
            "Štart appky na Windowse: ak sa natívne okno zavrie "
            "hneď po štarte, dashboard sa otvorí v prehliadači "
            "a bot zostáva bežať, namiesto tichého vypnutia. "
            "Chyby pri štarte sa zapisujú do logu.",
        ],
        "changed": [],
        "removed": [],
    },
    {
        "version": "1.1.0",
        "added": [
            "Nastavenia aplikácie v Setupe: upozornenia na "
            "aktualizáciu zapnúť/vypnúť, pri zavretí okna (X) "
            "nechať appku bežať na pozadí v tray a autostart "
            "po prihlásení do Windows a tlačidlo Skontrolovať "
            "aktualizácie na manuálnu kontrolu.",
            "Témy vzhľadu dashboardu: Moderný tmavý, Gaming neón, "
            "Čistý minimalistický a Stream kokpit. Prepneš ich v hlavičke "
            "alebo v Setupe a voľba sa pamätá aj po aktualizácii.",
            "Prepínanie jazyka slovenčina/angličtina: appka aj správy "
            "bota, prepínač v dashboarde a v Setupe.",
            "Discord modul: vlastný Discord bot v appke (uvítanie členov, "
            "live oznámenia, !ping a vlastné príkazy), sprievodca "
            "v kategórii Discord. Predvolene je vypnutý.",
            "Zvukové alerty za body: !zvuk <meno> a zoznam !zvuky, "
            "OBS widget /sound-alerts, vstavané aj vlastné zvuky "
            "z priečinka sounds.",
            "Príkaz !clip: na Twitchi vytvorí klip cez API a pošle odkaz "
            "do chatu (po aktualizácii treba v Setupe znova Pripojiť "
            "Twitch); na Kicku a YouTube bot zrozumiteľne povie, že clip "
            "API pre botov nemajú.",
            "Cieľ followerov: OBS widget /follower-goal s progresom, "
            "počet z API platformy alebo ručne z dashboardu.",
            "Automatický shoutout pri followe s odkazom na kanál "
            "a ochranou proti spamu.",
            "Loyalty úrovne: body za aktivitu v chate, príkaz !uroven "
            "a prehľad najvernejších divákov v dashboarde.",
            "Okno „Čo je nové“ po aktualizácii: po prvom spustení novej "
            "verzie ukáže, čo bolo pridané, opravené, zmenené alebo "
            "odstránené. Neskôr ho otvoríš v Prehľade v karte Novinky.",
            "YouTube: nový člen a Super Chat sa ohlásia v chate.",
        ],
        "fixed": [
            "Moderovanie: timeout už posiela správne ID používateľa "
            "na všetkých platformách.",
            "YouTube live chat: bot ignoruje vlastné správy a históriu "
            "chatu po pripojení, príkazy sa nevykonajú spätne.",
        ],
        "changed": [
            "Nové číslovanie verzií: táto verzia je 1.1.0, "
            "predchádzajúca vydaná appka je 1.0.0.",
            "Ikona appky je naše N1GHT logo.",
            "YouTube: podrobný Google Cloud sprievodca priamo v Setupe.",
            "Moderovanie: v dashboarde sa dajú nastaviť povolené domény, "
            "CAPS a spam prahy, výnimka pre subov/členov a varovná správa.",
        ],
        "removed": [],
    },
    {
        "version": "1.0.0",
        "added": [
            "Plnohodnotná Windows aplikácia N1GHT-Bot.exe s vlastným oknom.",
            "Aktualizácie cez GitHub: banner „Dostupná aktualizácia“, "
            "stiahnutie, overenie checksumu a reštart appky.",
            "Import nastavení zo starého priečinka v Setupe.",
            "Sprievodca „Prvé spustenie“ a autostart po prihlásení "
            "do Windowsu.",
        ],
        "fixed": [],
        "changed": [
            "Predvolené nastavenia sú neutrálne, appku môže používať "
            "každý streamer s vlastnými účtami.",
        ],
        "removed": [],
    },
    {
        "version": "0.9.0",
        "added": [
            "Minihry o body: !duel, !kviz a !loteria.",
            "Obchod za body: !obchod a !kupit, nákupy vidno v dashboarde.",
            "Príkaz !help so zoznamom príkazov pre divákov.",
        ],
        "fixed": [],
        "changed": [],
        "removed": [],
    },
]


LEGACY_VERSIONS = {
    "2026.12.31.1": (0, 9, 0),
    "2026.12.31.2": (1, 0, 0),
    "2026.12.31.3": (1, 1, 0),
    "2026.12.31.4": (1, 1, 1),
    "2026.12.31.5": (1, 1, 2),
    "2026.12.31.6": (1, 1, 2),
}


def version_key(version: str) -> tuple[int, ...]:
    """Verzia ako tuple čísel na porovnanie; nečíselné časti sú 0.

    Staré dátumové verzie sa mapujú na sémantické (2026.12.31.2
    je 1.0.0), aby aktualizácia na 1.1.0 bola správne novšia.
    """
    legacy = LEGACY_VERSIONS.get(str(version or "").strip().lstrip("v"))
    if legacy:
        return legacy
    parts = []
    for part in str(version or "").strip().lstrip("v").split("."):
        digits = "".join(ch for ch in part if ch.isdigit())
        parts.append(int(digits) if digits else 0)
    return tuple(parts) or (0,)


def notes_for(version: str) -> dict | None:
    for entry in PATCH_NOTES:
        if entry["version"] == version:
            return entry
    return None


def _public_entry(entry: dict, language: str = i18n.DEFAULT_LANGUAGE) -> dict:
    """Záznam len s kategóriami, ktoré majú aspoň jeden bod.

    Popisky kategórií a položky sa preložia do jazyka appky
    (chýbajúci preklad padá na slovenský zdrojový text).
    """
    categories = [
        {"key": key,
         "label": i18n.translate_message(label, language),
         "items": [i18n.translate_message(item, language)
                   for item in entry.get(key) or []]}
        for key, label in CATEGORIES
        if entry.get(key)
    ]
    return {"version": entry["version"], "categories": categories}


def seen_version(config: dict) -> str:
    app = (config or {}).get("app") or {}
    return str(app.get("seen_patch_notes_version") or "").strip()


def state(config: dict, *, current: str = __version__,
          has_existing_data: bool = False) -> dict:
    """Či po štarte ukázať okno „Čo je nové“ a s akým obsahom.

    - seen == current: okno sa už pre túto verziu ukázalo, neukazovať.
    - seen je staršia verzia: ukázať záznamy novšie ako seen
      (pri preskočení verzií všetky medzitým).
    - seen chýba a existujú dáta z predchádzajúcej inštalácie
      (config/.env/body): aktualizácia zo staršej verzie bez tejto
      funkcie, ukázať záznam aktuálnej verzie.
    - seen chýba a žiadne dáta: čistá inštalácia, okno nevyskakuje
      (dashboard si verziu potichu označí ako videnú).
    """
    seen = seen_version(config)
    language = i18n.ui_language(config)
    fresh = not seen and not has_existing_data
    show = False
    entries: list[dict] = []
    if seen == current or version_key(seen) > version_key(current):
        show = False
    elif seen:
        entries = [e for e in PATCH_NOTES
                   if version_key(seen) < version_key(e["version"])
                   <= version_key(current)]
        show = bool(entries)
    elif has_existing_data:
        entry = notes_for(current)
        entries = [entry] if entry else []
        show = bool(entries)
    return {
        "current_version": current,
        "seen_version": seen,
        "fresh_install": fresh,
        "show": show,
        "notes": [_public_entry(e, language) for e in entries],
        "history": [_public_entry(e, language) for e in PATCH_NOTES],
    }


def acknowledge(config: dict, *, current: str = __version__) -> dict:
    """Označ aktuálnu verziu ako videnú priamo v configu."""
    app = config.setdefault("app", {})
    if not isinstance(app, dict):
        app = {}
        config["app"] = app
    app["seen_patch_notes_version"] = current
    return config


def render_markdown(version: str | None = None) -> str:
    """Patch notes ako Markdown do README (jeden zdroj pravdy)."""
    entry = notes_for(version or __version__)
    if entry is None:
        return ""
    lines = [f"## Patch notes {entry['version']}", "",
             "Len nové a zmenené v tejto verzii:", ""]
    for key, label in CATEGORIES:
        items = entry.get(key) or []
        if not items:
            continue
        lines.append(f"### {label}")
        lines.append("")
        lines.extend(f"- {item}" for item in items)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"
