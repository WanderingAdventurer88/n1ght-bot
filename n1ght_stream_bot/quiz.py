"""Kvízové otázky pre !kviz (slovenčina, hry + všeobecný prehľad).

Každá otázka: (otázka, [prijateľné odpovede]). Odpovede sa porovnávajú
bez diakritiky, veľkých písmen a interpunkcie, takže stačí napísať
napr. „pariz“ namiesto „Paríž“.
"""
from __future__ import annotations

import re
import unicodedata

QUESTIONS: list[tuple[str, list[str]]] = [
    ("Koľko hráčov má futbalový tím na ihrisku?", ["11", "jedenast"]),
    ("Ktoré mesto je hlavné mesto Francúzska?", ["pariz"]),
    ("Koľko minút má hodina?", ["60", "sestdesiat"]),
    ("Ako sa volá najväčšia planéta slnečnej sústavy?", ["jupiter"]),
    ("Koľko strán má trojuholník?", ["3", "tri"]),
    ("Ktorá farba vznikne zmiešaním modrej a žltej?", ["zelena"]),
    ("V ktorom roku pristáli ľudia prvýkrát na Mesiaci?", ["1969"]),
    ("Ako sa volá najdlhšia rieka na svete?", ["nil"]),
    ("Koľko dní má priestupný rok?", ["366"]),
    ("Ktorý živočích je najväčší cicavec na svete?",
     ["velryba", "modra velryba", "vraskavec obrovsky"]),
    ("Ako sa volá hlavné mesto Slovenska?", ["bratislava"]),
    ("Koľko je 7 × 8?", ["56"]),
    ("Ktorý kov je pri izbovej teplote tekutý?", ["ortut"]),
    ("Ako sa volá najvyšší vrch Slovenska?",
     ["gerlachovsky stit", "gerlach"]),
    ("Koľko hráčov tvorí hokejový tím na ľade vrátane brankára?",
     ["6", "sest"]),
    ("V ktorej hre sa stavia z kociek a bojuje s creepermi?",
     ["minecraft"]),
    ("Ako sa volá hlavná postava série The Legend of Zelda?", ["link"]),
    ("V ktorej hre skáče taliansky inštalatér po hubách?", ["mario"]),
    ("Koľko hráčov má tím v Counter-Strike 2 v jednom zápase?",
     ["5", "pat"]),
    ("Ako sa volá mapa v CS2 s dvoma bombovými miestami A a B a názvom po púšti?",
     ["dust2", "dust 2"]),
    ("Ktorá spoločnosť vytvorila PlayStation?", ["sony"]),
    ("Ako sa volá virtuálna mena vo Fortnite?", ["v-bucks", "vbucks"]),
    ("V ktorej hre padáš z lietadla na ostrov so 100 hráčmi?",
     ["fortnite", "pubg"]),
    ("Ako sa volá najpredávanejšia hra všetkých čias?", ["minecraft"]),
    ("Ktorý Pokémon je žltá elektrická myš?", ["pikachu"]),
    ("Ako sa volá hlavné mesto Japonska?", ["tokio", "tokyo"]),
    ("Koľko kontinentov je na Zemi?", ["7", "sedem"]),
    ("Ktorý orgán pumpuje krv v tele?", ["srdce"]),
    ("Ako sa volá chemická značka vody?", ["h2o"]),
    ("Koľko sekúnd má minúta?", ["60", "sestdesiat"]),
    ("Ktoré zviera sa nazýva kráľom zvierat?", ["lev"]),
    ("Ako sa volá najmenšia planéta slnečnej sústavy?", ["merkur"]),
    ("V ktorom meste stojí Eiffelova veža?", ["pariz"]),
    ("Koľko rokov má storočie?", ["100", "sto"]),
    ("Ako sa volá rieka, ktorá tečie cez Bratislavu?", ["dunaj"]),
    ("Ktorá hra od Rockstaru sa odohráva v Los Santos?",
     ["gta v", "gta 5", "grand theft auto v", "grand theft auto 5"]),
    ("Ako sa volá hlavná postava série God of War?", ["kratos"]),
    ("Koľko kôl má základný zápas v boxe o titul?", ["12", "dvanast"]),
    ("Ktorý šport sa hrá s pukom na ľade?", ["hokej"]),
    ("Ako sa volá najväčší oceán na Zemi?", ["tichy ocean", "pacifik"]),
]


def normalize(text: str) -> str:
    """Odpoveď bez diakritiky/interpunkcie, malými písmenami."""
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"[^a-z0-9 ]+", " ", text.lower())
    return " ".join(text.split())


def is_correct(answer: str, accepted: list[str]) -> bool:
    normalized = normalize(answer)
    return bool(normalized) and normalized in {normalize(a) for a in accepted}
