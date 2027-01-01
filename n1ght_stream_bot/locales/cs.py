"""České překlady. Klíč = slovenský zdrojový text/šablona.

Pořadí odpovídá anglickému slovníku (UI, server/widgety/patch notes,
bot zprávy) – na pořadí záleží při pattern matchingu
``translate_message()``: konkrétní složené šablony jsou před
obecnou ``@{user}, {reason}.`` na konci.
"""

TRANSLATIONS: dict[str, str] = {
    '!body': '!body',
    '!clip': '!clip',
    '!clip zapnutý': '!clip zapnutý',
    '!duel @meno <stavka>': '!duel @jmeno <sazka>',
    '!help': '!help',
    '!kupit <polozka>': '!kupit <polozka>',
    '!kviz': '!kviz',
    '!loteria <stavka>': '!loteria <sazka>',
    '!obchod': '!obchod',
    '!ping': '!ping',
    '!uroven': '!uroven',
    '!zvuk fanfara': '!zvuk fanfara',
    '!zvuky': '!zvuky',
    "${escHtml(h.time)} · ${escHtml(h.prize)} · 🏆 @${escHtml(h.winner)} (${escHtml(h.platform)})${h.redraw?' · prelosované':''}": "${escHtml(h.time)} · ${escHtml(h.prize)} · 🏆 @${escHtml(h.winner)} (${escHtml(h.platform)})${h.redraw?' · přelosováno':''}",
    '&arena=night|winter|lava': '&arena=night|winter|lava',
    '&sound=1': '&sound=1',
    '(520×140).': '(520×140).',
    '(General Information) a': '(General Information) a',
    '(Setup sa uloží sám), v Kick Developer aplikácii zapni webhooky a nastav webhook URL na': '(Setup se uloží sám), v Kick Developer aplikaci zapni webhooky a nastav webhook URL na',
    '(arénu ukážky vieš prepnúť aj parametrom': '(arénu ukázky můžeš přepnout i parametrem',
    '(bez nich nefunguje uvítanie a príkazy).': '(bez nich nefunguje uvítání a příkazy).',
    '(cez ngrok doménu, ak ju máš vyplnenú vyššie – adresa sa tu sama prepíše). 6. Client ID a Client Secret vlož do polí vyššie, ulož a klikni Pripojiť YouTube. Bot potom sám nájde live chat tvojho vysielania; príkazy fungujú, keď stream beží. Poznámka: YouTube API má dennú kvótu, pri veľmi dlhých streamoch môže chat ku koncu dňa prestať odpovedať – v Logoch to uvidíš.': '(přes ngrok doménu, pokud ji máš vyplněnou výše – adresa se tu sama přepíše). 6. Client ID a Client Secret vlož do polí výše, ulož a klikni Připojit YouTube. Bot pak sám najde live chat tvého vysílání; příkazy fungují, když stream běží. Poznámka: YouTube API má denní kvótu, při velmi dlouhých streamech může chat ke konci dne přestat odpovídat – v Logech to uvidíš.',
    '(follower sa z chatu overiť nedá, platformy to neposielajú)': '(followera z chatu ověřit nejde, platformy to neposílají)',
    '(nové oprávnenie clips:edit) a kanál musí byť live.': '(nové oprávnění clips:edit) a kanál musí být live.',
    '(otázka o body, prvý správny v chate vyhráva, cooldown 5 minút, moderátor hneď),': '(otázka o body, první správný v chatu vyhrává, cooldown 5 minut, moderátor hned),',
    '(pozadie je priehľadné). Zmeny sa vo widgete prejavia samy do pár sekúnd.': '(pozadí je průhledné). Změny se ve widgetu projeví samy do pár sekund.',
    '(pozadie je priehľadné, mimo bitky je widget neviditeľný). Ukážka bez giveaway:': '(pozadí je průhledné, mimo bitku je widget neviditelný). Ukázka bez giveaway:',
    '(pozadie priehľadné). Počet sa berie z API platformy, kde to ide (Twitch/Kick/YouTube), inak z ručného počtu nižšie.': '(pozadí průhledné). Počet se bere z API platformy, kde to jde (Twitch/Kick/YouTube), jinak z ručního počtu níže.',
    '(pozadie priehľadné). Vstavané zvuky: fanfara, bubon, zvon, minca, laser, potlesk. Vlastné zvuky: vlož .mp3/.wav/.ogg do priečinka': '(pozadí průhledné). Vestavěné zvuky: fanfara, bubon, zvon, minca, laser, potlesk. Vlastní zvuky: vlož .mp3/.wav/.ogg do složky',
    '(prepínač nižšie) a URL sa nezmení – klikať už netreba. Ak ngrok polia necháš prázdne, použije sa cloudflared quick tunnel, ale jeho URL sa po každom spustení mení a v Kicku ju treba aktualizovať. Nakoniec skontroluj, že v kategórii': '(přepínač níže) a URL se nezmění – klikat už netřeba. Pokud ngrok pole necháš prázdná, použije se cloudflared quick tunnel, ale jeho URL se po každém spuštění mění a v Kicku ji je třeba aktualizovat. Nakonec zkontroluj, že v kategorii',
    '(prihlasovanie minútu, jeden vstup na meno, víťaz berie bank). Zoznam príkazov pre divákov:': '(přihlašování minutu, jeden vstup na jméno, vítěz bere bank). Seznam příkazů pro diváky:',
    '(prijatie !prijat, odmietnutie !odmietnut, výzva vyprší po minúte a stávka sa vráti),': '(přijetí !prijat, odmítnutí !odmietnut, výzva vyprší po minutě a sázka se vrátí),',
    '(sekcia Platformy) je': '(sekce Platformy) je',
    '), klikni Importovať, appku zavri a znova otvor. Potom môžeš starý priečinok vymazať.': '), klikni Importovat, appku zavři a znovu otevři. Pak můžeš starou složku smazat.',
    '). Výherca sa losuje vopred podľa šancí, animácia je len vizualizácia – posledný zostávajúci bojovník je vylosovaný výherca a do chatu sa oznámi až po skončení animácie.': '). Výherce se losuje předem podle šancí, animace je jen vizualizace – poslední zbývající bojovník je vylosovaný výherce a do chatu se oznámí až po skončení animace.',
    '+ Pridať príkaz': '+ Přidat příkaz',
    '+ Pridať časovač': '+ Přidat časovač',
    '+ tvoje vlastné príkazy zo stream bota).': '+ tvoje vlastní příkazy ze stream bota).',
    ', ceny ukáže': ', ceny ukáže',
    ', inak bot jej príkazy a udalosti ignoruje (aj keď je pripojená v kategórii 🔌 Setup). Po zmene klikni': ', jinak bot její příkazy a události ignoruje (i když je připojená v kategorii 🔌 Setup). Po změně klikni',
    ', klikni': ', klikni',
    ', nad ending scénu (pozadie je priehľadné, mimo prehrávania je widget neviditeľný). Ukážka:': ', nad ending scénu (pozadí je průhledné, mimo přehrávání je widget neviditelný). Ukázka:',
    ', pomenuj ju napr. N1GHT Bot.': ', pojmenuj ji např. N1GHT Bot.',
    ', strhnú sa mu body a zvuk zaznie v OBS widgete. Pridaj Browser Source': ', strhnou se mu body a zvuk zazní v OBS widgetu. Přidej Browser Source',
    ', ulož.': ', ulož.',
    ', veľkosť': ', velikost',
    ', vyber kanály a klikni': ', vyber kanály a klikni',
    ', vyber svoj server a potvrď oprávnenia.': ', vyber svůj server a potvrď oprávnění.',
    ', zostatok a úroveň ukáže aj': ', zůstatek a úroveň ukáže i',
    ', zvuk parametrom': ', zvuk parametrem',
    '.': '.',
    '. 3.': '. 3.',
    '. 4.': '. 4.',
    '. 5. Do': '. 5. Do',
    '. Botovi daj v kanáli moderátora.': '. Botovi dej v kanálu moderátora.',
    '. Potom sa tunel po každom štarte bota spustí': '. Pak se tunel po každém startu bota spustí',
    '. Pridaj Browser Source': '. Přidej Browser Source',
    '. Pripojenie platformy v kategórii 🔌 Setup ju zapne automaticky.': '. Připojení platformy v kategorii 🔌 Setup ji zapne automaticky.',
    '. Shoutout bot pošle hneď sám, výber hry a vlastný príkaz sa zaznamenajú nižšie, aby si ich vybavil.': '. Shoutout bot pošle hned sám, výběr hry a vlastní příkaz se zaznamenají níže, abys je vyřídil.',
    '.env': '.env',
    '.panel{display:grid}aside .tab{display:none}': '.panel{display:grid}aside .tab{display:none}',
    '0 mien': '0 jmen',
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
    'Akcia': 'Akce',
    'Ako to funguje na platformách:': 'Jak to funguje na platformách:',
    'Aktivita sa počíta za posledných (minút)': 'Aktivita se počítá za posledních (minut)',
    'Aktualizovať': 'Aktualizovat',
    'Aktualizácia zlyhala, stará verzia beží ďalej.': 'Aktualizace selhala, stará verze běží dál.',
    'Aktualizácie: appka po štarte sama skontroluje GitHub a ak je novšia verzia, hore vyskočí banner s tlačidlom Aktualizovať. Nastavenia a body ostanú zachované. Keď appka beží v tray, otvoríš ju kliknutím na ikonu N1GHT pri hodinách, tam ju vieš aj ukončiť.': 'Aktualizace: appka po startu sama zkontroluje GitHub a pokud je novější verze, nahoře vyskočí banner s tlačítkem Aktualizovat. Nastavení a body zůstanou zachované. Když appka běží v tray, otevřeš ji kliknutím na ikonu N1GHT u hodin, tam ji můžeš i ukončit.',
    'Aktívni diváci v chate dostávajú pravidelne body navyše (platformy zoznam divákov botovi nedávajú, preto sa počíta aktivita v chate). Úroveň si divák pozrie cez': 'Aktivní diváci v chatu dostávají pravidelně body navíc (platformy seznam diváků botovi nedávají, proto se počítá aktivita v chatu). Úroveň si divák prohlédne přes',
    'Aplikácia: dev.twitch.tv/console (bot účet). Twitch vyžaduje HTTPS, preto Redirect URI nastav presne na': 'Aplikace: dev.twitch.tv/console (bot účet). Twitch vyžaduje HTTPS, proto Redirect URI nastav přesně na',
    'Aplikácia: kick.com → Settings → Developer. Redirect URI nastav presne na': 'Aplikace: kick.com → Settings → Developer. Redirect URI nastav přesně na',
    'Appka má všetky funkcie, staré aj nové. Tvoje osobné pripojenia (Kick/Twitch, heslo, ngrok doména) a body sú ale len v starom priečinku bota. Sem vlož cestu k starému priečinku (napr.': 'Appka má všechny funkce, staré i nové. Tvoje osobní připojení (Kick/Twitch, heslo, ngrok doména) a body jsou ale jen ve staré složce bota. Sem vlož cestu ke staré složce (např.',
    'Authorized redirect URIs': 'Authorized redirect URIs',
    'BOT': 'BOT',
    'Battle animácia pre OBS:': 'Battle animace pro OBS:',
    'Beží len keď beží táto appka na PC': 'Běží jen když běží tato appka na PC',
    'Blokovať CAPS': 'Blokovat CAPS',
    'Blokovať cudzie linky': 'Blokovat cizí linky',
    'Blokovať spam (opakované správy)': 'Blokovat spam (opakované zprávy)',
    'Body za interval': 'Body za interval',
    'Bot': 'Bot',
    'Brať počet z API platformy (keď sa dá)': 'Brát počet z API platformy (když to jde)',
    'C:\\Users\\tvoje-meno\\Desktop\\N1GHT Bot\\n1ght-stream-bot': 'C:\\Users\\tvoje-jmeno\\Desktop\\N1GHT Bot\\n1ght-stream-bot',
    'CAPS: min. dĺžka správy': 'CAPS: min. délka zprávy',
    'CAPS: podiel veľkých písmen (0–1)': 'CAPS: podíl velkých písmen (0–1)',
    'Cena': 'Cena',
    'Cena zvuku (body)': 'Cena zvuku (body)',
    'Cena: shoutout': 'Cena: shoutout',
    'Cena: vlastny-prikaz': 'Cena: vlastny-prikaz',
    'Cena: vyber-hry': 'Cena: vyber-hry',
    'Cesta k priečinku widgetu (prázdne = nájsť automaticky vedľa priečinka bota)': 'Cesta ke složce widgetu (prázdné = najít automaticky vedle složky bota)',
    'Cesta k starému priečinku bota': 'Cesta ke staré složce bota',
    'Choď na': 'Jdi na',
    'Cieľ': 'Cíl',
    'Cieľ followerov': 'Cíl followerů',
    'Cooldown (s)': 'Cooldown (s)',
    'Cooldown medzi shoutoutmi (s)': 'Cooldown mezi shoutouty (s)',
    'Cooldown medzi uvítaniami (sekundy)': 'Cooldown mezi uvítáními (sekundy)',
    'Cooldown medzi zvukmi (s)': 'Cooldown mezi zvuky (s)',
    'Cooldown na diváka (s)': 'Cooldown na diváka (s)',
    'Cooldown na toho istého človeka (s)': 'Cooldown na stejného člověka (s)',
    'Credentials → Create credentials → OAuth client ID': 'Credentials → Create credentials → OAuth client ID',
    'Dashboard vieš ovládať aj z telefónu cez tunelovú adresu. Na počítači heslo netreba,': 'Dashboard můžeš ovládat i z telefonu přes tunelovou adresu. Na počítači heslo netřeba,',
    'Detail (voliteľné)': 'Detail (volitelné)',
    'Discord': 'Discord',
    'Discord Application ID': 'Discord Application ID',
    'Discord bot token': 'Discord bot token',
    'Discord modul zapnutý': 'Discord modul zapnutý',
    'Diváci kupujú cez': 'Diváci kupují přes',
    'Divák napíše': 'Divák napíše',
    'Dostupné zvuky:': 'Dostupné zvuky:',
    'Filmové titulky na záver streamu – bot si počas streamu zaznamenáva follow/sub/gift z Kicku a Twitchu a na konci ich prehrá v OBS. Pridaj Browser Source': 'Filmové titulky na závěr streamu – bot si během streamu zaznamenává follow/sub/gift z Kicku a Twitchu a na konci je přehraje v OBS. Přidej Browser Source',
    'Follow': 'Follow',
    'Follow shoutout zapnutý': 'Follow shoutout zapnutý',
    'Fronta je prázdna.': 'Fronta je prázdná.',
    'Gift sub': 'Gift sub',
    'Giveaway': 'Giveaway',
    'Heslo chráni prístup cez tunel (mobil). Na tomto počítači ho zadávať netreba a súčasné heslo tu pri zmene nevyplňuj – stačí nové. Zmena hesla odhlási všetky prihlásené mobily.': 'Heslo chrání přístup přes tunel (mobil). Na tomto počítači ho zadávat netřeba a současné heslo tu při změně nevyplňuj – stačí nové. Změna hesla odhlásí všechny přihlášené mobily.',
    'Hlasitosť (0–1)': 'Hlasitost (0–1)',
    'Hry a body': 'Hry a body',
    'Hry zapnuté (!kocky, !coinflip, !duel, !kviz, !loteria, !body, !topbody, !obchod)': 'Hry zapnuté (!kocky, !coinflip, !duel, !kviz, !loteria, !body, !topbody, !obchod)',
    'ID kanála z výpisu vyššie': 'ID kanálu z výpisu výše',
    'ID roly': 'ID role',
    'ID roly (Discord: Nastavenia servera → Roly → pravý klik → Kopírovať ID, treba Developer Mode)': 'ID role (Discord: Nastavení serveru → Role → pravý klik → Kopírovat ID, je třeba Developer Mode)',
    'Importovať nastavenia': 'Importovat nastavení',
    'Interval (minúty)': 'Interval (minuty)',
    'Interval prepínania (sekundy)': 'Interval přepínání (sekundy)',
    'KICKs': 'KICKs',
    'Kanál oznámení (ID)': 'Kanál oznámení (ID)',
    'Kanál oznámení nastavený, nezabudni Uložiť nastavenia.': 'Kanál oznámení nastavený, nezapomeň Uložit nastavení.',
    'Kanál uvítania (ID)': 'Kanál uvítání (ID)',
    'Kanál uvítania nastavený, nezabudni Uložiť nastavenia.': 'Kanál uvítání nastavený, nezapomeň Uložit nastavení.',
    'Každý': 'Každý',
    'Keď divák prvýkrát napíše do chatu (Kick, Twitch aj YouTube), bot ho raz privíta @menom. Uvítaní si pamätá aj po reštarte, moderátori a ty sa nevítajú. Cooldown chráni chat pred spamom, keď raid prinesie veľa nových ľudí naraz.': 'Když divák poprvé napíše do chatu (Kick, Twitch i YouTube), bot ho jednou přivítá @jménem. Uvítané si pamatuje i po restartu, moderátoři a ty se nevítáte. Cooldown chrání chat před spamem, když raid přivede hodně nových lidí najednou.',
    'Keď niekto dá follow (Twitch EventSub, Kick webhook), bot poďakuje v chate a dá odkaz na jeho kanál. Cooldowny chránia chat pred spamom pri follow botting vlne aj opakovanom follow/unfollow.': 'Když někdo dá follow (Twitch EventSub, Kick webhook), bot poděkuje v chatu a dá odkaz na jeho kanál. Cooldowny chrání chat před spamem při follow botting vlně i opakovaném follow/unfollow.',
    'Keď príde raid, bot poďakuje v chate a dá odkaz na kanál raidera. Funguje na Twitchi (EventSub); Kick oficiálny raid webhook neposiela, tam sa raid automaticky zistiť nedá.': 'Když přijde raid, bot poděkuje v chatu a dá odkaz na kanál raidera. Funguje na Twitchi (EventSub); Kick oficiální raid webhook neposílá, tam se raid automaticky zjistit nedá.',
    'Kick': 'Kick',
    'Kick / Twitch / YouTube kanálov a zapni platformy, ktoré používaš.': 'Kick / Twitch / YouTube kanálů a zapni platformy, které používáš.',
    'Kick a YouTube': 'Kick a YouTube',
    'Kick posiela chat a udalosti na verejnú HTTPS adresu, tvoj PC ju sám nemá – preto treba tunel.': 'Kick posílá chat a události na veřejnou HTTPS adresu, tvůj PC ji sám nemá – proto je třeba tunel.',
    'Kick webhooky (príjem správ z Kicku)': 'Kick webhooky (příjem zpráv z Kicku)',
    'Kontrola aktualizácií zlyhala.': 'Kontrola aktualizací selhala.',
    'Kto môže použiť': 'Kdo může použít',
    'Kľúčové slovo': 'Klíčové slovo',
    'Len moderátori': 'Jen moderátoři',
    'Len pre subov/členov': 'Jen pro suby/členy',
    'Live oznámenia zapnuté': 'Live oznámení zapnutá',
    'Logy': 'Logy',
    'Loyalty zapnuté': 'Loyalty zapnuté',
    'Max. piesní na používateľa': 'Max. písní na uživatele',
    'Max. piesní vo fronte': 'Max. písní ve frontě',
    'Max. stávka': 'Max. sázka',
    'Max. stávka (body)': 'Max. sázka (body)',
    'Meno / handle': 'Jméno / handle',
    'Message Content Intent': 'Message Content Intent',
    'Min. stávka': 'Min. sázka',
    'Min. stávka (body)': 'Min. sázka (body)',
    'Minihry:': 'Minihry:',
    'Minimálne body (0 = bez podmienky)': 'Minimální body (0 = bez podmínky)',
    'Moderovanie': 'Moderování',
    'Moderácia zapnutá': 'Moderace zapnutá',
    'Máš najnovšiu verziu': 'Máš nejnovější verzi',
    'N1GHT': 'N1GHT',
    'N1GHT Bot je zadarmo pre každého streamera. Tokeny a heslá ostávajú len na tvojom PC v súbore': 'N1GHT Bot je zdarma pro každého streamera. Tokeny a hesla zůstávají jen na tvém PC v souboru',
    'Na tej istej stránke zapni': 'Na stejné stránce zapni',
    'Najprv v Setupe vyplň Discord Application ID a ulož.': 'Nejdřív v Setupu vyplň Discord Application ID a ulož.',
    'Najprv vlož cestu k starému priečinku.': 'Nejdřív vlož cestu ke staré složce.',
    'Najprv vyplň ID kanála oznámení.': 'Nejdřív vyplň ID kanálu oznámení.',
    'Najvernejší diváci': 'Nejvěrnější diváci',
    'Nastavenie Spotify': 'Nastavení Spotify',
    'Nastaviť / zmeniť heslo': 'Nastavit / změnit heslo',
    'Načítavam adresu tunela…': 'Načítám adresu tunelu…',
    'Načítavam servery…': 'Načítám servery…',
    'Načítavam…': 'Načítám…',
    'Načítať servery a kanály': 'Načíst servery a kanály',
    'Nepodarilo sa uložiť': 'Nepodařilo se uložit',
    'Nepodarilo sa začať pripojenie.': 'Nepodařilo se začít připojení.',
    'Neskôr': 'Později',
    'New Application': 'New Application',
    'Nižšie klikni': 'Níže klikni',
    'Nižšie v Setupe vyplň ID zo svojich developer aplikácií a pripoj vlastné účty. Odporúčame samostatný bot účet a dať mu v kanáli moderátora.': 'Níže v Setupu vyplň ID ze svých developer aplikací a připoj vlastní účty. Doporučujeme samostatný bot účet a dát mu v kanálu moderátora.',
    'Notifikácie': 'Notifikace',
    'Nové heslo (aspoň 8 znakov)': 'Nové heslo (alespoň 8 znaků)',
    'Nové heslo ešte raz': 'Nové heslo ještě jednou',
    'Now playing pre OBS – Browser Source': 'Now playing pro OBS – Browser Source',
    'Nákupy': 'Nákupy',
    'Návod krok za krokom:': 'Návod krok za krokem:',
    'OAuth consent screen': 'OAuth consent screen',
    'Odhlásiť sa': 'Odhlásit se',
    'Odporúčaný ngrok (pevná adresa):': 'Doporučený ngrok (pevná adresa):',
    'Otvoriť widget': 'Otevřít widget',
    'Pingnúť rolu pri live': 'Pingnout roli při live',
    'Platforma': 'Platforma',
    'Platforma musí byť': 'Platforma musí být',
    'Popisok': 'Popisek',
    'Posielať aj na Discord (webhook z env)': 'Posílat i na Discord (webhook z env)',
    'Posielať odkaz na klip aj na Discord webhook (treba zapnúť aj v Notifikáciách)': 'Posílat odkaz na klip i na Discord webhook (je třeba zapnout i v Notifikacích)',
    'Posielať varovnú správu do chatu': 'Posílat varovnou zprávu do chatu',
    'Poslať testovaciu správu do kanála oznámení': 'Poslat testovací zprávu do kanálu oznámení',
    'Posledné:': 'Poslední:',
    'Potvrdzovať prihlásenie v chate': 'Potvrzovat přihlášení v chatu',
    'Povolené domény (oddeľ čiarkou)': 'Povolené domény (odděl čárkou)',
    'Pozvať bota na server': 'Pozvat bota na server',
    'Pre Twitch webhooky a mobilné ovládanie si vytvor vlastnú ngrok statickú doménu a vyplň ju v Setupe.': 'Pro Twitch webhooky a mobilní ovládání si vytvoř vlastní ngrok statickou doménu a vyplň ji v Setupu.',
    'Prefix príkazov': 'Prefix příkazů',
    'Prehľad': 'Přehled',
    'Prelosovať': 'Přelosovat',
    'Pridať do titulkov': 'Přidat do titulků',
    'Pridať ručne (donate a pod.) – meno': 'Přidat ručně (donate apod.) – jméno',
    'Priečinok:': 'Složka:',
    'Pripojiť Kick': 'Připojit Kick',
    'Pripojiť Twitch': 'Připojit Twitch',
    'Pripojiť YouTube': 'Připojit YouTube',
    'Progres bar do OBS. Pridaj Browser Source': 'Progres bar do OBS. Přidej Browser Source',
    'Príkazy': 'Příkazy',
    'Príkazy zapnuté (!ping, !help + vlastné príkazy)': 'Příkazy zapnuté (!ping, !help + vlastní příkazy)',
    'Príkazy, časované správy a texty si uprav v dashboarde podľa seba. Ak prechádzaš zo starého priečinka bota, použi import nastavení nižšie.': 'Příkazy, časované zprávy a texty si uprav v dashboardu podle sebe. Pokud přecházíš ze staré složky bota, použij import nastavení níže.',
    'Raid shoutout zapnutý': 'Raid shoutout zapnutý',
    'Reset Token': 'Reset Token',
    'Reset zoznamu': 'Reset seznamu',
    'Reštartujem appku…': 'Restartuji appku…',
    'Rovnaká šanca pre všetkých': 'Stejná šance pro všechny',
    'Rozumiem': 'Rozumím',
    'Ručný aktuálny počet (záloha)': 'Ruční aktuální počet (záloha)',
    'Server Members Intent': 'Server Members Intent',
    'Servery načítané, vyber kanály tlačidlami.': 'Servery načtené, vyber kanály tlačítky.',
    'Setup': 'Setup',
    'Setup / Pripojenie': 'Setup / Připojení',
    'Skontrolovať aktualizácie': 'Zkontrolovat aktualizace',
    'Song request': 'Song request',
    'Spam: max. opakovaní': 'Spam: max. opakování',
    'Spam: okno (sekundy)': 'Spam: okno (sekundy)',
    'Spustiť': 'Spustit',
    'Spustiť N1GHT Bot automaticky po prihlásení do Windows': 'Spustit N1GHT Bot automaticky po přihlášení do Windows',
    '⚙️ Nastavenia aplikácie': '⚙️ Nastavení aplikace',
    'Upozornenia na aktualizáciu (banner, keď je novšia verzia)': 'Upozornění na aktualizaci (banner, když je novější verze)',
    'Pri zavretí okna (X) nechať appku bežať na pozadí v tray': 'Při zavření okna (X) nechat appku běžet na pozadí v tray',
    'Nastavenia aplikácie uložené.': 'Nastavení aplikace uložená.',
    'Spustiť giveaway': 'Spustit giveaway',
    'Spustiť tunel': 'Spustit tunel',
    'Spustiť tunel automaticky po štarte bota': 'Spustit tunel automaticky po startu bota',
    'Spúšťať Spotify widget spolu s botom': 'Spouštět Spotify widget spolu s botem',
    'Stav platforiem': 'Stav platforem',
    'Stav tunela:': 'Stav tunelu:',
    'Stav:': 'Stav:',
    'Sub': 'Sub',
    'Sub a jeho tier sa pozná z odznaku v chate; pri účastníkovi nižšie vieš tier nastaviť aj ručne (—/T1/T2/T3) a suba prepnúť ⭐. Pri šanciach podľa tieru majú subovia v battle animácii zlaté brnenie a viac životov podľa váhy tieru, pri rovnakej šanci vyzerajú všetci rovnako. Nastavenie šancí sa ukladá a pri ďalšom otvorení dashboardu sa obnoví.': 'Sub a jeho tier se pozná z odznaku v chatu; u účastníka níže můžeš tier nastavit i ručně (—/T1/T2/T3) a suba přepnout ⭐. Při šancích podle tieru mají subové v battle animaci zlaté brnění a více životů podle váhy tieru, při stejné šanci vypadají všichni stejně. Nastavení šancí se ukládá a při dalším otevření dashboardu se obnoví.',
    'Subovia/členovia + moderátori': 'Subové/členové + moderátoři',
    'Súčasné heslo (len pri zmene z mobilu)': 'Současné heslo (jen při změně z mobilu)',
    'Sťahujem aktualizáciu…': 'Stahuji aktualizaci…',
    'Test user': 'Test user',
    'Text ({channel}, {platform}, {url}, {title})': 'Text ({channel}, {platform}, {url}, {title})',
    'Text ({user} = follower, {url} = odkaz na jeho kanál)': 'Text ({user} = follower, {url} = odkaz na jeho kanál)',
    'Text ({user} = označenie člena)': 'Text ({user} = označení člena)',
    'Text shoutoutu ({user} = raider, {viewers} = počet divákov, {url} = odkaz na jeho kanál)': 'Text shoutoutu ({user} = raider, {viewers} = počet diváků, {url} = odkaz na jeho kanál)',
    'Text správy': 'Text zprávy',
    'Text uvítania ({user} = meno diváka)': 'Text uvítání ({user} = jméno diváka)',
    'Tier 1': 'Tier 1',
    'Tier 2': 'Tier 2',
    'Tier 3': 'Tier 3',
    'Timeout (sekundy)': 'Timeout (sekundy)',
    'Trvanie prihlasovania (minúty, 0 = bez limitu)': 'Trvání přihlašování (minuty, 0 = bez limitu)',
    'Tu zapni modul, klikni': 'Tady zapni modul, klikni',
    'Twitch': 'Twitch',
    'Twitch:': 'Twitch:',
    'Ukladám Setup a spúšťam tunel…': 'Ukládám Setup a spouštím tunel…',
    'Ukončiť': 'Ukončit',
    'Uložené': 'Uložené',
    'Uložené lokálne ✅': 'Uložené lokálně ✅',
    'Uložené ✅': 'Uložené ✅',
    'Uložiť Setup': 'Uložit Setup',
    'Uložiť nastavenia': 'Uložit nastavení',
    'Uvítanie zapnuté': 'Uvítání zapnuté',
    'V kategórii': 'V kategorii',
    'Varovná správa ({user} = meno)': 'Varovná zpráva ({user} = jméno)',
    'Vlastný Discord bot pre tvoj server: uvítanie nových členov, live oznámenia pre tvoje Kick/Twitch/YouTube kanály a príkazy (': 'Vlastní Discord bot pro tvůj server: uvítání nových členů, live oznámení pro tvoje Kick/Twitch/YouTube kanály a příkazy (',
    'Vymazať zoznam outro titulkov?': 'Smazat seznam outro titulků?',
    'Vyplň ID zo svojich developer aplikácií, ulož a klikni Pripojiť. Tokeny sa uložia len do súboru': 'Vyplň ID ze svých developer aplikací, ulož a klikni Připojit. Tokeny se uloží jen do souboru',
    'Váhy tierov suba (× šanca oproti ostatným)': 'Váhy tierů suba (× šance oproti ostatním)',
    'Výnimka pre subov/členov': 'Výjimka pro suby/členy',
    'Vľavo': 'Vlevo',
    'Web application': 'Web application',
    'Widget do OBS, ktorý strieda tvoje siete s ikonami a': 'Widget do OBS, který střídá tvoje sítě s ikonami a',
    'Widget zapnutý': 'Widget zapnutý',
    'Widgety': 'Widgety',
    'Widgety sa vedia spúšťať': 'Widgety se umí spouštět',
    'YouTube': 'YouTube',
    'YouTube (odberatelia)': 'YouTube (odběratelé)',
    'YouTube Data API v3': 'YouTube Data API v3',
    'Zakázané slová (oddeľ čiarkou)': 'Zakázaná slova (odděl čárkou)',
    'Zapnuté (!predpoved, !tip, !anketa, !hlas – spúšťa moderátor)': 'Zapnuté (!predpoved, !tip, !anketa, !hlas – spouští moderátor)',
    'Zapnuté (!sr, !fronta, !skip pre moderátorov)': 'Zapnuté (!sr, !fronta, !skip pro moderátory)',
    'Zapnúť zvuky (meče, dav, fanfáry)': 'Zapnout zvuky (meče, dav, fanfáry)',
    'Zaregistrovať webhooky': 'Zaregistrovat webhooky',
    'Zastaviť': 'Zastavit',
    'Zatiaľ nikto.': 'Zatím nikdo.',
    'Zatiaľ žiadne novinky.': 'Zatím žádné novinky.',
    'Zatiaľ žiadne nákupy.': 'Zatím žádné nákupy.',
    'Zatiaľ žiadne zaznamenané udalosti.': 'Zatím žádné zaznamenané události.',
    'Zatiaľ žiadny víťaz – čaká sa na losovanie.': 'Zatím žádný vítěz – čeká se na losování.',
    'Zavrieť': 'Zavřít',
    'Zvuk battle animácie': 'Zvuk battle animace',
    'Zvukové alerty zapnuté': 'Zvukové alerty zapnuté',
    'a': 'a',
    'a klikni': 'a klikni',
    'a nič netreba znova nastavovať. Ak widget už beží, bot druhú kópiu nespustí.': 'a nic netřeba znovu nastavovat. Pokud widget už běží, bot druhou kopii nespustí.',
    'a pri jeho vypnutí sa ukončia spolu s ním. Každý widget zostáva samostatný vo vlastnom priečinku – funguje aj bez bota cez jeho': 'a při jeho vypnutí se ukončí spolu s ním. Každý widget zůstává samostatný ve vlastní složce – funguje i bez bota přes jeho',
    'a token skopíruj.': 'a token zkopíruj.',
    'beží': 'běží',
    'beží (mimo bota)': 'běží (mimo bota)',
    'cez oficiálne API, po aktualizácii treba v Setupe znova kliknúť': 'přes oficiální API, po aktualizaci je třeba v Setupu znovu kliknout',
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
    'https://tvoja-domena/oauth/twitch': 'https://tvoje-domena/oauth/twitch',
    'https://tvoja-domena/webhook/kick': 'https://tvoje-domena/webhook/kick',
    'kick zaškrtnutý': 'kick zaškrtnutý',
    'kick: zapnutý · pripravený': 'kick: zapnutý · připravený',
    'len raz. Potom klikni': 'jen jednou. Pak klikni',
    'mazanie a dočasný ban v live chate dovoľuje len moderátorovi chatu – ak bot moderátor nie je, správa ostane a v Logoch uvidíš, že zmazanie zlyhalo. Moderátori a majiteľ kanála majú výnimku vždy.': 'mazání a dočasný ban v live chatu dovoluje jen moderátorovi chatu – pokud bot moderátor není, zpráva zůstane a v Logech uvidíš, že smazání selhalo. Moderátoři a majitel kanálu mají výjimku vždy.',
    'mobilom načítaj QR kód,': 'mobilem načti QR kód,',
    'napr. 10 €': 'např. 10 €',
    'napr. AnonymnyHrdina': 'např. AnonymnyHrdina',
    'napr. C:\\Users\\...\\spotify-widget': 'např. C:\\Users\\...\\spotify-widget',
    'napr. Steam kľúč / 10 €': 'např. Steam klíč / 10 €',
    'nastav si heslo (karta 🔐 pod týmto),': 'nastav si heslo (karta 🔐 pod tímto),',
    'nebeží': 'neběží',
    'nenájdený': 'nenalezený',
    'nepripojený': 'nepřipojený',
    'ngrok authtoken': 'ngrok authtoken',
    'ngrok statickú doménu': 'ngrok statickou doménu',
    'nižšie. Postup:': 'níže. Postup:',
    'oficiálne clip API pre botov nemajú – bot to v chate zrozumiteľne povie a klip sa robí tlačidlom na stránke.': 'oficiální clip API pro boty nemají – bot to v chatu srozumitelně řekne a klip se dělá tlačítkem na stránce.',
    'ovládanie pre Kick · Twitch · YouTube': 'ovládání pro Kick · Twitch · YouTube',
    'poďakovanie': 'poděkování',
    'pridaj Browser Source': 'přidej Browser Source',
    'prihlasovanie ešte ${Math.ceil(a.seconds_left/60)} min': 'přihlašování ještě ${Math.ceil(a.seconds_left/60)} min',
    'prihlasovanie otvorené': 'přihlašování otevřené',
    'prihlasovanie uzavreté': 'přihlašování uzavřené',
    'prihlás sa a pridaj si stránku na plochu ako appku (Android Chrome: menu ⋮ → Pridať na plochu; iPhone Safari: Zdieľať → Pridať na plochu). Bot aj tunel musia na PC bežať.': 'přihlas se a přidej si stránku na plochu jako appku (Android Chrome: menu ⋮ → Přidat na plochu; iPhone Safari: Sdílet → Přidat na plochu). Bot i tunel musí na PC běžet.',
    'pripojený': 'připojený',
    'rovnaká šanca pre všetkých': 'stejná šance pro všechny',
    'si nastav vlastný socials handle a v Setupe heslo dashboardu pre mobil.': 'si nastav vlastní socials handle a v Setupu heslo dashboardu pro mobil.',
    'sounds': 'sounds',
    'start-windows.bat': 'start-windows.bat',
    'sub': 'sub',
    'subovia majú ${fmtWeight(a.sub_weight)}× väčšiu šancu': 'subové mají ${fmtWeight(a.sub_weight)}× větší šanci',
    'svojich': 'svých',
    'sám': 'sám',
    'v mobile sa prihlásiš heslom': 'v mobilu se přihlásíš heslem',
    'vedia správu zmazať aj dať timeout, bot musí byť moderátor kanála.': 'umí zprávu smazat i dát timeout, bot musí být moderátor kanálu.',
    'vedľa aplikácie a samy sa obnovujú. Nikdy ich neposielaj do chatu.': 'vedle aplikace a samy se obnovují. Nikdy je neposílej do chatu.',
    'vedľa aplikácie, nikam sa neposielajú.': 'vedle aplikace, nikam se neposílají.',
    'vedľa appky, názov súboru bez prípony je názov zvuku. Zoznam pre divákov:': 'vedle appky, název souboru bez přípony je název zvuku. Seznam pro diváky:',
    'vedľa appky.': 'vedle appky.',
    'vlož': 'vlož',
    'vlož presne': 'vlož přesně',
    'vyplň názvy': 'vyplň názvy',
    'vytvorí klip a pošle odkaz do chatu.': 'vytvoří klip a pošle odkaz do chatu.',
    'vyššie vyplň': 'výše vyplň',
    'zatiaľ nikto': 'zatím nikdo',
    'zaškrtnutá': 'zaškrtnutá',
    'zároveň s botom': 'zároveň s botem',
    'Úrovne (jeden riadok: Názov = body)': 'Úrovně (jeden řádek: Název = body)',
    'Účastníci (${entrants.length}) – ⭐ prepne suba,': 'Účastníci (${entrants.length}) – ⭐ přepne suba,',
    'Časované správy': 'Časované zprávy',
    'Šance podľa tieru suba': 'Šance podle tieru suba',
    'Šance pri losovaní': 'Šance při losování',
    'Štartovné body': 'Startovní body',
    'šance podľa tieru suba (T1': 'šance podle tieru suba (T1',
    'Žiadna giveaway nebeží.': 'Žádná giveaway neběží.',
    'Žiadny server – skontroluj token a či je bot pozvaný na server.': 'Žádný server – zkontroluj token a zda je bot pozvaný na server.',
    '– bez toho bot príkazy ignoruje (registrácia webhookov ho zapne automaticky). V kategórii 📊 Prehľad (Stav platforiem) musí svietiť': '– bez toho bot příkazy ignoruje (registrace webhooků ho zapne automaticky). V kategorii 📊 Přehled (Stav platforem) musí svítit',
    '– keď appku zavrieš, Discord bot bude offline. Token ostáva len lokálne v': '– když appku zavřeš, Discord bot bude offline. Token zůstává jen lokálně v',
    '•••••• (prázdne = ponechať)': '•••••• (prázdné = ponechat)',
    '…': '…',
    '→': '→',
    '→ External, vyplň názov a svoj e-mail, seba pridaj ako': '→ External, vyplň název a svůj e-mail, sebe přidej jako',
    '→ typ': '→ typ',
    '→ vytvor projekt. 2.': '→ vytvoř projekt. 2.',
    '→ zapni': '→ zapni',
    '⏰': '⏰',
    '⏰ Časované správy': '⏰ Časované zprávy',
    '▶️ Otestovať zvuk fanfara': '▶️ Otestovat zvuk fanfara',
    '⚔️': '⚔️',
    '⚔️ Aréna battle animácie': '⚔️ Aréna battle animace',
    '⚔️ Battle prelosovať': '⚔️ Battle přelosovat',
    '⚔️ Spustiť battle animáciu': '⚔️ Spustit battle animaci',
    '⚠️ Heslo ešte nie je nastavené – najprv si ho nastav v karte 🔐 nižšie, inak sa z mobilu neprihlásiš.': '⚠️ Heslo ještě není nastavené – nejdřív si ho nastav v kartě 🔐 níže, jinak se z mobilu nepřihlásíš.',
    '⚡ Rýchle akcie': '⚡ Rychlé akce',
    '✅ Heslo je nastavené – mobilom načítaj QR kód a prihlás sa.': '✅ Heslo je nastavené – mobilem načti QR kód a přihlas se.',
    '✕': '✕',
    '❄️ Zimná (sneh)': '❄️ Zimní (sníh)',
    '⭐ Loyalty úrovne': '⭐ Loyalty úrovně',
    '🆕 Novinky': '🆕 Novinky',
    '🌋 Lávová (žeravé pukliny)': '🌋 Lávová (žhavé pukliny)',
    '🌐 Platformy': '🌐 Platformy',
    '🌙 Nočná (mesiac, fakle)': '🌙 Noční (měsíc, pochodně)',
    '🎁': '🎁',
    '🎁 Giveaway': '🎁 Giveaway',
    '🎉 Čo je nové': '🎉 Co je nového',
    '🎉 Čo je nové vo verzii': '🎉 Co je nového ve verzi',
    '🎬 Clip príkaz': '🎬 Clip příkaz',
    '🎬 Outro titulky': '🎬 Outro titulky',
    '🎬 Prehrať outro': '🎬 Přehrát outro',
    '🎮': '🎮',
    '🎮 Hry o body': '🎮 Hry o body',
    '🎮 Príkazy': '🎮 Příkazy',
    '🎯 Cieľ followerov': '🎯 Cíl followerů',
    '🎵': '🎵',
    '🎵 Song request': '🎵 Song request',
    '🎵 Spotify widget': '🎵 Spotify widget',
    '🏆 Losovať výhercu': '🏆 Losovat výherce',
    '🏆 Panel víťaza': '🏆 Panel vítěze',
    '🏆 Víťaz giveaway': '🏆 Vítěz giveaway',
    '🏟️ Gladiátorská (piesok, západ slnka)': '🏟️ Gladiátorská (písek, západ slunce)',
    '👋 Prvé spustenie – nastavenie krok za krokom': '👋 První spuštění – nastavení krok za krokem',
    '👋 Uvítanie nových divákov': '👋 Uvítání nových diváků',
    '👋 Uvítanie nových členov': '👋 Uvítání nových členů',
    '💜 Shoutout pri followe': '💜 Shoutout při followu',
    '💬': '💬',
    '💬 Discord modul': '💬 Discord modul',
    '💬 Príkazy': '💬 Příkazy',
    '📊': '📊',
    '📊 Prehľad': '📊 Přehled',
    '📊 Stav platforiem': '📊 Stav platforem',
    '📋': '📋',
    '📋 Logy': '📋 Logy',
    '📜 Zobraziť patch notes': '📜 Zobrazit patch notes',
    '📥 Import nastavení zo starého priečinka': '📥 Import nastavení ze staré složky',
    '📱 Mobil / Setup': '📱 Mobil / Setup',
    '📱 Ovládanie z mobilu': '📱 Ovládání z mobilu',
    '📲 Pridať na plochu ako appku': '📲 Přidat na plochu jako appku',
    '🔄 Dostupná aktualizácia': '🔄 Dostupná aktualizace',
    '🔊 Zvukové alerty za body': '🔊 Zvukové alerty za body',
    '🔌': '🔌',
    '🔌 Setup – pripojenie platforiem': '🔌 Setup – připojení platforem',
    '🔐 Heslo dashboardu (pre mobil)': '🔐 Heslo dashboardu (pro mobil)',
    '🔔': '🔔',
    '🔔 Kick notifikácie': '🔔 Kick notifikace',
    '🔗 Socials rotátor': '🔗 Socials rotátor',
    '🔮 Predpovede a ankety': '🔮 Předpovědi a ankety',
    '🔴 Live oznámenia': '🔴 Live oznámení',
    '🖥️ Aplikácia': '🖥️ Aplikace',
    '🚨 Shoutout pri raide': '🚨 Shoutout při raidu',
    '🛒 Obchod za body': '🛒 Obchod za body',
    '🛡️': '🛡️',
    '🛡️ Moderácia': '🛡️ Moderace',
    '🧩': '🧩',
    '🧩 Widgety': '🧩 Widgety',
    'N1GHT Bot – ovládanie': 'N1GHT Bot – ovládání',
    'ovládanie': 'ovládání',
    'Kanál': 'Kanál',
    'Príkaz (bez !)': 'Příkaz (bez !)',
    'Odpoveď': 'Odpověď',
    'Zapnutý': 'Zapnutý',
    'Zmazať': 'Smazat',
    'Názov': 'Název',
    'Správa': 'Zpráva',
    'Text odpovede': 'Text odpovědi',
    'novy': 'novy',
    'novy-casovac': 'novy-casovac',
    'Vitaj v N1GHT komunite, @{user}! 🌙': 'Vítej v N1GHT komunitě, @{user}! 🌙',
    'Vitaj na serveri, {user}! 🌙': 'Vítej na serveru, {user}! 🌙',
    'Uložené {time}': 'Uložené {time}',
    'zapnutý': 'zapnutý',
    'vypnutý': 'vypnutý',
    'pripravený': 'připravený',
    'online': 'online',
    'offline': 'offline',
    '⚠️ {platform} je pripojený, ale': '⚠️ {platform} je připojený, ale',
    '– bot jeho príkazy ignoruje. Zaškrtni ho v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '– bot jeho příkazy ignoruje. Zaškrtni ho v kategorii 📊 Přehled (sekce Platformy) a klikni Uložit nastavení.',
    '⚠️ {platform} je pripojený, ale vypnutý – bot jeho príkazy ignoruje. Zaškrtni ho v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '⚠️ {platform} je připojený, ale vypnutý – bot jeho příkazy ignoruje. Zaškrtni ho v kategorii 📊 Přehled (sekce Platformy) a klikni Uložit nastavení.',
    'Verzia bota:': 'Verze bota:',
    'Verzia bota: {version}': 'Verze bota: {version}',
    'beží na {url}': 'běží na {url}',
    'nebeží – {error}': 'neběží – {error}',
    'Fronta: {queue}': 'Fronta: {queue}',
    'Zatiaľ žiadne logy.': 'Zatím žádné logy.',
    '{price} bodov': '{price} bodů',
    'bodov': 'bodů',
    'vybavené': 'vyřízené',
    'Označiť ako vybavené': 'Označit jako vyřízené',
    'Importujem…': 'Importuji…',
    'Import zlyhal.': 'Import selhal.',
    'Máš najnovšiu verziu {version}.': 'Máš nejnovější verzi {version}.',
    'Je dostupná nová verzia': 'Je dostupná nová verze',
    'vyplnené': 'vyplněné',
    'Kick Client ID': 'Kick Client ID',
    'Kick Client Secret': 'Kick Client Secret',
    'Verejná HTTPS URL pre webhooky (tunel)': 'Veřejná HTTPS URL pro webhooky (tunel)',
    'ngrok statická doména (napr. nieco.ngrok-free.app)': 'ngrok statická doména (např. neco.ngrok-free.app)',
    'Twitch Client ID': 'Twitch Client ID',
    'Twitch Client Secret': 'Twitch Client Secret',
    'Twitch ID tvojho kanála (doplní sa samo)': 'Twitch ID tvého kanálu (doplní se samo)',
    'YouTube (Google) Client ID': 'YouTube (Google) Client ID',
    'YouTube (Google) Client Secret': 'YouTube (Google) Client Secret',
    'Discord webhook URL (clip/oznámenia)': 'Discord webhook URL (clip/oznámení)',
    'Discord Application ID (pre invite link)': 'Discord Application ID (pro invite link)',
    'Discord bot token (modul, len lokálne)': 'Discord bot token (modul, jen lokálně)',
    'Redirect URI nižšie idú cez pevnú verejnú (ngrok) adresu. Pred kliknutím na Pripojiť musí bežať tunel (Spustiť tunel nižšie).': 'Redirect URI níže jdou přes pevnou veřejnou (ngrok) adresu. Před kliknutím na Připojit musí běžet tunel (Spustit tunel níže).',
    'Redirect URI nižšie sú lokálne. Pre Twitch (vyžaduje HTTPS) najprv vyššie vyplň ngrok statickú doménu a authtoken, ulož Setup a spusti tunel – adresa sa potom zmení na verejnú.': 'Redirect URI níže jsou lokální. Pro Twitch (vyžaduje HTTPS) nejdřív výše vyplň ngrok statickou doménu a authtoken, ulož Setup a spusť tunel – adresa se pak změní na veřejnou.',
    'Priečinok: {path}': 'Složka: {path}',
    '{count} meno': '{count} jméno',
    '{count} mien': '{count} jmen',
    'meno': 'jméno',
    'mien': 'jmen',
    'Posledné: {items}': 'Poslední: {items}',
    'resub': 'resub',
    'kľúčové slovo': 'klíčové slovo',
    '· kľúčové slovo': '· klíčové slovo',
    'prihlasovanie ešte {minutes} min': 'přihlašování ještě {minutes} min',
    'subovia majú {weight}× väčšiu šancu': 'subové mají {weight}× větší šanci',
    'šance podľa tieru suba (T1 {tier1}× · T2 {tier2}× · T3 {tier3}×)': 'šance podle tieru suba (T1 {tier1}× · T2 {tier2}× · T3 {tier3}×)',
    'Účastníci ({count}) – ⭐ prepne suba, tier nastavíš výberom —/T1/T2/T3:': 'Účastníci ({count}) – ⭐ přepne suba, tier nastavíš výběrem —/T1/T2/T3:',
    'tier nastavíš výberom —/T1/T2/T3:': 'tier nastavíš výběrem —/T1/T2/T3:',
    'Prepnúť suba': 'Přepnout suba',
    'Nastaviť tier účastníka': 'Nastavit tier účastníka',
    '— bez tieru': '— bez tieru',
    'váha': 'váha',
    '· váha': '· váha',
    'cena:': 'cena:',
    '· cena:': '· cena:',
    'Správy víťaza z chatu (najnovšie dole):': 'Zprávy vítěze z chatu (nejnovější dole):',
    'Víťaz zatiaľ do chatu nič nenapísal.': 'Vítěz zatím do chatu nic nenapsal.',
    'História výhercov:': 'Historie výherců:',
    'prelosované': 'přelosované',
    '· prelosované': '· přelosované',
    'QR kód na otvorenie dashboardu v mobile': 'QR kód na otevření dashboardu v mobilu',
    'Adresa pre mobil:': 'Adresa pro mobil:',
    'Adresa pre mobil: {url}': 'Adresa pro mobil: {url}',
    '⚠️ Tunelová adresa zatiaľ nie je nastavená – vyššie vyplň ngrok statickú doménu a authtoken, ulož Setup a klikni Spustiť tunel.': '⚠️ Tunelová adresa zatím není nastavená – výše vyplň ngrok statickou doménu a authtoken, ulož Setup a klikni Spustit tunel.',
    'Dostupné zvuky: {sounds}': 'Dostupné zvuky: {sounds}',
    'vlastný súbor': 'vlastní soubor',
    ', vlastný súbor': ', vlastní soubor',
    '({price} b.)': '({price} b.)',
    '({price} b., vlastný súbor)': '({price} b., vlastní soubor)',
    'použiť pre oznámenia': 'použít pro oznámení',
    'použiť pre uvítanie': 'použít pro uvítání',
    'Verzia {version}': 'Verze {version}',
    '📜 Patch notes': '📜 Patch notes',
    '🎉 Čo je nové vo verzii {version}': '🎉 Co je nového ve verzi {version}',
    'Jazyk': 'Jazyk',
    'Jazyk aplikácie': 'Jazyk aplikace',
    'Jazyk dashboardu': 'Jazyk dashboardu',
    'Jazyk bota': 'Jazyk bota',
    'Jazyk správ bota': 'Jazyk zpráv bota',
    'Rovnaký ako jazyk appky': 'Stejný jako jazyk appky',
    'Slovenčina': 'Slovenština',
    'English': 'English',
    '🌐 Jazyk': '🌐 Jazyk',
    'Jazyk aplikácie prepne celý dashboard. Jazyk správ bota určuje, v akom jazyku bot odpovedá v chate; tvoje vlastné texty sa nemenia.': 'Jazyk aplikace přepne celý dashboard. Jazyk zpráv bota určuje, v jakém jazyce bot odpovídá v chatu; tvoje vlastní texty se nemění.',
    'Jazyk správ bota do chatu': 'Jazyk zpráv bota do chatu',
    'Rovnaký ako jazyk aplikácie': 'Stejný jako jazyk aplikace',
    'Jazyk / Language': 'Jazyk / Language',
    '🎨 Téma vzhľadu': '🎨 Téma vzhledu',
    'Téma vzhľadu': 'Téma vzhledu',
    'Vyber si vzhľad celého dashboardu. Voľba sa uloží a ostane aj po reštarte či aktualizácii.': 'Vyber si vzhled celého dashboardu. Volba se uloží a zůstane i po restartu či aktualizaci.',
    'Moderný tmavý': 'Moderní tmavý',
    'Gaming neón': 'Gaming neon',
    'Čistý minimalistický': 'Čistý minimalistický',
    'Stream kokpit': 'Stream kokpit',
    'Tmavý dashboard v N1GHT farbách': 'Tmavý dashboard v N1GHT barvách',
    'Tmavomodrý neónový gaming štýl': 'Tmavomodrý neonový gaming styl',
    'Svetlý a vzdušný dizajn': 'Světlý a vzdušný design',
    'Gradient sidebar a veľké karty': 'Gradient sidebar a velké karty',
    'Aktualizácia appky: pomocný skript teraz počká, kým sa stará appka úplne vypne, až potom nahradí súbor a novú verziu sám znova spustí.': 'Aktualizace appky: pomocný skript teď počká, než se stará appka úplně vypne, až pak nahradí soubor a novou verzi sám znovu spustí.',
    'Témy vzhľadu dashboardu: Moderný tmavý, Gaming neón, Čistý minimalistický a Stream kokpit. Prepneš ich v hlavičke alebo v Setupe a voľba sa pamätá aj po aktualizácii.': 'Témata vzhledu dashboardu: Moderní tmavý, Gaming neon, Čistý minimalistický a Stream kokpit. Přepneš je v hlavičce nebo v Setupu a volba se pamatuje i po aktualizaci.',
    '🌐': '🌐',
    '🎨': '🎨',
    '✨ Pridané': '✨ Přidané',
    '🛠️ Opravené': '🛠️ Opravené',
    '🔄 Zmenené': '🔄 Změněné',
    '🗑️ Odstránené': '🗑️ Odstraněné',
    'Prepínanie jazyka: angličtina sa už naozaj prepne. Slovník prekladov chýbal v zabalenej appke, takže prepnutie do angličtiny nič nespravilo.': 'Přepínání jazyka: angličtina se už opravdu přepne. Slovník překladů chyběl v zabalené appce, takže přepnutí do angličtiny nic neudělalo.',
    'Aktualizácia appky: appka si už neponúka vlastnú verziu ako aktualizáciu donekonečna. Prechodové vydania 1.1.0 až 1.1.2 sa správne porovnávajú so sémantickými verziami a od tejto verzie idú aktualizácie normálne.': 'Aktualizace appky: appka si už nenabízí vlastní verzi jako aktualizaci donekonečna. Přechodová vydání 1.1.0 až 1.1.2 se správně porovnávají se sémantickými verzemi a od této verze jdou aktualizace normálně.',
    'Štart appky na Windowse: okno appky teraz beží oddelene od bota, takže ak sa okno nepodarí otvoriť, dashboard sa otvorí v prehliadači a bot zostáva bežať.': 'Start appky na Windows: okno appky teď běží odděleně od bota, takže pokud se okno nepodaří otevřít, dashboard se otevře v prohlížeči a bot zůstává běžet.',
    'Štart appky na Windowse: ak sa natívne okno zavrie hneď po štarte, dashboard sa otvorí v prehliadači a bot zostáva bežať, namiesto tichého vypnutia. Chyby pri štarte sa zapisujú do logu.': 'Start appky na Windows: pokud se nativní okno zavře hned po startu, dashboard se otevře v prohlížeči a bot zůstává běžet, místo tichého vypnutí. Chyby při startu se zapisují do logu.',
    'Nastavenia aplikácie v Setupe: upozornenia na aktualizáciu zapnúť/vypnúť, pri zavretí okna (X) nechať appku bežať na pozadí v tray a autostart po prihlásení do Windows a tlačidlo Skontrolovať aktualizácie na manuálnu kontrolu.': 'Nastavení aplikace v Setupu: upozornění na aktualizaci zapnout/vypnout, při zavření okna (X) nechat appku běžet na pozadí v tray a autostart po přihlášení do Windows a tlačítko Zkontrolovat aktualizace na manuální kontrolu.',
    'Nové číslovanie verzií: táto verzia je 1.1.0, predchádzajúca vydaná appka je 1.0.0.': 'Nové číslování verzí: tato verze je 1.1.0, předchozí vydaná appka je 1.0.0.',
    'Ikona appky je naše N1GHT logo.': 'Ikona appky je naše N1GHT logo.',
    'Prepínanie jazyka slovenčina/angličtina: appka aj správy bota, prepínač v dashboarde a v Setupe.': 'Přepínání jazyka slovenština/angličtina: appka i zprávy bota, přepínač v dashboardu a v Setupu.',
    'Discord modul: vlastný Discord bot v appke (uvítanie členov, live oznámenia, !ping a vlastné príkazy), sprievodca v kategórii Discord. Predvolene je vypnutý.': 'Discord modul: vlastní Discord bot v appce (uvítání členů, live oznámení, !ping a vlastní příkazy), průvodce v kategorii Discord. Ve výchozím stavu je vypnutý.',
    'Zvukové alerty za body: !zvuk <meno> a zoznam !zvuky, OBS widget /sound-alerts, vstavané aj vlastné zvuky z priečinka sounds.': 'Zvukové alerty za body: !zvuk <meno> a seznam !zvuky, OBS widget /sound-alerts, vestavěné i vlastní zvuky ze složky sounds.',
    'Príkaz !clip: na Twitchi vytvorí klip cez API a pošle odkaz do chatu (po aktualizácii treba v Setupe znova Pripojiť Twitch); na Kicku a YouTube bot zrozumiteľne povie, že clip API pre botov nemajú.': 'Příkaz !clip: na Twitchi vytvoří klip přes API a pošle odkaz do chatu (po aktualizaci je třeba v Setupu znovu Připojit Twitch); na Kicku a YouTube bot srozumitelně řekne, že clip API pro boty nemají.',
    'Cieľ followerov: OBS widget /follower-goal s progresom, počet z API platformy alebo ručne z dashboardu.': 'Cíl followerů: OBS widget /follower-goal s progresem, počet z API platformy nebo ručně z dashboardu.',
    'Automatický shoutout pri followe s odkazom na kanál a ochranou proti spamu.': 'Automatický shoutout při followu s odkazem na kanál a ochranou proti spamu.',
    'Loyalty úrovne: body za aktivitu v chate, príkaz !uroven a prehľad najvernejších divákov v dashboarde.': 'Loyalty úrovně: body za aktivitu v chatu, příkaz !uroven a přehled nejvěrnějších diváků v dashboardu.',
    'Okno „Čo je nové“ po aktualizácii: po prvom spustení novej verzie ukáže, čo bolo pridané, opravené, zmenené alebo odstránené. Neskôr ho otvoríš v Prehľade v karte Novinky.': 'Okno „Co je nového“ po aktualizaci: po prvním spuštění nové verze ukáže, co bylo přidané, opravené, změněné nebo odstraněné. Později ho otevřeš v Přehledu v kartě Novinky.',
    'YouTube: nový člen a Super Chat sa ohlásia v chate.': 'YouTube: nový člen a Super Chat se ohlásí v chatu.',
    'Moderovanie: timeout už posiela správne ID používateľa na všetkých platformách.': 'Moderování: timeout už posílá správné ID uživatele na všech platformách.',
    'YouTube live chat: bot ignoruje vlastné správy a históriu chatu po pripojení, príkazy sa nevykonajú spätne.': 'YouTube live chat: bot ignoruje vlastní zprávy a historii chatu po připojení, příkazy se nevykonají zpětně.',
    'YouTube: podrobný Google Cloud sprievodca priamo v Setupe.': 'YouTube: podrobný Google Cloud průvodce přímo v Setupu.',
    'Moderovanie: v dashboarde sa dajú nastaviť povolené domény, CAPS a spam prahy, výnimka pre subov/členov a varovná správa.': 'Moderování: v dashboardu se dají nastavit povolené domény, CAPS a spam prahy, výjimka pro suby/členy a varovná zpráva.',
    'Plnohodnotná Windows aplikácia N1GHT-Bot.exe s vlastným oknom.': 'Plnohodnotná Windows aplikace N1GHT-Bot.exe s vlastním oknem.',
    'Aktualizácie cez GitHub: banner „Dostupná aktualizácia“, stiahnutie, overenie checksumu a reštart appky.': 'Aktualizace přes GitHub: banner „Dostupná aktualizace“, stažení, ověření checksumu a restart appky.',
    'Import nastavení zo starého priečinka v Setupe.': 'Import nastavení ze staré složky v Setupu.',
    'Sprievodca „Prvé spustenie“ a autostart po prihlásení do Windowsu.': 'Průvodce „První spuštění“ a autostart po přihlášení do Windows.',
    'Predvolené nastavenia sú neutrálne, appku môže používať každý streamer s vlastnými účtami.': 'Výchozí nastavení jsou neutrální, appku může používat každý streamer s vlastními účty.',
    'Minihry o body: !duel, !kviz a !loteria.': 'Minihry o body: !duel, !kviz a !loteria.',
    'Obchod za body: !obchod a !kupit, nákupy vidno v dashboarde.': 'Obchod za body: !obchod a !kupit, nákupy jsou vidět v dashboardu.',
    'Príkaz !help so zoznamom príkazov pre divákov.': 'Příkaz !help se seznamem příkazů pro diváky.',
    'Najprv nastav heslo': 'Nejdřív nastav heslo',
    'Ovládanie z mobilu ešte nie je zapnuté. Na počítači otvor dashboard, v kategórii 🔌 Setup / Pripojenie nájdi 📱 Ovládanie z mobilu a nastav si heslo. Potom načítaj QR kód znova a prihlás sa.': 'Ovládání z mobilu ještě není zapnuté. Na počítači otevři dashboard, v kategorii 🔌 Setup / Připojení najdi 📱 Ovládání z mobilu a nastav si heslo. Pak načti QR kód znovu a přihlas se.',
    'Vytvor si heslo': 'Vytvoř si heslo',
    'Dashboard beží nonstop a je dostupný cez internet, preto potrebuje heslo. Zadaj jednorazový setup kód, ktorý ti dal Jozif, a zvol si vlastné heslo.': 'Dashboard běží nonstop a je dostupný přes internet, proto potřebuje heslo. Zadej jednorázový setup kód, který ti dal Jozif, a zvol si vlastní heslo.',
    'Setup kód': 'Setup kód',
    'Heslo ešte raz': 'Heslo ještě jednou',
    'Nastaviť heslo a prihlásiť sa': 'Nastavit heslo a přihlásit se',
    'Prihlásenie': 'Přihlášení',
    'Zadaj heslo dashboardu N1GHT Bot.': 'Zadej heslo dashboardu N1GHT Bot.',
    'Heslo': 'Heslo',
    'Prihlásiť sa': 'Přihlásit se',
    'Nepodarilo sa.': 'Nepodařilo se.',
    'Server neodpovedá, skús znova.': 'Server neodpovídá, zkus znovu.',
    'Pripojené ✅': 'Připojené ✅',
    'Nepodarilo sa ❌': 'Nepodařilo se ❌',
    'Späť do aplikácie N1GHT Bot': 'Zpět do aplikace N1GHT Bot',
    'Platforma vrátila chybu: {error}': 'Platforma vrátila chybu: {error}',
    'chýba autorizačný kód': 'chybí autorizační kód',
    'Platforma vrátila chybu: chýba autorizačný kód': 'Platforma vrátila chybu: chybí autorizační kód',
    'Prihlás sa prosím.': 'Přihlas se prosím.',
    'Outro widget funguje len lokálne na tomto počítači.': 'Outro widget funguje jen lokálně na tomto počítači.',
    'Socials widget funguje len lokálne na tomto počítači.': 'Socials widget funguje jen lokálně na tomto počítači.',
    'Battle widget funguje len lokálne na tomto počítači.': 'Battle widget funguje jen lokálně na tomto počítači.',
    'Zvukové alerty fungujú len lokálne na tomto počítači.': 'Zvukové alerty fungují jen lokálně na tomto počítači.',
    'Len lokálne.': 'Jen lokálně.',
    'Zvuk sa nenašiel.': 'Zvuk se nenašel.',
    'Follower widget funguje len lokálne na tomto počítači.': 'Follower widget funguje jen lokálně na tomto počítači.',
    'Tunelová adresa nie je nastavená.': 'Tunelová adresa není nastavená.',
    'Chýba bezpečnostná hlavička.': 'Chybí bezpečnostní hlavička.',
    'Toto sa dá nastaviť len lokálne na počítači.': 'Tohle se dá nastavit jen lokálně na počítači.',
    'Najprv klikni Spustiť tunel – OAuth redirect ide cez verejnú tunelovú adresu a bez bežiaceho tunela by sa pripojenie nemalo kam vrátiť.': 'Nejdřív klikni Spustit tunel – OAuth redirect jde přes veřejnou tunelovou adresu a bez běžícího tunelu by se připojení nemělo kam vrátit.',
    ' Platforma {platform} je zároveň zapnutá v kategórii 📊 Prehľad (sekcia Platformy).': ' Platforma {platform} je zároveň zapnutá v kategorii 📊 Přehled (sekce Platformy).',
    ' Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': ' Platforma kick je zároveň zapnutá v kategorii 📊 Přehled (bez toho bot příkazy ignoruje).',
    'Šance giveaway sa nepodarilo uložiť do configu: {error}': 'Šance giveaway se nepodařilo uložit do configu: {error}',
    'Šance giveaway sa nepodarilo uložiť: {error}': 'Šance giveaway se nepodařilo uložit: {error}',
    'Aréna battle animácie: 🏟️ Gladiátorská, zvuk zapnutý.': 'Aréna battle animace: 🏟️ Gladiátorská, zvuk zapnutý.',
    'Aréna battle animácie: 🏟️ Gladiátorská, zvuk vypnutý.': 'Aréna battle animace: 🏟️ Gladiátorská, zvuk vypnutý.',
    'Aréna battle animácie: 🌙 Nočná, zvuk zapnutý.': 'Aréna battle animace: 🌙 Noční, zvuk zapnutý.',
    'Aréna battle animácie: 🌙 Nočná, zvuk vypnutý.': 'Aréna battle animace: 🌙 Noční, zvuk vypnutý.',
    'Aréna battle animácie: ❄️ Zimná, zvuk zapnutý.': 'Aréna battle animace: ❄️ Zimní, zvuk zapnutý.',
    'Aréna battle animácie: ❄️ Zimná, zvuk vypnutý.': 'Aréna battle animace: ❄️ Zimní, zvuk vypnutý.',
    'Aréna battle animácie: 🌋 Lávová, zvuk zapnutý.': 'Aréna battle animace: 🌋 Lávová, zvuk zapnutý.',
    'Aréna battle animácie: 🌋 Lávová, zvuk vypnutý.': 'Aréna battle animace: 🌋 Lávová, zvuk vypnutý.',
    '🏟️ Gladiátorská': '🏟️ Gladiátorská',
    '🌙 Nočná': '🌙 Noční',
    '❄️ Zimná': '❄️ Zimní',
    '🌋 Lávová': '🌋 Lávová',
    'Šance giveaway: rovnaká šanca pre všetkých.': 'Šance giveaway: stejná šance pro všechny.',
    'Šance giveaway podľa tieru suba: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×.': 'Šance giveaway podle tieru suba: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×.',
    'Tier musí byť 0–3 (0 = bez tieru).': 'Tier musí být 0–3 (0 = bez tieru).',
    ' (Backend zatiaľ nepozná tiery, uložené len ako sub/nie sub.)': ' (Backend zatím nezná tiery, uložené jen jako sub/není sub.)',
    '{message} (Backend zatiaľ nepozná tiery, uložené len ako sub/nie sub.)': '{message} (Backend zatím nezná tiery, uložené jen jako sub/není sub.)',
    'Nastavenie tieru nie je dostupné.': 'Nastavení tieru není dostupné.',
    'Neznáma akcia.': 'Neznámá akce.',
    ' ⚠️ Pozor: žiadna platforma nie je zapnutá (kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu prihlásiť.': ' ⚠️ Pozor: žádná platforma není zapnutá (kategorie 📊 Přehled, sekce Platformy), diváci se zatím nemohou přihlásit.',
    '{message} ⚠️ Pozor: žiadna platforma nie je zapnutá (kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu prihlásiť.': '{message} ⚠️ Pozor: žádná platforma není zapnutá (kategorie 📊 Přehled, sekce Platformy), diváci se zatím nemohou přihlásit.',
    'Battle animácia spustená ({seconds} s), výherca @{winner} sa oznámi po nej.': 'Battle animace spuštěná ({seconds} s), výherce @{winner} se oznámí po ní.',
    'Nákup označený ako vybavený.': 'Nákup označený jako vyřízený.',
    'Nákup sa nenašiel.': 'Nákup se nenašel.',
    '🌙 Test z N1GHT Bot appky – Discord modul funguje!': '🌙 Test z N1GHT Bot appky – Discord modul funguje!',
    'Testovacia správa odoslaná na Discord.': 'Testovací zpráva odeslaná na Discord.',
    'Test zlyhal – skontroluj token, ID kanála a oprávnenia bota (pozri Logy).': 'Test selhal – zkontroluj token, ID kanálu a oprávnění bota (podívej se do Logů).',
    'Zvuk {name} zaradený do widgetu.': 'Zvuk {name} zařazený do widgetu.',
    'Zvuk sa nepodarilo zaradiť: neznámy zvuk': 'Zvuk se nepodařilo zařadit: neznámý zvuk',
    'Zvuk sa nepodarilo zaradiť: zvuky majú cooldown, skús o {wait} s': 'Zvuk se nepodařilo zařadit: zvuky mají cooldown, zkus za {wait} s',
    'Zvuk sa nepodarilo zaradiť: tvoj ďalší zvuk bude možný o {wait} s': 'Zvuk se nepodařilo zařadit: tvůj další zvuk bude možný za {wait} s',
    'Zvuk sa nepodarilo zaradiť: {reason}': 'Zvuk se nepodařilo zařadit: {reason}',
    'Vypnutie je povolené len lokálne z tohto počítača.': 'Vypnutí je povolené jen lokálně z tohoto počítače.',
    'Bot sa vypína.': 'Bot se vypíná.',
    'Heslo ešte nie je nastavené.': 'Heslo ještě není nastavené.',
    'Príliš veľa zlých pokusov. Skús znova o {seconds} s.': 'Příliš mnoho špatných pokusů. Zkus znovu za {seconds} s.',
    'Nesprávne heslo.': 'Nesprávné heslo.',
    'Heslo už je nastavené, prihlás sa.': 'Heslo už je nastavené, přihlas se.',
    'Vytvorenie hesla je dostupné len v server režime.': 'Vytvoření hesla je dostupné jen v server režimu.',
    'Nesprávny setup kód.': 'Nesprávný setup kód.',
    'Heslá sa nezhodujú.': 'Hesla se neshodují.',
    'Súčasné heslo nesedí.': 'Současné heslo nesedí.',
    'Nové heslá sa nezhodujú.': 'Nová hesla se neshodují.',
    'Setup uložený lokálne do .env.': 'Setup uložený lokálně do .env.',
    'Import nastavení zo starého priečinka: {files}': 'Import nastavení ze staré složky: {files}',
    'Vypínam bota (stop-windows.bat).': 'Vypínám bota (stop-windows.bat).',
    'Prihlásenie do dashboardu.': 'Přihlášení do dashboardu.',
    'Neúspešný pokus o prihlásenie do dashboardu.': 'Neúspěšný pokus o přihlášení do dashboardu.',
    'Heslo dashboardu vytvorené cez setup kód.': 'Heslo dashboardu vytvořené přes setup kód.',
    'Heslo dashboardu zmenené.': 'Heslo dashboardu změněné.',
    '[kick] webhook {event} odmietnutý: neplatný podpis.': '[kick] webhook {event} odmítnutý: neplatný podpis.',
    '[kick] webhook prijatý: chat správa od @{user}: {content}': '[kick] webhook přijatý: chat zpráva od @{user}: {content}',
    '[kick] webhook prijatý: {event}': '[kick] webhook přijatý: {event}',
    '[kick] spracovanie webhooku {event} zlyhalo: {error}': '[kick] zpracování webhooku {event} selhalo: {error}',
    'N1GHT Bot aplikácia: http://{host}:{port}  (Ctrl+C = koniec)': 'N1GHT Bot aplikace: http://{host}:{port}  (Ctrl+C = konec)',
    'Heslo musí mať aspoň {length} znakov.': 'Heslo musí mít alespoň {length} znaků.',
    'Heslo musí mať aspoň 8 znakov.': 'Heslo musí mít alespoň 8 znaků.',
    'Heslo dashboardu je nastavené.': 'Heslo dashboardu je nastavené.',
    'Autostart je dostupný len vo Windowse.': 'Autostart je dostupný jen ve Windows.',
    'Autostart sa nepodarilo nastaviť: {error}': 'Autostart se nepodařilo nastavit: {error}',
    'Appka sa spustí sama po prihlásení do Windows.': 'Appka se spustí sama po přihlášení do Windows.',
    'Autostart po prihlásení je vypnutý.': 'Autostart po přihlášení je vypnutý.',
    'Neznáma platforma {platform}.': 'Neznámá platforma {platform}.',
    'Najprv vyplň a ulož {platform} Client ID a Client Secret.': 'Nejdřív vyplň a ulož {platform} Client ID a Client Secret.',
    'Autorizácia vypršala alebo nesedí – skús Pripojiť znova.': 'Autorizace vypršela nebo nesedí – zkus Připojit znovu.',
    'Výmena kódu zlyhala (HTTP {status}). Skontroluj Client ID/Secret a redirect URI v nastaveniach aplikácie.': 'Výměna kódu selhala (HTTP {status}). Zkontroluj Client ID/Secret a redirect URI v nastaveních aplikace.',
    '{platform} je pripojený. Tokeny sú uložené lokálne a budú sa samy obnovovať.': '{platform} je připojený. Tokeny jsou uložené lokálně a budou se samy obnovovat.',
    '{platform} je pripojený. Tokeny sú uložené lokálne a budú sa samy obnovovať. Platforma {platform2} je zároveň zapnutá v kategórii 📊 Prehľad (sekcia Platformy).': '{platform} je připojený. Tokeny jsou uložené lokálně a budou se samy obnovovat. Platforma {platform2} je zároveň zapnutá v kategorii 📊 Přehled (sekce Platformy).',
    'Najprv pripoj Kick (tlačidlo Pripojiť Kick).': 'Nejdřív připoj Kick (tlačítko Připojit Kick).',
    'Chýba verejná HTTPS URL. Spusti tunel nižšie alebo vlož vlastnú URL a ulož – bez nej Kick nevie, kam posielať správy.': 'Chybí veřejná HTTPS URL. Spusť tunel níže nebo vlož vlastní URL a ulož – bez ní Kick neví, kam posílat zprávy.',
    'Webhooky zaregistrované.': 'Webhooky zaregistrované.',
    ' Kick potvrdil odbery: {events}.': ' Kick potvrdil odběry: {events}.',
    ' Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': ' Nezapomeň v Kick Developer nastaveních aplikace zapnout webhooky a nastavit URL na {url}/webhook/kick',
    'Webhooky zaregistrované. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': 'Webhooky zaregistrované. Nezapomeň v Kick Developer nastaveních aplikace zapnout webhooky a nastavit URL na {url}/webhook/kick',
    'Webhooky zaregistrované. Kick potvrdil odbery: {events}. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': 'Webhooky zaregistrované. Kick potvrdil odběry: {events}. Nezapomeň v Kick Developer nastaveních aplikace zapnout webhooky a nastavit URL na {url}/webhook/kick',
    'Webhooky zaregistrované. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': 'Webhooky zaregistrované. Nezapomeň v Kick Developer nastaveních aplikace zapnout webhooky a nastavit URL na {url}/webhook/kick Platforma kick je zároveň zapnutá v kategorii 📊 Přehled (bez toho bot příkazy ignoruje).',
    'Webhooky zaregistrované. Kick potvrdil odbery: {events}. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': 'Webhooky zaregistrované. Kick potvrdil odběry: {events}. Nezapomeň v Kick Developer nastaveních aplikace zapnout webhooky a nastavit URL na {url}/webhook/kick Platforma kick je zároveň zapnutá v kategorii 📊 Přehled (bez toho bot příkazy ignoruje).',
    'Registrácia webhookov zlyhala (HTTP {status}). Skontroluj, či má aplikácia zapnuté webhooky a scope events:subscribe.': 'Registrace webhooků selhala (HTTP {status}). Zkontroluj, zda má aplikace zapnuté webhooky a scope events:subscribe.',
    'ngrok statická doména nie je platná. Vlož len doménu z ngrok dashboardu, napr. nieco.ngrok-free.app (bez cesty /webhook/kick).': 'ngrok statická doména není platná. Vlož jen doménu z ngrok dashboardu, např. neco.ngrok-free.app (bez cesty /webhook/kick).',
    'Tunel už beží na pevnej adrese {url}. Webhook URL sa po reštarte nemení.': 'Tunel už běží na pevné adrese {url}. Webhook URL se po restartu nemění.',
    'Tunel už beží: {url}': 'Tunel už běží: {url}',
    'ngrok nie je nainštalovaný alebo ho aplikácia nevie nájsť. Vo Windowse ho nainštaluj príkazom `winget install ngrok -s msstore` (alebo z ngrok.com/download/windows), reštartuj N1GHT Bot a skús znova. Ak chceš zatiaľ cloudflared, vymaž pole ngrok statická doména a ulož Setup.': 'ngrok není nainstalovaný nebo ho aplikace neumí najít. Ve Windows ho nainstaluj příkazem `winget install ngrok -s msstore` (nebo z ngrok.com/download/windows), restartuj N1GHT Bot a zkus znovu. Pokud chceš zatím cloudflared, smaž pole ngrok statická doména a ulož Setup.',
    'cloudflared nie je nainštalovaný. Stiahni ho z developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads alebo vyplň ngrok statickú doménu a authtoken v Setupe.': 'cloudflared není nainstalovaný. Stáhni ho z developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads nebo vyplň ngrok statickou doménu a authtoken v Setupu.',
    'Chýba ngrok authtoken. Skopíruj ho z dashboard.ngrok.com (Your Authtoken), vlož ho do Setupu a ulož. Nikdy ho neposielaj do chatu.': 'Chybí ngrok authtoken. Zkopíruj ho z dashboard.ngrok.com (Your Authtoken), vlož ho do Setupu a ulož. Nikdy ho neposílej do chatu.',
    'Tunel ({provider}) sa nepodarilo spustiť: {error}': 'Tunel ({provider}) se nepodařilo spustit: {error}',
    'Tunel beží na pevnej adrese {url} – webhook URL {url2}/webhook/kick nastav v Kick Developer aplikácii len raz a potom klikni Zaregistrovať webhooky. Po reštarte bota sa tunel spustí sám, URL sa nezmení.': 'Tunel běží na pevné adrese {url} – webhook URL {url2}/webhook/kick nastav v Kick Developer aplikaci jen jednou a pak klikni Zaregistrovat webhooky. Po restartu bota se tunel spustí sám, URL se nezmění.',
    'Tunel beží: {url} – túto URL nastav v Kick Developer aplikácii ako webhook URL + /webhook/kick a potom klikni Zaregistrovať webhooky.': 'Tunel běží: {url} – tuto URL nastav v Kick Developer aplikaci jako webhook URL + /webhook/kick a pak klikni Zaregistrovat webhooky.',
    'ngrok tunel sa nepodarilo spustiť. Skontroluj, či statická doména a authtoken patria k tomu istému ngrok účtu a či už doménu nepoužíva iný ngrok proces.': 'ngrok tunel se nepodařilo spustit. Zkontroluj, zda statická doména a authtoken patří ke stejnému ngrok účtu a zda už doménu nepoužívá jiný ngrok proces.',
    ' ngrok hlási: {detail}': ' ngrok hlásí: {detail}',
    'ngrok tunel sa nepodarilo spustiť. Skontroluj, či statická doména a authtoken patria k tomu istému ngrok účtu a či už doménu nepoužíva iný ngrok proces. ngrok hlási: {detail}': 'ngrok tunel se nepodařilo spustit. Zkontroluj, zda statická doména a authtoken patří ke stejnému ngrok účtu a zda už doménu nepoužívá jiný ngrok proces. ngrok hlásí: {detail}',
    'Tunel sa nepodarilo spustiť (URL neprišla). Skontroluj pripojenie a skús znova.': 'Tunel se nepodařilo spustit (URL nepřišla). Zkontroluj připojení a zkus znovu.',
    'Kontrola aktualizácií zlyhala: {error}': 'Kontrola aktualizací selhala: {error}',
    'Dostupná aktualizácia {version} (aktuálna {current}).': 'Dostupná aktualizace {version} (aktuální {current}).',
    'Aktualizácia jedným kliknutím funguje len v nainštalovanej appke (N1GHT-Bot.exe).': 'Aktualizace jedním kliknutím funguje jen v nainstalované appce (N1GHT-Bot.exe).',
    'Aktualizácia už prebieha.': 'Aktualizace už probíhá.',
    'Žiadna novšia verzia nie je dostupná.': 'Žádná novější verze není dostupná.',
    'Sťahujem aktualizáciu {version}…': 'Stahuji aktualizaci {version}…',
    'Stiahnutý súbor nesedí s checksumom, aktualizáciu som zrušil. Stará verzia beží ďalej.': 'Stažený soubor nesedí s checksumem, aktualizaci jsem zrušil. Stará verze běží dál.',
    'Aktualizácia {version} stiahnutá a overená, appka sa reštartuje.': 'Aktualizace {version} stažená a ověřená, appka se restartuje.',
    'Aktualizácia {version} je stiahnutá. Appka sa teraz reštartuje.': 'Aktualizace {version} je stažená. Appka se teď restartuje.',
    'Aktualizácia zlyhala': 'Aktualizace selhala',
    'Aktualizácia zlyhala: {error}. Stará verzia beží ďalej.': 'Aktualizace selhala: {error}. Stará verze běží dál.',
    'Zadaj cestu k starému priečinku bota.': 'Zadej cestu ke staré složce bota.',
    'Priečinok {path} neexistuje. Skontroluj cestu.': 'Složka {path} neexistuje. Zkontroluj cestu.',
    'To je priečinok tejto appky, nie starý priečinok. Vyber priečinok starého bota.': 'To je složka této appky, ne stará složka. Vyber složku starého bota.',
    'V tom priečinku som nenašiel žiadne nastavenia (.env, config.json, points.json). Vyber priečinok, kde bol starý bot.': 'V té složce jsem nenašel žádná nastavení (.env, config.json, points.json). Vyber složku, kde byl starý bot.',
    'Importované: {files}. Teraz appku zavri a znova otvor, aby sa pripojenia načítali. Potom môžeš starý priečinok pokojne vymazať.': 'Importované: {files}. Teď appku zavři a znovu otevři, aby se připojení načetla. Pak můžeš starou složku klidně smazat.',
    'nepripojený – vyplň Setup a klikni Pripojiť Kick': 'nepřipojený – vyplň Setup a klikni Připojit Kick',
    'pripojený, ale chýba verejná URL pre webhooky (Setup)': 'připojený, ale chybí veřejná URL pro webhooky (Setup)',
    'pripojený (EventSub, chat beží)': 'připojený (EventSub, chat běží)',
    'pripojený (EventSub), ale odber chatu zlyhal – pozri Logy': 'připojený (EventSub), ale odběr chatu selhal – podívej se do Logů',
    'pripojený, dopĺňam ID kanála/bota – ak to trvá, pozri Logy': 'připojený, doplňuji ID kanálu/bota – pokud to trvá, podívej se do Logů',
    'nepripojený – vyplň Setup a klikni Pripojiť Twitch': 'nepřipojený – vyplň Setup a klikni Připojit Twitch',
    'nepripojený – vyplň Setup a klikni Pripojiť YouTube': 'nepřipojený – vyplň Setup a klikni Připojit YouTube',
    'pripojený, čaká na livestream (liveChatId nájde sám)': 'připojený, čeká na livestream (liveChatId najde sám)',
    'pripravený (live chat beží)': 'připravený (live chat běží)',
    '[kick] správa neodoslaná – chýba token (pripoj Kick v Setup).': '[kick] zpráva neodeslaná – chybí token (připoj Kick v Setupu).',
    '[kick] správa neodoslaná – nepoznám ID kanála {channel} (broadcaster_user_id). Skontroluj názov kanála v kategórii 📊 Prehľad (sekcia Platformy) a pripojenie Kicku.': '[kick] zpráva neodeslaná – neznám ID kanálu {channel} (broadcaster_user_id). Zkontroluj název kanálu v kategorii 📊 Přehled (sekce Platformy) a připojení Kicku.',
    '[kick] odoslanie správy ZLYHALO: HTTP {status}, is_sent={sent}, broadcaster_user_id={broadcaster}, odpoveď Kick API: {detail}': '[kick] odeslání zprávy SELHALO: HTTP {status}, is_sent={sent}, broadcaster_user_id={broadcaster}, odpověď Kick API: {detail}',
    '[kick] zmazanie správy zlyhalo: HTTP {status}, odpoveď Kick API: {detail}': '[kick] smazání zprávy selhalo: HTTP {status}, odpověď Kick API: {detail}',
    '[kick] ID kanála {channel} sa nepodarilo overiť cez API (HTTP {status}: {detail}); použijem uložené ID {saved}.': '[kick] ID kanálu {channel} se nepodařilo ověřit přes API (HTTP {status}: {detail}); použiji uložené ID {saved}.',
    '[kick] ID kanála {channel} opravené na {resolved} (predtým uložené {saved} – to bolo pravdepodobne ID bot účtu, správy chodili do jeho chatu).': '[kick] ID kanálu {channel} opravené na {resolved} (předtím uložené {saved} – to bylo pravděpodobně ID bot účtu, zprávy chodily do jeho chatu).',
    '[kick] ID kanála z webhooku: {webhook} (uložené bolo {saved}) – opravujem, odpovede pôjdu do tohto kanála.': '[kick] ID kanálu z webhooku: {webhook} (uložené bylo {saved}) – opravuji, odpovědi půjdou do tohoto kanálu.',
    'nič': 'nic',
    '[twitch] správa neodoslaná – chýba token (pripoj Twitch v Setupe).': '[twitch] zpráva neodeslaná – chybí token (připoj Twitch v Setupu).',
    '[twitch] správa neodoslaná – nepoznám ID kanála {channel} alebo ID bota. Pozri Logy vyššie.': '[twitch] zpráva neodeslaná – neznám ID kanálu {channel} nebo ID bota. Podívej se do Logů výše.',
    '[twitch] odoslanie správy ZLYHALO: HTTP {status}, is_sent={sent}, odpoveď Twitch API: {detail}': '[twitch] odeslání zprávy SELHALO: HTTP {status}, is_sent={sent}, odpověď Twitch API: {detail}',
    '[twitch] zmazanie správy zlyhalo: HTTP {status}, {detail}': '[twitch] smazání zprávy selhalo: HTTP {status}, {detail}',
    '[twitch] ID bot účtu sa nepodarilo zistiť (HTTP {status}: {detail}). Skús znova Pripojiť Twitch v Setupe.': '[twitch] ID bot účtu se nepodařilo zjistit (HTTP {status}: {detail}). Zkus znovu Připojit Twitch v Setupu.',
    '[twitch] ID kanála {channel} sa nepodarilo zistiť (HTTP {status}: {detail}). Skontroluj názov Twitch kanála v kategórii 📊 Prehľad (sekcia Platformy).': '[twitch] ID kanálu {channel} se nepodařilo zjistit (HTTP {status}: {detail}). Zkontroluj název Twitch kanálu v kategorii 📊 Přehled (sekce Platformy).',
    '[twitch] ID bot účtu doplnené: {id} ({login}).': '[twitch] ID bot účtu doplněné: {id} ({login}).',
    '[twitch] ID kanála {channel} doplnené: {id} (predtým uložené {saved}).': '[twitch] ID kanálu {channel} doplněné: {id} (předtím uložené {saved}).',
    '[twitch] čakám na pripojenie v Setupe (chýba token/Client ID).': '[twitch] čekám na připojení v Setupu (chybí token/Client ID).',
    '[twitch] čakám na ID kanála/bota – bez nich EventSub chat nebeží a príkazy nefungujú. Dôvod je v Logoch vyššie.': '[twitch] čekám na ID kanálu/bota – bez nich EventSub chat neběží a příkazy nefungují. Důvod je v Logech výše.',
    '[twitch] EventSub pripojený, chat kanála {channel} beží – príkazy ako !discord majú fungovať.': '[twitch] EventSub připojený, chat kanálu {channel} běží – příkazy jako !discord mají fungovat.',
    '[twitch] EventSub žiada reconnect – prepájam sa.': '[twitch] EventSub žádá reconnect – přepojuji se.',
    '[twitch] EventSub odber {type} zaregistrovaný (HTTP {status}).': '[twitch] EventSub odběr {type} zaregistrovaný (HTTP {status}).',
    '[twitch] EventSub odber chatu ZLYHAL: HTTP {status}, odpoveď Twitch API: {detail}. Príkazy nebudú fungovať. Skontroluj: bot je moderátor kanála {channel} (alebo kanál autorizoval aplikáciu), pripojenie v Setupe je ako bot účet a má scope user:read:chat – pri pochybnostiach klikni znova Pripojiť Twitch.': '[twitch] EventSub odběr chatu SELHAL: HTTP {status}, odpověď Twitch API: {detail}. Příkazy nebudou fungovat. Zkontroluj: bot je moderátor kanálu {channel} (nebo kanál autorizoval aplikaci), připojení v Setupu je jako bot účet a má scope user:read:chat – při pochybnostech klikni znovu Připojit Twitch.',
    '[twitch] voliteľný EventSub odber {type} neprešiel: HTTP {status}, {detail}. Chat a príkazy tým nie sú dotknuté.': '[twitch] volitelný EventSub odběr {type} neprošel: HTTP {status}, {detail}. Chat a příkazy tím nejsou dotčené.',
    '[twitch] odber {type} bol zrušený ({status}). Ak ide o chat, skús znova Pripojiť Twitch a skontroluj moderátora bota.': '[twitch] odběr {type} byl zrušený ({status}). Pokud jde o chat, zkus znovu Připojit Twitch a zkontroluj moderátora bota.',
    '[youtube] správa neodoslaná – chýba token alebo nebeží livestream.': '[youtube] zpráva neodeslaná – chybí token nebo neběží livestream.',
    '[youtube] livestream nájdený, live chat beží – príkazy majú fungovať.': '[youtube] livestream nalezený, live chat běží – příkazy mají fungovat.',
    '[youtube] live chat nedostupný (HTTP {status}) – čakám na livestream. Ak stream beží, skontroluj pripojenie YouTube v Setupe a kvótu API.': '[youtube] live chat nedostupný (HTTP {status}) – čekám na livestream. Pokud stream běží, zkontroluj připojení YouTube v Setupu a kvótu API.',
    'nepripojený – vlož Discord bot token v Setupe': 'nepřipojený – vlož Discord bot token v Setupu',
    'vypnutý (zapni ho v kategórii Discord)': 'vypnutý (zapni ho v kategorii Discord)',
    'pripojený ako {user}': 'připojený jako {user}',
    'token Discord odmietol (HTTP {status})': 'token Discord odmítl (HTTP {status})',
    'chyba: token Discord odmietol (HTTP {status})': 'chyba: token Discord odmítl (HTTP {status})',
    'chyba: {error}': 'chyba: {error}',
    'pripája sa…': 'připojuje se…',
    '[discord] správa sa nepodarilo odoslať (HTTP {status}: {detail}). Skontroluj ID kanála a oprávnenia bota.': '[discord] zprávu se nepodařilo odeslat (HTTP {status}: {detail}). Zkontroluj ID kanálu a oprávnění bota.',
    '[discord] modul pripojený ako {user} ({count} serverov).': '[discord] modul připojený jako {user} ({count} serverů).',
    '[discord] uvítaný nový člen {user}.': '[discord] uvítaný nový člen {user}.',
    '[discord] live oznámenie odoslané ({platform}: {channel}).': '[discord] live oznámení odeslané ({platform}: {channel}).',
    '[discord] gateway chyba: {error} – reconnect o 15 s.': '[discord] gateway chyba: {error} – reconnect za 15 s.',
    '[discord] live kontrola zlyhala: {error}': '[discord] live kontrola selhala: {error}',
    '🔴 {channel} je práve live na {platform}!': '🔴 {channel} je právě live na {platform}!',
    '🏓 Pong! N1GHT Bot beží.': '🏓 Pong! N1GHT Bot běží.',
    '🎮 Príkazy: {prefix}ping': '🎮 Příkazy: {prefix}ping',
    'Now playing pre OBS – Browser Source http://127.0.0.1:8888/ (520×140).': 'Now playing pro OBS – Browser Source http://127.0.0.1:8888/ (520×140).',
    'Widgety sú v server režime vypnuté – Spotify widget beží na tvojom PC pri OBS a spúšťa ho lokálna aplikácia bota.': 'Widgety jsou v server režimu vypnuté – Spotify widget běží na tvém PC u OBS a spouští ho lokální aplikace bota.',
    'beží (spustený botom) na {url}': 'běží (spuštěný botem) na {url}',
    'spúšťa sa…': 'spouští se…',
    'beží na {url} (spustený mimo bota – bot druhú kópiu nespustí)': 'běží na {url} (spuštěný mimo bota – bot druhou kopii nespustí)',
    '{name}: nastavená cesta „{path}“ neobsahuje {script}. Oprav ju v dashboarde v kategórii 🧩 Widgety.': '{name}: nastavená cesta „{path}“ neobsahuje {script}. Oprav ji v dashboardu v kategorii 🧩 Widgety.',
    '{name} sa nenašiel – priečinok {names} má byť vedľa priečinka bota (alebo cestu nastav v dashboarde v kategórii 🧩 Widgety).': '{name} se nenašel – složka {names} má být vedle složky bota (nebo cestu nastav v dashboardu v kategorii 🧩 Widgety).',
    '{name} už beží (spustený botom).': '{name} už běží (spuštěný botem).',
    '{name}: nenašiel sa Python na spustenie widgetu. Nainštaluj Python 3 z python.org a zaškrtni „Add python.exe to PATH“.': '{name}: nenašel se Python na spuštění widgetu. Nainstaluj Python 3 z python.org a zaškrtni „Add python.exe to PATH“.',
    '{name} sa nepodarilo spustiť: {error}': '{name} se nepodařilo spustit: {error}',
    '{name} zastavený.': '{name} zastavený.',
    '{name} spustený z {path} – {url}': '{name} spuštěný z {path} – {url}',
    'Neznámy widget.': 'Neznámý widget.',
    '{name} už beží (spustený mimo bota), bot ho nechá tak a sleduje.': '{name} už běží (spuštěný mimo bota), bot ho nechá tak a sleduje.',
    '{name} už beží (spustený mimo bota), bot druhú kópiu nespustí a len ho sleduje.': '{name} už běží (spuštěný mimo bota), bot druhou kopii nespustí a jen ho sleduje.',
    '{name} beží mimo bota – bot ho už nebude sledovať ani reštartovať. Zastavíš ho zatvorením jeho okna.': '{name} běží mimo bota – bot ho už nebude sledovat ani restartovat. Zastavíš ho zavřením jeho okna.',
    '{name} nebeží.': '{name} neběží.',
    'Autostart widgetu: {message}': 'Autostart widgetu: {message}',
    '{name} prestal bežať, bot ho spúšťa znova.': '{name} přestal běžet, bot ho spouští znovu.',
    '{name} opakovane padá (kód {code}), bot ho už neskúša reštartovať. Pozri logy vyššie.': '{name} opakovaně padá (kód {code}), bot ho už nezkouší restartovat. Podívej se do logů výše.',
    '{name} skončil (kód {code})': '{name} skončil (kód {code})',
    '{name} skončil (kód {code}) – reštart {restarts}/{max} o {delay} s.': '{name} skončil (kód {code}) – restart {restarts}/{max} za {delay} s.',
    '{name} skončil (kód {code}): {tail} – reštart {restarts}/{max} o {delay} s.': '{name} skončil (kód {code}): {tail} – restart {restarts}/{max} za {delay} s.',
    ' – reštart {restarts}/{max} o {delay} s.': ' – restart {restarts}/{max} za {delay} s.',
    '{name} beží na {url}': '{name} běží na {url}',
    'Konfigurácia načítaná znova z dashboardu.': 'Konfigurace načtená znovu z dashboardu.',
    'Platforma {platform} zapnutá (kategória 📊 Prehľad, sekcia Platformy).': 'Platforma {platform} zapnutá (kategorie 📊 Přehled, sekce Platformy).',
    '{name}: nastavenia uložené, widget beží.': '{name}: nastavení uložená, widget běží.',
    '{name}: autostart vypnutý. Bežiaci widget zostáva bežať, zastavíš ho tlačidlom Zastaviť.': '{name}: autostart vypnutý. Běžící widget zůstává běžet, zastavíš ho tlačítkem Zastavit.',
    'Tunel beží, po štarte bota sa spustí sám.': 'Tunel běží, po startu bota se spustí sám.',
    'Automatické spúšťanie tunela zapnuté – tunel sa spúšťa (ak je v Setupe ngrok doména + authtoken).': 'Automatické spouštění tunelu zapnuté – tunel se spouští (pokud je v Setupu ngrok doména + authtoken).',
    'Automatické spúšťanie tunela vypnuté. Bežiaci tunel zostáva bežať do vypnutia bota.': 'Automatické spouštění tunelu vypnuté. Běžící tunel zůstává běžet do vypnutí bota.',
    'N1GHT Bot beží. Pripojenie platforiem: kategória 🔌 Setup v aplikácii.': 'N1GHT Bot běží. Připojení platforem: kategorie 🔌 Setup v aplikaci.',
    'Tunel sa sám nespustí – v kategórii 🔌 Setup chýba ngrok doména alebo authtoken. Po vyplnení sa spustí sám.': 'Tunel se sám nespustí – v kategorii 🔌 Setup chybí ngrok doména nebo authtoken. Po vyplnění se spustí sám.',
    '[{platform}] časovaná správa odoslaná': '[{platform}] časovaná zpráva odeslaná',
    'Loyalty: body pripísané {count} aktívnym divákom.': 'Loyalty: body připsané {count} aktivním divákům.',
    '[{platform}] príkaz od @{user} ignorovaný – platforma {platform2} je vypnutá. Zapni ju v dashboarde v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '[{platform}] příkaz od @{user} ignorovaný – platforma {platform2} je vypnutá. Zapni ji v dashboardu v kategorii 📊 Přehled (sekce Platformy) a klikni Uložit nastavení.',
    '[{platform}] moderácia {action} @{user}: {reason}': '[{platform}] moderace {action} @{user}: {reason}',
    '[{platform}] zmazanie správy @{user} sa nepodarilo (bot musí byť moderátor; YouTube mazanie vyžaduje moderátora live chatu).': '[{platform}] smazání zprávy @{user} se nepodařilo (bot musí být moderátor; YouTube mazání vyžaduje moderátora live chatu).',
    '[{platform}] timeout @{user} sa nepodarilo (chýba ID používateľa alebo oprávnenie moderátora).': '[{platform}] timeout @{user} se nepodařil (chybí ID uživatele nebo oprávnění moderátora).',
    '[{platform}] uvítaný nový divák @{user}': '[{platform}] uvítaný nový divák @{user}',
    '[{platform}] uvítanie @{user} sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] uvítání @{user} se nepodařilo odeslat (podívej se do Logů výše).',
    '[{platform}] príkaz od @{user} -> odpoveď odoslaná': '[{platform}] příkaz od @{user} -> odpověď odeslaná',
    '[{platform}] príkaz od @{user} prijatý, ale odoslanie odpovede zlyhalo (pozri Logy / HTTP chybu vyššie). Skontroluj pripojenie platformy v Setup.': '[{platform}] příkaz od @{user} přijatý, ale odeslání odpovědi selhalo (podívej se do Logů / HTTP chybu výše). Zkontroluj připojení platformy v Setupu.',
    '[{platform}] príkaz od @{user} prijatý, ale bez odpovede (neznámy príkaz, cooldown alebo vypnutý príkaz pre túto platformu).': '[{platform}] příkaz od @{user} přijatý, ale bez odpovědi (neznámý příkaz, cooldown nebo vypnutý příkaz pro tuto platformu).',
    '[{platform}] udalosť {event} ignorovaná – platforma je vypnutá (kategória 📊 Prehľad v dashboarde).': '[{platform}] událost {event} ignorovaná – platforma je vypnutá (kategorie 📊 Přehled v dashboardu).',
    'Udalosť {event}: @{user}': 'Událost {event}: @{user}',
    '[{platform}] raid shoutout odoslaný': '[{platform}] raid shoutout odeslaný',
    '[{platform}] raid shoutout sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] raid shoutout se nepodařilo odeslat (podívej se do Logů výše).',
    '[{platform}] follow shoutout odoslaný': '[{platform}] follow shoutout odeslaný',
    '[{platform}] follow shoutout sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] follow shoutout se nepodařilo odeslat (podívej se do Logů výše).',
    '🎬 Nový klip od @{user}: {url}': '🎬 Nový klip od @{user}: {url}',
    'ručne': 'ručně',
    '🎺 Fanfára': '🎺 Fanfára',
    '🥁 Bubny (drumroll)': '🥁 Bubny (drumroll)',
    '🔔 Zvonček': '🔔 Zvoneček',
    '🪙 Minca (coin)': '🪙 Mince (coin)',
    '👏 Potlesk': '👏 Potlesk',
    'neznámy zvuk': 'neznámý zvuk',
    'zvuky majú cooldown, skús o {wait} s': 'zvuky mají cooldown, zkus za {wait} s',
    'tvoj ďalší zvuk bude možný o {wait} s': 'tvůj další zvuk bude možný za {wait} s',
    'klipy môžu vytvárať len moderátori': 'klipy mohou vytvářet jen moderátoři',
    'klipy môžu vytvárať len subovia/členovia a moderátori': 'klipy mohou vytvářet jen subové/členové a moderátoři',
    '@{user}, ďalší klip bude možný o {left} s.': '@{user}, další klip bude možný za {left} s.',
    '@{user}, Kick zatiaľ nemá oficiálne API na tvorbu klipov pre botov, klip sprav tlačidlom Clip priamo na stránke streamu. 🎬': '@{user}, Kick zatím nemá oficiální API na tvorbu klipů pro boty, klip udělej tlačítkem Clip přímo na stránce streamu. 🎬',
    '@{user}, YouTube nemá API na tvorbu klipov pre botov, klip sprav tlačidlom ✂️ pod videom. 🎬': '@{user}, YouTube nemá API na tvorbu klipů pro boty, klip udělej tlačítkem ✂️ pod videem. 🎬',
    '@{user}, Twitch nie je pripojený, klip sa nedá vytvoriť.': '@{user}, Twitch není připojený, klip se nedá vytvořit.',
    '🎬 Klip vytvorený, @{user}! {url} (chvíľu môže trvať, kým sa spracuje)': '🎬 Klip vytvořený, @{user}! {url} (chvíli může trvat, než se zpracuje)',
    '@{user}, klip sa nepodarilo vytvoriť: botovmu Twitch tokenu chýba oprávnenie clips:edit. Streamer musí v Setupe znova kliknúť Pripojiť Twitch a povoliť ho.': '@{user}, klip se nepodařilo vytvořit: botovu Twitch tokenu chybí oprávnění clips:edit. Streamer musí v Setupu znovu kliknout Připojit Twitch a povolit ho.',
    '@{user}, klip sa nedá vytvoriť – kanál práve nie je live alebo nemá VOD.': '@{user}, klip se nedá vytvořit – kanál právě není live nebo nemá VOD.',
    '@{user}, klip sa nepodarilo vytvoriť (Twitch HTTP {status}{detail}).': '@{user}, klip se nepodařilo vytvořit (Twitch HTTP {status}{detail}).',
    'N1GHT Bot – cieľ followerov': 'N1GHT Bot – cíl followerů',
    'followerov': 'followerů',
    'N1GHT Bot – zvukové alerty': 'N1GHT Bot – zvukové alerty',
    '🔊 fanfara': '🔊 fanfara',
    '🔊 bubon': '🔊 buben',
    '🔊 zvon': '🔊 zvon',
    '🔊 minca': '🔊 mince',
    '🔊 laser': '🔊 laser',
    '🔊 potlesk': '🔊 potlesk',
    'N1GHT Socials rotátor': 'N1GHT Socials rotátor',
    'N1GHT Outro titulky': 'N1GHT Outro titulky',
    'ĎAKUJEM ZA DNEŠNÝ STREAM': 'DĚKUJI ZA DNEŠNÍ STREAM',
    'Donaty': 'Donaty',
    'Darované suby': 'Darované suby',
    'KICKs a bits': 'KICKs a bits',
    'Noví subovia': 'Noví subové',
    'Obnovené suby': 'Obnovené suby',
    'Noví followeri': 'Noví followeři',
    'Špeciálne poďakovanie': 'Speciální poděkování',
    'Ďakujem každému, kto dnes pozeral, písal do chatu a bol tu so mnou. ❤️': 'Děkuji každému, kdo dnes koukal, psal do chatu a byl tu se mnou. ❤️',
    'Vidíme sa nabudúce!': 'Uvidíme se příště!',
    '@celá N1GHT komunita': '@celá N1GHT komunita',
    'ÚSKOK!': 'ÚSKOK!',
    'BLOK!': 'BLOK!',
    'KOMBO ×{combo}!': 'KOMBO ×{combo}!',
    '⭐ Subovia: tier 1 {tier1}× · tier 2 {tier2}× · tier 3 {tier3}× (zlaté brnenie)': '⭐ Subové: tier 1 {tier1}× · tier 2 {tier2}× · tier 3 {tier3}× (zlaté brnění)',
    '⭐ Subovia majú {weight}× väčšiu šancu (zlaté brnenie podľa tieru)': '⭐ Subové mají {weight}× větší šanci (zlaté brnění podle tieru)',
    'Prihlasovanie uzavreté – losujeme čoskoro! ⚔️': 'Přihlašování uzavřené – losujeme brzy! ⚔️',
    'Prihlás sa napísaním {keyword} do chatu!': 'Přihlas se napsáním {keyword} do chatu!',
    '👥 Účastníkov: {count}': '👥 Účastníků: {count}',
    'Aréna čaká na bojovníkov…': 'Aréna čeká na bojovníky…',
    '+{count} ďalších bojovníkov čaká mimo záberu': '+{count} dalších bojovníků čeká mimo záběr',
    '+{count} ďalších bojovníkov padlo mimo záberu': '+{count} dalších bojovníků padlo mimo záběr',
    'Finálový duel – vyhráva posledný zostávajúci!': 'Finálový duel – vyhrává poslední zbývající!',
    '{count} bojovníkov vstupuje do arény – vyhráva posledný zostávajúci!': '{count} bojovníků vstupuje do arény – vyhrává poslední zbývající!',
    '🏆 Výherca!': '🏆 Výherce!',
    '⚔️ Zostáva: {count}': '⚔️ Zbývá: {count}',
    'BOJUJTE!': 'BOJUJTE!',
    '🏆 VÝHERCA 🏆': '🏆 VÝHERCE 🏆',
    'vyhráva 🎁 {prize}': 'vyhrává 🎁 {prize}',
    'vyhráva 🎁 Steam kľúč (ukážka)': 'vyhrává 🎁 Steam klíč (ukázka)',
    '🏆 Finále! {attacker} vs {victim} – kto vyhrá?': '🏆 Finále! {attacker} vs {victim} – kdo vyhraje?',
    '⚔️ {attacker} ide po {victim}!': '⚔️ {attacker} jde po {victim}!',
    '💀 {attacker} vyradil {victim}! Zostáva {left} bojovníkov': '💀 {attacker} vyřadil {victim}! Zbývá {left} bojovníků',
    '💀 {attacker} poslal k zemi {victim}! Zostáva {left} bojovníkov': '💀 {attacker} poslal k zemi {victim}! Zbývá {left} bojovníků',
    '💀 {attacker} knokautoval {victim}! Zostáva {left} bojovníkov': '💀 {attacker} knokautoval {victim}! Zbývá {left} bojovníků',
    '💀 {attacker} vyhodil z arény {victim}! Zostáva {left} bojovníkov': '💀 {attacker} vyhodil z arény {victim}! Zbývá {left} bojovníků',
    '💀 {attacker} rozsekal {victim}! Zostáva {left} bojovníkov': '💀 {attacker} rozsekal {victim}! Zbývá {left} bojovníků',
    '💀 {attacker} odpálil {victim}! Zostáva {left} bojovníkov': '💀 {attacker} odpálil {victim}! Zbývá {left} bojovníků',
    '💀 {attacker} poslal spať {victim}! Zostáva {left} bojovníkov': '💀 {attacker} poslal spát {victim}! Zbývá {left} bojovníků',
    '🏆 {attacker} vyradil {victim} a vyhráva!': '🏆 {attacker} vyřadil {victim} a vyhrává!',
    '🏆 {attacker} poslal k zemi {victim} a vyhráva!': '🏆 {attacker} poslal k zemi {victim} a vyhrává!',
    '🏆 {attacker} knokautoval {victim} a vyhráva!': '🏆 {attacker} knokautoval {victim} a vyhrává!',
    '🏆 {attacker} vyhodil z arény {victim} a vyhráva!': '🏆 {attacker} vyhodil z arény {victim} a vyhrává!',
    '🏆 {attacker} rozsekal {victim} a vyhráva!': '🏆 {attacker} rozsekal {victim} a vyhrává!',
    '🏆 {attacker} odpálil {victim} a vyhráva!': '🏆 {attacker} odpálil {victim} a vyhrává!',
    '🏆 {attacker} poslal spať {victim} a vyhráva!': '🏆 {attacker} poslal spát {victim} a vyhrává!',
    'Token {platform} obnovený cez refresh token.': 'Token {platform} obnovený přes refresh token.',
    'Obnovenie tokenu {platform} zlyhalo (HTTP {status}).': 'Obnovení tokenu {platform} selhalo (HTTP {status}).',
    'Kontrola tokenu {platform} zlyhala: {error}': 'Kontrola tokenu {platform} selhala: {error}',
    'Doplnenie ID po pripojení {platform} zlyhalo: {error}': 'Doplnění ID po připojení {platform} selhalo: {error}',
    'ID Kick kanála {channel} sa nepodarilo zistiť (HTTP {status}) – doplní sa z prvého webhooku.': 'ID Kick kanálu {channel} se nepodařilo zjistit (HTTP {status}) – doplní se z prvního webhooku.',
    'ID Twitch kanála {channel} sa nepodarilo zistiť (HTTP {status}) – adaptér to skúsi znova pri štarte.': 'ID Twitch kanálu {channel} se nepodařilo zjistit (HTTP {status}) – adaptér to zkusí znovu při startu.',
    'Kick webhook: verejný kľúč nedostupný, udalosť odmietnutá.': 'Kick webhook: veřejný klíč nedostupný, událost odmítnutá.',
    'Kick verejný kľúč sa nepodarilo spracovať: {error}': 'Kick veřejný klíč se nepodařilo zpracovat: {error}',
    'pywebview chýba, dashboard otvorím v prehliadači.': 'pywebview chybí, dashboard otevřu v prohlížeči.',
    'Natívne okno zlyhalo, skúsim prehliadač.': 'Nativní okno selhalo, zkusím prohlížeč.',
    'WS handshake odmietnutý': 'WS handshake odmítnutý',
    'WS uzavreté': 'WS uzavřené',
    '[kick] odoslanie správy: HTTP {status}, is_sent={sent}, message_id={message}, type=user, broadcaster_user_id={broadcaster} (kanál {channel}).': '[kick] odeslání zprávy: HTTP {status}, is_sent={sent}, message_id={message}, type=user, broadcaster_user_id={broadcaster} (kanál {channel}).',
    '[twitch] odoslanie správy: HTTP {status}, is_sent={sent}, message_id={message} (kanál {channel}).': '[twitch] odeslání zprávy: HTTP {status}, is_sent={sent}, message_id={message} (kanál {channel}).',
    '# N1GHT Bot – lokálne tajomstvá. NIKDY nezdieľaj ani neposielaj do chatu!': '# N1GHT Bot – lokální tajemství. NIKDY nesdílej ani neposílej do chatu!',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Výhra +{bet} bodov! Zostatok: {balance}.': '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Výhra +{bet} bodů! Zůstatek: {balance}.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Prehra -{bet} bodov. Zostatok: {balance}.': '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Prohra -{bet} bodů. Zůstatek: {balance}.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Remíza, stávka sa vracia. Zostatok: {balance}.': '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Remíza, sázka se vrací. Zůstatek: {balance}.',
    '⚔️ Losovanie giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ Losování giveaway o {prize} jako BATTLE ROYALE! {count} bojovníků vstupuje do arény, poslední zbývající vyhrává! 🏆',
    '⚔️ Prelosovanie giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ Přelosování giveaway o {prize} jako BATTLE ROYALE! {count} bojovníků vstupuje do arény, poslední zbývající vyhrává! 🏆',
    '🏆 @{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '🏆 @{user} vyhrává giveaway o {prize}! Gratulujeme, ozvi se do 2 minut, jinak losujeme znovu.',
    '🏆 Prelosované! @{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '🏆 Přelosované! @{user} vyhrává giveaway o {prize}! Gratulujeme, ozvi se do 2 minut, jinak losujeme znovu.',
    '⏭️ Preskočené: {title}. Ďalšia: {next_title} (@{next_user}).': '⏭️ Přeskočené: {title}. Další: {next_title} (@{next_user}).',
    '⏭️ Preskočené: {title}. Fronta je prázdna.': '⏭️ Přeskočené: {title}. Fronta je prázdná.',
    '🎵 Fronta: {listing} (+{count} ďalších)': '🎵 Fronta: {listing} (+{count} dalších)',
    '@{user}, zadaj stávku v bodoch, napr. !kocky 50': '@{user}, zadej sázku v bodech, např. !kocky 50',
    '@{user}, stávka musí byť {low}–{high} bodov.': '@{user}, sázka musí být {low}–{high} bodů.',
    '@{user}, máš len {balance} bodov, toľko staviť nemôžeš.': '@{user}, máš jen {balance} bodů, tolik vsadit nemůžeš.',
    '@{user}, máš len {balance} bodov.': '@{user}, máš jen {balance} bodů.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}.': '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}.',
    '{head} Výhra +{bet} bodov! Zostatok: {balance}.': '{head} Výhra +{bet} bodů! Zůstatek: {balance}.',
    '{head} Prehra -{bet} bodov. Zostatok: {balance}.': '{head} Prohra -{bet} bodů. Zůstatek: {balance}.',
    '{head} Remíza, stávka sa vracia. Zostatok: {balance}.': '{head} Remíza, sázka se vrací. Zůstatek: {balance}.',
    '@{user}, použi !coinflip hlava 50 alebo !coinflip znak 50': '@{user}, použij !coinflip hlava 50 nebo !coinflip znak 50',
    'hlava': 'hlava',
    'znak': 'znak',
    '🪙 Padla {landed}! @{user} vyhráva +{bet} bodov. Zostatok: {balance}.': '🪙 Padla {landed}! @{user} vyhrává +{bet} bodů. Zůstatek: {balance}.',
    '🪙 Padla {landed}. @{user} prehráva -{bet} bodov. Zostatok: {balance}.': '🪙 Padla {landed}. @{user} prohrává -{bet} bodů. Zůstatek: {balance}.',
    '@{user}, máš {balance} bodov (úroveň: {level}).': '@{user}, máš {balance} bodů (úroveň: {level}).',
    'Zatiaľ nikto nemá body. Skús !kocky 50 🎲': 'Zatím nikdo nemá body. Zkus !kocky 50 🎲',
    '🏆 Top body: {listing}': '🏆 Top body: {listing}',
    '@{user}, použi !duel @meno <stavka>, napr. !duel @kamos 100': '@{user}, použij !duel @jmeno <sazka>, např. !duel @kamos 100',
    '@{user}, sám so sebou duelovať nemôžeš. 😄': '@{user}, sám se sebou duelovat nemůžeš. 😄',
    '@{user}, už máš čakajúcu výzvu, počkaj na odpoveď.': '@{user}, už máš čekající výzvu, počkej na odpověď.',
    '@{user}, @{target} už má čakajúcu výzvu.': '@{user}, @{target} už má čekající výzvu.',
    '⚔️ @{user} vyzýva @{target} na duel o {bet} bodov! @{target}, prijmi cez !prijat alebo odmietni cez !odmietnut (máš {timeout} s).': '⚔️ @{user} vyzývá @{target} na duel o {bet} bodů! @{target}, přijmi přes !prijat nebo odmítni přes !odmietnut (máš {timeout} s).',
    '@{user}, nikto ťa práve nevyzýva na duel.': '@{user}, nikdo tě právě nevyzývá na duel.',
    '@{user}, výzva už vypršala, @{challenger} dostal stávku späť.': '@{user}, výzva už vypršela, @{challenger} dostal sázku zpět.',
    '@{user}, na duel potrebuješ {bet} bodov, máš len {balance}.': '@{user}, na duel potřebuješ {bet} bodů, máš jen {balance}.',
    '⚔️ Duel @{challenger} vs @{user} o {bet} bodov vyhráva @{winner} a berie bank {bank} bodov! Zostatok víťaza: {balance}.': '⚔️ Duel @{challenger} vs @{user} o {bet} bodů vyhrává @{winner} a bere bank {bank} bodů! Zůstatek vítěze: {balance}.',
    '⚔️ @{user} odmietol duel, @{challenger} dostáva {bet} bodov späť.': '⚔️ @{user} odmítl duel, @{challenger} dostává {bet} bodů zpět.',
    '⚔️ Duelová výzva pre @{target} vypršala, @{challenger} dostáva {bet} bodov späť.': '⚔️ Duelová výzva pro @{target} vypršela, @{challenger} dostává {bet} bodů zpět.',
    '@{user}, kvíz už beží, odpovedaj v chate!': '@{user}, kvíz už běží, odpovídej v chatu!',
    '@{user}, ďalší kvíz bude možný o {wait} s (moderátor ho môže spustiť hneď).': '@{user}, další kvíz bude možný za {wait} s (moderátor ho může spustit hned).',
    '🧠 KVÍZ o {reward} bodov: {question} Odpovedaj v chate, máš {seconds} s. Prvý správny vyhráva!': '🧠 KVÍZ o {reward} bodů: {question} Odpovídej v chatu, máš {seconds} s. První správný vyhrává!',
    '🧠 Správne, @{user}! Vyhrávaš {reward} bodov. Zostatok: {balance}.': '🧠 Správně, @{user}! Vyhráváš {reward} bodů. Zůstatek: {balance}.',
    '🧠 Kvíz skončil bez víťaza. Správna odpoveď: {answer}.': '🧠 Kvíz skončil bez vítěze. Správná odpověď: {answer}.',
    '@{user}, lotéria bola pred chvíľou, skús o minútu.': '@{user}, loterie byla před chvílí, zkus za minutu.',
    '🎟️ LOTÉRIA o bank! @{user} zakladá lotériu so stávkou {bet} bodov. Prihlás sa cez !loteria (rovnaká stávka), žrebuje sa o {seconds} s. Jeden vstup na meno.': '🎟️ LOTERIE o bank! @{user} zakládá loterii se sázkou {bet} bodů. Přihlas se přes !loteria (stejná sázka), losuje se za {seconds} s. Jeden vstup na jméno.',
    '@{user}, lotéria sa práve žrebuje, počkaj na výsledok.': '@{user}, loterie se právě losuje, počkej na výsledek.',
    '@{user}, v lotérii už si, jeden vstup na meno.': '@{user}, v loterii už jsi, jeden vstup na jméno.',
    '@{user}, vstup do lotérie stojí {bet} bodov, máš len {balance}.': '@{user}, vstup do loterie stojí {bet} bodů, máš jen {balance}.',
    '🎟️ @{user} je v lotérii! Bank: {bank} bodov ({count} hráčov).': '🎟️ @{user} je v loterii! Bank: {bank} bodů ({count} hráčů).',
    '🎟️ Lotéria skončila bez žrebovania (len jeden hráč), @{user} dostáva {bet} bodov späť.': '🎟️ Loterie skončila bez losování (jen jeden hráč), @{user} dostává {bet} bodů zpět.',
    '🎟️ LOTÉRIU vyhráva @{user} a berie bank {bank} bodov! Zostatok: {balance}. Gratulujeme!': '🎟️ LOTERII vyhrává @{user} a bere bank {bank} bodů! Zůstatek: {balance}. Gratulujeme!',
    '!kupit {key} – {price} b.': '!kupit {key} – {price} b.',
    '🛒 Obchod za body (máš {balance}): {listing}': '🛒 Obchod za body (máš {balance}): {listing}',
    '@{user}, použi !kupit shoutout / vyber-hry / vlastny-prikaz. Ceny ukáže !obchod.': '@{user}, použij !kupit shoutout / vyber-hry / vlastny-prikaz. Ceny ukáže !obchod.',
    '@{user}, napíš aj čo má príkaz robiť, napr. !kupit vlastny-prikaz !ahoj = pozdrav pre mňa': '@{user}, napiš i co má příkaz dělat, např. !kupit vlastny-prikaz !ahoj = pozdrav pro mě',
    '@{user}, napíš aj akú hru chceš, napr. !kupit vyber-hry Minecraft': '@{user}, napiš i jakou hru chceš, např. !kupit vyber-hry Minecraft',
    '@{user}, {item} stojí {price} bodov, máš len {balance}. Nič sa ti nestrhlo.': '@{user}, {item} stojí {price} bodů, máš jen {balance}. Nic se ti nestrhlo.',
    '📣 SHOUTOUT pre @{user}! Ďakujeme, že si tu s nami v N1GHT komunite, choďte ho podporiť! 🔥 (Zostatok: {balance} bodov.)': '📣 SHOUTOUT pro @{user}! Děkujeme, že jsi tu s námi v N1GHT komunitě, běžte ho podpořit! 🔥 (Zůstatek: {balance} bodů.)',
    '🛒 @{user}, kúpené: {item} za {price} bodov. Jay to uvidí v dashboarde a vybaví. Zostatok: {balance} bodov.': '🛒 @{user}, koupené: {item} za {price} bodů. Jay to uvidí v dashboardu a vyřídí. Zůstatek: {balance} bodů.',
    '🎮 Príkazy: !kocky <stavka> · !coinflip hlava|znak <stavka> · !duel @meno <stavka> (!prijat/!odmietnut) · !kviz · !loteria <stavka> · !body · !topbody · !obchod · !kupit <polozka> · !zvuk <meno> (!zvuky) · !uroven · !clip · !sr <pieseň> · !discord · !socials': '🎮 Příkazy: !kocky <sazka> · !coinflip hlava|znak <sazka> · !duel @jmeno <sazka> (!prijat/!odmietnut) · !kviz · !loteria <sazka> · !body · !topbody · !obchod · !kupit <polozka> · !zvuk <jmeno> (!zvuky) · !uroven · !clip · !sr <pisen> · !discord · !socials',
    '📣 Shoutout v chate (bot ťa hneď pochváli pred všetkými)': '📣 Shoutout v chatu (bot tě hned pochválí před všemi)',
    '🎮 Výber hry (Jay si žiadosť pozrie v dashboarde)': '🎮 Výběr hry (Jay si žádost prohlédne v dashboardu)',
    '✏️ Vlastný príkaz (napíš za položku, čo má robiť)': '✏️ Vlastní příkaz (napiš za položku, co má dělat)',
    '@{user}, predpoveď môže spustiť len moderátor.': '@{user}, předpověď může spustit jen moderátor.',
    'Už beží predpoveď, najprv ju ukonči cez !predpoved-koniec <číslo>.': 'Už běží předpověď, nejdřív ji ukonči přes !predpoved-koniec <číslo>.',
    'Použi: !predpoved Otázka? | možnosť 1 | možnosť 2 (2–5 možností)': 'Použij: !predpoved Otázka? | možnost 1 | možnost 2 (2–5 možností)',
    '🎯 Predpoveď: {question} Možnosti: {listing}. Tipuj cez !tip <číslo> <body>.': '🎯 Předpověď: {question} Možnosti: {listing}. Tipuj přes !tip <číslo> <body>.',
    '@{user}, práve nebeží žiadna predpoveď.': '@{user}, právě neběží žádná předpověď.',
    '@{user}, použi !tip <číslo možnosti> <body>, napr. !tip 1 100': '@{user}, použij !tip <číslo možnosti> <body>, např. !tip 1 100',
    '@{user}, možnosť musí byť 1–{count}.': '@{user}, možnost musí být 1–{count}.',
    '@{user}, už si tipoval, tip sa nedá meniť.': '@{user}, už jsi tipoval, tip se nedá měnit.',
    '🎯 @{user} tipuje {bet} bodov na „{option}“.': '🎯 @{user} tipuje {bet} bodů na „{option}“.',
    'Práve nebeží žiadna predpoveď.': 'Právě neběží žádná předpověď.',
    '{i}. {option}: {total} b.': '{i}. {option}: {total} b.',
    '🎯 {question} Bank: {pool} bodov ({count} tipov). {listing}': '🎯 {question} Bank: {pool} bodů ({count} tipů). {listing}',
    '@{user}, predpoveď môže ukončiť len moderátor.': '@{user}, předpověď může ukončit jen moderátor.',
    'Zadaj číslo víťaznej možnosti 1–{count}.': 'Zadej číslo vítězné možnosti 1–{count}.',
    '🎯 Správna možnosť: „{option}“. Nikto netipoval správne, stávky sa vracajú.': '🎯 Správná možnost: „{option}“. Nikdo netipoval správně, sázky se vrací.',
    '🎯 Správna možnosť: „{option}“. Bank {pool} bodov si delia: {payouts}': '🎯 Správná možnost: „{option}“. Bank {pool} bodů si dělí: {payouts}',
    '@{user}, anketu môže spustiť len moderátor.': '@{user}, anketu může spustit jen moderátor.',
    'Už beží anketa, najprv ju ukonči cez !anketa-koniec.': 'Už běží anketa, nejdřív ji ukonči přes !anketa-koniec.',
    'Použi: !anketa Otázka? | možnosť 1 | možnosť 2 (2–5 možností)': 'Použij: !anketa Otázka? | možnost 1 | možnost 2 (2–5 možností)',
    '📊 Anketa: {question} Možnosti: {listing}. Hlasuj cez !hlas <číslo>.': '📊 Anketa: {question} Možnosti: {listing}. Hlasuj přes !hlas <číslo>.',
    '@{user}, práve nebeží žiadna anketa.': '@{user}, právě neběží žádná anketa.',
    '@{user}, hlasuj číslom 1–{count}, napr. !hlas 1': '@{user}, hlasuj číslem 1–{count}, např. !hlas 1',
    'Práve nebeží žiadna anketa.': 'Právě neběží žádná anketa.',
    '📊 {question} Hlasov: {count}. {listing}': '📊 {question} Hlasů: {count}. {listing}',
    '@{user}, anketu môže ukončiť len moderátor.': '@{user}, anketu může ukončit jen moderátor.',
    '📊 Anketa skončila: {question} Vyhráva „{winners}“ ({best} hlasov). {listing}': '📊 Anketa skončila: {question} Vyhrává „{winners}“ ({best} hlasů). {listing}',
    '@{user}, použi !sr <YouTube link alebo názov piesne>': '@{user}, použij !sr <YouTube odkaz nebo název písně>',
    '@{user}, fronta je plná ({max} piesní).': '@{user}, fronta je plná ({max} písní).',
    '@{user}, vo fronte už máš {mine} piesní (max {max}).': '@{user}, ve frontě už máš {mine} písní (max {max}).',
    '@{user}, beriem len YouTube linky alebo názov piesne.': '@{user}, beru jen YouTube odkazy nebo název písně.',
    '@{user}, táto pieseň už vo fronte je.': '@{user}, tato píseň už ve frontě je.',
    '🎵 @{user}, pridané do fronty na pozíciu {position}: {title}': '🎵 @{user}, přidané do fronty na pozici {position}: {title}',
    '🎵 Fronta je prázdna. Pridaj pieseň cez !sr <link alebo názov>.': '🎵 Fronta je prázdná. Přidej píseň přes !sr <odkaz nebo název>.',
    ' (+{count} ďalších)': ' (+{count} dalších)',
    '🎵 Fronta: {listing}{more}': '🎵 Fronta: {listing}{more}',
    '@{user}, preskočiť pieseň môže len moderátor.': '@{user}, přeskočit píseň může jen moderátor.',
    '🎵 Fronta je prázdna, nie je čo preskočiť.': '🎵 Fronta je prázdná, není co přeskočit.',
    ' Ďalšia: {title} (@{user}).': ' Další: {title} (@{user}).',
    ' Fronta je prázdna.': ' Fronta je prázdná.',
    '⏭️ Preskočené: {title}.{next}': '⏭️ Přeskočené: {title}.{next}',
    '{name} ({price} b.)': '{name} ({price} b.)',
    '🔊 Zvuky za body (!zvuk <meno>): {listing}': '🔊 Zvuky za body (!zvuk <jmeno>): {listing}',
    '@{user}, zvuk „{name}“ nepoznám. Zoznam ukáže !zvuky.': '@{user}, zvuk „{name}“ neznám. Seznam ukáže !zvuky.',
    '@{user}, zvuk {name} stojí {price} bodov, máš len {balance}. Nič sa ti nestrhlo.': '@{user}, zvuk {name} stojí {price} bodů, máš jen {balance}. Nic se ti nestrhlo.',
    '@{user}, {reason}. Body sa ti nestrhli.': '@{user}, {reason}. Body se ti nestrhly.',
    '@{user}, na zvuk {name} ti chýbajú body.': '@{user}, na zvuk {name} ti chybí body.',
    '🔊 @{user} púšťa zvuk {name} za {price} bodov! Zostatok: {balance}.': '🔊 @{user} pouští zvuk {name} za {price} bodů! Zůstatek: {balance}.',
    '🔫 Laser': '🔫 Laser',
    '⭐ @{user}, úroveň {level} ({balance} bodov). Do úrovne {next_level} ti chýba {missing} bodov.': '⭐ @{user}, úroveň {level} ({balance} bodů). Do úrovně {next_level} ti chybí {missing} bodů.',
    '⭐ @{user}, úroveň {level} ({balance} bodov) – najvyššia úroveň! 🏆': '⭐ @{user}, úroveň {level} ({balance} bodů) – nejvyšší úroveň! 🏆',
    'Nový divák': 'Nový divák',
    'Pravidelný divák': 'Pravidelný divák',
    'Verný fanúšik': 'Věrný fanoušek',
    'Legenda N1GHT': 'Legenda N1GHT',
    'Divák': 'Divák',
    'Zadaj cenu giveaway.': 'Zadej cenu giveaway.',
    'Kľúčové slovo musí byť jedno slovo, napr. !giveaway.': 'Klíčové slovo musí být jedno slovo, např. !giveaway.',
    'len pre subov/členov': 'jen pro suby/členy',
    'všetci majú rovnakú šancu': 'všichni mají stejnou šanci',
    'subovia majú väčšiu šancu: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×': 'subové mají větší šanci: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×',
    'minimálne {points} bodov': 'minimálně {points} bodů',
    ' Prihlasovanie beží {minutes} minút.': ' Přihlašování běží {minutes} minut.',
    '🎁 GIVEAWAY o {prize}!{suffix} Prihlás sa napísaním {keyword} do chatu.{duration} Veľa šťastia! 🍀': '🎁 GIVEAWAY o {prize}!{suffix} Přihlas se napsáním {keyword} do chatu.{duration} Hodně štěstí! 🍀',
    'Žiadna giveaway práve nebeží.': 'Žádná giveaway právě neběží.',
    '🎁 Giveaway o {prize} ukončená. Účastníkov: {count}.': '🎁 Giveaway o {prize} ukončená. Účastníků: {count}.',
    '🎁 Prihlasovanie do giveaway o {prize} je uzavreté. Účastníkov: {count}. Losujeme čoskoro! 🍀': '🎁 Přihlašování do giveaway o {prize} je uzavřené. Účastníků: {count}. Losujeme brzy! 🍀',
    '@{user}, prihlasovanie do giveaway je už uzavreté.': '@{user}, přihlašování do giveaway je už uzavřené.',
    '@{user}, táto giveaway je len pre subov/členov. Ďakujeme za podporu! 💜': '@{user}, tato giveaway je jen pro suby/členy. Děkujeme za podporu! 💜',
    '@{user}, na giveaway treba aspoň {points} bodov, máš {balance}.': '@{user}, na giveaway je třeba alespoň {points} bodů, máš {balance}.',
    '@{user}, meno {user} už je v giveaway prihlásené (z platformy {platform}), jedno meno = jedno prihlásenie.': '@{user}, jméno {user} už je v giveaway přihlášené (z platformy {platform}), jedno jméno = jedno přihlášení.',
    '🎁 @{user} je v hre o {prize}! (účastníkov: {count})': '🎁 @{user} je ve hře o {prize}! (účastníků: {count})',
    'Tier musí byť číslo 0–3.': 'Tier musí být číslo 0–3.',
    'Taký účastník v giveaway nie je.': 'Takový účastník v giveaway není.',
    'Tier {tier} ⭐': 'Tier {tier} ⭐',
    'sub ⭐': 'sub ⭐',
    'nie sub': 'není sub',
    '@{user} označený ako {label}.': '@{user} označený jako {label}.',
    'Zatiaľ sa nikto neprihlásil, nie je koho losovať.': 'Zatím se nikdo nepřihlásil, není koho losovat.',
    'Všetci účastníci už boli vylosovaní. Spusti novú giveaway, ak chceš losovať znova.': 'Všichni účastníci už byli vylosovaní. Spusť novou giveaway, pokud chceš losovat znovu.',
    '🏆 Prelosované! ': '🏆 Přelosované! ',
    '{prefix}@{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '{prefix}@{user} vyhrává giveaway o {prize}! Gratulujeme, ozvi se do 2 minut, jinak losujeme znovu.',
    'Na battle animáciu treba aspoň 2 účastníkov. S jedným použi klasické losovanie.': 'Na battle animaci je třeba alespoň 2 účastníků. S jedním použij klasické losování.',
    'Losovanie': 'Losování',
    'Prelosovanie': 'Přelosování',
    '⚔️ {verb} giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ {verb} giveaway o {prize} jako BATTLE ROYALE! {count} bojovníků vstupuje do arény, poslední zbývající vyhrává! 🏆',
    'zakázané slovo: {word}': 'zakázané slovo: {word}',
    'nepovolený link': 'nepovolený odkaz',
    'priveľa veľkých písmen': 'příliš mnoho velkých písmen',
    'spam (opakované správy)': 'spam (opakované zprávy)',
    'Pridaj sa na náš Discord! Odkaz nájdeš v popise streamu.': 'Přidej se na náš Discord! Odkaz najdeš v popisu streamu.',
    'Moje sociálne siete nájdeš v popise streamu.': 'Moje sociální sítě najdeš v popisu streamu.',
    'Setup nájdeš v popise streamu a na Discorde v kanáli odkazy.': 'Setup najdeš v popisu streamu a na Discordu v kanálu odkazy.',
    '🔴 Pridaj sa do našej komunity na Discorde! Odkaz je v popise streamu.': '🔴 Přidej se do naší komunity na Discordu! Odkaz je v popisu streamu.',
    '@{user}, prosím dodržiavaj pravidlá chatu.': '@{user}, prosím dodržuj pravidla chatu.',
    'Ďakujeme za follow, @{user}! Vitaj v N1GHT 🎮': 'Děkujeme za follow, @{user}! Vítej v N1GHT 🎮',
    'Ďakujeme za sub, @{user}! 🔥': 'Děkujeme za sub, @{user}! 🔥',
    '@{user} daroval sub pre @{target}! Ďakujeme! 🎁': '@{user} daroval sub pro @{target}! Děkujeme! 🎁',
    '🚨 RAID! Ďakujeme @{user} za raid s {viewers} divákmi! Choďte ho podporiť: {url} 🔥': '🚨 RAID! Děkujeme @{user} za raid s {viewers} diváky! Běžte ho podpořit: {url} 🔥',
    '💜 Ďakujeme za follow, @{user}! Choďte ho podporiť: {url}': '💜 Děkujeme za follow, @{user}! Běžte ho podpořit: {url}',
    'Udalosť {event_type}: @{user}': 'Událost {event_type}: @{user}',
    '@{user}, {reason}.': '@{user}, {reason}.',
}

# 1.2.0: Nastavenia, nove temy, patch notes
TRANSLATIONS.update({
    'Nastavenia': 'Nastavení',
    'Pripojenie platforiem': 'Připojení platforem',
    '⚙️ Aplikácia a mobil': '⚙️ Aplikace a mobil',
    'Modrý oceán': 'Modrý oceán',
    'Hlboká modrá s tyrkysovým akcentom': 'Hluboká modrá s tyrkysovým akcentem',
    'Lesná zelená': 'Lesní zelená',
    'Tmavozelený pokojný vzhľad': 'Tmavě zelený klidný vzhled',
    'Západ slnka': 'Západ slunce',
    'Oranžovo-ružový gradient': 'Oranžovo-růžový gradient',
    'Retro béžová': 'Retro béžová',
    'Svetlý retro papierový štýl': 'Světlý retro papírový styl',
    'Nová kategória Nastavenia: jazyk, téma vzhľadu, nastavenia aplikácie, ovládanie z mobilu a heslo dashboardu sú teraz prehľadne na jednom mieste. V Pripojení platforiem ostalo len pripojenie Kicku, Twitchu, YouTube a tunela.': 'Nová kategorie Nastavení: jazyk, téma vzhledu, nastavení aplikace, ovládání z mobilu a heslo dashboardu jsou teď přehledně na jednom místě. V Připojení platforem zůstalo jen připojení Kicku, Twitchu, YouTube a tunelu.',
    'Dva nové jazyky: čeština a nemčina pre dashboard aj správy bota do chatu, popri slovenčine a angličtine.': 'Dva nové jazyky: čeština a němčina pro dashboard i zprávy bota do chatu, vedle slovenštiny a angličtiny.',
    'Štyri nové témy vzhľadu: Modrý oceán, Lesná zelená, Západ slnka a Retro béžová.': 'Čtyři nová témata vzhledu: Modrý oceán, Lesní zelená, Západ slunce a Retro béžová.',
})
TRANSLATIONS.update({'Deutsch': 'Deutsch', 'Čeština': 'Čeština', '⚙️': '⚙️'})

# 1.3.0: analytika, planovac, zaloha, diagnostika, demo
TRANSLATIONS.update({'Analytika': 'Analytika',
 'Cooldown na toho istého raidera (s)': 'Cooldown na stejného raidera (s)',
 'Diváci, followeri, najaktívnejší ľudia v chate a najpoužívanejšie príkazy. Dáta sa ukladajú len lokálne na tvojom PC.': 'Diváci, '
                                                                                                                          'followeři, '
                                                                                                                          'nejaktivnější '
                                                                                                                          'lidé '
                                                                                                                          'v '
                                                                                                                          'chatu '
                                                                                                                          'a '
                                                                                                                          'nejpoužívanější '
                                                                                                                          'příkazy. '
                                                                                                                          'Data '
                                                                                                                          'se '
                                                                                                                          'ukládají '
                                                                                                                          'jen '
                                                                                                                          'lokálně '
                                                                                                                          'na '
                                                                                                                          'tvém '
                                                                                                                          'PC.',
 'Dátum a čas': 'Datum a čas',
 'Jedným kliknutím si stiahneš zálohu nastavení, bodov a príkazov do jedného súboru. Tokeny a heslá v zálohe nie sú, tie ostávajú len na tvojom PC.': 'Jedním '
                                                                                                                                                      'kliknutím '
                                                                                                                                                      'si '
                                                                                                                                                      'stáhneš '
                                                                                                                                                      'zálohu '
                                                                                                                                                      'nastavení, '
                                                                                                                                                      'bodů '
                                                                                                                                                      'a '
                                                                                                                                                      'příkazů '
                                                                                                                                                      'do '
                                                                                                                                                      'jednoho '
                                                                                                                                                      'souboru. '
                                                                                                                                                      'Tokeny '
                                                                                                                                                      'a '
                                                                                                                                                      'hesla '
                                                                                                                                                      'v '
                                                                                                                                                      'záloze '
                                                                                                                                                      'nejsou, '
                                                                                                                                                      'ty '
                                                                                                                                                      'zůstávají '
                                                                                                                                                      'jen '
                                                                                                                                                      'na '
                                                                                                                                                      'tvém '
                                                                                                                                                      'PC.',
 'Magyar': 'Magyar',
 'Min. počet divákov raidu': 'Min. počet diváků raidu',
 'Naplánuj stream a bot pred ním pošle oznámenie do chatu a do Discord modulu (60 a 15 minút pred začiatkom).': 'Naplánuj '
                                                                                                                'stream '
                                                                                                                'a '
                                                                                                                'bot '
                                                                                                                'před '
                                                                                                                'ním '
                                                                                                                'pošle '
                                                                                                                'oznámení '
                                                                                                                'do '
                                                                                                                'chatu '
                                                                                                                'a '
                                                                                                                'do '
                                                                                                                'Discord '
                                                                                                                'modulu '
                                                                                                                '(60 '
                                                                                                                'a '
                                                                                                                '15 '
                                                                                                                'minut '
                                                                                                                'před '
                                                                                                                'začátkem).',
 'Názov streamu': 'Název streamu',
 'Obdobie (dni)': 'Období (dny)',
 'Obnoviť': 'Obnovit',
 'Obnoviť zo zálohy (súbor)': 'Obnovit ze zálohy (soubor)',
 'Plánovač': 'Plánovač',
 'Polski': 'Polski',
 'Skontroluje Twitch token a povolenie na klipy, ngrok tunel, Spotify widget a Discord modul. Tokeny sa nikdy nezobrazujú.': 'Zkontroluje '
                                                                                                                             'Twitch '
                                                                                                                             'token '
                                                                                                                             'a '
                                                                                                                             'povolení '
                                                                                                                             'na '
                                                                                                                             'klipy, '
                                                                                                                             'ngrok '
                                                                                                                             'tunel, '
                                                                                                                             'Spotify '
                                                                                                                             'widget '
                                                                                                                             'a '
                                                                                                                             'Discord '
                                                                                                                             'modul. '
                                                                                                                             'Tokeny '
                                                                                                                             'se '
                                                                                                                             'nikdy '
                                                                                                                             'nezobrazují.',
 'Stíšiť uvítania po raide (sekundy, 0 = vypnuté)': 'Ztišit uvítání po raidu (sekundy, 0 = '
                                                    'vypnuto)',
 'Veľké tlačidlá počas streamu: giveaway, anketa a zvuky. PC aj tunel musia bežať.': 'Velká '
                                                                                     'tlačítka '
                                                                                     'během '
                                                                                     'streamu: '
                                                                                     'giveaway, '
                                                                                     'anketa a '
                                                                                     'zvuky. PC i '
                                                                                     'tunel musí '
                                                                                     'běžet.',
 'Vlastná farba akcentu (podľa tvojho kanála)': 'Vlastní barva akcentu (podle tvého kanálu)',
 'Vyskúšaj zvukové alerty, follower goal, follow shoutout a loyalty úrovne bez živého streamu. Demo nič neposiela do chatu divákom.': 'Vyzkoušej '
                                                                                                                                      'zvukové '
                                                                                                                                      'alerty, '
                                                                                                                                      'follower '
                                                                                                                                      'goal, '
                                                                                                                                      'follow '
                                                                                                                                      'shoutout '
                                                                                                                                      'a '
                                                                                                                                      'loyalty '
                                                                                                                                      'úrovně '
                                                                                                                                      'bez '
                                                                                                                                      'živého '
                                                                                                                                      'streamu. '
                                                                                                                                      'Demo '
                                                                                                                                      'nic '
                                                                                                                                      'neposílá '
                                                                                                                                      'do '
                                                                                                                                      'chatu '
                                                                                                                                      'divákům.',
 'Zrušiť vlastnú farbu': 'Zrušit vlastní barvu',
 'napr. GTA RP večer': 'např. GTA RP večer',
 '⏹️ Stop giveaway': '⏹️ Stop giveaway',
 '➕ Pridať stream': '➕ Přidat stream',
 '⬆️ Obnoviť zálohu': '⬆️ Obnovit zálohu',
 '⬇️ Stiahnuť zálohu': '⬇️ Stáhnout zálohu',
 '⭐ Test loyalty úrovne': '⭐ Test loyalty úrovně',
 '🎁 Štart giveaway': '🎁 Start giveaway',
 '🎯 Test follower goal': '🎯 Test follower goal',
 '🏆 Losovať': '🏆 Losovat',
 '💜 Test follow shoutoutu': '💜 Test follow shoutoutu',
 '💬 Test Discord modulu': '💬 Test Discord modulu',
 '💾 Záloha a obnova nastavení': '💾 Záloha a obnova nastavení',
 '📈': '📈',
 '📈 Analytika streamu': '📈 Analytika streamu',
 '📊 Nová anketa': '📊 Nová anketa',
 '📊 Ukončiť anketu': '📊 Ukončit anketu',
 '📱 Rýchle akcie z mobilu': '📱 Rychlé akce z mobilu',
 '🔊 Fanfára': '🔊 Fanfára',
 '🔊 Test zvuku': '🔊 Test zvuku',
 '🗓️': '🗓️',
 '🗓️ Plánovač streamov': '🗓️ Plánovač streamů',
 '🧪 Testovací režim bez streamu': '🧪 Testovací režim bez streamu',
 '🩺 Diagnostika pripojenia': '🩺 Diagnostika připojení',
 '🩺 Skontrolovať pripojenie': '🩺 Zkontrolovat připojení',
 'Diagnostika pripojenia v Pripojení platforiem: kontrola Twitch tokenu a povolenia na klipy, ngrok tunela, Spotify widgetu a Discord modulu s presným postupom opravy.': 'Diagnostika '
                                                                                                                                                                          'připojení '
                                                                                                                                                                          'v '
                                                                                                                                                                          'Připojení '
                                                                                                                                                                          'platforem: '
                                                                                                                                                                          'kontrola '
                                                                                                                                                                          'Twitch '
                                                                                                                                                                          'tokenu '
                                                                                                                                                                          'a '
                                                                                                                                                                          'povolení '
                                                                                                                                                                          'na '
                                                                                                                                                                          'klipy, '
                                                                                                                                                                          'ngrok '
                                                                                                                                                                          'tunelu, '
                                                                                                                                                                          'Spotify '
                                                                                                                                                                          'widgetu '
                                                                                                                                                                          'a '
                                                                                                                                                                          'Discord '
                                                                                                                                                                          'modulu '
                                                                                                                                                                          's '
                                                                                                                                                                          'přesným '
                                                                                                                                                                          'postupem '
                                                                                                                                                                          'opravy.',
 'Testovací režim bez streamu: zvukové alerty, follower goal, follow shoutout, loyalty úrovne a Discord modul sa dajú vyskúšať z dashboardu.': 'Testovací '
                                                                                                                                               'režim '
                                                                                                                                               'bez '
                                                                                                                                               'streamu: '
                                                                                                                                               'zvukové '
                                                                                                                                               'alerty, '
                                                                                                                                               'follower '
                                                                                                                                               'goal, '
                                                                                                                                               'follow '
                                                                                                                                               'shoutout, '
                                                                                                                                               'loyalty '
                                                                                                                                               'úrovně '
                                                                                                                                               'a '
                                                                                                                                               'Discord '
                                                                                                                                               'modul '
                                                                                                                                               'se '
                                                                                                                                               'dají '
                                                                                                                                               'vyzkoušet '
                                                                                                                                               'z '
                                                                                                                                               'dashboardu.',
 'Záloha a obnova nastavení jedným kliknutím v Nastaveniach (bez tokenov a hesiel).': 'Záloha a '
                                                                                      'obnova '
                                                                                      'nastavení '
                                                                                      'jedním '
                                                                                      'kliknutím v '
                                                                                      'Nastaveních '
                                                                                      '(bez tokenů '
                                                                                      'a hesel).',
 'Nová kategória Analytika: diváci, followeri, najaktívnejší v chate a najpoužívanejšie príkazy.': 'Nová '
                                                                                                   'kategorie '
                                                                                                   'Analytika: '
                                                                                                   'diváci, '
                                                                                                   'followeři, '
                                                                                                   'nejaktivnější '
                                                                                                   'v '
                                                                                                   'chatu '
                                                                                                   'a '
                                                                                                   'nejpoužívanější '
                                                                                                   'příkazy.',
 'Dva nové jazyky: poľština a maďarčina pre dashboard aj správy bota do chatu.': 'Dva nové jazyky: '
                                                                                 'polština a '
                                                                                 'maďarština pro '
                                                                                 'dashboard i '
                                                                                 'zprávy bota do '
                                                                                 'chatu.',
 'Vlastná farba akcentu podľa tvojho kanála v Nastaveniach, popri ôsmich témach vzhľadu.': 'Vlastní '
                                                                                           'barva '
                                                                                           'akcentu '
                                                                                           'podle '
                                                                                           'tvého '
                                                                                           'kanálu '
                                                                                           'v '
                                                                                           'Nastaveních, '
                                                                                           'vedle '
                                                                                           'osmi '
                                                                                           'témat '
                                                                                           'vzhledu.',
 'Mobilné rýchle akcie v Prehľade: giveaway, anketa a zvuky veľkými tlačidlami.': 'Mobilní rychlé '
                                                                                  'akce v '
                                                                                  'Přehledu: '
                                                                                  'giveaway, '
                                                                                  'anketa a zvuky '
                                                                                  'velkými '
                                                                                  'tlačítky.',
 'Plánovač streamov: oznámenia pred streamom do chatu a Discord modulu.': 'Plánovač streamů: '
                                                                          'oznámení před streamem '
                                                                          'do chatu a Discord '
                                                                          'modulu.',
 'Automatické obnovenie Twitch a Kick tokenov s jasným upozornením v dashboarde, keď obnova zlyhá a treba sa pripojiť znova.': 'Automatické '
                                                                                                                               'obnovení '
                                                                                                                               'Twitch '
                                                                                                                               'a '
                                                                                                                               'Kick '
                                                                                                                               'tokenů '
                                                                                                                               's '
                                                                                                                               'jasným '
                                                                                                                               'upozorněním '
                                                                                                                               'v '
                                                                                                                               'dashboardu, '
                                                                                                                               'když '
                                                                                                                               'obnovení '
                                                                                                                               'selže '
                                                                                                                               'a '
                                                                                                                               'je '
                                                                                                                               'třeba '
                                                                                                                               'se '
                                                                                                                               'připojit '
                                                                                                                               'znovu.',
 'Spotify widget sa nájde aj vo vnorenom priečinku, server.py už nemusí byť priamo v nastavenej ceste.': 'Spotify '
                                                                                                         'widget '
                                                                                                         'se '
                                                                                                         'najde '
                                                                                                         'i '
                                                                                                         've '
                                                                                                         'vnořené '
                                                                                                         'složce, '
                                                                                                         'server.py '
                                                                                                         'už '
                                                                                                         'nemusí '
                                                                                                         'být '
                                                                                                         'přímo '
                                                                                                         'v '
                                                                                                         'nastavené '
                                                                                                         'cestě.',
 'Shoutouty a uvítania: minimálny počet divákov raidu, cooldown na raidera a stíšenie individuálnych uvítaní po raide.': 'Shoutouty '
                                                                                                                         'a '
                                                                                                                         'uvítání: '
                                                                                                                         'minimální '
                                                                                                                         'počet '
                                                                                                                         'diváků '
                                                                                                                         'raidu, '
                                                                                                                         'cooldown '
                                                                                                                         'na '
                                                                                                                         'raidera '
                                                                                                                         'a '
                                                                                                                         'ztišení '
                                                                                                                         'individuálních '
                                                                                                                         'uvítání '
                                                                                                                         'po '
                                                                                                                         'raidu.'})

# 1.3.0 rozlozenie
TRANSLATIONS.update({'🧭 Rozloženie aplikácie': '🧭 Rozložení aplikace',
 'Vyber si vzhľad a rozloženie dashboardu. Téma a farby sa nastavujú nezávisle nižšie, takže každé rozloženie funguje s každou témou vrátane svetlých.': 'Vyber '
                                                                                                                                                         'si '
                                                                                                                                                         'vzhled '
                                                                                                                                                         'a '
                                                                                                                                                         'rozložení '
                                                                                                                                                         'dashboardu. '
                                                                                                                                                         'Téma '
                                                                                                                                                         'a '
                                                                                                                                                         'barvy '
                                                                                                                                                         'se '
                                                                                                                                                         'nastavují '
                                                                                                                                                         'nezávisle '
                                                                                                                                                         'níže, '
                                                                                                                                                         'takže '
                                                                                                                                                         'každé '
                                                                                                                                                         'rozložení '
                                                                                                                                                         'funguje '
                                                                                                                                                         's '
                                                                                                                                                         'každým '
                                                                                                                                                         'tématem '
                                                                                                                                                         'včetně '
                                                                                                                                                         'světlých.',
 'Moderný sidebar': 'Moderní sidebar',
 'Bočné menu a karty ako v návrhu 1': 'Boční menu a karty jako v návrhu 1',
 'Stream kokpit': 'Stream kokpit',
 'Horné menu a veľké tlačidlá ako v návrhu 2': 'Horní menu a velká tlačítka jako v návrhu 2',
 'Minimalistický': 'Minimalistický',
 'Čisté horné menu a vzdušné karty ako v návrhu 3': 'Čisté horní menu a vzdušné karty jako v '
                                                    'návrhu 3',
 'Gaming widgety': 'Gaming widgety',
 'Úzky ikonový pás a widget karty ako v návrhu 4': 'Úzký ikonový pás a widget karty jako v návrhu '
                                                   '4',
 'Štyri rozloženia aplikácie v Nastaveniach: Moderný sidebar, Stream kokpit, Minimalistický a Gaming widgety. Rozloženie sa kombinuje s každou témou a farbami vrátane svetlých.': 'Čtyři '
                                                                                                                                                                                   'rozložení '
                                                                                                                                                                                   'aplikace '
                                                                                                                                                                                   'v '
                                                                                                                                                                                   'Nastaveních: '
                                                                                                                                                                                   'Moderní '
                                                                                                                                                                                   'sidebar, '
                                                                                                                                                                                   'Stream '
                                                                                                                                                                                   'kokpit, '
                                                                                                                                                                                   'Minimalistický '
                                                                                                                                                                                   'a '
                                                                                                                                                                                   'Gaming '
                                                                                                                                                                                   'widgety. '
                                                                                                                                                                                   'Rozložení '
                                                                                                                                                                                   'se '
                                                                                                                                                                                   'kombinuje '
                                                                                                                                                                                   's '
                                                                                                                                                                                   'každým '
                                                                                                                                                                                   'tématem '
                                                                                                                                                                                   'a '
                                                                                                                                                                                   'barvami '
                                                                                                                                                                                   'včetně '
                                                                                                                                                                                   'světlých.'})
TRANSLATIONS.update({'Naše N1GHT logo v hlavičke, bočnom paneli, prihlasovacej stránke a ikonách aplikácie vo všetkých rozloženiach a témach.': 'Naše '
                                                                                                                            'N1GHT '
                                                                                                                            'logo '
                                                                                                                            'v '
                                                                                                                            'hlavičce, '
                                                                                                                            'bočním '
                                                                                                                            'panelu, '
                                                                                                                            'přihlašovací '
                                                                                                                            'stránce '
                                                                                                                            'a '
                                                                                                                            'ikonách '
                                                                                                                            'aplikace '
                                                                                                                            've '
                                                                                                                            'všech '
                                                                                                                            'rozloženích '
                                                                                                                            'a '
                                                                                                                            'tématech.'})
TRANSLATIONS.update({'N1GHT Bot': 'N1GHT Bot', 'N1GHT logo': 'N1GHT logo'})
