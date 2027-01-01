"""Polskie tłumaczenia. Klucz = słowacki tekst źródłowy/szablon.

Kolejność odpowiada czeskiemu/niemieckiemu słownikowi – kolejność ma
znaczenie przy dopasowywaniu wzorców ``translate_message()``: konkretne
złożone szablony są przed ogólną ``@{user}, {reason}.`` na końcu.
"""


TRANSLATIONS: dict[str, str] = {
    '!body': '!body',
    '!clip': '!clip',
    '!clip zapnutý': '!clip włączony',
    '!duel @meno <stavka>': '!duel @meno <stavka>',
    '!help': '!help',
    '!kupit <polozka>': '!kupit <polozka>',
    '!kviz': '!kviz',
    '!loteria <stavka>': '!loteria <stavka>',
    '!obchod': '!obchod',
    '!ping': '!ping',
    '!uroven': '!uroven',
    '!zvuk fanfara': '!zvuk fanfara',
    '!zvuky': '!zvuky',
    "${escHtml(h.time)} · ${escHtml(h.prize)} · 🏆 @${escHtml(h.winner)} (${escHtml(h.platform)})${h.redraw?' · prelosované':''}": "${escHtml(h.time)} · ${escHtml(h.prize)} · 🏆 @${escHtml(h.winner)} (${escHtml(h.platform)})${h.redraw?' · losowano ponownie':''}",
    '&arena=night|winter|lava': '&arena=night|winter|lava',
    '&sound=1': '&sound=1',
    '(520×140).': '(520×140).',
    '(General Information) a': '(General Information) i',
    '(Setup sa uloží sám), v Kick Developer aplikácii zapni webhooky a nastav webhook URL na': '(Setup zapisze się sam), w aplikacji Kick Developer włącz webhooki i ustaw adres URL webhooka na',
    '(arénu ukážky vieš prepnúť aj parametrom': '(arenę podglądu możesz przełączyć także parametrem',
    '(bez nich nefunguje uvítanie a príkazy).': '(bez nich nie działają powitania i komendy).',
    '(cez ngrok doménu, ak ju máš vyplnenú vyššie – adresa sa tu sama prepíše). 6. Client ID a Client Secret vlož do polí vyššie, ulož a klikni Pripojiť YouTube. Bot potom sám nájde live chat tvojho vysielania; príkazy fungujú, keď stream beží. Poznámka: YouTube API má dennú kvótu, pri veľmi dlhých streamoch môže chat ku koncu dňa prestať odpovedať – v Logoch to uvidíš.': '(przez twoją domenę ngrok, jeśli wypełniłeś ją powyżej – adres tutaj sam się zaktualizuje). 6. Wpisz Client ID i Client Secret w pola powyżej, zapisz i kliknij Połącz YouTube. Bot sam znajdzie czat na żywo twojej transmisji; komendy działają, gdy stream jest uruchomiony. Uwaga: API YouTube ma dzienny limit, przy bardzo długich streamach czat może pod koniec dnia przestać odpowiadać – zobaczysz to w Logach.',
    '(follower sa z chatu overiť nedá, platformy to neposielajú)': '(followerów nie da się zweryfikować z czatu, platformy tego nie wysyłają)',
    '(nové oprávnenie clips:edit) a kanál musí byť live.': '(nowe uprawnienie clips:edit), a kanał musi być na żywo.',
    '(otázka o body, prvý správny v chate vyhráva, cooldown 5 minút, moderátor hneď),': '(pytanie o punkty, pierwsza poprawna odpowiedź na czacie wygrywa, cooldown 5 minut, moderator może od razu),',
    '(pozadie je priehľadné). Zmeny sa vo widgete prejavia samy do pár sekúnd.': '(przezroczyste tło). Zmiany pojawią się w widżecie same w ciągu kilku sekund.',
    '(pozadie je priehľadné, mimo bitky je widget neviditeľný). Ukážka bez giveaway:': '(przezroczyste tło, poza walką widżet jest niewidoczny). Podgląd bez giveaway:',
    '(pozadie priehľadné). Počet sa berie z API platformy, kde to ide (Twitch/Kick/YouTube), inak z ručného počtu nižšie.': '(przezroczyste tło). Liczba jest pobierana z API platformy, gdy to możliwe (Twitch/Kick/YouTube), w przeciwnym razie z ręcznej liczby poniżej.',
    '(pozadie priehľadné). Vstavané zvuky: fanfara, bubon, zvon, minca, laser, potlesk. Vlastné zvuky: vlož .mp3/.wav/.ogg do priečinka': '(przezroczyste tło). Wbudowane dźwięki: fanfara, bubon, zvon, minca, laser, potlesk. Własne dźwięki: włóż pliki .mp3/.wav/.ogg do folderu',
    '(prepínač nižšie) a URL sa nezmení – klikať už netreba. Ak ngrok polia necháš prázdne, použije sa cloudflared quick tunnel, ale jeho URL sa po každom spustení mení a v Kicku ju treba aktualizovať. Nakoniec skontroluj, že v kategórii': '(przełącznik poniżej), a adres URL się nie zmieni – klikanie nie będzie już potrzebne. Jeśli zostawisz pola ngrok puste, użyty zostanie cloudflared quick tunnel, ale jego adres URL zmienia się przy każdym uruchomieniu i trzeba go aktualizować w Kicku. Na koniec sprawdź, czy w kategorii',
    '(prihlasovanie minútu, jeden vstup na meno, víťaz berie bank). Zoznam príkazov pre divákov:': '(zapisy przez minutę, jedno zgłoszenie na nazwę, zwycięzca bierze pulę). Lista komend dla widzów:',
    '(prijatie !prijat, odmietnutie !odmietnut, výzva vyprší po minúte a stávka sa vráti),': '(przyjęcie !prijat, odrzucenie !odmietnut, wyzwanie wygasa po minucie, a zakład wraca),',
    '(sekcia Platformy) je': '(sekcja Platformy) jest',
    '), klikni Importovať, appku zavri a znova otvor. Potom môžeš starý priečinok vymazať.': '), kliknij Importuj, zamknij aplikację i otwórz ją ponownie. Potem możesz usunąć stary folder.',
    '). Výherca sa losuje vopred podľa šancí, animácia je len vizualizácia – posledný zostávajúci bojovník je vylosovaný výherca a do chatu sa oznámi až po skončení animácie.': '). Zwycięzca jest losowany z wyprzedzeniem według szans, animacja jest tylko wizualizacją – ostatni stojący wojownik to wylosowany zwycięzca, a na czacie zostanie ogłoszony dopiero po zakończeniu animacji.',
    '+ Pridať príkaz': '+ Dodaj komendę',
    '+ Pridať časovač': '+ Dodaj timer',
    '+ tvoje vlastné príkazy zo stream bota).': '+ twoje własne komendy z bota streamowego).',
    ', ceny ukáže': ', ceny pokaże',
    ', inak bot jej príkazy a udalosti ignoruje (aj keď je pripojená v kategórii 🔌 Setup). Po zmene klikni': ', w przeciwnym razie bot ignoruje jej komendy i zdarzenia (nawet jeśli jest połączona w kategorii 🔌 Setup). Po zmianie kliknij',
    ', klikni': ', kliknij',
    ', nad ending scénu (pozadie je priehľadné, mimo prehrávania je widget neviditeľný). Ukážka:': ', nad scenę końcową (przezroczyste tło, poza odtwarzaniem widżet jest niewidoczny). Podgląd:',
    ', pomenuj ju napr. N1GHT Bot.': ', nazwij ją np. N1GHT Bot.',
    ', strhnú sa mu body a zvuk zaznie v OBS widgete. Pridaj Browser Source': ', zostaną mu odjęte punkty, a dźwięk zabrzmi w widżecie OBS. Dodaj Browser Source',
    ', ulož.': ', zapisz.',
    ', veľkosť': ', rozmiar',
    ', vyber kanály a klikni': ', wybierz kanały i kliknij',
    ', vyber svoj server a potvrď oprávnenia.': ', wybierz swój serwer i potwierdź uprawnienia.',
    ', zostatok a úroveň ukáže aj': ', saldo i poziom pokaże też',
    ', zvuk parametrom': ', dźwięk parametrem',
    '.': '.',
    '. 3.': '. 3.',
    '. 4.': '. 4.',
    '. 5. Do': '. 5. W',
    '. Botovi daj v kanáli moderátora.': '. Daj botowi moderatora na kanale.',
    '. Potom sa tunel po každom štarte bota spustí': '. Potem tunel po każdym uruchomieniu bota uruchomi się',
    '. Pridaj Browser Source': '. Dodaj Browser Source',
    '. Pripojenie platformy v kategórii 🔌 Setup ju zapne automaticky.': '. Połączenie platformy w kategorii 🔌 Setup włączy ją automatycznie.',
    '. Shoutout bot pošle hneď sám, výber hry a vlastný príkaz sa zaznamenajú nižšie, aby si ich vybavil.': '. Shoutout bot wyśle od razu sam, wybór gry i własna komenda zapiszą się poniżej, abyś je obsłużył.',
    '.env': '.env',
    '.panel{display:grid}aside .tab{display:none}': '.panel{display:grid}aside .tab{display:none}',
    '0 mien': '0 nazw',
    '1.': '1.',
    '1280×720': '1280×720',
    '1920×1080': '1920×1080',
    '2.': '2.',
    '3.': '3.',
    '460×120': '460×120',
    '520×120': '520×120',
    '800×300': '800×300',
    '@Streamer': '@Streamer',
    'APIs & Services → Library': 'APIs & Services → Library',
    'Add Bot': 'Add Bot',
    'Akcia': 'Akcja',
    'Ako to funguje na platformách:': 'Jak to działa na platformach:',
    'Aktivita sa počíta za posledných (minút)': 'Aktywność liczona jest za ostatnie (minuty)',
    'Aktualizovať': 'Aktualizuj',
    'Aktualizácia zlyhala, stará verzia beží ďalej.': 'Aktualizacja nie powiodła się, stara wersja działa dalej.',
    'Aktualizácie: appka po štarte sama skontroluje GitHub a ak je novšia verzia, hore vyskočí banner s tlačidlom Aktualizovať. Nastavenia a body ostanú zachované. Keď appka beží v tray, otvoríš ju kliknutím na ikonu N1GHT pri hodinách, tam ju vieš aj ukončiť.': 'Aktualizacje: aplikacja po uruchomieniu sama sprawdzi GitHuba, a jeśli jest nowsza wersja, na górze pojawi się baner z przyciskiem Aktualizuj. Ustawienia i punkty zostaną zachowane. Gdy aplikacja działa w zasobniku, otworzysz ją, klikając ikonę N1GHT przy zegarze, tam możesz ją też zamknąć.',
    'Aktívni diváci v chate dostávajú pravidelne body navyše (platformy zoznam divákov botovi nedávajú, preto sa počíta aktivita v chate). Úroveň si divák pozrie cez': 'Aktywni widzowie na czacie regularnie otrzymują dodatkowe punkty (platformy nie dają botowi listy widzów, dlatego liczona jest aktywność na czacie). Poziom widz sprawdzi przez',
    'Aplikácia: dev.twitch.tv/console (bot účet). Twitch vyžaduje HTTPS, preto Redirect URI nastav presne na': 'Aplikacja: dev.twitch.tv/console (konto bota). Twitch wymaga HTTPS, dlatego Redirect URI ustaw dokładnie na',
    'Aplikácia: kick.com → Settings → Developer. Redirect URI nastav presne na': 'Aplikacja: kick.com → Settings → Developer. Redirect URI ustaw dokładnie na',
    'Appka má všetky funkcie, staré aj nové. Tvoje osobné pripojenia (Kick/Twitch, heslo, ngrok doména) a body sú ale len v starom priečinku bota. Sem vlož cestu k starému priečinku (napr.': 'Aplikacja ma wszystkie funkcje, stare i nowe. Twoje osobiste połączenia (Kick/Twitch, hasło, domena ngrok) i punkty są jednak tylko w starym folderze bota. Wklej tutaj ścieżkę do starego folderu (np.',
    'Authorized redirect URIs': 'Authorized redirect URIs',
    'BOT': 'BOT',
    'Battle animácia pre OBS:': 'Animacja walki do OBS:',
    'Beží len keď beží táto appka na PC': 'Działa tylko, gdy ta aplikacja działa na PC',
    'Blokovať CAPS': 'Blokuj CAPS',
    'Blokovať cudzie linky': 'Blokuj obce linki',
    'Blokovať spam (opakované správy)': 'Blokuj spam (powtarzające się wiadomości)',
    'Body za interval': 'Punkty za interwał',
    'Bot': 'Bot',
    'Brať počet z API platformy (keď sa dá)': 'Pobieraj liczbę z API platformy (gdy się da)',
    'C:\\Users\\tvoje-meno\\Desktop\\N1GHT Bot\\n1ght-stream-bot': 'C:\\Users\\twoje-imie\\Desktop\\N1GHT Bot\\n1ght-stream-bot',
    'CAPS: min. dĺžka správy': 'CAPS: min. długość wiadomości',
    'CAPS: podiel veľkých písmen (0–1)': 'CAPS: udział wielkich liter (0–1)',
    'Cena': 'Nagroda',
    'Cena zvuku (body)': 'Cena dźwięku (punkty)',
    'Cena: shoutout': 'Cena: shoutout',
    'Cena: vlastny-prikaz': 'Cena: vlastny-prikaz',
    'Cena: vyber-hry': 'Cena: vyber-hry',
    'Cesta k priečinku widgetu (prázdne = nájsť automaticky vedľa priečinka bota)': 'Ścieżka do folderu widżetu (puste = znajdź automatycznie obok folderu bota)',
    'Cesta k starému priečinku bota': 'Ścieżka do starego folderu bota',
    'Choď na': 'Idź do',
    'Cieľ': 'Follower',
    'Cieľ followerov': 'Cel followerów',
    'Cooldown (s)': 'Cooldown (s)',
    'Cooldown medzi shoutoutmi (s)': 'Cooldown między shoutoutami (s)',
    'Cooldown medzi uvítaniami (sekundy)': 'Cooldown między powitaniami (sekundy)',
    'Cooldown medzi zvukmi (s)': 'Cooldown między dźwiękami (s)',
    'Cooldown na diváka (s)': 'Cooldown na widza (s)',
    'Cooldown na toho istého človeka (s)': 'Cooldown na tę samą osobę (s)',
    'Credentials → Create credentials → OAuth client ID': 'Credentials → Create credentials → OAuth client ID',
    'Dashboard vieš ovládať aj z telefónu cez tunelovú adresu. Na počítači heslo netreba,': 'Dashboard możesz obsługiwać także z telefonu przez adres tunelu. Na komputerze hasło nie jest potrzebne,',
    'Detail (voliteľné)': 'Szczegóły (opcjonalnie)',
    'Discord': 'Discord',
    'Discord Application ID': 'Discord Application ID',
    'Discord bot token': 'Token bota Discord',
    'Discord modul zapnutý': 'Moduł Discord włączony',
    'Diváci kupujú cez': 'Widzowie kupują przez',
    'Divák napíše': 'Widz napisze',
    'Dostupné zvuky:': 'Dostępne dźwięki:',
    'Filmové titulky na záver streamu – bot si počas streamu zaznamenáva follow/sub/gift z Kicku a Twitchu a na konci ich prehrá v OBS. Pridaj Browser Source': 'Filmowe napisy na koniec streama – bot podczas streama zapisuje follow/sub/gift z Kicka i Twitcha i na końcu odtworzy je w OBS. Dodaj Browser Source',
    'Follow': 'Follow',
    'Follow shoutout zapnutý': 'Follow shoutout włączony',
    'Fronta je prázdna.': 'Kolejka jest pusta.',
    'Gift sub': 'Gift sub',
    'Giveaway': 'Giveaway',
    'Heslo chráni prístup cez tunel (mobil). Na tomto počítači ho zadávať netreba a súčasné heslo tu pri zmene nevyplňuj – stačí nové. Zmena hesla odhlási všetky prihlásené mobily.': 'Hasło chroni dostęp przez tunel (telefon). Na tym komputerze nie musisz go wpisywać, a obecnego hasła przy zmianie tutaj nie wypełniaj – wystarczy nowe. Zmiana hasła wyloguje wszystkie zalogowane telefony.',
    'Hlasitosť (0–1)': 'Głośność (0–1)',
    'Hry a body': 'Gry i punkty',
    'Hry zapnuté (!kocky, !coinflip, !duel, !kviz, !loteria, !body, !topbody, !obchod)': 'Gry włączone (!kocky, !coinflip, !duel, !kviz, !loteria, !body, !topbody, !obchod)',
    'ID kanála z výpisu vyššie': 'ID kanału z listy powyżej',
    'ID roly': 'ID roli',
    'ID roly (Discord: Nastavenia servera → Roly → pravý klik → Kopírovať ID, treba Developer Mode)': 'ID roli (Discord: Ustawienia serwera → Role → prawy klik → Kopiuj ID, potrzebny Developer Mode)',
    'Importovať nastavenia': 'Importuj ustawienia',
    'Interval (minúty)': 'Interwał (minuty)',
    'Interval prepínania (sekundy)': 'Interwał przełączania (sekundy)',
    'KICKs': 'KICKs',
    'Kanál oznámení (ID)': 'Kanał ogłoszeń (ID)',
    'Kanál oznámení nastavený, nezabudni Uložiť nastavenia.': 'Kanał ogłoszeń ustawiony, nie zapomnij Zapisać ustawień.',
    'Kanál uvítania (ID)': 'Kanał powitań (ID)',
    'Kanál uvítania nastavený, nezabudni Uložiť nastavenia.': 'Kanał powitań ustawiony, nie zapomnij Zapisać ustawień.',
    'Každý': 'Każdy',
    'Keď divák prvýkrát napíše do chatu (Kick, Twitch aj YouTube), bot ho raz privíta @menom. Uvítaní si pamätá aj po reštarte, moderátori a ty sa nevítajú. Cooldown chráni chat pred spamom, keď raid prinesie veľa nových ľudí naraz.': 'Gdy widz pierwszy raz napisze na czacie (Kick, Twitch i YouTube), bot raz przywita go @nazwą. Przywitanych pamięta także po restarcie, moderatorzy i ty nie są witani. Cooldown chroni czat przed spamem, gdy raid przyniesie naraz dużo nowych osób.',
    'Keď niekto dá follow (Twitch EventSub, Kick webhook), bot poďakuje v chate a dá odkaz na jeho kanál. Cooldowny chránia chat pred spamom pri follow botting vlne aj opakovanom follow/unfollow.': 'Gdy ktoś da follow (Twitch EventSub, webhook Kicka), bot podziękuje na czacie i poda link do jego kanału. Cooldowny chronią czat przed spamem przy fali follow botów i powtarzanym follow/unfollow.',
    'Keď príde raid, bot poďakuje v chate a dá odkaz na kanál raidera. Funguje na Twitchi (EventSub); Kick oficiálny raid webhook neposiela, tam sa raid automaticky zistiť nedá.': 'Gdy przyjdzie raid, bot podziękuje na czacie i poda link do kanału raidera. Działa na Twitchu (EventSub); Kick nie wysyła oficjalnego webhooka raidu, tam raidu nie da się wykryć automatycznie.',
    'Kick': 'Kick',
    'Kick / Twitch / YouTube kanálov a zapni platformy, ktoré používaš.': 'kanałów Kick / Twitch / YouTube i włącz platformy, których używasz.',
    'Kick a YouTube': 'Kick i YouTube',
    'Kick posiela chat a udalosti na verejnú HTTPS adresu, tvoj PC ju sám nemá – preto treba tunel.': 'Kick wysyła czat i zdarzenia na publiczny adres HTTPS, twój PC sam go nie ma – dlatego potrzebny jest tunel.',
    'Kick webhooky (príjem správ z Kicku)': 'Webhooki Kicka (odbieranie wiadomości z Kicka)',
    'Kontrola aktualizácií zlyhala.': 'Sprawdzanie aktualizacji nie powiodło się.',
    'Kto môže použiť': 'Kto może użyć',
    'Kľúčové slovo': 'Słowo kluczowe',
    'Len moderátori': 'Tylko moderatorzy',
    'Len pre subov/členov': 'Tylko dla subów/członków',
    'Live oznámenia zapnuté': 'Ogłoszenia live włączone',
    'Logy': 'Logi',
    'Loyalty zapnuté': 'Loyalty włączone',
    'Max. piesní na používateľa': 'Maks. piosenek na użytkownika',
    'Max. piesní vo fronte': 'Maks. piosenek w kolejce',
    'Max. stávka': 'Maks. zakład',
    'Max. stávka (body)': 'Maks. zakład (punkty)',
    'Meno / handle': 'Nazwa / handle',
    'Message Content Intent': 'Message Content Intent',
    'Min. stávka': 'Min. zakład',
    'Min. stávka (body)': 'Min. zakład (punkty)',
    'Minihry:': 'Minigry:',
    'Minimálne body (0 = bez podmienky)': 'Minimalne punkty (0 = bez warunku)',
    'Moderovanie': 'Moderowanie',
    'Moderácia zapnutá': 'Moderacja włączona',
    'Máš najnovšiu verziu': 'Masz najnowszą wersję',
    'N1GHT': 'N1GHT',
    'N1GHT Bot je zadarmo pre každého streamera. Tokeny a heslá ostávajú len na tvojom PC v súbore': 'N1GHT Bot jest za darmo dla każdego streamera. Tokeny i hasła zostają tylko na twoim PC w pliku',
    'Na tej istej stránke zapni': 'Na tej samej stronie włącz',
    'Najprv v Setupe vyplň Discord Application ID a ulož.': 'Najpierw w Setupie wypełnij Discord Application ID i zapisz.',
    'Najprv vlož cestu k starému priečinku.': 'Najpierw wpisz ścieżkę do starego folderu.',
    'Najprv vyplň ID kanála oznámení.': 'Najpierw wypełnij ID kanału ogłoszeń.',
    'Najvernejší diváci': 'Najwierniejsi widzowie',
    'Nastavenie Spotify': 'Ustawienia Spotify',
    'Nastaviť / zmeniť heslo': 'Ustaw / zmień hasło',
    'Načítavam adresu tunela…': 'Wczytuję adres tunelu…',
    'Načítavam servery…': 'Wczytuję serwery…',
    'Načítavam…': 'Wczytuję…',
    'Načítať servery a kanály': 'Wczytaj serwery i kanały',
    'Nepodarilo sa uložiť': 'Nie udało się zapisać',
    'Nepodarilo sa začať pripojenie.': 'Nie udało się rozpocząć połączenia.',
    'Neskôr': 'Później',
    'New Application': 'New Application',
    'Nižšie klikni': 'Poniżej kliknij',
    'Nižšie v Setupe vyplň ID zo svojich developer aplikácií a pripoj vlastné účty. Odporúčame samostatný bot účet a dať mu v kanáli moderátora.': 'Poniżej w Setupie wypełnij ID ze swoich aplikacji deweloperskich i połącz własne konta. Polecamy osobne konto bota i nadanie mu moderatora na kanale.',
    'Notifikácie': 'Powiadomienia',
    'Nové heslo (aspoň 8 znakov)': 'Nowe hasło (co najmniej 8 znaków)',
    'Nové heslo ešte raz': 'Nowe hasło jeszcze raz',
    'Now playing pre OBS – Browser Source': 'Now playing do OBS – Browser Source',
    'Nákupy': 'Zakupy',
    'Návod krok za krokom:': 'Instrukcja krok po kroku:',
    'OAuth consent screen': 'OAuth consent screen',
    'Odhlásiť sa': 'Wyloguj się',
    'Odporúčaný ngrok (pevná adresa):': 'Polecany ngrok (stały adres):',
    'Otvoriť widget': 'Otwórz widżet',
    'Pingnúť rolu pri live': 'Pinguj rolę przy live',
    'Platforma': 'Platforma',
    'Platforma musí byť': 'Platforma musi być',
    'Popisok': 'Etykieta',
    'Posielať aj na Discord (webhook z env)': 'Wysyłaj także na Discord (webhook z env)',
    'Posielať odkaz na klip aj na Discord webhook (treba zapnúť aj v Notifikáciách)': 'Wysyłaj link do klipu także na webhook Discorda (trzeba włączyć także w Powiadomieniach)',
    'Posielať varovnú správu do chatu': 'Wysyłaj wiadomość ostrzegawczą na czat',
    'Poslať testovaciu správu do kanála oznámení': 'Wyślij wiadomość testową do kanału ogłoszeń',
    'Posledné:': 'Ostatnie:',
    'Potvrdzovať prihlásenie v chate': 'Potwierdzaj zgłoszenia na czacie',
    'Povolené domény (oddeľ čiarkou)': 'Dozwolone domeny (oddziel przecinkiem)',
    'Pozvať bota na server': 'Zaproś bota na serwer',
    'Pre Twitch webhooky a mobilné ovládanie si vytvor vlastnú ngrok statickú doménu a vyplň ju v Setupe.': 'Do webhooków Twitcha i sterowania mobilnego utwórz własną statyczną domenę ngrok i wypełnij ją w Setupie.',
    'Prefix príkazov': 'Prefiks komend',
    'Prehľad': 'Przegląd',
    'Prelosovať': 'Losuj ponownie',
    'Pridať do titulkov': 'Dodaj do napisów',
    'Pridať ručne (donate a pod.) – meno': 'Dodaj ręcznie (donate itp.) – nazwa',
    'Priečinok:': 'Folder:',
    'Pripojiť Kick': 'Połącz Kick',
    'Pripojiť Twitch': 'Połącz Twitch',
    'Pripojiť YouTube': 'Połącz YouTube',
    'Progres bar do OBS. Pridaj Browser Source': 'Pasek postępu do OBS. Dodaj Browser Source',
    'Príkazy': 'Komendy',
    'Príkazy zapnuté (!ping, !help + vlastné príkazy)': 'Komendy włączone (!ping, !help + własne komendy)',
    'Príkazy, časované správy a texty si uprav v dashboarde podľa seba. Ak prechádzaš zo starého priečinka bota, použi import nastavení nižšie.': 'Komendy, wiadomości czasowe i teksty dostosuj w dashboardzie według siebie. Jeśli przechodzisz ze starego folderu bota, użyj importu ustawień poniżej.',
    'Raid shoutout zapnutý': 'Raid shoutout włączony',
    'Reset Token': 'Reset Token',
    'Reset zoznamu': 'Resetuj listę',
    'Reštartujem appku…': 'Restartuję aplikację…',
    'Rovnaká šanca pre všetkých': 'Równa szansa dla wszystkich',
    'Rozumiem': 'Rozumiem',
    'Ručný aktuálny počet (záloha)': 'Ręczna aktualna liczba (kopia zapasowa)',
    'Server Members Intent': 'Server Members Intent',
    'Servery načítané, vyber kanály tlačidlami.': 'Serwery wczytane, wybierz kanały przyciskami.',
    'Setup': 'Setup',
    'Setup / Pripojenie': 'Setup / Połączenie',
    'Skontrolovať aktualizácie': 'Sprawdź aktualizacje',
    'Song request': 'Song request',
    'Spam: max. opakovaní': 'Spam: maks. powtórzeń',
    'Spam: okno (sekundy)': 'Spam: okno (sekundy)',
    'Spustiť': 'Uruchom',
    'Spustiť N1GHT Bot automaticky po prihlásení do Windows': 'Uruchamiaj N1GHT Bot automatycznie po zalogowaniu do Windows',
    '⚙️ Nastavenia aplikácie': '⚙️ Ustawienia aplikacji',
    'Upozornenia na aktualizáciu (banner, keď je novšia verzia)': 'Powiadomienia o aktualizacji (baner, gdy jest nowsza wersja)',
    'Pri zavretí okna (X) nechať appku bežať na pozadí v tray': 'Przy zamykaniu okna (X) zostaw aplikację działającą w tle w zasobniku',
    'Nastavenia aplikácie uložené.': 'Ustawienia aplikacji zapisane.',
    'Spustiť giveaway': 'Uruchom giveaway',
    'Spustiť tunel': 'Uruchom tunel',
    'Spustiť tunel automaticky po štarte bota': 'Uruchamiaj tunel automatycznie po starcie bota',
    'Spúšťať Spotify widget spolu s botom': 'Uruchamiaj widżet Spotify razem z botem',
    'Stav platforiem': 'Stan platform',
    'Stav tunela:': 'Stan tunelu:',
    'Stav:': 'Stan:',
    'Sub': 'Sub',
    'Sub a jeho tier sa pozná z odznaku v chate; pri účastníkovi nižšie vieš tier nastaviť aj ručne (—/T1/T2/T3) a suba prepnúť ⭐. Pri šanciach podľa tieru majú subovia v battle animácii zlaté brnenie a viac životov podľa váhy tieru, pri rovnakej šanci vyzerajú všetci rovnako. Nastavenie šancí sa ukladá a pri ďalšom otvorení dashboardu sa obnoví.': 'Suba i jego tier rozpoznaje się po odznace na czacie; przy uczestniku poniżej możesz tier ustawić także ręcznie (—/T1/T2/T3), a suba przełączyć ⭐. Przy szansach według tieru subowie mają w animacji walki złotą zbroję i więcej zdrowia według wagi tieru, przy równej szansie wszyscy wyglądają tak samo. Ustawienie szans zapisuje się i przy kolejnym otwarciu dashboardu zostanie przywrócone.',
    'Subovia/členovia + moderátori': 'Subowie/członkowie + moderatorzy',
    'Súčasné heslo (len pri zmene z mobilu)': 'Obecne hasło (tylko przy zmianie z telefonu)',
    'Sťahujem aktualizáciu…': 'Pobieram aktualizację…',
    'Test user': 'Test user',
    'Text ({channel}, {platform}, {url}, {title})': 'Tekst ({channel}, {platform}, {url}, {title})',
    'Text ({user} = follower, {url} = odkaz na jeho kanál)': 'Tekst ({user} = follower, {url} = link do jego kanału)',
    'Text ({user} = označenie člena)': 'Tekst ({user} = oznaczenie członka)',
    'Text shoutoutu ({user} = raider, {viewers} = počet divákov, {url} = odkaz na jeho kanál)': 'Tekst shoutoutu ({user} = raider, {viewers} = liczba widzów, {url} = link do jego kanału)',
    'Text správy': 'Tekst wiadomości',
    'Text uvítania ({user} = meno diváka)': 'Tekst powitania ({user} = nazwa widza)',
    'Tier 1': 'Tier 1',
    'Tier 2': 'Tier 2',
    'Tier 3': 'Tier 3',
    'Timeout (sekundy)': 'Timeout (sekundy)',
    'Trvanie prihlasovania (minúty, 0 = bez limitu)': 'Czas zapisów (minuty, 0 = bez limitu)',
    'Tu zapni modul, klikni': 'Tutaj włącz moduł, kliknij',
    'Twitch': 'Twitch',
    'Twitch:': 'Twitch:',
    'Ukladám Setup a spúšťam tunel…': 'Zapisuję Setup i uruchamiam tunel…',
    'Ukončiť': 'Zakończ',
    'Uložené': 'Zapisane',
    'Uložené lokálne ✅': 'Zapisane lokalnie ✅',
    'Uložené ✅': 'Zapisane ✅',
    'Uložiť Setup': 'Zapisz Setup',
    'Uložiť nastavenia': 'Zapisz ustawienia',
    'Uvítanie zapnuté': 'Powitanie włączone',
    'V kategórii': 'W kategorii',
    'Varovná správa ({user} = meno)': 'Wiadomość ostrzegawcza ({user} = nazwa)',
    'Vlastný Discord bot pre tvoj server: uvítanie nových členov, live oznámenia pre tvoje Kick/Twitch/YouTube kanály a príkazy (': 'Własny bot Discord dla twojego serwera: powitanie nowych członków, ogłoszenia live dla twoich kanałów Kick/Twitch/YouTube i komendy (',
    'Vymazať zoznam outro titulkov?': 'Usunąć listę napisów outro?',
    'Vyplň ID zo svojich developer aplikácií, ulož a klikni Pripojiť. Tokeny sa uložia len do súboru': 'Wypełnij ID ze swoich aplikacji deweloperskich, zapisz i kliknij Połącz. Tokeny zapiszą się tylko do pliku',
    'Váhy tierov suba (× šanca oproti ostatným)': 'Wagi tierów suba (× szansa wobec pozostałych)',
    'Výnimka pre subov/členov': 'Wyjątek dla subów/członków',
    'Vľavo': 'Po lewej',
    'Web application': 'Web application',
    'Widget do OBS, ktorý strieda tvoje siete s ikonami a': 'Widżet do OBS, który przełącza twoje sieci z ikonami i',
    'Widget zapnutý': 'Widżet włączony',
    'Widgety': 'Widżety',
    'Widgety sa vedia spúšťať': 'Widżety mogą się uruchamiać',
    'YouTube': 'YouTube',
    'YouTube (odberatelia)': 'YouTube (subskrybenci)',
    'YouTube Data API v3': 'YouTube Data API v3',
    'Zakázané slová (oddeľ čiarkou)': 'Zakazane słowa (oddziel przecinkiem)',
    'Zapnuté (!predpoved, !tip, !anketa, !hlas – spúšťa moderátor)': 'Włączone (!predpoved, !tip, !anketa, !hlas – uruchamia moderator)',
    'Zapnuté (!sr, !fronta, !skip pre moderátorov)': 'Włączone (!sr, !fronta, !skip dla moderatorów)',
    'Zapnúť zvuky (meče, dav, fanfáry)': 'Włącz dźwięki (miecze, tłum, fanfary)',
    'Zaregistrovať webhooky': 'Zarejestruj webhooki',
    'Zastaviť': 'Zatrzymaj',
    'Zatiaľ nikto.': 'Na razie nikt.',
    'Zatiaľ žiadne novinky.': 'Na razie brak nowości.',
    'Zatiaľ žiadne nákupy.': 'Na razie brak zakupów.',
    'Zatiaľ žiadne zaznamenané udalosti.': 'Na razie brak zapisanych zdarzeń.',
    'Zatiaľ žiadny víťaz – čaká sa na losovanie.': 'Na razie brak zwycięzcy – czeka się na losowanie.',
    'Zavrieť': 'Zamknij',
    'Zvuk battle animácie': 'Dźwięk animacji walki',
    'Zvukové alerty zapnuté': 'Alerty dźwiękowe włączone',
    'a': 'i',
    'a klikni': 'i kliknij',
    'a nič netreba znova nastavovať. Ak widget už beží, bot druhú kópiu nespustí.': 'i nic nie trzeba ustawiać ponownie. Jeśli widżet już działa, bot nie uruchomi drugiej kopii.',
    'a pri jeho vypnutí sa ukončia spolu s ním. Každý widget zostáva samostatný vo vlastnom priečinku – funguje aj bez bota cez jeho': 'a przy jego wyłączeniu zakończą się razem z nim. Każdy widżet zostaje samodzielny we własnym folderze – działa także bez bota przez jego',
    'a token skopíruj.': 'i skopiuj token.',
    'beží': 'działa',
    'beží (mimo bota)': 'działa (poza botem)',
    'cez oficiálne API, po aktualizácii treba v Setupe znova kliknúť': 'przez oficjalne API, po aktualizacji trzeba w Setupie ponownie kliknąć',
    'console.cloud.google.com': 'console.cloud.google.com',
    'discord.com/developers/applications': 'discord.com/developers/applications',
    'donate': 'donate',
    'follow': 'follow',
    'gift sub': 'gift sub',
    'http://127.0.0.1:8765/follower-goal': 'http://127.0.0.1:8765/follower-goal',
    'http://127.0.0.1:8765/giveaway-battle': 'http://127.0.0.1:8765/giveaway-battle',
    'http://127.0.0.1:8765/giveaway-battle?demo=12': 'http://127.0.0.1:8765/giveaway-battle?demo=12',
    'http://127.0.0.1:8765/oauth/kick': 'http://127.0.0.1:8765/oauth/kick',
    'http://127.0.0.1:8765/oauth/youtube': 'http://127.0.0.1:8765/oauth/youtube',
    'http://127.0.0.1:8765/outro': 'http://127.0.0.1:8765/outro',
    'http://127.0.0.1:8765/outro?demo=1': 'http://127.0.0.1:8765/outro?demo=1',
    'http://127.0.0.1:8765/socials': 'http://127.0.0.1:8765/socials',
    'http://127.0.0.1:8765/sound-alerts': 'http://127.0.0.1:8765/sound-alerts',
    'http://127.0.0.1:8888/': 'http://127.0.0.1:8888/',
    'https://tvoja-domena/oauth/twitch': 'https://twoja-domena/oauth/twitch',
    'https://tvoja-domena/webhook/kick': 'https://twoja-domena/webhook/kick',
    'kick zaškrtnutý': 'kick zaznaczony',
    'kick: zapnutý · pripravený': 'kick: włączony · gotowy',
    'len raz. Potom klikni': 'tylko raz. Potem kliknij',
    'mazanie a dočasný ban v live chate dovoľuje len moderátorovi chatu – ak bot moderátor nie je, správa ostane a v Logoch uvidíš, že zmazanie zlyhalo. Moderátori a majiteľ kanála majú výnimku vždy.': 'usuwanie i tymczasowy ban na czacie na żywo pozwala tylko moderatorowi czatu – jeśli bot nie jest moderatorem, wiadomość zostanie, a w Logach zobaczysz, że usuwanie się nie powiodło. Moderatorzy i właściciel kanału mają zawsze wyjątek.',
    'mobilom načítaj QR kód,': 'telefonem zeskanuj kod QR,',
    'napr. 10 €': 'np. 10 €',
    'napr. AnonymnyHrdina': 'np. AnonimowyBohater',
    'napr. C:\\Users\\...\\spotify-widget': 'np. C:\\Users\\...\\spotify-widget',
    'napr. Steam kľúč / 10 €': 'np. klucz Steam / 10 €',
    'nastav si heslo (karta 🔐 pod týmto),': 'ustaw sobie hasło (karta 🔐 poniżej),',
    'nebeží': 'nie działa',
    'nenájdený': 'nie znaleziono',
    'nepripojený': 'niepołączony',
    'ngrok authtoken': 'ngrok authtoken',
    'ngrok statickú doménu': 'statyczną domenę ngrok',
    'nižšie. Postup:': 'poniżej. Procedura:',
    'oficiálne clip API pre botov nemajú – bot to v chate zrozumiteľne povie a klip sa robí tlačidlom na stránke.': 'nie mają oficjalnego API klipów dla botów – bot powie to zrozumiale na czacie, a klip robi się przyciskiem na stronie.',
    'ovládanie pre Kick · Twitch · YouTube': 'sterowanie dla Kick · Twitch · YouTube',
    'poďakovanie': 'podziękowanie',
    'pridaj Browser Source': 'dodaj Browser Source',
    'prihlasovanie ešte ${Math.ceil(a.seconds_left/60)} min': 'zapisy jeszcze ${Math.ceil(a.seconds_left/60)} min',
    'prihlasovanie otvorené': 'zapisy otwarte',
    'prihlasovanie uzavreté': 'zapisy zamknięte',
    'prihlás sa a pridaj si stránku na plochu ako appku (Android Chrome: menu ⋮ → Pridať na plochu; iPhone Safari: Zdieľať → Pridať na plochu). Bot aj tunel musia na PC bežať.': 'zaloguj się i dodaj stronę na ekran główny jako aplikację (Android Chrome: menu ⋮ → Dodaj do ekranu głównego; iPhone Safari: Udostępnij → Dodaj do ekranu początkowego). Bot i tunel muszą działać na PC.',
    'pripojený': 'połączony',
    'rovnaká šanca pre všetkých': 'równa szansa dla wszystkich',
    'si nastav vlastný socials handle a v Setupe heslo dashboardu pre mobil.': 'ustaw własny handle socials i w Setupie hasło dashboardu na telefon.',
    'sounds': 'sounds',
    'start-windows.bat': 'start-windows.bat',
    'sub': 'sub',
    'subovia majú ${fmtWeight(a.sub_weight)}× väčšiu šancu': 'subowie mają ${fmtWeight(a.sub_weight)}× większą szansę',
    'svojich': 'swoich',
    'sám': 'sam',
    'v mobile sa prihlásiš heslom': 'na telefonie zalogujesz się hasłem',
    'vedia správu zmazať aj dať timeout, bot musí byť moderátor kanála.': 'mogą usuwać wiadomość i dawać timeout, bot musi być moderatorem kanału.',
    'vedľa aplikácie a samy sa obnovujú. Nikdy ich neposielaj do chatu.': 'obok aplikacji i same się odświeżają. Nigdy nie wysyłaj ich na czat.',
    'vedľa aplikácie, nikam sa neposielajú.': 'obok aplikacji, nigdzie się nie wysyłają.',
    'vedľa appky, názov súboru bez prípony je názov zvuku. Zoznam pre divákov:': 'folder obok aplikacji, nazwa pliku bez rozszerzenia jest nazwą dźwięku. Lista dla widzów:',
    'vedľa appky.': 'obok aplikacji.',
    'vlož': 'wpisz',
    'vlož presne': 'wpisz dokładnie',
    'vyplň názvy': 'wypełnij nazwy',
    'vytvorí klip a pošle odkaz do chatu.': 'utworzy klip i wyśle link na czat.',
    'vyššie vyplň': 'powyżej wypełnij',
    'zatiaľ nikto': 'na razie nikt',
    'zaškrtnutá': 'zaznaczona',
    'zároveň s botom': 'razem z botem',
    'Úrovne (jeden riadok: Názov = body)': 'Poziomy (jeden wiersz: Nazwa = punkty)',
    'Účastníci (${entrants.length}) – ⭐ prepne suba,': 'Uczestnicy (${entrants.length}) – ⭐ przełączy suba,',
    'Časované správy': 'Wiadomości czasowe',
    'Šance podľa tieru suba': 'Szanse według tieru suba',
    'Šance pri losovaní': 'Szanse przy losowaniu',
    'Štartovné body': 'Punkty startowe',
    'šance podľa tieru suba (T1': 'szanse według tieru suba (T1',
    'Žiadna giveaway nebeží.': 'Żaden giveaway nie trwa.',
    'Žiadny server – skontroluj token a či je bot pozvaný na server.': 'Brak serwera – sprawdź token i czy bot jest zaproszony na serwer.',
    '– bez toho bot príkazy ignoruje (registrácia webhookov ho zapne automaticky). V kategórii 📊 Prehľad (Stav platforiem) musí svietiť': '– bez tego bot ignoruje komendy (rejestracja webhooków włączy go automatycznie). W kategorii 📊 Przegląd (Stan platform) musi świecić',
    '– keď appku zavrieš, Discord bot bude offline. Token ostáva len lokálne v': '– gdy zamkniesz aplikację, bot Discord będzie offline. Token zostaje tylko lokalnie w',
    '•••••• (prázdne = ponechať)': '•••••• (puste = zostawić)',
    '…': '…',
    '→': '→',
    '→ External, vyplň názov a svoj e-mail, seba pridaj ako': '→ External, wypełnij nazwę i swój e-mail, siebie dodaj jako',
    '→ typ': '→ typ',
    '→ vytvor projekt. 2.': '→ utwórz projekt. 2.',
    '→ zapni': '→ włącz',
    '⏰': '⏰',
    '⏰ Časované správy': '⏰ Wiadomości czasowe',
    '▶️ Otestovať zvuk fanfara': '▶️ Przetestuj dźwięk fanfara',
    '⚔️': '⚔️',
    '⚔️ Aréna battle animácie': '⚔️ Arena animacji walki',
    '⚔️ Battle prelosovať': '⚔️ Losuj walkę ponownie',
    '⚔️ Spustiť battle animáciu': '⚔️ Uruchom animację walki',
    '⚠️ Heslo ešte nie je nastavené – najprv si ho nastav v karte 🔐 nižšie, inak sa z mobilu neprihlásiš.': '⚠️ Hasło nie jest jeszcze ustawione – najpierw ustaw je w karcie 🔐 poniżej, inaczej nie zalogujesz się z telefonu.',
    '⚡ Rýchle akcie': '⚡ Szybkie akcje',
    '✅ Heslo je nastavené – mobilom načítaj QR kód a prihlás sa.': '✅ Hasło jest ustawione – telefonem zeskanuj kod QR i zaloguj się.',
    '✕': '✕',
    '❄️ Zimná (sneh)': '❄️ Zimowa (śnieg)',
    '⭐ Loyalty úrovne': '⭐ Poziomy loyalty',
    '🆕 Novinky': '🆕 Nowości',
    '🌋 Lávová (žeravé pukliny)': '🌋 Lawowa (żarzące się pęknięcia)',
    '🌐 Platformy': '🌐 Platformy',
    '🌙 Nočná (mesiac, fakle)': '🌙 Nocna (księżyc, pochodnie)',
    '🎁': '🎁',
    '🎁 Giveaway': '🎁 Giveaway',
    '🎉 Čo je nové': '🎉 Co nowego',
    '🎉 Čo je nové vo verzii': '🎉 Co nowego w wersji',
    '🎬 Clip príkaz': '🎬 Komenda clip',
    '🎬 Outro titulky': '🎬 Napisy outro',
    '🎬 Prehrať outro': '🎬 Odtwórz outro',
    '🎮': '🎮',
    '🎮 Hry o body': '🎮 Gry o punkty',
    '🎮 Príkazy': '🎮 Komendy',
    '🎯 Cieľ followerov': '🎯 Cel followerów',
    '🎵': '🎵',
    '🎵 Song request': '🎵 Song request',
    '🎵 Spotify widget': '🎵 Widżet Spotify',
    '🏆 Losovať výhercu': '🏆 Losuj zwycięzcę',
    '🏆 Panel víťaza': '🏆 Panel zwycięzcy',
    '🏆 Víťaz giveaway': '🏆 Zwycięzca giveaway',
    '🏟️ Gladiátorská (piesok, západ slnka)': '🏟️ Gladiatorska (piasek, zachód słońca)',
    '👋 Prvé spustenie – nastavenie krok za krokom': '👋 Pierwsze uruchomienie – ustawienie krok po kroku',
    '👋 Uvítanie nových divákov': '👋 Powitanie nowych widzów',
    '👋 Uvítanie nových členov': '👋 Powitanie nowych członków',
    '💜 Shoutout pri followe': '💜 Shoutout przy follow',
    '💬': '💬',
    '💬 Discord modul': '💬 Moduł Discord',
    '💬 Príkazy': '💬 Komendy',
    '📊': '📊',
    '📊 Prehľad': '📊 Przegląd',
    '📊 Stav platforiem': '📊 Stan platform',
    '📋': '📋',
    '📋 Logy': '📋 Logi',
    '📜 Zobraziť patch notes': '📜 Pokaż patch notes',
    '📥 Import nastavení zo starého priečinka': '📥 Import ustawień ze starego folderu',
    '📱 Mobil / Setup': '📱 Telefon / Setup',
    '📱 Ovládanie z mobilu': '📱 Sterowanie z telefonu',
    '📲 Pridať na plochu ako appku': '📲 Dodaj na ekran główny jako aplikację',
    '🔄 Dostupná aktualizácia': '🔄 Dostępna aktualizacja',
    '🔊 Zvukové alerty za body': '🔊 Alerty dźwiękowe za punkty',
    '🔌': '🔌',
    '🔌 Setup – pripojenie platforiem': '🔌 Setup – łączenie platform',
    '🔐 Heslo dashboardu (pre mobil)': '🔐 Hasło dashboardu (na telefon)',
    '🔔': '🔔',
    '🔔 Kick notifikácie': '🔔 Powiadomienia Kicka',
    '🔗 Socials rotátor': '🔗 Rotator socials',
    '🔮 Predpovede a ankety': '🔮 Przewidywania i ankiety',
    '🔴 Live oznámenia': '🔴 Ogłoszenia live',
    '🖥️ Aplikácia': '🖥️ Aplikacja',
    '🚨 Shoutout pri raide': '🚨 Shoutout przy raidzie',
    '🛒 Obchod za body': '🛒 Sklep za punkty',
    '🛡️': '🛡️',
    '🛡️ Moderácia': '🛡️ Moderacja',
    '🧩': '🧩',
    '🧩 Widgety': '🧩 Widżety',
    'N1GHT Bot – ovládanie': 'N1GHT Bot – sterowanie',
    'ovládanie': 'sterowanie',
    'Kanál': 'Kanał',
    'Príkaz (bez !)': 'Komenda (bez !)',
    'Odpoveď': 'Odpowiedź',
    'Zapnutý': 'Włączony',
    'Zmazať': 'Usuń',
    'Názov': 'Nazwa',
    'Správa': 'Wiadomość',
    'Text odpovede': 'Tekst odpowiedzi',
    'novy': 'nowy',
    'novy-casovac': 'novy-casovac',
    'Vitaj v N1GHT komunite, @{user}! 🌙': 'Witaj w społeczności N1GHT, @{user}! 🌙',
    'Vitaj na serveri, {user}! 🌙': 'Witaj na serwerze, {user}! 🌙',
    'Uložené {time}': 'Zapisane {time}',
    'zapnutý': 'włączony',
    'vypnutý': 'wyłączony',
    'pripravený': 'gotowy',
    'online': 'online',
    'offline': 'offline',
    '⚠️ {platform} je pripojený, ale': '⚠️ {platform} jest połączony, ale',
    '– bot jeho príkazy ignoruje. Zaškrtni ho v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '– bot ignoruje jego komendy. Zaznacz go w kategorii 📊 Przegląd (sekcja Platformy) i kliknij Zapisz ustawienia.',
    '⚠️ {platform} je pripojený, ale vypnutý – bot jeho príkazy ignoruje. Zaškrtni ho v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '⚠️ {platform} jest połączony, ale wyłączony – bot ignoruje jego komendy. Zaznacz go w kategorii 📊 Przegląd (sekcja Platformy) i kliknij Zapisz ustawienia.',
    'Verzia bota:': 'Wersja bota:',
    'Verzia bota: {version}': 'Wersja bota: {version}',
    'beží na {url}': 'działa pod {url}',
    'nebeží – {error}': 'nie działa – {error}',
    'Fronta: {queue}': 'Kolejka: {queue}',
    'Zatiaľ žiadne logy.': 'Na razie brak logów.',
    '{price} bodov': '{price} punktów',
    'bodov': 'punktów',
    'vybavené': 'załatwione',
    'Označiť ako vybavené': 'Oznacz jako załatwione',
    'Importujem…': 'Importuję…',
    'Import zlyhal.': 'Import nie powiódł się.',
    'Máš najnovšiu verziu {version}.': 'Masz najnowszą wersję {version}.',
    'Je dostupná nová verzia': 'Dostępna jest nowa wersja',
    'vyplnené': 'wypełnione',
    'Kick Client ID': 'Kick Client ID',
    'Kick Client Secret': 'Kick Client Secret',
    'Verejná HTTPS URL pre webhooky (tunel)': 'Publiczny adres URL HTTPS do webhooków (tunel)',
    'ngrok statická doména (napr. nieco.ngrok-free.app)': 'statyczna domena ngrok (np. cos.ngrok-free.app)',
    'Twitch Client ID': 'Twitch Client ID',
    'Twitch Client Secret': 'Twitch Client Secret',
    'Twitch ID tvojho kanála (doplní sa samo)': 'Twitch ID twojego kanału (uzupełni się samo)',
    'YouTube (Google) Client ID': 'YouTube (Google) Client ID',
    'YouTube (Google) Client Secret': 'YouTube (Google) Client Secret',
    'Discord webhook URL (clip/oznámenia)': 'Discord webhook URL (klipy/ogłoszenia)',
    'Discord Application ID (pre invite link)': 'Discord Application ID (do linku zaproszenia)',
    'Discord bot token (modul, len lokálne)': 'Token bota Discord (moduł, tylko lokalnie)',
    'Redirect URI nižšie idú cez pevnú verejnú (ngrok) adresu. Pred kliknutím na Pripojiť musí bežať tunel (Spustiť tunel nižšie).': 'Poniższe Redirect URI idą przez stały publiczny adres (ngrok). Przed kliknięciem Połącz tunel musi działać (Uruchom tunel poniżej).',
    'Redirect URI nižšie sú lokálne. Pre Twitch (vyžaduje HTTPS) najprv vyššie vyplň ngrok statickú doménu a authtoken, ulož Setup a spusti tunel – adresa sa potom zmení na verejnú.': 'Poniższe Redirect URI są lokalne. Dla Twitcha (wymaga HTTPS) najpierw powyżej wypełnij statyczną domenę ngrok i authtoken, zapisz Setup i uruchom tunel – adres zmieni się wtedy na publiczny.',
    'Priečinok: {path}': 'Folder: {path}',
    '{count} meno': '{count} nazwa',
    '{count} mien': '{count} nazw',
    'meno': 'nazwa',
    'mien': 'nazw',
    'Posledné: {items}': 'Ostatnie: {items}',
    'resub': 'resub',
    'kľúčové slovo': 'słowo kluczowe',
    '· kľúčové slovo': '· słowo kluczowe',
    'prihlasovanie ešte {minutes} min': 'zapisy jeszcze {minutes} min',
    'subovia majú {weight}× väčšiu šancu': 'subowie mają {weight}× większą szansę',
    'šance podľa tieru suba (T1 {tier1}× · T2 {tier2}× · T3 {tier3}×)': 'szanse według tieru suba (T1 {tier1}× · T2 {tier2}× · T3 {tier3}×)',
    'Účastníci ({count}) – ⭐ prepne suba, tier nastavíš výberom —/T1/T2/T3:': 'Uczestnicy ({count}) – ⭐ przełączy suba, tier ustawisz wyborem —/T1/T2/T3:',
    'tier nastavíš výberom —/T1/T2/T3:': 'tier ustawisz wyborem —/T1/T2/T3:',
    'Prepnúť suba': 'Przełącz suba',
    'Nastaviť tier účastníka': 'Ustaw tier uczestnika',
    '— bez tieru': '— bez tieru',
    'váha': 'waga',
    '· váha': '· waga',
    'cena:': 'nagroda:',
    '· cena:': '· nagroda:',
    'Správy víťaza z chatu (najnovšie dole):': 'Wiadomości zwycięzcy z czatu (najnowsze na dole):',
    'Víťaz zatiaľ do chatu nič nenapísal.': 'Zwycięzca na razie nic nie napisał na czacie.',
    'História výhercov:': 'Historia zwycięzców:',
    'prelosované': 'losowano ponownie',
    '· prelosované': '· losowano ponownie',
    'QR kód na otvorenie dashboardu v mobile': 'Kod QR do otwarcia dashboardu na telefonie',
    'Adresa pre mobil:': 'Adres na telefon:',
    'Adresa pre mobil: {url}': 'Adres na telefon: {url}',
    '⚠️ Tunelová adresa zatiaľ nie je nastavená – vyššie vyplň ngrok statickú doménu a authtoken, ulož Setup a klikni Spustiť tunel.': '⚠️ Adres tunelu nie jest jeszcze ustawiony – powyżej wypełnij statyczną domenę ngrok i authtoken, zapisz Setup i kliknij Uruchom tunel.',
    'Dostupné zvuky: {sounds}': 'Dostępne dźwięki: {sounds}',
    'vlastný súbor': 'własny plik',
    ', vlastný súbor': ', własny plik',
    '({price} b.)': '({price} pkt)',
    '({price} b., vlastný súbor)': '({price} pkt, własny plik)',
    'použiť pre oznámenia': 'użyj do ogłoszeń',
    'použiť pre uvítanie': 'użyj do powitania',
    'Verzia {version}': 'Wersja {version}',
    '📜 Patch notes': '📜 Patch notes',
    '🎉 Čo je nové vo verzii {version}': '🎉 Co nowego w wersji {version}',
    'Jazyk': 'Język',
    'Jazyk aplikácie': 'Język aplikacji',
    'Jazyk dashboardu': 'Język dashboardu',
    'Jazyk bota': 'Język bota',
    'Jazyk správ bota': 'Język wiadomości bota',
    'Rovnaký ako jazyk appky': 'Taki sam jak język aplikacji',
    'Slovenčina': 'Slovenčina',
    'English': 'English',
    '🌐 Jazyk': '🌐 Język',
    'Jazyk aplikácie prepne celý dashboard. Jazyk správ bota určuje, v akom jazyku bot odpovedá v chate; tvoje vlastné texty sa nemenia.': 'Język aplikacji przełączy cały dashboard. Język wiadomości bota określa, w jakim języku bot odpowiada na czacie; twoje własne teksty się nie zmieniają.',
    'Jazyk správ bota do chatu': 'Język wiadomości bota na czacie',
    'Rovnaký ako jazyk aplikácie': 'Taki sam jak język aplikacji',
    'Jazyk / Language': 'Język / Language',
    '🎨 Téma vzhľadu': '🎨 Motyw wyglądu',
    'Téma vzhľadu': 'Motyw wyglądu',
    'Vyber si vzhľad celého dashboardu. Voľba sa uloží a ostane aj po reštarte či aktualizácii.': 'Wybierz wygląd całego dashboardu. Wybór zapisze się i zostanie także po restarcie lub aktualizacji.',
    'Moderný tmavý': 'Nowoczesny ciemny',
    'Gaming neón': 'Gaming neon',
    'Čistý minimalistický': 'Czysty minimalistyczny',
    'Stream kokpit': 'Kokpit streama',
    'Tmavý dashboard v N1GHT farbách': 'Ciemny dashboard w kolorach N1GHT',
    'Tmavomodrý neónový gaming štýl': 'Ciemnoniebieski neonowy styl gamingowy',
    'Svetlý a vzdušný dizajn': 'Jasny i przestronny design',
    'Gradient sidebar a veľké karty': 'Gradientowy pasek boczny i duże karty',
    'Aktualizácia appky: pomocný skript teraz počká, kým sa stará appka úplne vypne, až potom nahradí súbor a novú verziu sám znova spustí.': 'Aktualizacja aplikacji: skrypt pomocniczy teraz poczeka, aż stara aplikacja całkowicie się wyłączy, dopiero potem zastąpi plik i sam ponownie uruchomi nową wersję.',
    'Témy vzhľadu dashboardu: Moderný tmavý, Gaming neón, Čistý minimalistický a Stream kokpit. Prepneš ich v hlavičke alebo v Setupe a voľba sa pamätá aj po aktualizácii.': 'Motywy wyglądu dashboardu: Nowoczesny ciemny, Gaming neon, Czysty minimalistyczny i Kokpit streama. Przełączysz je w nagłówku lub w Setupie, a wybór pamięta się także po aktualizacji.',
    '🌐': '🌐',
    '🎨': '🎨',
    '✨ Pridané': '✨ Dodane',
    '🛠️ Opravené': '🛠️ Poprawione',
    '🔄 Zmenené': '🔄 Zmienione',
    '🗑️ Odstránené': '🗑️ Usunięte',
    'Prepínanie jazyka: angličtina sa už naozaj prepne. Slovník prekladov chýbal v zabalenej appke, takže prepnutie do angličtiny nič nespravilo.': 'Przełączanie języka: angielski już naprawdę się przełączy. Słownika tłumaczeń brakowało w spakowanej aplikacji, więc przełączenie na angielski nic nie robiło.',
    'Aktualizácia appky: appka si už neponúka vlastnú verziu ako aktualizáciu donekonečna. Prechodové vydania 1.1.0 až 1.1.2 sa správne porovnávajú so sémantickými verziami a od tejto verzie idú aktualizácie normálne.': 'Aktualizacja aplikacji: aplikacja nie oferuje już własnej wersji jako aktualizacji w nieskończoność. Wydania przejściowe 1.1.0 do 1.1.2 poprawnie porównują się z wersjami semantycznymi i od tej wersji aktualizacje idą normalnie.',
    'Štart appky na Windowse: okno appky teraz beží oddelene od bota, takže ak sa okno nepodarí otvoriť, dashboard sa otvorí v prehliadači a bot zostáva bežať.': 'Start aplikacji na Windowsie: okno aplikacji działa teraz oddzielnie od bota, więc jeśli okna nie uda się otworzyć, dashboard otworzy się w przeglądarce, a bot dalej działa.',
    'Štart appky na Windowse: ak sa natívne okno zavrie hneď po štarte, dashboard sa otvorí v prehliadači a bot zostáva bežať, namiesto tichého vypnutia. Chyby pri štarte sa zapisujú do logu.': 'Start aplikacji na Windowsie: jeśli natywne okno zamknie się zaraz po starcie, dashboard otworzy się w przeglądarce, a bot dalej działa, zamiast cicho się wyłączyć. Błędy przy starcie zapisują się do logu.',
    'Nastavenia aplikácie v Setupe: upozornenia na aktualizáciu zapnúť/vypnúť, pri zavretí okna (X) nechať appku bežať na pozadí v tray a autostart po prihlásení do Windows a tlačidlo Skontrolovať aktualizácie na manuálnu kontrolu.': 'Ustawienia aplikacji w Setupie: powiadomienia o aktualizacji włączyć/wyłączyć, przy zamykaniu okna (X) zostawić aplikację działającą w tle w zasobniku, autostart po zalogowaniu do Windows i przycisk Sprawdź aktualizacje do ręcznej kontroli.',
    'Nové číslovanie verzií: táto verzia je 1.1.0, predchádzajúca vydaná appka je 1.0.0.': 'Nowa numeracja wersji: ta wersja to 1.1.0, poprzednia wydana aplikacja to 1.0.0.',
    'Ikona appky je naše N1GHT logo.': 'Ikoną aplikacji jest nasze logo N1GHT.',
    'Prepínanie jazyka slovenčina/angličtina: appka aj správy bota, prepínač v dashboarde a v Setupe.': 'Przełączanie języka słowacki/angielski: aplikacja i wiadomości bota, przełącznik w dashboardzie i w Setupie.',
    'Discord modul: vlastný Discord bot v appke (uvítanie členov, live oznámenia, !ping a vlastné príkazy), sprievodca v kategórii Discord. Predvolene je vypnutý.': 'Moduł Discord: własny bot Discord w aplikacji (powitanie członków, ogłoszenia live, !ping i własne komendy), przewodnik w kategorii Discord. Domyślnie jest wyłączony.',
    'Zvukové alerty za body: !zvuk <meno> a zoznam !zvuky, OBS widget /sound-alerts, vstavané aj vlastné zvuky z priečinka sounds.': 'Alerty dźwiękowe za punkty: !zvuk <nazwa> i lista !zvuky, widżet OBS /sound-alerts, wbudowane i własne dźwięki z folderu sounds.',
    'Príkaz !clip: na Twitchi vytvorí klip cez API a pošle odkaz do chatu (po aktualizácii treba v Setupe znova Pripojiť Twitch); na Kicku a YouTube bot zrozumiteľne povie, že clip API pre botov nemajú.': 'Komenda !clip: na Twitchu utworzy klip przez API i wyśle link na czat (po aktualizacji trzeba w Setupie ponownie Połączyć Twitch); na Kicku i YouTube bot zrozumiale powie, że nie mają API klipów dla botów.',
    'Cieľ followerov: OBS widget /follower-goal s progresom, počet z API platformy alebo ručne z dashboardu.': 'Cel followerów: widżet OBS /follower-goal z postępem, liczba z API platformy lub ręcznie z dashboardu.',
    'Automatický shoutout pri followe s odkazom na kanál a ochranou proti spamu.': 'Automatyczny shoutout przy follow z linkiem do kanału i ochroną przed spamem.',
    'Loyalty úrovne: body za aktivitu v chate, príkaz !uroven a prehľad najvernejších divákov v dashboarde.': 'Poziomy loyalty: punkty za aktywność na czacie, komenda !uroven i przegląd najwierniejszych widzów w dashboardzie.',
    'Okno „Čo je nové“ po aktualizácii: po prvom spustení novej verzie ukáže, čo bolo pridané, opravené, zmenené alebo odstránené. Neskôr ho otvoríš v Prehľade v karte Novinky.': 'Okno „Co nowego” po aktualizacji: po pierwszym uruchomieniu nowej wersji pokaże, co dodano, poprawiono, zmieniono lub usunięto. Później otworzysz je w Przeglądzie w karcie Nowości.',
    'YouTube: nový člen a Super Chat sa ohlásia v chate.': 'YouTube: nowy członek i Super Chat ogłoszą się na czacie.',
    'Moderovanie: timeout už posiela správne ID používateľa na všetkých platformách.': 'Moderowanie: timeout wysyła już poprawne ID użytkownika na wszystkich platformach.',
    'YouTube live chat: bot ignoruje vlastné správy a históriu chatu po pripojení, príkazy sa nevykonajú spätne.': 'Czat na żywo YouTube: bot ignoruje własne wiadomości i historię czatu po połączeniu, komendy nie wykonają się wstecznie.',
    'YouTube: podrobný Google Cloud sprievodca priamo v Setupe.': 'YouTube: szczegółowy przewodnik Google Cloud bezpośrednio w Setupie.',
    'Moderovanie: v dashboarde sa dajú nastaviť povolené domény, CAPS a spam prahy, výnimka pre subov/členov a varovná správa.': 'Moderowanie: w dashboardzie można ustawić dozwolone domeny, progi CAPS i spamu, wyjątek dla subów/członków i wiadomość ostrzegawczą.',
    'Plnohodnotná Windows aplikácia N1GHT-Bot.exe s vlastným oknom.': 'Pełnoprawna aplikacja Windows N1GHT-Bot.exe z własnym oknem.',
    'Aktualizácie cez GitHub: banner „Dostupná aktualizácia“, stiahnutie, overenie checksumu a reštart appky.': 'Aktualizacje przez GitHub: baner „Dostępna aktualizacja”, pobranie, weryfikacja sumy kontrolnej i restart aplikacji.',
    'Import nastavení zo starého priečinka v Setupe.': 'Import ustawień ze starego folderu w Setupie.',
    'Sprievodca „Prvé spustenie“ a autostart po prihlásení do Windowsu.': 'Przewodnik „Pierwsze uruchomienie” i autostart po zalogowaniu do Windows.',
    'Predvolené nastavenia sú neutrálne, appku môže používať každý streamer s vlastnými účtami.': 'Domyślne ustawienia są neutralne, aplikacji może używać każdy streamer z własnymi kontami.',
    'Minihry o body: !duel, !kviz a !loteria.': 'Minigry o punkty: !duel, !kviz i !loteria.',
    'Obchod za body: !obchod a !kupit, nákupy vidno v dashboarde.': 'Sklep za punkty: !obchod i !kupit, zakupy widać w dashboardzie.',
    'Príkaz !help so zoznamom príkazov pre divákov.': 'Komenda !help z listą komend dla widzów.',
    'Najprv nastav heslo': 'Najpierw ustaw hasło',
    'Ovládanie z mobilu ešte nie je zapnuté. Na počítači otvor dashboard, v kategórii 🔌 Setup / Pripojenie nájdi 📱 Ovládanie z mobilu a nastav si heslo. Potom načítaj QR kód znova a prihlás sa.': 'Sterowanie z telefonu nie jest jeszcze włączone. Na komputerze otwórz dashboard, w kategorii 🔌 Setup / Połączenie znajdź 📱 Sterowanie z telefonu i ustaw sobie hasło. Potem zeskanuj kod QR ponownie i zaloguj się.',
    'Vytvor si heslo': 'Utwórz sobie hasło',
    'Dashboard beží nonstop a je dostupný cez internet, preto potrebuje heslo. Zadaj jednorazový setup kód, ktorý ti dal Jozif, a zvol si vlastné heslo.': 'Dashboard działa nonstop i jest dostępny przez internet, dlatego potrzebuje hasła. Wpisz jednorazowy kod setupu, który dał ci Jozif, i wybierz własne hasło.',
    'Setup kód': 'Kod setupu',
    'Heslo ešte raz': 'Hasło jeszcze raz',
    'Nastaviť heslo a prihlásiť sa': 'Ustaw hasło i zaloguj się',
    'Prihlásenie': 'Logowanie',
    'Zadaj heslo dashboardu N1GHT Bot.': 'Wpisz hasło dashboardu N1GHT Bot.',
    'Heslo': 'Hasło',
    'Prihlásiť sa': 'Zaloguj się',
    'Nepodarilo sa.': 'Nie udało się.',
    'Server neodpovedá, skús znova.': 'Serwer nie odpowiada, spróbuj ponownie.',
    'Pripojené ✅': 'Połączono ✅',
    'Nepodarilo sa ❌': 'Nie udało się ❌',
    'Späť do aplikácie N1GHT Bot': 'Wróć do aplikacji N1GHT Bot',
    'Platforma vrátila chybu: {error}': 'Platforma zwróciła błąd: {error}',
    'chýba autorizačný kód': 'brak kodu autoryzacji',
    'Platforma vrátila chybu: chýba autorizačný kód': 'Platforma zwróciła błąd: brak kodu autoryzacji',
    'Prihlás sa prosím.': 'Zaloguj się proszę.',
    'Outro widget funguje len lokálne na tomto počítači.': 'Widżet outro działa tylko lokalnie na tym komputerze.',
    'Socials widget funguje len lokálne na tomto počítači.': 'Widżet socials działa tylko lokalnie na tym komputerze.',
    'Battle widget funguje len lokálne na tomto počítači.': 'Widżet battle działa tylko lokalnie na tym komputerze.',
    'Zvukové alerty fungujú len lokálne na tomto počítači.': 'Alerty dźwiękowe działają tylko lokalnie na tym komputerze.',
    'Len lokálne.': 'Tylko lokalnie.',
    'Zvuk sa nenašiel.': 'Nie znaleziono dźwięku.',
    'Follower widget funguje len lokálne na tomto počítači.': 'Widżet followerów działa tylko lokalnie na tym komputerze.',
    'Tunelová adresa nie je nastavená.': 'Adres tunelu nie jest ustawiony.',
    'Chýba bezpečnostná hlavička.': 'Brak nagłówka bezpieczeństwa.',
    'Toto sa dá nastaviť len lokálne na počítači.': 'To można ustawić tylko lokalnie na komputerze.',
    'Najprv klikni Spustiť tunel – OAuth redirect ide cez verejnú tunelovú adresu a bez bežiaceho tunela by sa pripojenie nemalo kam vrátiť.': 'Najpierw kliknij Uruchom tunel – przekierowanie OAuth idzie przez publiczny adres tunelu i bez działającego tunelu połączenie nie miałoby dokąd wrócić.',
    ' Platforma {platform} je zároveň zapnutá v kategórii 📊 Prehľad (sekcia Platformy).': ' Platforma {platform} jest jednocześnie włączona w kategorii 📊 Przegląd (sekcja Platformy).',
    ' Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': ' Platforma kick jest jednocześnie włączona w kategorii 📊 Przegląd (bez tego bot ignoruje komendy).',
    'Šance giveaway sa nepodarilo uložiť do configu: {error}': 'Nie udało się zapisać szans giveaway do configu: {error}',
    'Šance giveaway sa nepodarilo uložiť: {error}': 'Nie udało się zapisać szans giveaway: {error}',
    'Aréna battle animácie: 🏟️ Gladiátorská, zvuk zapnutý.': 'Arena animacji walki: 🏟️ Gladiatorska, dźwięk włączony.',
    'Aréna battle animácie: 🏟️ Gladiátorská, zvuk vypnutý.': 'Arena animacji walki: 🏟️ Gladiatorska, dźwięk wyłączony.',
    'Aréna battle animácie: 🌙 Nočná, zvuk zapnutý.': 'Arena animacji walki: 🌙 Nocna, dźwięk włączony.',
    'Aréna battle animácie: 🌙 Nočná, zvuk vypnutý.': 'Arena animacji walki: 🌙 Nocna, dźwięk wyłączony.',
    'Aréna battle animácie: ❄️ Zimná, zvuk zapnutý.': 'Arena animacji walki: ❄️ Zimowa, dźwięk włączony.',
    'Aréna battle animácie: ❄️ Zimná, zvuk vypnutý.': 'Arena animacji walki: ❄️ Zimowa, dźwięk wyłączony.',
    'Aréna battle animácie: 🌋 Lávová, zvuk zapnutý.': 'Arena animacji walki: 🌋 Lawowa, dźwięk włączony.',
    'Aréna battle animácie: 🌋 Lávová, zvuk vypnutý.': 'Arena animacji walki: 🌋 Lawowa, dźwięk wyłączony.',
    '🏟️ Gladiátorská': '🏟️ Gladiatorska',
    '🌙 Nočná': '🌙 Nocna',
    '❄️ Zimná': '❄️ Zimowa',
    '🌋 Lávová': '🌋 Lawowa',
    'Šance giveaway: rovnaká šanca pre všetkých.': 'Szanse giveaway: równa szansa dla wszystkich.',
    'Šance giveaway podľa tieru suba: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×.': 'Szanse giveaway według tieru suba: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×.',
    'Tier musí byť 0–3 (0 = bez tieru).': 'Tier musi być 0–3 (0 = bez tieru).',
    ' (Backend zatiaľ nepozná tiery, uložené len ako sub/nie sub.)': ' (Backend na razie nie zna tierów, zapisane tylko jako sub/nie sub.)',
    '{message} (Backend zatiaľ nepozná tiery, uložené len ako sub/nie sub.)': '{message} (Backend na razie nie zna tierów, zapisane tylko jako sub/nie sub.)',
    'Nastavenie tieru nie je dostupné.': 'Ustawienie tieru nie jest dostępne.',
    'Neznáma akcia.': 'Nieznana akcja.',
    ' ⚠️ Pozor: žiadna platforma nie je zapnutá (kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu prihlásiť.': ' ⚠️ Uwaga: żadna platforma nie jest włączona (kategoria 📊 Przegląd, sekcja Platformy), widzowie na razie nie mogą się zgłosić.',
    '{message} ⚠️ Pozor: žiadna platforma nie je zapnutá (kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu prihlásiť.': '{message} ⚠️ Uwaga: żadna platforma nie jest włączona (kategoria 📊 Przegląd, sekcja Platformy), widzowie na razie nie mogą się zgłosić.',
    'Battle animácia spustená ({seconds} s), výherca @{winner} sa oznámi po nej.': 'Animacja walki uruchomiona ({seconds} s), zwycięzca @{winner} zostanie ogłoszony po niej.',
    'Nákup označený ako vybavený.': 'Zakup oznaczony jako załatwiony.',
    'Nákup sa nenašiel.': 'Nie znaleziono zakupu.',
    '🌙 Test z N1GHT Bot appky – Discord modul funguje!': '🌙 Test z aplikacji N1GHT Bot – moduł Discord działa!',
    'Testovacia správa odoslaná na Discord.': 'Wiadomość testowa wysłana na Discord.',
    'Test zlyhal – skontroluj token, ID kanála a oprávnenia bota (pozri Logy).': 'Test nie powiódł się – sprawdź token, ID kanału i uprawnienia bota (zobacz Logi).',
    'Zvuk {name} zaradený do widgetu.': 'Dźwięk {name} dodany do kolejki widżetu.',
    'Zvuk sa nepodarilo zaradiť: neznámy zvuk': 'Nie udało się dodać dźwięku do kolejki: nieznany dźwięk',
    'Zvuk sa nepodarilo zaradiť: zvuky majú cooldown, skús o {wait} s': 'Nie udało się dodać dźwięku do kolejki: dźwięki mają cooldown, spróbuj za {wait} s',
    'Zvuk sa nepodarilo zaradiť: tvoj ďalší zvuk bude možný o {wait} s': 'Nie udało się dodać dźwięku do kolejki: twój kolejny dźwięk będzie możliwy za {wait} s',
    'Zvuk sa nepodarilo zaradiť: {reason}': 'Nie udało się dodać dźwięku do kolejki: {reason}',
    'Vypnutie je povolené len lokálne z tohto počítača.': 'Wyłączanie jest dozwolone tylko lokalnie z tego komputera.',
    'Bot sa vypína.': 'Bot się wyłącza.',
    'Heslo ešte nie je nastavené.': 'Hasło nie jest jeszcze ustawione.',
    'Príliš veľa zlých pokusov. Skús znova o {seconds} s.': 'Zbyt wiele błędnych prób. Spróbuj ponownie za {seconds} s.',
    'Nesprávne heslo.': 'Nieprawidłowe hasło.',
    'Heslo už je nastavené, prihlás sa.': 'Hasło jest już ustawione, zaloguj się.',
    'Vytvorenie hesla je dostupné len v server režime.': 'Tworzenie hasła jest dostępne tylko w trybie serwera.',
    'Nesprávny setup kód.': 'Nieprawidłowy kod setupu.',
    'Heslá sa nezhodujú.': 'Hasła się nie zgadzają.',
    'Súčasné heslo nesedí.': 'Obecne hasło się nie zgadza.',
    'Nové heslá sa nezhodujú.': 'Nowe hasła się nie zgadzają.',
    'Setup uložený lokálne do .env.': 'Setup zapisany lokalnie do .env.',
    'Import nastavení zo starého priečinka: {files}': 'Import ustawień ze starego folderu: {files}',
    'Vypínam bota (stop-windows.bat).': 'Wyłączam bota (stop-windows.bat).',
    'Prihlásenie do dashboardu.': 'Logowanie do dashboardu.',
    'Neúspešný pokus o prihlásenie do dashboardu.': 'Nieudana próba logowania do dashboardu.',
    'Heslo dashboardu vytvorené cez setup kód.': 'Hasło dashboardu utworzone przez kod setupu.',
    'Heslo dashboardu zmenené.': 'Hasło dashboardu zmienione.',
    '[kick] webhook {event} odmietnutý: neplatný podpis.': '[kick] webhook {event} odrzucony: nieprawidłowy podpis.',
    '[kick] webhook prijatý: chat správa od @{user}: {content}': '[kick] webhook odebrany: wiadomość na czacie od @{user}: {content}',
    '[kick] webhook prijatý: {event}': '[kick] webhook odebrany: {event}',
    '[kick] spracovanie webhooku {event} zlyhalo: {error}': '[kick] przetwarzanie webhooka {event} nie powiodło się: {error}',
    'N1GHT Bot aplikácia: http://{host}:{port}  (Ctrl+C = koniec)': 'Aplikacja N1GHT Bot: http://{host}:{port}  (Ctrl+C = koniec)',
    'Heslo musí mať aspoň {length} znakov.': 'Hasło musi mieć co najmniej {length} znaków.',
    'Heslo musí mať aspoň 8 znakov.': 'Hasło musi mieć co najmniej 8 znaków.',
    'Heslo dashboardu je nastavené.': 'Hasło dashboardu jest ustawione.',
    'Autostart je dostupný len vo Windowse.': 'Autostart jest dostępny tylko na Windowsie.',
    'Autostart sa nepodarilo nastaviť: {error}': 'Nie udało się ustawić autostartu: {error}',
    'Appka sa spustí sama po prihlásení do Windows.': 'Aplikacja uruchomi się sama po zalogowaniu do Windows.',
    'Autostart po prihlásení je vypnutý.': 'Autostart po zalogowaniu jest wyłączony.',
    'Neznáma platforma {platform}.': 'Nieznana platforma {platform}.',
    'Najprv vyplň a ulož {platform} Client ID a Client Secret.': 'Najpierw wypełnij i zapisz {platform} Client ID i Client Secret.',
    'Autorizácia vypršala alebo nesedí – skús Pripojiť znova.': 'Autoryzacja wygasła lub się nie zgadza – spróbuj Połączyć ponownie.',
    'Výmena kódu zlyhala (HTTP {status}). Skontroluj Client ID/Secret a redirect URI v nastaveniach aplikácie.': 'Wymiana kodu nie powiodła się (HTTP {status}). Sprawdź Client ID/Secret i redirect URI w ustawieniach aplikacji.',
    '{platform} je pripojený. Tokeny sú uložené lokálne a budú sa samy obnovovať.': '{platform} jest połączony. Tokeny są zapisane lokalnie i będą się same odświeżać.',
    '{platform} je pripojený. Tokeny sú uložené lokálne a budú sa samy obnovovať. Platforma {platform2} je zároveň zapnutá v kategórii 📊 Prehľad (sekcia Platformy).': '{platform} jest połączony. Tokeny są zapisane lokalnie i będą się same odświeżać. Platforma {platform2} jest jednocześnie włączona w kategorii 📊 Przegląd (sekcja Platformy).',
    'Najprv pripoj Kick (tlačidlo Pripojiť Kick).': 'Najpierw połącz Kick (przycisk Połącz Kick).',
    'Chýba verejná HTTPS URL. Spusti tunel nižšie alebo vlož vlastnú URL a ulož – bez nej Kick nevie, kam posielať správy.': 'Brakuje publicznego adresu URL HTTPS. Uruchom tunel poniżej lub wpisz własny adres URL i zapisz – bez niego Kick nie wie, dokąd wysyłać wiadomości.',
    'Webhooky zaregistrované.': 'Webhooki zarejestrowane.',
    ' Kick potvrdil odbery: {events}.': ' Kick potwierdził subskrypcje: {events}.',
    ' Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': ' Nie zapomnij w ustawieniach aplikacji Kick Developer włączyć webhooków i ustawić adresu URL na {url}/webhook/kick',
    'Webhooky zaregistrované. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': 'Webhooki zarejestrowane. Nie zapomnij w ustawieniach aplikacji Kick Developer włączyć webhooków i ustawić adresu URL na {url}/webhook/kick',
    'Webhooky zaregistrované. Kick potvrdil odbery: {events}. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': 'Webhooki zarejestrowane. Kick potwierdził subskrypcje: {events}. Nie zapomnij w ustawieniach aplikacji Kick Developer włączyć webhooków i ustawić adresu URL na {url}/webhook/kick',
    'Webhooky zaregistrované. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': 'Webhooki zarejestrowane. Nie zapomnij w ustawieniach aplikacji Kick Developer włączyć webhooków i ustawić adresu URL na {url}/webhook/kick Platforma kick jest jednocześnie włączona w kategorii 📊 Przegląd (bez tego bot ignoruje komendy).',
    'Webhooky zaregistrované. Kick potvrdil odbery: {events}. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': 'Webhooki zarejestrowane. Kick potwierdził subskrypcje: {events}. Nie zapomnij w ustawieniach aplikacji Kick Developer włączyć webhooków i ustawić adresu URL na {url}/webhook/kick Platforma kick jest jednocześnie włączona w kategorii 📊 Przegląd (bez tego bot ignoruje komendy).',
    'Registrácia webhookov zlyhala (HTTP {status}). Skontroluj, či má aplikácia zapnuté webhooky a scope events:subscribe.': 'Rejestracja webhooków nie powiodła się (HTTP {status}). Sprawdź, czy aplikacja ma włączone webhooki i scope events:subscribe.',
    'ngrok statická doména nie je platná. Vlož len doménu z ngrok dashboardu, napr. nieco.ngrok-free.app (bez cesty /webhook/kick).': 'Statyczna domena ngrok nie jest prawidłowa. Wpisz tylko domenę z dashboardu ngrok, np. cos.ngrok-free.app (bez ścieżki /webhook/kick).',
    'Tunel už beží na pevnej adrese {url}. Webhook URL sa po reštarte nemení.': 'Tunel już działa pod stałym adresem {url}. Adres URL webhooka po restarcie się nie zmienia.',
    'Tunel už beží: {url}': 'Tunel już działa: {url}',
    'ngrok nie je nainštalovaný alebo ho aplikácia nevie nájsť. Vo Windowse ho nainštaluj príkazom `winget install ngrok -s msstore` (alebo z ngrok.com/download/windows), reštartuj N1GHT Bot a skús znova. Ak chceš zatiaľ cloudflared, vymaž pole ngrok statická doména a ulož Setup.': 'ngrok nie jest zainstalowany lub aplikacja nie może go znaleźć. Na Windowsie zainstaluj go komendą `winget install ngrok -s msstore` (lub z ngrok.com/download/windows), zrestartuj N1GHT Bot i spróbuj ponownie. Jeśli chcesz na razie cloudflared, usuń pole statyczna domena ngrok i zapisz Setup.',
    'cloudflared nie je nainštalovaný. Stiahni ho z developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads alebo vyplň ngrok statickú doménu a authtoken v Setupe.': 'cloudflared nie jest zainstalowany. Pobierz go z developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads lub wypełnij statyczną domenę ngrok i authtoken w Setupie.',
    'Chýba ngrok authtoken. Skopíruj ho z dashboard.ngrok.com (Your Authtoken), vlož ho do Setupu a ulož. Nikdy ho neposielaj do chatu.': 'Brakuje ngrok authtoken. Skopiuj go z dashboard.ngrok.com (Your Authtoken), wklej do Setupu i zapisz. Nigdy nie wysyłaj go na czat.',
    'Tunel ({provider}) sa nepodarilo spustiť: {error}': 'Nie udało się uruchomić tunelu ({provider}): {error}',
    'Tunel beží na pevnej adrese {url} – webhook URL {url2}/webhook/kick nastav v Kick Developer aplikácii len raz a potom klikni Zaregistrovať webhooky. Po reštarte bota sa tunel spustí sám, URL sa nezmení.': 'Tunel działa pod stałym adresem {url} – adres URL webhooka {url2}/webhook/kick ustaw w aplikacji Kick Developer tylko raz, a potem kliknij Zarejestruj webhooki. Po restarcie bota tunel uruchomi się sam, adres URL się nie zmieni.',
    'Tunel beží: {url} – túto URL nastav v Kick Developer aplikácii ako webhook URL + /webhook/kick a potom klikni Zaregistrovať webhooky.': 'Tunel działa: {url} – ten adres URL ustaw w aplikacji Kick Developer jako adres URL webhooka + /webhook/kick, a potem kliknij Zarejestruj webhooki.',
    'ngrok tunel sa nepodarilo spustiť. Skontroluj, či statická doména a authtoken patria k tomu istému ngrok účtu a či už doménu nepoužíva iný ngrok proces.': 'Nie udało się uruchomić tunelu ngrok. Sprawdź, czy statyczna domena i authtoken należą do tego samego konta ngrok i czy domeny nie używa już inny proces ngrok.',
    ' ngrok hlási: {detail}': ' ngrok zgłasza: {detail}',
    'ngrok tunel sa nepodarilo spustiť. Skontroluj, či statická doména a authtoken patria k tomu istému ngrok účtu a či už doménu nepoužíva iný ngrok proces. ngrok hlási: {detail}': 'Nie udało się uruchomić tunelu ngrok. Sprawdź, czy statyczna domena i authtoken należą do tego samego konta ngrok i czy domeny nie używa już inny proces ngrok. ngrok zgłasza: {detail}',
    'Tunel sa nepodarilo spustiť (URL neprišla). Skontroluj pripojenie a skús znova.': 'Nie udało się uruchomić tunelu (adres URL nie przyszedł). Sprawdź połączenie i spróbuj ponownie.',
    'Kontrola aktualizácií zlyhala: {error}': 'Sprawdzanie aktualizacji nie powiodło się: {error}',
    'Dostupná aktualizácia {version} (aktuálna {current}).': 'Dostępna aktualizacja {version} (aktualna {current}).',
    'Aktualizácia jedným kliknutím funguje len v nainštalovanej appke (N1GHT-Bot.exe).': 'Aktualizacja jednym kliknięciem działa tylko w zainstalowanej aplikacji (N1GHT-Bot.exe).',
    'Aktualizácia už prebieha.': 'Aktualizacja już trwa.',
    'Žiadna novšia verzia nie je dostupná.': 'Żadna nowsza wersja nie jest dostępna.',
    'Sťahujem aktualizáciu {version}…': 'Pobieram aktualizację {version}…',
    'Stiahnutý súbor nesedí s checksumom, aktualizáciu som zrušil. Stará verzia beží ďalej.': 'Pobrany plik nie zgadza się z sumą kontrolną, anulowałem aktualizację. Stara wersja działa dalej.',
    'Aktualizácia {version} stiahnutá a overená, appka sa reštartuje.': 'Aktualizacja {version} pobrana i zweryfikowana, aplikacja się zrestartuje.',
    'Aktualizácia {version} je stiahnutá. Appka sa teraz reštartuje.': 'Aktualizacja {version} jest pobrana. Aplikacja teraz się zrestartuje.',
    'Aktualizácia zlyhala': 'Aktualizacja nie powiodła się',
    'Aktualizácia zlyhala: {error}. Stará verzia beží ďalej.': 'Aktualizacja nie powiodła się: {error}. Stara wersja działa dalej.',
    'Zadaj cestu k starému priečinku bota.': 'Wpisz ścieżkę do starego folderu bota.',
    'Priečinok {path} neexistuje. Skontroluj cestu.': 'Folder {path} nie istnieje. Sprawdź ścieżkę.',
    'To je priečinok tejto appky, nie starý priečinok. Vyber priečinok starého bota.': 'To jest folder tej aplikacji, nie stary folder. Wybierz folder starego bota.',
    'V tom priečinku som nenašiel žiadne nastavenia (.env, config.json, points.json). Vyber priečinok, kde bol starý bot.': 'W tym folderze nie znalazłem żadnych ustawień (.env, config.json, points.json). Wybierz folder, w którym był stary bot.',
    'Importované: {files}. Teraz appku zavri a znova otvor, aby sa pripojenia načítali. Potom môžeš starý priečinok pokojne vymazať.': 'Zaimportowano: {files}. Teraz zamknij aplikację i otwórz ją ponownie, aby połączenia się wczytały. Potem możesz spokojnie usunąć stary folder.',
    'nepripojený – vyplň Setup a klikni Pripojiť Kick': 'niepołączony – wypełnij Setup i kliknij Połącz Kick',
    'pripojený, ale chýba verejná URL pre webhooky (Setup)': 'połączony, ale brakuje publicznego adresu URL do webhooków (Setup)',
    'pripojený (EventSub, chat beží)': 'połączony (EventSub, czat działa)',
    'pripojený (EventSub), ale odber chatu zlyhal – pozri Logy': 'połączony (EventSub), ale subskrypcja czatu nie powiodła się – zobacz Logi',
    'pripojený, dopĺňam ID kanála/bota – ak to trvá, pozri Logy': 'połączony, uzupełniam ID kanału/bota – jeśli to trwa, zobacz Logi',
    'nepripojený – vyplň Setup a klikni Pripojiť Twitch': 'niepołączony – wypełnij Setup i kliknij Połącz Twitch',
    'nepripojený – vyplň Setup a klikni Pripojiť YouTube': 'niepołączony – wypełnij Setup i kliknij Połącz YouTube',
    'pripojený, čaká na livestream (liveChatId nájde sám)': 'połączony, czeka na livestream (liveChatId znajdzie sam)',
    'pripravený (live chat beží)': 'gotowy (czat na żywo działa)',
    '[kick] správa neodoslaná – chýba token (pripoj Kick v Setup).': '[kick] wiadomość niewysłana – brakuje tokenu (połącz Kick w Setupie).',
    '[kick] správa neodoslaná – nepoznám ID kanála {channel} (broadcaster_user_id). Skontroluj názov kanála v kategórii 📊 Prehľad (sekcia Platformy) a pripojenie Kicku.': '[kick] wiadomość niewysłana – nie znam ID kanału {channel} (broadcaster_user_id). Sprawdź nazwę kanału w kategorii 📊 Przegląd (sekcja Platformy) i połączenie Kicka.',
    '[kick] odoslanie správy ZLYHALO: HTTP {status}, is_sent={sent}, broadcaster_user_id={broadcaster}, odpoveď Kick API: {detail}': '[kick] wysłanie wiadomości NIE POWIODŁO SIĘ: HTTP {status}, is_sent={sent}, broadcaster_user_id={broadcaster}, odpowiedź API Kicka: {detail}',
    '[kick] zmazanie správy zlyhalo: HTTP {status}, odpoveď Kick API: {detail}': '[kick] usunięcie wiadomości nie powiodło się: HTTP {status}, odpowiedź API Kicka: {detail}',
    '[kick] ID kanála {channel} sa nepodarilo overiť cez API (HTTP {status}: {detail}); použijem uložené ID {saved}.': '[kick] ID kanału {channel} nie udało się zweryfikować przez API (HTTP {status}: {detail}); użyję zapisanego ID {saved}.',
    '[kick] ID kanála {channel} opravené na {resolved} (predtým uložené {saved} – to bolo pravdepodobne ID bot účtu, správy chodili do jeho chatu).': '[kick] ID kanału {channel} poprawione na {resolved} (wcześniej zapisane {saved} – to było prawdopodobnie ID konta bota, wiadomości szły na jego czat).',
    '[kick] ID kanála z webhooku: {webhook} (uložené bolo {saved}) – opravujem, odpovede pôjdu do tohto kanála.': '[kick] ID kanału z webhooka: {webhook} (zapisane było {saved}) – poprawiam, odpowiedzi pójdą na ten kanał.',
    'nič': 'nic',
    '[twitch] správa neodoslaná – chýba token (pripoj Twitch v Setupe).': '[twitch] wiadomość niewysłana – brakuje tokenu (połącz Twitch w Setupie).',
    '[twitch] správa neodoslaná – nepoznám ID kanála {channel} alebo ID bota. Pozri Logy vyššie.': '[twitch] wiadomość niewysłana – nie znam ID kanału {channel} ani ID bota. Zobacz Logi powyżej.',
    '[twitch] odoslanie správy ZLYHALO: HTTP {status}, is_sent={sent}, odpoveď Twitch API: {detail}': '[twitch] wysłanie wiadomości NIE POWIODŁO SIĘ: HTTP {status}, is_sent={sent}, odpowiedź API Twitcha: {detail}',
    '[twitch] zmazanie správy zlyhalo: HTTP {status}, {detail}': '[twitch] usunięcie wiadomości nie powiodło się: HTTP {status}, {detail}',
    '[twitch] ID bot účtu sa nepodarilo zistiť (HTTP {status}: {detail}). Skús znova Pripojiť Twitch v Setupe.': '[twitch] ID konta bota nie udało się ustalić (HTTP {status}: {detail}). Spróbuj ponownie Połączyć Twitch w Setupie.',
    '[twitch] ID kanála {channel} sa nepodarilo zistiť (HTTP {status}: {detail}). Skontroluj názov Twitch kanála v kategórii 📊 Prehľad (sekcia Platformy).': '[twitch] ID kanału {channel} nie udało się ustalić (HTTP {status}: {detail}). Sprawdź nazwę kanału Twitch w kategorii 📊 Przegląd (sekcja Platformy).',
    '[twitch] ID bot účtu doplnené: {id} ({login}).': '[twitch] ID konta bota uzupełnione: {id} ({login}).',
    '[twitch] ID kanála {channel} doplnené: {id} (predtým uložené {saved}).': '[twitch] ID kanału {channel} uzupełnione: {id} (wcześniej zapisane {saved}).',
    '[twitch] čakám na pripojenie v Setupe (chýba token/Client ID).': '[twitch] czekam na połączenie w Setupie (brakuje tokenu/Client ID).',
    '[twitch] čakám na ID kanála/bota – bez nich EventSub chat nebeží a príkazy nefungujú. Dôvod je v Logoch vyššie.': '[twitch] czekam na ID kanału/bota – bez nich czat EventSub nie działa i komendy nie działają. Powód jest w Logach powyżej.',
    '[twitch] EventSub pripojený, chat kanála {channel} beží – príkazy ako !discord majú fungovať.': '[twitch] EventSub połączony, czat kanału {channel} działa – komendy jak !discord mają działać.',
    '[twitch] EventSub žiada reconnect – prepájam sa.': '[twitch] EventSub prosi o reconnect – łączę się ponownie.',
    '[twitch] EventSub odber {type} zaregistrovaný (HTTP {status}).': '[twitch] subskrypcja EventSub {type} zarejestrowana (HTTP {status}).',
    '[twitch] EventSub odber chatu ZLYHAL: HTTP {status}, odpoveď Twitch API: {detail}. Príkazy nebudú fungovať. Skontroluj: bot je moderátor kanála {channel} (alebo kanál autorizoval aplikáciu), pripojenie v Setupe je ako bot účet a má scope user:read:chat – pri pochybnostiach klikni znova Pripojiť Twitch.': '[twitch] subskrypcja czatu EventSub NIE POWIODŁA SIĘ: HTTP {status}, odpowiedź API Twitcha: {detail}. Komendy nie będą działać. Sprawdź: bot jest moderatorem kanału {channel} (lub kanał autoryzował aplikację), połączenie w Setupie jest jako konto bota i ma scope user:read:chat – w razie wątpliwości kliknij ponownie Połącz Twitch.',
    '[twitch] voliteľný EventSub odber {type} neprešiel: HTTP {status}, {detail}. Chat a príkazy tým nie sú dotknuté.': '[twitch] opcjonalna subskrypcja EventSub {type} nie przeszła: HTTP {status}, {detail}. Czat i komendy nie są tym dotknięte.',
    '[twitch] odber {type} bol zrušený ({status}). Ak ide o chat, skús znova Pripojiť Twitch a skontroluj moderátora bota.': '[twitch] subskrypcja {type} została anulowana ({status}). Jeśli chodzi o czat, spróbuj ponownie Połączyć Twitch i sprawdź moderatora bota.',
    '[youtube] správa neodoslaná – chýba token alebo nebeží livestream.': '[youtube] wiadomość niewysłana – brakuje tokenu lub nie trwa livestream.',
    '[youtube] livestream nájdený, live chat beží – príkazy majú fungovať.': '[youtube] livestream znaleziony, czat na żywo działa – komendy mają działać.',
    '[youtube] live chat nedostupný (HTTP {status}) – čakám na livestream. Ak stream beží, skontroluj pripojenie YouTube v Setupe a kvótu API.': '[youtube] czat na żywo niedostępny (HTTP {status}) – czekam na livestream. Jeśli stream trwa, sprawdź połączenie YouTube w Setupie i limit API.',
    'nepripojený – vlož Discord bot token v Setupe': 'niepołączony – wpisz token bota Discord w Setupie',
    'vypnutý (zapni ho v kategórii Discord)': 'wyłączony (włącz go w kategorii Discord)',
    'pripojený ako {user}': 'połączony jako {user}',
    'token Discord odmietol (HTTP {status})': 'Discord odrzucił token (HTTP {status})',
    'chyba: token Discord odmietol (HTTP {status})': 'błąd: Discord odrzucił token (HTTP {status})',
    'chyba: {error}': 'błąd: {error}',
    'pripája sa…': 'łączy się…',
    '[discord] správa sa nepodarilo odoslať (HTTP {status}: {detail}). Skontroluj ID kanála a oprávnenia bota.': '[discord] wiadomości nie udało się wysłać (HTTP {status}: {detail}). Sprawdź ID kanału i uprawnienia bota.',
    '[discord] modul pripojený ako {user} ({count} serverov).': '[discord] moduł połączony jako {user} ({count} serwerów).',
    '[discord] uvítaný nový člen {user}.': '[discord] przywitano nowego członka {user}.',
    '[discord] live oznámenie odoslané ({platform}: {channel}).': '[discord] ogłoszenie live wysłane ({platform}: {channel}).',
    '[discord] gateway chyba: {error} – reconnect o 15 s.': '[discord] błąd gateway: {error} – reconnect za 15 s.',
    '[discord] live kontrola zlyhala: {error}': '[discord] kontrola live nie powiodła się: {error}',
    '🔴 {channel} je práve live na {platform}!': '🔴 {channel} jest właśnie live na {platform}!',
    '🏓 Pong! N1GHT Bot beží.': '🏓 Pong! N1GHT Bot działa.',
    '🎮 Príkazy: {prefix}ping': '🎮 Komendy: {prefix}ping',
    'Now playing pre OBS – Browser Source http://127.0.0.1:8888/ (520×140).': 'Now playing do OBS – Browser Source http://127.0.0.1:8888/ (520×140).',
    'Widgety sú v server režime vypnuté – Spotify widget beží na tvojom PC pri OBS a spúšťa ho lokálna aplikácia bota.': 'Widżety są w trybie serwera wyłączone – widżet Spotify działa na twoim PC przy OBS i uruchamia go lokalna aplikacja bota.',
    'beží (spustený botom) na {url}': 'działa (uruchomiony przez bota) pod {url}',
    'spúšťa sa…': 'uruchamia się…',
    'beží na {url} (spustený mimo bota – bot druhú kópiu nespustí)': 'działa pod {url} (uruchomiony poza botem – bot nie uruchomi drugiej kopii)',
    '{name}: nastavená cesta „{path}“ neobsahuje {script}. Oprav ju v dashboarde v kategórii 🧩 Widgety.': '{name}: ustawiona ścieżka „{path}” nie zawiera {script}. Popraw ją w dashboardzie w kategorii 🧩 Widżety.',
    '{name} sa nenašiel – priečinok {names} má byť vedľa priečinka bota (alebo cestu nastav v dashboarde v kategórii 🧩 Widgety).': '{name} nie został znaleziony – folder {names} ma być obok folderu bota (lub ścieżkę ustaw w dashboardzie w kategorii 🧩 Widżety).',
    '{name} už beží (spustený botom).': '{name} już działa (uruchomiony przez bota).',
    '{name}: nenašiel sa Python na spustenie widgetu. Nainštaluj Python 3 z python.org a zaškrtni „Add python.exe to PATH“.': '{name}: nie znaleziono Pythona do uruchomienia widżetu. Zainstaluj Python 3 z python.org i zaznacz „Add python.exe to PATH”.',
    '{name} sa nepodarilo spustiť: {error}': '{name} nie udało się uruchomić: {error}',
    '{name} zastavený.': '{name} zatrzymany.',
    '{name} spustený z {path} – {url}': '{name} uruchomiony z {path} – {url}',
    'Neznámy widget.': 'Nieznany widżet.',
    '{name} už beží (spustený mimo bota), bot ho nechá tak a sleduje.': '{name} już działa (uruchomiony poza botem), bot zostawi go tak i obserwuje.',
    '{name} už beží (spustený mimo bota), bot druhú kópiu nespustí a len ho sleduje.': '{name} już działa (uruchomiony poza botem), bot nie uruchomi drugiej kopii i tylko go obserwuje.',
    '{name} beží mimo bota – bot ho už nebude sledovať ani reštartovať. Zastavíš ho zatvorením jeho okna.': '{name} działa poza botem – bot nie będzie go już obserwować ani restartować. Zatrzymasz go, zamykając jego okno.',
    '{name} nebeží.': '{name} nie działa.',
    'Autostart widgetu: {message}': 'Autostart widżetu: {message}',
    '{name} prestal bežať, bot ho spúšťa znova.': '{name} przestał działać, bot uruchamia go ponownie.',
    '{name} opakovane padá (kód {code}), bot ho už neskúša reštartovať. Pozri logy vyššie.': '{name} wielokrotnie się wysypuje (kod {code}), bot nie będzie już próbować go restartować. Zobacz logi powyżej.',
    '{name} skončil (kód {code})': '{name} zakończył się (kod {code})',
    '{name} skončil (kód {code}) – reštart {restarts}/{max} o {delay} s.': '{name} zakończył się (kod {code}) – restart {restarts}/{max} za {delay} s.',
    '{name} skončil (kód {code}): {tail} – reštart {restarts}/{max} o {delay} s.': '{name} zakończył się (kod {code}): {tail} – restart {restarts}/{max} za {delay} s.',
    ' – reštart {restarts}/{max} o {delay} s.': ' – restart {restarts}/{max} za {delay} s.',
    '{name} beží na {url}': '{name} działa pod {url}',
    'Konfigurácia načítaná znova z dashboardu.': 'Konfiguracja wczytana ponownie z dashboardu.',
    'Platforma {platform} zapnutá (kategória 📊 Prehľad, sekcia Platformy).': 'Platforma {platform} włączona (kategoria 📊 Przegląd, sekcja Platformy).',
    '{name}: nastavenia uložené, widget beží.': '{name}: ustawienia zapisane, widżet działa.',
    '{name}: autostart vypnutý. Bežiaci widget zostáva bežať, zastavíš ho tlačidlom Zastaviť.': '{name}: autostart wyłączony. Działający widżet dalej działa, zatrzymasz go przyciskiem Zatrzymaj.',
    'Tunel beží, po štarte bota sa spustí sám.': 'Tunel działa, po starcie bota uruchomi się sam.',
    'Automatické spúšťanie tunela zapnuté – tunel sa spúšťa (ak je v Setupe ngrok doména + authtoken).': 'Automatyczne uruchamianie tunelu włączone – tunel się uruchamia (jeśli w Setupie jest domena ngrok + authtoken).',
    'Automatické spúšťanie tunela vypnuté. Bežiaci tunel zostáva bežať do vypnutia bota.': 'Automatyczne uruchamianie tunelu wyłączone. Działający tunel dalej działa do wyłączenia bota.',
    'N1GHT Bot beží. Pripojenie platforiem: kategória 🔌 Setup v aplikácii.': 'N1GHT Bot działa. Łączenie platform: kategoria 🔌 Setup w aplikacji.',
    'Tunel sa sám nespustí – v kategórii 🔌 Setup chýba ngrok doména alebo authtoken. Po vyplnení sa spustí sám.': 'Tunel sam się nie uruchomi – w kategorii 🔌 Setup brakuje domeny ngrok lub authtokenu. Po wypełnieniu uruchomi się sam.',
    '[{platform}] časovaná správa odoslaná': '[{platform}] wiadomość czasowa wysłana',
    'Loyalty: body pripísané {count} aktívnym divákom.': 'Loyalty: punkty przypisane {count} aktywnym widzom.',
    '[{platform}] príkaz od @{user} ignorovaný – platforma {platform2} je vypnutá. Zapni ju v dashboarde v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '[{platform}] komenda od @{user} zignorowana – platforma {platform2} jest wyłączona. Włącz ją w dashboardzie w kategorii 📊 Przegląd (sekcja Platformy) i kliknij Zapisz ustawienia.',
    '[{platform}] moderácia {action} @{user}: {reason}': '[{platform}] moderacja {action} @{user}: {reason}',
    '[{platform}] zmazanie správy @{user} sa nepodarilo (bot musí byť moderátor; YouTube mazanie vyžaduje moderátora live chatu).': '[{platform}] usunięcie wiadomości @{user} nie powiodło się (bot musi być moderatorem; usuwanie na YouTube wymaga moderatora czatu na żywo).',
    '[{platform}] timeout @{user} sa nepodarilo (chýba ID používateľa alebo oprávnenie moderátora).': '[{platform}] timeout @{user} nie powiódł się (brakuje ID użytkownika lub uprawnienia moderatora).',
    '[{platform}] uvítaný nový divák @{user}': '[{platform}] przywitano nowego widza @{user}',
    '[{platform}] uvítanie @{user} sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] powitania @{user} nie udało się wysłać (zobacz Logi powyżej).',
    '[{platform}] príkaz od @{user} -> odpoveď odoslaná': '[{platform}] komenda od @{user} -> odpowiedź wysłana',
    '[{platform}] príkaz od @{user} prijatý, ale odoslanie odpovede zlyhalo (pozri Logy / HTTP chybu vyššie). Skontroluj pripojenie platformy v Setup.': '[{platform}] komenda od @{user} odebrana, ale wysłanie odpowiedzi nie powiodło się (zobacz Logi / błąd HTTP powyżej). Sprawdź połączenie platformy w Setupie.',
    '[{platform}] príkaz od @{user} prijatý, ale bez odpovede (neznámy príkaz, cooldown alebo vypnutý príkaz pre túto platformu).': '[{platform}] komenda od @{user} odebrana, ale bez odpowiedzi (nieznana komenda, cooldown lub wyłączona komenda dla tej platformy).',
    '[{platform}] udalosť {event} ignorovaná – platforma je vypnutá (kategória 📊 Prehľad v dashboarde).': '[{platform}] zdarzenie {event} zignorowane – platforma jest wyłączona (kategoria 📊 Przegląd w dashboardzie).',
    'Udalosť {event}: @{user}': 'Zdarzenie {event}: @{user}',
    '[{platform}] raid shoutout odoslaný': '[{platform}] raid shoutout wysłany',
    '[{platform}] raid shoutout sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] raid shoutoutu nie udało się wysłać (zobacz Logi powyżej).',
    '[{platform}] follow shoutout odoslaný': '[{platform}] follow shoutout wysłany',
    '[{platform}] follow shoutout sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] follow shoutoutu nie udało się wysłać (zobacz Logi powyżej).',
    '🎬 Nový klip od @{user}: {url}': '🎬 Nowy klip od @{user}: {url}',
    'ručne': 'ręcznie',
    '🎺 Fanfára': '🎺 Fanfara',
    '🥁 Bubny (drumroll)': '🥁 Bębny (drumroll)',
    '🔔 Zvonček': '🔔 Dzwonek',
    '🪙 Minca (coin)': '🪙 Moneta (coin)',
    '👏 Potlesk': '👏 Oklaski',
    'neznámy zvuk': 'nieznany dźwięk',
    'zvuky majú cooldown, skús o {wait} s': 'dźwięki mają cooldown, spróbuj za {wait} s',
    'tvoj ďalší zvuk bude možný o {wait} s': 'twój kolejny dźwięk będzie możliwy za {wait} s',
    'klipy môžu vytvárať len moderátori': 'klipy mogą tworzyć tylko moderatorzy',
    'klipy môžu vytvárať len subovia/členovia a moderátori': 'klipy mogą tworzyć tylko subowie/członkowie i moderatorzy',
    '@{user}, ďalší klip bude možný o {left} s.': '@{user}, kolejny klip będzie możliwy za {left} s.',
    '@{user}, Kick zatiaľ nemá oficiálne API na tvorbu klipov pre botov, klip sprav tlačidlom Clip priamo na stránke streamu. 🎬': '@{user}, Kick nie ma jeszcze oficjalnego API do tworzenia klipów dla botów, klip zrób przyciskiem Clip bezpośrednio na stronie streama. 🎬',
    '@{user}, YouTube nemá API na tvorbu klipov pre botov, klip sprav tlačidlom ✂️ pod videom. 🎬': '@{user}, YouTube nie ma API do tworzenia klipów dla botów, klip zrób przyciskiem ✂️ pod filmem. 🎬',
    '@{user}, Twitch nie je pripojený, klip sa nedá vytvoriť.': '@{user}, Twitch nie jest połączony, klipu nie da się utworzyć.',
    '🎬 Klip vytvorený, @{user}! {url} (chvíľu môže trvať, kým sa spracuje)': '🎬 Klip utworzony, @{user}! {url} (chwilę może potrwać, zanim się przetworzy)',
    '@{user}, klip sa nepodarilo vytvoriť: botovmu Twitch tokenu chýba oprávnenie clips:edit. Streamer musí v Setupe znova kliknúť Pripojiť Twitch a povoliť ho.': '@{user}, klipu nie udało się utworzyć: tokenowi Twitch bota brakuje uprawnienia clips:edit. Streamer musi w Setupie ponownie kliknąć Połącz Twitch i je zezwolić.',
    '@{user}, klip sa nedá vytvoriť – kanál práve nie je live alebo nemá VOD.': '@{user}, klipu nie da się utworzyć – kanał właśnie nie jest live lub nie ma VOD.',
    '@{user}, klip sa nepodarilo vytvoriť (Twitch HTTP {status}{detail}).': '@{user}, klipu nie udało się utworzyć (Twitch HTTP {status}{detail}).',
    'N1GHT Bot – cieľ followerov': 'N1GHT Bot – cel followerów',
    'followerov': 'followerów',
    'N1GHT Bot – zvukové alerty': 'N1GHT Bot – alerty dźwiękowe',
    '🔊 fanfara': '🔊 fanfara',
    '🔊 bubon': '🔊 bęben',
    '🔊 zvon': '🔊 dzwonek',
    '🔊 minca': '🔊 moneta',
    '🔊 laser': '🔊 laser',
    '🔊 potlesk': '🔊 oklaski',
    'N1GHT Socials rotátor': 'Rotator socials N1GHT',
    'N1GHT Outro titulky': 'Napisy outro N1GHT',
    'ĎAKUJEM ZA DNEŠNÝ STREAM': 'DZIĘKUJĘ ZA DZISIEJSZY STREAM',
    'Donaty': 'Donaty',
    'Darované suby': 'Darowane suby',
    'KICKs a bits': 'KICKs i bits',
    'Noví subovia': 'Nowi subowie',
    'Obnovené suby': 'Odnowione suby',
    'Noví followeri': 'Nowi followerzy',
    'Špeciálne poďakovanie': 'Specjalne podziękowanie',
    'Ďakujem každému, kto dnes pozeral, písal do chatu a bol tu so mnou. ❤️': 'Dziękuję każdemu, kto dziś oglądał, pisał na czacie i był tu ze mną. ❤️',
    'Vidíme sa nabudúce!': 'Do zobaczenia następnym razem!',
    '@celá N1GHT komunita': '@cała społeczność N1GHT',
    'ÚSKOK!': 'UNIK!',
    'BLOK!': 'BLOK!',
    'KOMBO ×{combo}!': 'KOMBO ×{combo}!',
    '⭐ Subovia: tier 1 {tier1}× · tier 2 {tier2}× · tier 3 {tier3}× (zlaté brnenie)': '⭐ Subowie: tier 1 {tier1}× · tier 2 {tier2}× · tier 3 {tier3}× (złota zbroja)',
    '⭐ Subovia majú {weight}× väčšiu šancu (zlaté brnenie podľa tieru)': '⭐ Subowie mają {weight}× większą szansę (złota zbroja według tieru)',
    'Prihlasovanie uzavreté – losujeme čoskoro! ⚔️': 'Zapisy zamknięte – losujemy wkrótce! ⚔️',
    'Prihlás sa napísaním {keyword} do chatu!': 'Zgłoś się, wpisując {keyword} na czacie!',
    '👥 Účastníkov: {count}': '👥 Uczestników: {count}',
    'Aréna čaká na bojovníkov…': 'Arena czeka na wojowników…',
    '+{count} ďalších bojovníkov čaká mimo záberu': '+{count} kolejnych wojowników czeka poza kadrem',
    '+{count} ďalších bojovníkov padlo mimo záberu': '+{count} kolejnych wojowników padło poza kadrem',
    'Finálový duel – vyhráva posledný zostávajúci!': 'Finałowy pojedynek – wygrywa ostatni stojący!',
    '{count} bojovníkov vstupuje do arény – vyhráva posledný zostávajúci!': '{count} wojowników wchodzi na arenę – wygrywa ostatni stojący!',
    '🏆 Výherca!': '🏆 Zwycięzca!',
    '⚔️ Zostáva: {count}': '⚔️ Zostaje: {count}',
    'BOJUJTE!': 'WALCZCIE!',
    '🏆 VÝHERCA 🏆': '🏆 ZWYCIĘZCA 🏆',
    'vyhráva 🎁 {prize}': 'wygrywa 🎁 {prize}',
    'vyhráva 🎁 Steam kľúč (ukážka)': 'wygrywa 🎁 klucz Steam (podgląd)',
    '🏆 Finále! {attacker} vs {victim} – kto vyhrá?': '🏆 Finał! {attacker} vs {victim} – kto wygra?',
    '⚔️ {attacker} ide po {victim}!': '⚔️ {attacker} idzie po {victim}!',
    '💀 {attacker} vyradil {victim}! Zostáva {left} bojovníkov': '💀 {attacker} wyeliminował {victim}! Zostaje {left} wojowników',
    '💀 {attacker} poslal k zemi {victim}! Zostáva {left} bojovníkov': '💀 {attacker} powalił {victim}! Zostaje {left} wojowników',
    '💀 {attacker} knokautoval {victim}! Zostáva {left} bojovníkov': '💀 {attacker} znokautował {victim}! Zostaje {left} wojowników',
    '💀 {attacker} vyhodil z arény {victim}! Zostáva {left} bojovníkov': '💀 {attacker} wyrzucił z areny {victim}! Zostaje {left} wojowników',
    '💀 {attacker} rozsekal {victim}! Zostáva {left} bojovníkov': '💀 {attacker} rozciął {victim}! Zostaje {left} wojowników',
    '💀 {attacker} odpálil {victim}! Zostáva {left} bojovníkov': '💀 {attacker} wysadził {victim}! Zostaje {left} wojowników',
    '💀 {attacker} poslal spať {victim}! Zostáva {left} bojovníkov': '💀 {attacker} uśpił {victim}! Zostaje {left} wojowników',
    '🏆 {attacker} vyradil {victim} a vyhráva!': '🏆 {attacker} wyeliminował {victim} i wygrywa!',
    '🏆 {attacker} poslal k zemi {victim} a vyhráva!': '🏆 {attacker} powalił {victim} i wygrywa!',
    '🏆 {attacker} knokautoval {victim} a vyhráva!': '🏆 {attacker} znokautował {victim} i wygrywa!',
    '🏆 {attacker} vyhodil z arény {victim} a vyhráva!': '🏆 {attacker} wyrzucił z areny {victim} i wygrywa!',
    '🏆 {attacker} rozsekal {victim} a vyhráva!': '🏆 {attacker} rozciął {victim} i wygrywa!',
    '🏆 {attacker} odpálil {victim} a vyhráva!': '🏆 {attacker} wysadził {victim} i wygrywa!',
    '🏆 {attacker} poslal spať {victim} a vyhráva!': '🏆 {attacker} uśpił {victim} i wygrywa!',
    'Token {platform} obnovený cez refresh token.': 'Token {platform} odnowiony przez refresh token.',
    'Obnovenie tokenu {platform} zlyhalo (HTTP {status}).': 'Odnowienie tokenu {platform} nie powiodło się (HTTP {status}).',
    'Kontrola tokenu {platform} zlyhala: {error}': 'Kontrola tokenu {platform} nie powiodła się: {error}',
    'Doplnenie ID po pripojení {platform} zlyhalo: {error}': 'Uzupełnienie ID po połączeniu {platform} nie powiodło się: {error}',
    'ID Kick kanála {channel} sa nepodarilo zistiť (HTTP {status}) – doplní sa z prvého webhooku.': 'ID kanału Kick {channel} nie udało się ustalić (HTTP {status}) – uzupełni się z pierwszego webhooka.',
    'ID Twitch kanála {channel} sa nepodarilo zistiť (HTTP {status}) – adaptér to skúsi znova pri štarte.': 'ID kanału Twitch {channel} nie udało się ustalić (HTTP {status}) – adapter spróbuje ponownie przy starcie.',
    'Kick webhook: verejný kľúč nedostupný, udalosť odmietnutá.': 'Webhook Kicka: klucz publiczny niedostępny, zdarzenie odrzucone.',
    'Kick verejný kľúč sa nepodarilo spracovať: {error}': 'Klucza publicznego Kicka nie udało się przetworzyć: {error}',
    'pywebview chýba, dashboard otvorím v prehliadači.': 'brakuje pywebview, dashboard otworzę w przeglądarce.',
    'Natívne okno zlyhalo, skúsim prehliadač.': 'Natywne okno nie powiodło się, spróbuję przeglądarki.',
    'WS handshake odmietnutý': 'WS handshake odrzucony',
    'WS uzavreté': 'WS zamknięte',
    '[kick] odoslanie správy: HTTP {status}, is_sent={sent}, message_id={message}, type=user, broadcaster_user_id={broadcaster} (kanál {channel}).': '[kick] wysłanie wiadomości: HTTP {status}, is_sent={sent}, message_id={message}, type=user, broadcaster_user_id={broadcaster} (kanał {channel}).',
    '[twitch] odoslanie správy: HTTP {status}, is_sent={sent}, message_id={message} (kanál {channel}).': '[twitch] wysłanie wiadomości: HTTP {status}, is_sent={sent}, message_id={message} (kanał {channel}).',
    '# N1GHT Bot – lokálne tajomstvá. NIKDY nezdieľaj ani neposielaj do chatu!': '# N1GHT Bot – lokalne sekrety. NIGDY nie udostępniaj ani nie wysyłaj na czat!',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Výhra +{bet} bodov! Zostatok: {balance}.': '🎲 @{user} rzucił {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Wygrana +{bet} punktów! Saldo: {balance}.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Prehra -{bet} bodov. Zostatok: {balance}.': '🎲 @{user} rzucił {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Przegrana -{bet} punktów. Saldo: {balance}.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Remíza, stávka sa vracia. Zostatok: {balance}.': '🎲 @{user} rzucił {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Remis, zakład wraca. Saldo: {balance}.',
    '⚔️ Losovanie giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ Losowanie giveaway o {prize} jako BATTLE ROYALE! {count} wojowników wchodzi na arenę, ostatni stojący wygrywa! 🏆',
    '⚔️ Prelosovanie giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ Ponowne losowanie giveaway o {prize} jako BATTLE ROYALE! {count} wojowników wchodzi na arenę, ostatni stojący wygrywa! 🏆',
    '🏆 @{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '🏆 @{user} wygrywa giveaway o {prize}! Gratulacje, odezwij się w ciągu 2 minut, inaczej losujemy ponownie.',
    '🏆 Prelosované! @{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '🏆 Losowano ponownie! @{user} wygrywa giveaway o {prize}! Gratulacje, odezwij się w ciągu 2 minut, inaczej losujemy ponownie.',
    '⏭️ Preskočené: {title}. Ďalšia: {next_title} (@{next_user}).': '⏭️ Pominięto: {title}. Następna: {next_title} (@{next_user}).',
    '⏭️ Preskočené: {title}. Fronta je prázdna.': '⏭️ Pominięto: {title}. Kolejka jest pusta.',
    '🎵 Fronta: {listing} (+{count} ďalších)': '🎵 Kolejka: {listing} (+{count} kolejnych)',
    '@{user}, zadaj stávku v bodoch, napr. !kocky 50': '@{user}, podaj zakład w punktach, np. !kocky 50',
    '@{user}, stávka musí byť {low}–{high} bodov.': '@{user}, zakład musi być {low}–{high} punktów.',
    '@{user}, máš len {balance} bodov, toľko staviť nemôžeš.': '@{user}, masz tylko {balance} punktów, tyle nie możesz postawić.',
    '@{user}, máš len {balance} bodov.': '@{user}, masz tylko {balance} punktów.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}.': '🎲 @{user} rzucił {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}.',
    '{head} Výhra +{bet} bodov! Zostatok: {balance}.': '{head} Wygrana +{bet} punktów! Saldo: {balance}.',
    '{head} Prehra -{bet} bodov. Zostatok: {balance}.': '{head} Przegrana -{bet} punktów. Saldo: {balance}.',
    '{head} Remíza, stávka sa vracia. Zostatok: {balance}.': '{head} Remis, zakład wraca. Saldo: {balance}.',
    '@{user}, použi !coinflip hlava 50 alebo !coinflip znak 50': '@{user}, użyj !coinflip hlava 50 (orzeł) lub !coinflip znak 50 (reszka)',
    'hlava': 'orzeł',
    'znak': 'reszka',
    '🪙 Padla {landed}! @{user} vyhráva +{bet} bodov. Zostatok: {balance}.': '🪙 Wypadł {landed}! @{user} wygrywa +{bet} punktów. Saldo: {balance}.',
    '🪙 Padla {landed}. @{user} prehráva -{bet} bodov. Zostatok: {balance}.': '🪙 Wypadł {landed}. @{user} przegrywa -{bet} punktów. Saldo: {balance}.',
    '@{user}, máš {balance} bodov (úroveň: {level}).': '@{user}, masz {balance} punktów (poziom: {level}).',
    'Zatiaľ nikto nemá body. Skús !kocky 50 🎲': 'Na razie nikt nie ma punktów. Spróbuj !kocky 50 🎲',
    '🏆 Top body: {listing}': '🏆 Top punkty: {listing}',
    '@{user}, použi !duel @meno <stavka>, napr. !duel @kamos 100': '@{user}, użyj !duel @nazwa <zakład>, np. !duel @kolega 100',
    '@{user}, sám so sebou duelovať nemôžeš. 😄': '@{user}, nie możesz pojedynkować się sam ze sobą. 😄',
    '@{user}, už máš čakajúcu výzvu, počkaj na odpoveď.': '@{user}, masz już oczekujące wyzwanie, poczekaj na odpowiedź.',
    '@{user}, @{target} už má čakajúcu výzvu.': '@{user}, @{target} ma już oczekujące wyzwanie.',
    '⚔️ @{user} vyzýva @{target} na duel o {bet} bodov! @{target}, prijmi cez !prijat alebo odmietni cez !odmietnut (máš {timeout} s).': '⚔️ @{user} wyzywa @{target} na pojedynek o {bet} punktów! @{target}, przyjmij przez !prijat lub odrzuć przez !odmietnut (masz {timeout} s).',
    '@{user}, nikto ťa práve nevyzýva na duel.': '@{user}, nikt właśnie nie wyzywa cię na pojedynek.',
    '@{user}, výzva už vypršala, @{challenger} dostal stávku späť.': '@{user}, wyzwanie już wygasło, @{challenger} dostał zakład z powrotem.',
    '@{user}, na duel potrebuješ {bet} bodov, máš len {balance}.': '@{user}, na pojedynek potrzebujesz {bet} punktów, masz tylko {balance}.',
    '⚔️ Duel @{challenger} vs @{user} o {bet} bodov vyhráva @{winner} a berie bank {bank} bodov! Zostatok víťaza: {balance}.': '⚔️ Pojedynek @{challenger} vs @{user} o {bet} punktów wygrywa @{winner} i bierze pulę {bank} punktów! Saldo zwycięzcy: {balance}.',
    '⚔️ @{user} odmietol duel, @{challenger} dostáva {bet} bodov späť.': '⚔️ @{user} odrzucił pojedynek, @{challenger} dostaje {bet} punktów z powrotem.',
    '⚔️ Duelová výzva pre @{target} vypršala, @{challenger} dostáva {bet} bodov späť.': '⚔️ Wyzwanie pojedynkowe dla @{target} wygasło, @{challenger} dostaje {bet} punktów z powrotem.',
    '@{user}, kvíz už beží, odpovedaj v chate!': '@{user}, quiz już trwa, odpowiadaj na czacie!',
    '@{user}, ďalší kvíz bude možný o {wait} s (moderátor ho môže spustiť hneď).': '@{user}, kolejny quiz będzie możliwy za {wait} s (moderator może go uruchomić od razu).',
    '🧠 KVÍZ o {reward} bodov: {question} Odpovedaj v chate, máš {seconds} s. Prvý správny vyhráva!': '🧠 QUIZ o {reward} punktów: {question} Odpowiadaj na czacie, masz {seconds} s. Pierwszy poprawny wygrywa!',
    '🧠 Správne, @{user}! Vyhrávaš {reward} bodov. Zostatok: {balance}.': '🧠 Poprawnie, @{user}! Wygrywasz {reward} punktów. Saldo: {balance}.',
    '🧠 Kvíz skončil bez víťaza. Správna odpoveď: {answer}.': '🧠 Quiz zakończył się bez zwycięzcy. Poprawna odpowiedź: {answer}.',
    '@{user}, lotéria bola pred chvíľou, skús o minútu.': '@{user}, loteria była przed chwilą, spróbuj za minutę.',
    '🎟️ LOTÉRIA o bank! @{user} zakladá lotériu so stávkou {bet} bodov. Prihlás sa cez !loteria (rovnaká stávka), žrebuje sa o {seconds} s. Jeden vstup na meno.': '🎟️ LOTERIA o pulę! @{user} zakłada loterię z zakładem {bet} punktów. Zgłoś się przez !loteria (taki sam zakład), losowanie za {seconds} s. Jedno zgłoszenie na nazwę.',
    '@{user}, lotéria sa práve žrebuje, počkaj na výsledok.': '@{user}, loteria właśnie się losuje, poczekaj na wynik.',
    '@{user}, v lotérii už si, jeden vstup na meno.': '@{user}, już jesteś w loterii, jedno zgłoszenie na nazwę.',
    '@{user}, vstup do lotérie stojí {bet} bodov, máš len {balance}.': '@{user}, wejście do loterii kosztuje {bet} punktów, masz tylko {balance}.',
    '🎟️ @{user} je v lotérii! Bank: {bank} bodov ({count} hráčov).': '🎟️ @{user} jest w loterii! Pula: {bank} punktów ({count} graczy).',
    '🎟️ Lotéria skončila bez žrebovania (len jeden hráč), @{user} dostáva {bet} bodov späť.': '🎟️ Loteria zakończyła się bez losowania (tylko jeden gracz), @{user} dostaje {bet} punktów z powrotem.',
    '🎟️ LOTÉRIU vyhráva @{user} a berie bank {bank} bodov! Zostatok: {balance}. Gratulujeme!': '🎟️ LOTERIĘ wygrywa @{user} i bierze pulę {bank} punktów! Saldo: {balance}. Gratulacje!',
    '!kupit {key} – {price} b.': '!kupit {key} – {price} pkt.',
    '🛒 Obchod za body (máš {balance}): {listing}': '🛒 Sklep za punkty (masz {balance}): {listing}',
    '@{user}, použi !kupit shoutout / vyber-hry / vlastny-prikaz. Ceny ukáže !obchod.': '@{user}, użyj !kupit shoutout / vyber-hry / vlastny-prikaz. Ceny pokaże !obchod.',
    '@{user}, napíš aj čo má príkaz robiť, napr. !kupit vlastny-prikaz !ahoj = pozdrav pre mňa': '@{user}, napisz też, co komenda ma robić, np. !kupit vlastny-prikaz !czesc = pozdrowienie dla mnie',
    '@{user}, napíš aj akú hru chceš, napr. !kupit vyber-hry Minecraft': '@{user}, napisz też, jaką grę chcesz, np. !kupit vyber-hry Minecraft',
    '@{user}, {item} stojí {price} bodov, máš len {balance}. Nič sa ti nestrhlo.': '@{user}, {item} kosztuje {price} punktów, masz tylko {balance}. Nic ci nie odjęto.',
    '📣 SHOUTOUT pre @{user}! Ďakujeme, že si tu s nami v N1GHT komunite, choďte ho podporiť! 🔥 (Zostatok: {balance} bodov.)': '📣 SHOUTOUT dla @{user}! Dziękujemy, że jesteś tu z nami w społeczności N1GHT, idźcie go wesprzeć! 🔥 (Saldo: {balance} punktów.)',
    '🛒 @{user}, kúpené: {item} za {price} bodov. Jay to uvidí v dashboarde a vybaví. Zostatok: {balance} bodov.': '🛒 @{user}, kupione: {item} za {price} punktów. Jay zobaczy to w dashboardzie i załatwi. Saldo: {balance} punktów.',
    '🎮 Príkazy: !kocky <stavka> · !coinflip hlava|znak <stavka> · !duel @meno <stavka> (!prijat/!odmietnut) · !kviz · !loteria <stavka> · !body · !topbody · !obchod · !kupit <polozka> · !zvuk <meno> (!zvuky) · !uroven · !clip · !sr <pieseň> · !discord · !socials': '🎮 Komendy: !kocky <zakład> · !coinflip hlava|znak <zakład> · !duel @nazwa <zakład> (!prijat/!odmietnut) · !kviz · !loteria <zakład> · !body · !topbody · !obchod · !kupit <przedmiot> · !zvuk <nazwa> (!zvuky) · !uroven · !clip · !sr <piosenka> · !discord · !socials',
    '📣 Shoutout v chate (bot ťa hneď pochváli pred všetkými)': '📣 Shoutout na czacie (bot od razu pochwali cię przed wszystkimi)',
    '🎮 Výber hry (Jay si žiadosť pozrie v dashboarde)': '🎮 Wybór gry (Jay obejrzy prośbę w dashboardzie)',
    '✏️ Vlastný príkaz (napíš za položku, čo má robiť)': '✏️ Własna komenda (napisz za przedmiotem, co ma robić)',
    '@{user}, predpoveď môže spustiť len moderátor.': '@{user}, przewidywanie może uruchomić tylko moderator.',
    'Už beží predpoveď, najprv ju ukonči cez !predpoved-koniec <číslo>.': 'Przewidywanie już trwa, najpierw zakończ je przez !predpoved-koniec <liczba>.',
    'Použi: !predpoved Otázka? | možnosť 1 | možnosť 2 (2–5 možností)': 'Użyj: !predpoved Pytanie? | opcja 1 | opcja 2 (2–5 opcji)',
    '🎯 Predpoveď: {question} Možnosti: {listing}. Tipuj cez !tip <číslo> <body>.': '🎯 Przewidywanie: {question} Opcje: {listing}. Obstawiaj przez !tip <liczba> <punkty>.',
    '@{user}, práve nebeží žiadna predpoveď.': '@{user}, właśnie nie trwa żadne przewidywanie.',
    '@{user}, použi !tip <číslo možnosti> <body>, napr. !tip 1 100': '@{user}, użyj !tip <liczba opcji> <punkty>, np. !tip 1 100',
    '@{user}, možnosť musí byť 1–{count}.': '@{user}, opcja musi być 1–{count}.',
    '@{user}, už si tipoval, tip sa nedá meniť.': '@{user}, już obstawiłeś, zakładu nie da się zmienić.',
    '🎯 @{user} tipuje {bet} bodov na „{option}“.': '🎯 @{user} obstawia {bet} punktów na „{option}”.',
    'Práve nebeží žiadna predpoveď.': 'Właśnie nie trwa żadne przewidywanie.',
    '{i}. {option}: {total} b.': '{i}. {option}: {total} pkt.',
    '🎯 {question} Bank: {pool} bodov ({count} tipov). {listing}': '🎯 {question} Pula: {pool} punktów ({count} zakładów). {listing}',
    '@{user}, predpoveď môže ukončiť len moderátor.': '@{user}, przewidywanie może zakończyć tylko moderator.',
    'Zadaj číslo víťaznej možnosti 1–{count}.': 'Podaj liczbę zwycięskiej opcji 1–{count}.',
    '🎯 Správna možnosť: „{option}“. Nikto netipoval správne, stávky sa vracajú.': '🎯 Poprawna opcja: „{option}”. Nikt nie obstawił poprawnie, zakłady wracają.',
    '🎯 Správna možnosť: „{option}“. Bank {pool} bodov si delia: {payouts}': '🎯 Poprawna opcja: „{option}”. Pulę {pool} punktów dzielą: {payouts}',
    '@{user}, anketu môže spustiť len moderátor.': '@{user}, ankietę może uruchomić tylko moderator.',
    'Už beží anketa, najprv ju ukonči cez !anketa-koniec.': 'Ankieta już trwa, najpierw zakończ ją przez !anketa-koniec.',
    'Použi: !anketa Otázka? | možnosť 1 | možnosť 2 (2–5 možností)': 'Użyj: !anketa Pytanie? | opcja 1 | opcja 2 (2–5 opcji)',
    '📊 Anketa: {question} Možnosti: {listing}. Hlasuj cez !hlas <číslo>.': '📊 Ankieta: {question} Opcje: {listing}. Głosuj przez !hlas <liczba>.',
    '@{user}, práve nebeží žiadna anketa.': '@{user}, właśnie nie trwa żadna ankieta.',
    '@{user}, hlasuj číslom 1–{count}, napr. !hlas 1': '@{user}, głosuj liczbą 1–{count}, np. !hlas 1',
    'Práve nebeží žiadna anketa.': 'Właśnie nie trwa żadna ankieta.',
    '📊 {question} Hlasov: {count}. {listing}': '📊 {question} Głosów: {count}. {listing}',
    '@{user}, anketu môže ukončiť len moderátor.': '@{user}, ankietę może zakończyć tylko moderator.',
    '📊 Anketa skončila: {question} Vyhráva „{winners}“ ({best} hlasov). {listing}': '📊 Ankieta zakończyła się: {question} Wygrywa „{winners}” ({best} głosów). {listing}',
    '@{user}, použi !sr <YouTube link alebo názov piesne>': '@{user}, użyj !sr <link YouTube lub nazwa piosenki>',
    '@{user}, fronta je plná ({max} piesní).': '@{user}, kolejka jest pełna ({max} piosenek).',
    '@{user}, vo fronte už máš {mine} piesní (max {max}).': '@{user}, w kolejce masz już {mine} piosenek (maks. {max}).',
    '@{user}, beriem len YouTube linky alebo názov piesne.': '@{user}, przyjmuję tylko linki YouTube lub nazwę piosenki.',
    '@{user}, táto pieseň už vo fronte je.': '@{user}, ta piosenka już jest w kolejce.',
    '🎵 @{user}, pridané do fronty na pozíciu {position}: {title}': '🎵 @{user}, dodano do kolejki na pozycję {position}: {title}',
    '🎵 Fronta je prázdna. Pridaj pieseň cez !sr <link alebo názov>.': '🎵 Kolejka jest pusta. Dodaj piosenkę przez !sr <link lub nazwa>.',
    ' (+{count} ďalších)': ' (+{count} kolejnych)',
    '🎵 Fronta: {listing}{more}': '🎵 Kolejka: {listing}{more}',
    '@{user}, preskočiť pieseň môže len moderátor.': '@{user}, pominąć piosenkę może tylko moderator.',
    '🎵 Fronta je prázdna, nie je čo preskočiť.': '🎵 Kolejka jest pusta, nie ma czego pominąć.',
    ' Ďalšia: {title} (@{user}).': ' Następna: {title} (@{user}).',
    ' Fronta je prázdna.': ' Kolejka jest pusta.',
    '⏭️ Preskočené: {title}.{next}': '⏭️ Pominięto: {title}.{next}',
    '{name} ({price} b.)': '{name} ({price} pkt.)',
    '🔊 Zvuky za body (!zvuk <meno>): {listing}': '🔊 Dźwięki za punkty (!zvuk <nazwa>): {listing}',
    '@{user}, zvuk „{name}“ nepoznám. Zoznam ukáže !zvuky.': '@{user}, dźwięku „{name}” nie znam. Listę pokaże !zvuky.',
    '@{user}, zvuk {name} stojí {price} bodov, máš len {balance}. Nič sa ti nestrhlo.': '@{user}, dźwięk {name} kosztuje {price} punktów, masz tylko {balance}. Nic ci nie odjęto.',
    '@{user}, {reason}. Body sa ti nestrhli.': '@{user}, {reason}. Punktów ci nie odjęto.',
    '@{user}, na zvuk {name} ti chýbajú body.': '@{user}, na dźwięk {name} brakuje ci punktów.',
    '🔊 @{user} púšťa zvuk {name} za {price} bodov! Zostatok: {balance}.': '🔊 @{user} puszcza dźwięk {name} za {price} punktów! Saldo: {balance}.',
    '🔫 Laser': '🔫 Laser',
    '⭐ @{user}, úroveň {level} ({balance} bodov). Do úrovne {next_level} ti chýba {missing} bodov.': '⭐ @{user}, poziom {level} ({balance} punktów). Do poziomu {next_level} brakuje ci {missing} punktów.',
    '⭐ @{user}, úroveň {level} ({balance} bodov) – najvyššia úroveň! 🏆': '⭐ @{user}, poziom {level} ({balance} punktów) – najwyższy poziom! 🏆',
    'Nový divák': 'Nowy widz',
    'Pravidelný divák': 'Stały widz',
    'Verný fanúšik': 'Wierny fan',
    'Legenda N1GHT': 'Legenda N1GHT',
    'Divák': 'Widz',
    'Zadaj cenu giveaway.': 'Podaj nagrodę giveaway.',
    'Kľúčové slovo musí byť jedno slovo, napr. !giveaway.': 'Słowo kluczowe musi być jednym słowem, np. !giveaway.',
    'len pre subov/členov': 'tylko dla subów/członków',
    'všetci majú rovnakú šancu': 'wszyscy mają równą szansę',
    'subovia majú väčšiu šancu: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×': 'subowie mają większą szansę: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×',
    'minimálne {points} bodov': 'co najmniej {points} punktów',
    ' Prihlasovanie beží {minutes} minút.': ' Zapisy trwają {minutes} minut.',
    '🎁 GIVEAWAY o {prize}!{suffix} Prihlás sa napísaním {keyword} do chatu.{duration} Veľa šťastia! 🍀': '🎁 GIVEAWAY o {prize}!{suffix} Zgłoś się, wpisując {keyword} na czacie.{duration} Powodzenia! 🍀',
    'Žiadna giveaway práve nebeží.': 'Żaden giveaway właśnie nie trwa.',
    '🎁 Giveaway o {prize} ukončená. Účastníkov: {count}.': '🎁 Giveaway o {prize} zakończony. Uczestników: {count}.',
    '🎁 Prihlasovanie do giveaway o {prize} je uzavreté. Účastníkov: {count}. Losujeme čoskoro! 🍀': '🎁 Zapisy do giveaway o {prize} są zamknięte. Uczestników: {count}. Losujemy wkrótce! 🍀',
    '@{user}, prihlasovanie do giveaway je už uzavreté.': '@{user}, zapisy do giveaway są już zamknięte.',
    '@{user}, táto giveaway je len pre subov/členov. Ďakujeme za podporu! 💜': '@{user}, ten giveaway jest tylko dla subów/członków. Dziękujemy za wsparcie! 💜',
    '@{user}, na giveaway treba aspoň {points} bodov, máš {balance}.': '@{user}, na giveaway potrzeba co najmniej {points} punktów, masz {balance}.',
    '@{user}, meno {user} už je v giveaway prihlásené (z platformy {platform}), jedno meno = jedno prihlásenie.': '@{user}, nazwa {user} jest już zgłoszona do giveaway (z platformy {platform}), jedna nazwa = jedno zgłoszenie.',
    '🎁 @{user} je v hre o {prize}! (účastníkov: {count})': '🎁 @{user} jest w grze o {prize}! (uczestników: {count})',
    'Tier musí byť číslo 0–3.': 'Tier musi być liczbą 0–3.',
    'Taký účastník v giveaway nie je.': 'Takiego uczestnika w giveaway nie ma.',
    'Tier {tier} ⭐': 'Tier {tier} ⭐',
    'sub ⭐': 'sub ⭐',
    'nie sub': 'nie sub',
    '@{user} označený ako {label}.': '@{user} oznaczony jako {label}.',
    'Zatiaľ sa nikto neprihlásil, nie je koho losovať.': 'Na razie nikt się nie zgłosił, nie ma kogo losować.',
    'Všetci účastníci už boli vylosovaní. Spusti novú giveaway, ak chceš losovať znova.': 'Wszyscy uczestnicy zostali już wylosowani. Uruchom nowy giveaway, jeśli chcesz losować ponownie.',
    '🏆 Prelosované! ': '🏆 Losowano ponownie! ',
    '{prefix}@{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '{prefix}@{user} wygrywa giveaway o {prize}! Gratulacje, odezwij się w ciągu 2 minut, inaczej losujemy ponownie.',
    'Na battle animáciu treba aspoň 2 účastníkov. S jedným použi klasické losovanie.': 'Na animację walki potrzeba co najmniej 2 uczestników. Z jednym użyj klasycznego losowania.',
    'Losovanie': 'Losowanie',
    'Prelosovanie': 'Ponowne losowanie',
    '⚔️ {verb} giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ {verb} giveaway o {prize} jako BATTLE ROYALE! {count} wojowników wchodzi na arenę, ostatni stojący wygrywa! 🏆',
    'zakázané slovo: {word}': 'zakazane słowo: {word}',
    'nepovolený link': 'niedozwolony link',
    'priveľa veľkých písmen': 'za dużo wielkich liter',
    'spam (opakované správy)': 'spam (powtarzające się wiadomości)',
    'Pridaj sa na náš Discord! Odkaz nájdeš v popise streamu.': 'Dołącz do naszego Discorda! Link znajdziesz w opisie streama.',
    'Moje sociálne siete nájdeš v popise streamu.': 'Moje sieci społecznościowe znajdziesz w opisie streama.',
    'Setup nájdeš v popise streamu a na Discorde v kanáli odkazy.': 'Setup znajdziesz w opisie streama i na Discordzie w kanale linki.',
    '🔴 Pridaj sa do našej komunity na Discorde! Odkaz je v popise streamu.': '🔴 Dołącz do naszej społeczności na Discordzie! Link jest w opisie streama.',
    '@{user}, prosím dodržiavaj pravidlá chatu.': '@{user}, proszę przestrzegaj zasad czatu.',
    'Ďakujeme za follow, @{user}! Vitaj v N1GHT 🎮': 'Dziękujemy za follow, @{user}! Witaj w N1GHT 🎮',
    'Ďakujeme za sub, @{user}! 🔥': 'Dziękujemy za sub, @{user}! 🔥',
    '@{user} daroval sub pre @{target}! Ďakujeme! 🎁': '@{user} podarował sub dla @{target}! Dziękujemy! 🎁',
    '🚨 RAID! Ďakujeme @{user} za raid s {viewers} divákmi! Choďte ho podporiť: {url} 🔥': '🚨 RAID! Dziękujemy @{user} za raid z {viewers} widzami! Idźcie go wesprzeć: {url} 🔥',
    '💜 Ďakujeme za follow, @{user}! Choďte ho podporiť: {url}': '💜 Dziękujemy za follow, @{user}! Idźcie go wesprzeć: {url}',
    'Udalosť {event_type}: @{user}': 'Zdarzenie {event_type}: @{user}',
    '@{user}, {reason}.': '@{user}, {reason}.',
    'Nastavenia': 'Ustawienia',
    'Pripojenie platforiem': 'Łączenie platform',
    '⚙️ Aplikácia a mobil': '⚙️ Aplikacja i telefon',
    'Modrý oceán': 'Niebieski ocean',
    'Hlboká modrá s tyrkysovým akcentom': 'Głęboki niebieski z turkusowym akcentem',
    'Lesná zelená': 'Leśna zieleń',
    'Tmavozelený pokojný vzhľad': 'Spokojny ciemnozielony wygląd',
    'Západ slnka': 'Zachód słońca',
    'Oranžovo-ružový gradient': 'Pomarańczowo-różowy gradient',
    'Retro béžová': 'Retro beż',
    'Svetlý retro papierový štýl': 'Jasny retro papierowy styl',
    'Nová kategória Nastavenia: jazyk, téma vzhľadu, nastavenia aplikácie, ovládanie z mobilu a heslo dashboardu sú teraz prehľadne na jednom mieste. V Pripojení platforiem ostalo len pripojenie Kicku, Twitchu, YouTube a tunela.': 'Nowa kategoria Ustawienia: język, motyw wyglądu, ustawienia aplikacji, sterowanie z telefonu i hasło dashboardu są teraz przejrzyście w jednym miejscu. W Łączeniu platform zostało tylko łączenie Kicka, Twitcha, YouTube i tunelu.',
    'Dva nové jazyky: čeština a nemčina pre dashboard aj správy bota do chatu, popri slovenčine a angličtine.': 'Dwa nowe języki: czeski i niemiecki dla dashboardu i wiadomości bota na czacie, obok słowackiego i angielskiego.',
    'Štyri nové témy vzhľadu: Modrý oceán, Lesná zelená, Západ slnka a Retro béžová.': 'Cztery nowe motywy wyglądu: Niebieski ocean, Leśna zieleń, Zachód słońca i Retro beż.',
    'Deutsch': 'Deutsch',
    'Čeština': 'Čeština',
    '⚙️': '⚙️',
}

# 1.3.0: analytika, planovac, zaloha, diagnostika, demo
TRANSLATIONS.update({'Analytika': 'Analityka',
 'Cooldown na toho istého raidera (s)': 'Cooldown dla tego samego raidera (s)',
 'Diváci, followeri, najaktívnejší ľudia v chate a najpoužívanejšie príkazy. Dáta sa ukladajú len lokálne na tvojom PC.': 'Widzowie, '
                                                                                                                          'obserwujący, '
                                                                                                                          'najaktywniejsze '
                                                                                                                          'osoby '
                                                                                                                          'na '
                                                                                                                          'czacie '
                                                                                                                          'i '
                                                                                                                          'najczęściej '
                                                                                                                          'używane '
                                                                                                                          'komendy. '
                                                                                                                          'Dane '
                                                                                                                          'są '
                                                                                                                          'zapisywane '
                                                                                                                          'tylko '
                                                                                                                          'lokalnie '
                                                                                                                          'na '
                                                                                                                          'Twoim '
                                                                                                                          'PC.',
 'Dátum a čas': 'Data i godzina',
 'Jedným kliknutím si stiahneš zálohu nastavení, bodov a príkazov do jedného súboru. Tokeny a heslá v zálohe nie sú, tie ostávajú len na tvojom PC.': 'Jednym '
                                                                                                                                                      'kliknięciem '
                                                                                                                                                      'pobierzesz '
                                                                                                                                                      'kopię '
                                                                                                                                                      'zapasową '
                                                                                                                                                      'ustawień, '
                                                                                                                                                      'punktów '
                                                                                                                                                      'i '
                                                                                                                                                      'komend '
                                                                                                                                                      'do '
                                                                                                                                                      'jednego '
                                                                                                                                                      'pliku. '
                                                                                                                                                      'Tokenów '
                                                                                                                                                      'i '
                                                                                                                                                      'haseł '
                                                                                                                                                      'nie '
                                                                                                                                                      'ma '
                                                                                                                                                      'w '
                                                                                                                                                      'kopii; '
                                                                                                                                                      'zostają '
                                                                                                                                                      'tylko '
                                                                                                                                                      'na '
                                                                                                                                                      'Twoim '
                                                                                                                                                      'PC.',
 'Magyar': 'Magyar',
 'Min. počet divákov raidu': 'Min. liczba widzów raidu',
 'Naplánuj stream a bot pred ním pošle oznámenie do chatu a do Discord modulu (60 a 15 minút pred začiatkom).': 'Zaplanuj '
                                                                                                                'stream, '
                                                                                                                'a '
                                                                                                                'bot '
                                                                                                                'ogłosi '
                                                                                                                'go '
                                                                                                                'na '
                                                                                                                'czacie '
                                                                                                                'i '
                                                                                                                'w '
                                                                                                                'module '
                                                                                                                'Discord '
                                                                                                                '(60 '
                                                                                                                'i '
                                                                                                                '15 '
                                                                                                                'minut '
                                                                                                                'przed '
                                                                                                                'rozpoczęciem).',
 'Názov streamu': 'Tytuł streamu',
 'Obdobie (dni)': 'Okres (dni)',
 'Obnoviť': 'Odśwież',
 'Obnoviť zo zálohy (súbor)': 'Przywróć z kopii zapasowej (plik)',
 'Plánovač': 'Planer',
 'Polski': 'Polski',
 'Skontroluje Twitch token a povolenie na klipy, ngrok tunel, Spotify widget a Discord modul. Tokeny sa nikdy nezobrazujú.': 'Sprawdza '
                                                                                                                             'token '
                                                                                                                             'Twitcha '
                                                                                                                             'i '
                                                                                                                             'uprawnienie '
                                                                                                                             'do '
                                                                                                                             'klipów, '
                                                                                                                             'tunel '
                                                                                                                             'ngrok, '
                                                                                                                             'widget '
                                                                                                                             'Spotify '
                                                                                                                             'i '
                                                                                                                             'moduł '
                                                                                                                             'Discord. '
                                                                                                                             'Tokeny '
                                                                                                                             'nigdy '
                                                                                                                             'nie '
                                                                                                                             'są '
                                                                                                                             'pokazywane.',
 'Stíšiť uvítania po raide (sekundy, 0 = vypnuté)': 'Wycisz powitania po raidzie (sekundy, 0 = '
                                                    'wyłączone)',
 'Veľké tlačidlá počas streamu: giveaway, anketa a zvuky. PC aj tunel musia bežať.': 'Duże '
                                                                                     'przyciski '
                                                                                     'podczas '
                                                                                     'streamu: '
                                                                                     'giveaway, '
                                                                                     'ankieta i '
                                                                                     'dźwięki. PC '
                                                                                     'i tunel '
                                                                                     'muszą '
                                                                                     'działać.',
 'Vlastná farba akcentu (podľa tvojho kanála)': 'Własny kolor akcentu (dopasowany do Twojego '
                                                'kanału)',
 'Vyskúšaj zvukové alerty, follower goal, follow shoutout a loyalty úrovne bez živého streamu. Demo nič neposiela do chatu divákom.': 'Wypróbuj '
                                                                                                                                      'alerty '
                                                                                                                                      'dźwiękowe, '
                                                                                                                                      'cel '
                                                                                                                                      'obserwujących, '
                                                                                                                                      'follow '
                                                                                                                                      'shoutout '
                                                                                                                                      'i '
                                                                                                                                      'poziomy '
                                                                                                                                      'loyalty '
                                                                                                                                      'bez '
                                                                                                                                      'streamu '
                                                                                                                                      'na '
                                                                                                                                      'żywo. '
                                                                                                                                      'Demo '
                                                                                                                                      'nic '
                                                                                                                                      'nie '
                                                                                                                                      'wysyła '
                                                                                                                                      'widzom '
                                                                                                                                      'na '
                                                                                                                                      'czacie.',
 'Zrušiť vlastnú farbu': 'Usuń własny kolor',
 'napr. GTA RP večer': 'np. wieczór GTA RP',
 '⏹️ Stop giveaway': '⏹️ Zatrzymaj giveaway',
 '➕ Pridať stream': '➕ Dodaj stream',
 '⬆️ Obnoviť zálohu': '⬆️ Przywróć kopię',
 '⬇️ Stiahnuť zálohu': '⬇️ Pobierz kopię',
 '⭐ Test loyalty úrovne': '⭐ Test poziomu loyalty',
 '🎁 Štart giveaway': '🎁 Start giveaway',
 '🎯 Test follower goal': '🎯 Test celu obserwujących',
 '🏆 Losovať': '🏆 Losuj',
 '💜 Test follow shoutoutu': '💜 Test follow shoutoutu',
 '💬 Test Discord modulu': '💬 Test modułu Discord',
 '💾 Záloha a obnova nastavení': '💾 Kopia zapasowa i przywracanie ustawień',
 '📈': '📈',
 '📈 Analytika streamu': '📈 Analityka streamu',
 '📊 Nová anketa': '📊 Nowa ankieta',
 '📊 Ukončiť anketu': '📊 Zakończ ankietę',
 '📱 Rýchle akcie z mobilu': '📱 Szybkie akcje z telefonu',
 '🔊 Fanfára': '🔊 Fanfara',
 '🔊 Test zvuku': '🔊 Test dźwięku',
 '🗓️': '🗓️',
 '🗓️ Plánovač streamov': '🗓️ Planer streamów',
 '🧪 Testovací režim bez streamu': '🧪 Tryb testowy bez streamu',
 '🩺 Diagnostika pripojenia': '🩺 Diagnostyka połączenia',
 '🩺 Skontrolovať pripojenie': '🩺 Sprawdź połączenie',
 'Diagnostika pripojenia v Pripojení platforiem: kontrola Twitch tokenu a povolenia na klipy, ngrok tunela, Spotify widgetu a Discord modulu s presným postupom opravy.': 'Diagnostyka '
                                                                                                                                                                          'połączenia '
                                                                                                                                                                          'w '
                                                                                                                                                                          'Połączeniach '
                                                                                                                                                                          'platform: '
                                                                                                                                                                          'sprawdza '
                                                                                                                                                                          'token '
                                                                                                                                                                          'Twitcha '
                                                                                                                                                                          'i '
                                                                                                                                                                          'uprawnienie '
                                                                                                                                                                          'do '
                                                                                                                                                                          'klipów, '
                                                                                                                                                                          'tunel '
                                                                                                                                                                          'ngrok, '
                                                                                                                                                                          'widget '
                                                                                                                                                                          'Spotify '
                                                                                                                                                                          'i '
                                                                                                                                                                          'moduł '
                                                                                                                                                                          'Discord, '
                                                                                                                                                                          'z '
                                                                                                                                                                          'dokładnymi '
                                                                                                                                                                          'krokami '
                                                                                                                                                                          'naprawy.',
 'Testovací režim bez streamu: zvukové alerty, follower goal, follow shoutout, loyalty úrovne a Discord modul sa dajú vyskúšať z dashboardu.': 'Tryb '
                                                                                                                                               'testowy '
                                                                                                                                               'bez '
                                                                                                                                               'streamu: '
                                                                                                                                               'alerty '
                                                                                                                                               'dźwiękowe, '
                                                                                                                                               'cel '
                                                                                                                                               'obserwujących, '
                                                                                                                                               'follow '
                                                                                                                                               'shoutout, '
                                                                                                                                               'poziomy '
                                                                                                                                               'loyalty '
                                                                                                                                               'i '
                                                                                                                                               'moduł '
                                                                                                                                               'Discord '
                                                                                                                                               'można '
                                                                                                                                               'wypróbować '
                                                                                                                                               'z '
                                                                                                                                               'dashboardu.',
 'Záloha a obnova nastavení jedným kliknutím v Nastaveniach (bez tokenov a hesiel).': 'Kopia '
                                                                                      'zapasowa i '
                                                                                      'przywracanie '
                                                                                      'ustawień '
                                                                                      'jednym '
                                                                                      'kliknięciem '
                                                                                      'w '
                                                                                      'Ustawieniach '
                                                                                      '(bez '
                                                                                      'tokenów i '
                                                                                      'haseł).',
 'Nová kategória Analytika: diváci, followeri, najaktívnejší v chate a najpoužívanejšie príkazy.': 'Nowa '
                                                                                                   'kategoria '
                                                                                                   'Analityka: '
                                                                                                   'widzowie, '
                                                                                                   'obserwujący, '
                                                                                                   'najaktywniejsi '
                                                                                                   'na '
                                                                                                   'czacie '
                                                                                                   'i '
                                                                                                   'najczęściej '
                                                                                                   'używane '
                                                                                                   'komendy.',
 'Dva nové jazyky: poľština a maďarčina pre dashboard aj správy bota do chatu.': 'Dwa nowe języki: '
                                                                                 'polski i '
                                                                                 'węgierski dla '
                                                                                 'dashboardu i '
                                                                                 'wiadomości bota '
                                                                                 'na czacie.',
 'Vlastná farba akcentu podľa tvojho kanála v Nastaveniach, popri ôsmich témach vzhľadu.': 'Własny '
                                                                                           'kolor '
                                                                                           'akcentu '
                                                                                           'dopasowany '
                                                                                           'do '
                                                                                           'Twojego '
                                                                                           'kanału '
                                                                                           'w '
                                                                                           'Ustawieniach, '
                                                                                           'obok '
                                                                                           'ośmiu '
                                                                                           'motywów '
                                                                                           'wyglądu.',
 'Mobilné rýchle akcie v Prehľade: giveaway, anketa a zvuky veľkými tlačidlami.': 'Mobilne szybkie '
                                                                                  'akcje w '
                                                                                  'Przeglądzie: '
                                                                                  'giveaway, '
                                                                                  'ankieta i '
                                                                                  'dźwięki dużymi '
                                                                                  'przyciskami.',
 'Plánovač streamov: oznámenia pred streamom do chatu a Discord modulu.': 'Planer streamów: '
                                                                          'ogłoszenia przed '
                                                                          'streamem na czacie i w '
                                                                          'module Discord.',
 'Automatické obnovenie Twitch a Kick tokenov s jasným upozornením v dashboarde, keď obnova zlyhá a treba sa pripojiť znova.': 'Automatyczne '
                                                                                                                               'odnawianie '
                                                                                                                               'tokenów '
                                                                                                                               'Twitcha '
                                                                                                                               'i '
                                                                                                                               'Kicka '
                                                                                                                               'z '
                                                                                                                               'wyraźnym '
                                                                                                                               'ostrzeżeniem '
                                                                                                                               'w '
                                                                                                                               'dashboardzie, '
                                                                                                                               'gdy '
                                                                                                                               'odnowienie '
                                                                                                                               'się '
                                                                                                                               'nie '
                                                                                                                               'powiedzie '
                                                                                                                               'i '
                                                                                                                               'trzeba '
                                                                                                                               'połączyć '
                                                                                                                               'się '
                                                                                                                               'ponownie.',
 'Spotify widget sa nájde aj vo vnorenom priečinku, server.py už nemusí byť priamo v nastavenej ceste.': 'Widget '
                                                                                                         'Spotify '
                                                                                                         'jest '
                                                                                                         'teraz '
                                                                                                         'znajdowany '
                                                                                                         'także '
                                                                                                         'w '
                                                                                                         'zagnieżdżonym '
                                                                                                         'folderze; '
                                                                                                         'server.py '
                                                                                                         'nie '
                                                                                                         'musi '
                                                                                                         'już '
                                                                                                         'być '
                                                                                                         'bezpośrednio '
                                                                                                         'w '
                                                                                                         'ustawionej '
                                                                                                         'ścieżce.',
 'Shoutouty a uvítania: minimálny počet divákov raidu, cooldown na raidera a stíšenie individuálnych uvítaní po raide.': 'Shoutouty '
                                                                                                                         'i '
                                                                                                                         'powitania: '
                                                                                                                         'minimalna '
                                                                                                                         'liczba '
                                                                                                                         'widzów '
                                                                                                                         'raidu, '
                                                                                                                         'cooldown '
                                                                                                                         'dla '
                                                                                                                         'raidera '
                                                                                                                         'i '
                                                                                                                         'wyciszanie '
                                                                                                                         'pojedynczych '
                                                                                                                         'powitań '
                                                                                                                         'po '
                                                                                                                         'raidzie.'})

# 1.3.0 rozlozenie
TRANSLATIONS.update({'🧭 Rozloženie aplikácie': '🧭 Układ aplikacji',
 'Vyber si vzhľad a rozloženie dashboardu. Téma a farby sa nastavujú nezávisle nižšie, takže každé rozloženie funguje s každou témou vrátane svetlých.': 'Wybierz '
                                                                                                                                                         'wygląd '
                                                                                                                                                         'i '
                                                                                                                                                         'układ '
                                                                                                                                                         'dashboardu. '
                                                                                                                                                         'Motyw '
                                                                                                                                                         'i '
                                                                                                                                                         'kolory '
                                                                                                                                                         'ustawiasz '
                                                                                                                                                         'niezależnie '
                                                                                                                                                         'poniżej, '
                                                                                                                                                         'więc '
                                                                                                                                                         'każdy '
                                                                                                                                                         'układ '
                                                                                                                                                         'działa '
                                                                                                                                                         'z '
                                                                                                                                                         'każdym '
                                                                                                                                                         'motywem, '
                                                                                                                                                         'także '
                                                                                                                                                         'jasnym.',
 'Moderný sidebar': 'Nowoczesny sidebar',
 'Bočné menu a karty ako v návrhu 1': 'Menu boczne i karty jak w projekcie 1',
 'Stream kokpit': 'Kokpit streamu',
 'Horné menu a veľké tlačidlá ako v návrhu 2': 'Górne menu i duże przyciski jak w projekcie 2',
 'Minimalistický': 'Minimalistyczny',
 'Čisté horné menu a vzdušné karty ako v návrhu 3': 'Czyste górne menu i przestronne karty jak w '
                                                    'projekcie 3',
 'Gaming widgety': 'Widgety gamingowe',
 'Úzky ikonový pás a widget karty ako v návrhu 4': 'Wąski pasek ikon i karty widgetów jak w '
                                                   'projekcie 4',
 'Štyri rozloženia aplikácie v Nastaveniach: Moderný sidebar, Stream kokpit, Minimalistický a Gaming widgety. Rozloženie sa kombinuje s každou témou a farbami vrátane svetlých.': 'Cztery '
                                                                                                                                                                                   'układy '
                                                                                                                                                                                   'aplikacji '
                                                                                                                                                                                   'w '
                                                                                                                                                                                   'Ustawieniach: '
                                                                                                                                                                                   'Nowoczesny '
                                                                                                                                                                                   'sidebar, '
                                                                                                                                                                                   'Kokpit '
                                                                                                                                                                                   'streamu, '
                                                                                                                                                                                   'Minimalistyczny '
                                                                                                                                                                                   'i '
                                                                                                                                                                                   'Widgety '
                                                                                                                                                                                   'gamingowe. '
                                                                                                                                                                                   'Układ '
                                                                                                                                                                                   'łączy '
                                                                                                                                                                                   'się '
                                                                                                                                                                                   'z '
                                                                                                                                                                                   'każdym '
                                                                                                                                                                                   'motywem '
                                                                                                                                                                                   'i '
                                                                                                                                                                                   'kolorami, '
                                                                                                                                                                                   'także '
                                                                                                                                                                                   'jasnymi.'})
TRANSLATIONS.update({'Naše N1GHT logo v hlavičke, bočnom paneli, prihlasovacej stránke a ikonách aplikácie vo všetkých rozloženiach a témach.': 'Nasze '
                                                                                                                            'logo '
                                                                                                                            'N1GHT '
                                                                                                                            'w '
                                                                                                                            'nagłówku, '
                                                                                                                            'panelu '
                                                                                                                            'bocznym, '
                                                                                                                            'stronie '
                                                                                                                            'logowania '
                                                                                                                            'i '
                                                                                                                            'ikonach '
                                                                                                                            'aplikacji '
                                                                                                                            'w '
                                                                                                                            'każdym '
                                                                                                                            'układzie '
                                                                                                                            'i '
                                                                                                                            'motywie.'})
TRANSLATIONS.update({'N1GHT Bot': 'N1GHT Bot', 'N1GHT logo': 'N1GHT logo'})
