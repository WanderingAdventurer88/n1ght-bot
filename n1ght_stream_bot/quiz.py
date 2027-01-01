"""Kvízové otázky pre !kviz (slovenčina aj angličtina, hry + všeobecný prehľad).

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


# Anglická banka otázok (rovnaký počet a poradie tém ako slovenská).
# Odpovede v angličtine, čísla ostávajú; pri vlastných menách sa
# prijíma aj slovenský tvar.
QUESTIONS_EN: list[tuple[str, list[str]]] = [
    ("How many players does a football (soccer) team have on the pitch?",
     ["11", "eleven"]),
    ("What is the capital city of France?", ["paris"]),
    ("How many minutes are there in an hour?", ["60", "sixty"]),
    ("What is the largest planet in the Solar System?", ["jupiter"]),
    ("How many sides does a triangle have?", ["3", "three"]),
    ("What colour do you get by mixing blue and yellow?", ["green"]),
    ("In which year did humans first land on the Moon?", ["1969"]),
    ("What is the longest river in the world?", ["nile", "the nile"]),
    ("How many days does a leap year have?", ["366"]),
    ("What is the largest mammal in the world?",
     ["blue whale", "whale"]),
    ("What is the capital city of Slovakia?", ["bratislava"]),
    ("What is 7 x 8?", ["56", "fifty six", "fifty-six"]),
    ("Which metal is liquid at room temperature?", ["mercury"]),
    ("What is the highest peak in Slovakia?",
     ["gerlachovsky stit", "gerlach"]),
    ("How many players does an ice hockey team have on the ice, including the goalie?",
     ["6", "six"]),
    ("In which game do you build with blocks and fight creepers?",
     ["minecraft"]),
    ("What is the name of the main character in The Legend of Zelda series?",
     ["link"]),
    ("In which game does an Italian plumber jump on mushrooms?",
     ["mario", "super mario"]),
    ("How many players does a Counter-Strike 2 team have in a match?",
     ["5", "five"]),
    ("What is the CS2 map with two bomb sites A and B, named after a desert?",
     ["dust2", "dust 2"]),
    ("Which company created the PlayStation?", ["sony"]),
    ("What is the virtual currency in Fortnite called?",
     ["v-bucks", "vbucks", "v bucks"]),
    ("In which game do you drop from a plane onto an island with 100 players?",
     ["fortnite", "pubg"]),
    ("What is the best-selling game of all time?", ["minecraft"]),
    ("Which Pokemon is a yellow electric mouse?", ["pikachu"]),
    ("What is the capital city of Japan?", ["tokyo"]),
    ("How many continents are there on Earth?", ["7", "seven"]),
    ("Which organ pumps blood around the body?", ["heart", "the heart"]),
    ("What is the chemical symbol for water?", ["h2o"]),
    ("How many seconds are there in a minute?", ["60", "sixty"]),
    ("Which animal is called the king of the animals?",
     ["lion", "the lion"]),
    ("What is the smallest planet in the Solar System?", ["mercury"]),
    ("In which city does the Eiffel Tower stand?", ["paris"]),
    ("How many years are there in a century?", ["100", "one hundred"]),
    ("What is the name of the river that flows through Bratislava?",
     ["danube", "the danube", "dunaj"]),
    ("Which Rockstar game is set in Los Santos?",
     ["gta v", "gta 5", "grand theft auto v", "grand theft auto 5"]),
    ("What is the name of the main character in the God of War series?",
     ["kratos"]),
    ("How many rounds does a standard championship boxing match have?",
     ["12", "twelve"]),
    ("Which sport is played with a puck on ice?",
     ["ice hockey", "hockey"]),
    ("What is the largest ocean on Earth?",
     ["pacific", "pacific ocean", "the pacific"]),
]


def questions_for(language: str = "sk") -> list[tuple[str, list[str]]]:
    """Banka otázok podľa jazyka bota (en = anglická, inak slovenská)."""
    code = str(language or "sk").strip().lower().split("-")[0]
    return QUESTIONS_EN if code == "en" else QUESTIONS


def normalize(text: str) -> str:
    """Odpoveď bez diakritiky/interpunkcie, malými písmenami."""
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"[^a-z0-9 ]+", " ", text.lower())
    return " ".join(text.split())


def is_correct(answer: str, accepted: list[str]) -> bool:
    normalized = normalize(answer)
    return bool(normalized) and normalized in {normalize(a) for a in accepted}
