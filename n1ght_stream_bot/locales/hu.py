"""Magyar fordítások. Kulcs = szlovák forrásszöveg/sablon.

A sorrend a cseh/német szótárnak felel meg – a sorrend számít a
``translate_message()`` mintaillesztésénél: a konkrét összetett sablonok
az általános ``@{user}, {reason}.`` előtt állnak a végén.
"""


TRANSLATIONS: dict[str, str] = {
    '!body': '!body',
    '!clip': '!clip',
    '!clip zapnutý': '!clip bekapcsolva',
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
    "${escHtml(h.time)} · ${escHtml(h.prize)} · 🏆 @${escHtml(h.winner)} (${escHtml(h.platform)})${h.redraw?' · prelosované':''}": "${escHtml(h.time)} · ${escHtml(h.prize)} · 🏆 @${escHtml(h.winner)} (${escHtml(h.platform)})${h.redraw?' · újrasorsolva':''}",
    '&arena=night|winter|lava': '&arena=night|winter|lava',
    '&sound=1': '&sound=1',
    '(520×140).': '(520×140).',
    '(General Information) a': '(General Information) és',
    '(Setup sa uloží sám), v Kick Developer aplikácii zapni webhooky a nastav webhook URL na': '(A Setup magától mentődik), a Kick Developer alkalmazásban kapcsold be a webhookokat, és állítsd a webhook URL-t erre:',
    '(arénu ukážky vieš prepnúť aj parametrom': '(a bemutató arénáját paraméterrel is átválthatod:',
    '(bez nich nefunguje uvítanie a príkazy).': '(nélkülük nem működik az üdvözlés és a parancsok).',
    '(cez ngrok doménu, ak ju máš vyplnenú vyššie – adresa sa tu sama prepíše). 6. Client ID a Client Secret vlož do polí vyššie, ulož a klikni Pripojiť YouTube. Bot potom sám nájde live chat tvojho vysielania; príkazy fungujú, keď stream beží. Poznámka: YouTube API má dennú kvótu, pri veľmi dlhých streamoch môže chat ku koncu dňa prestať odpovedať – v Logoch to uvidíš.': '(az ngrok domaineden keresztül, ha fent kitöltötted – az itteni cím magától frissül). 6. Írd be a Client ID-t és a Client Secretet a fenti mezőkbe, ments, és kattints a YouTube csatlakoztatására. A bot ezután magától megtalálja az adásod élő csevegését; a parancsok akkor működnek, amikor a stream fut. Megjegyzés: a YouTube API-nak napi kvótája van, nagyon hosszú streameknél a csevegés a nap vége felé abbahagyhatja a válaszadást – a Logokban látni fogod.',
    '(follower sa z chatu overiť nedá, platformy to neposielajú)': '(a követőket nem lehet a csevegésből ellenőrizni, a platformok nem küldik ezt)',
    '(nové oprávnenie clips:edit) a kanál musí byť live.': '(új clips:edit jogosultság), és a csatornának élőnek kell lennie.',
    '(otázka o body, prvý správny v chate vyhráva, cooldown 5 minút, moderátor hneď),': '(kérdés pontokért, az első helyes válasz a csevegésben nyer, 5 perces cooldown, a moderátor azonnal indíthatja),',
    '(pozadie je priehľadné). Zmeny sa vo widgete prejavia samy do pár sekúnd.': '(átlátszó háttér). A változások néhány másodpercen belül maguktól megjelennek a widgetben.',
    '(pozadie je priehľadné, mimo bitky je widget neviditeľný). Ukážka bez giveaway:': '(átlátszó háttér, a csata alatt a widget láthatatlan). Bemutató giveaway nélkül:',
    '(pozadie priehľadné). Počet sa berie z API platformy, kde to ide (Twitch/Kick/YouTube), inak z ručného počtu nižšie.': '(átlátszó háttér). A számot a platform API-jából veszi, ahol lehet (Twitch/Kick/YouTube), különben az alábbi kézi számból.',
    '(pozadie priehľadné). Vstavané zvuky: fanfara, bubon, zvon, minca, laser, potlesk. Vlastné zvuky: vlož .mp3/.wav/.ogg do priečinka': '(átlátszó háttér). Beépített hangok: fanfara, bubon, zvon, minca, laser, potlesk. Saját hangok: tegyél .mp3/.wav/.ogg fájlokat ebbe a mappába:',
    '(prepínač nižšie) a URL sa nezmení – klikať už netreba. Ak ngrok polia necháš prázdne, použije sa cloudflared quick tunnel, ale jeho URL sa po každom spustení mení a v Kicku ju treba aktualizovať. Nakoniec skontroluj, že v kategórii': '(kapcsoló lent), és az URL nem változik – kattintani már nem kell. Ha üresen hagyod az ngrok mezőket, cloudflared quick tunnel lesz használva, de annak URL-je minden indításkor változik, és a Kickben frissíteni kell. Végül ellenőrizd, hogy a kategóriában',
    '(prihlasovanie minútu, jeden vstup na meno, víťaz berie bank). Zoznam príkazov pre divákov:': '(jelentkezés egy percig, egy nevezés névenként, a nyertes viszi a bankot). Parancslista nézőknek:',
    '(prijatie !prijat, odmietnutie !odmietnut, výzva vyprší po minúte a stávka sa vráti),': '(elfogadás !prijat, elutasítás !odmietnut, a kihívás egy perc múlva lejár, és a tét visszajár),',
    '(sekcia Platformy) je': '(Platformok szakasz) van',
    '), klikni Importovať, appku zavri a znova otvor. Potom môžeš starý priečinok vymazať.': '), kattints az Importálásra, zárd be az alkalmazást, és nyisd meg újra. Utána törölheted a régi mappát.',
    '). Výherca sa losuje vopred podľa šancí, animácia je len vizualizácia – posledný zostávajúci bojovník je vylosovaný výherca a do chatu sa oznámi až po skončení animácie.': '). A nyertest előre sorsolják az esélyek alapján, az animáció csak vizualizáció – az utolsó állva maradó harcos a kisorsolt nyertes, és a csevegésben csak az animáció vége után jelentik be.',
    '+ Pridať príkaz': '+ Parancs hozzáadása',
    '+ Pridať časovač': '+ Időzítő hozzáadása',
    '+ tvoje vlastné príkazy zo stream bota).': '+ a saját parancsaid a stream botból).',
    ', ceny ukáže': ', az árakat mutatja',
    ', inak bot jej príkazy a udalosti ignoruje (aj keď je pripojená v kategórii 🔌 Setup). Po zmene klikni': ', különben a bot figyelmen kívül hagyja a parancsait és eseményeit (még akkor is, ha a 🔌 Setup kategóriában csatlakoztatva van). Módosítás után kattints',
    ', klikni': ', kattints',
    ', nad ending scénu (pozadie je priehľadné, mimo prehrávania je widget neviditeľný). Ukážka:': ', az ending jelenet fölé (átlátszó háttér, lejátszáson kívül a widget láthatatlan). Bemutató:',
    ', pomenuj ju napr. N1GHT Bot.': ', nevezd el pl. N1GHT Botnak.',
    ', strhnú sa mu body a zvuk zaznie v OBS widgete. Pridaj Browser Source': ', levonják a pontjait, és a hang megszólal az OBS widgetben. Adj hozzá Browser Source-t',
    ', ulož.': ', ments.',
    ', veľkosť': ', méret',
    ', vyber kanály a klikni': ', válaszd ki a csatornákat, és kattints',
    ', vyber svoj server a potvrď oprávnenia.': ', válaszd ki a szerveredet, és erősítsd meg a jogosultságokat.',
    ', zostatok a úroveň ukáže aj': ', az egyenleget és a szintet is mutatja',
    ', zvuk parametrom': ', hang paraméterrel',
    '.': '.',
    '. 3.': '. 3.',
    '. 4.': '. 4.',
    '. 5. Do': '. 5. A',
    '. Botovi daj v kanáli moderátora.': '. Adj a botnak moderátort a csatornán.',
    '. Potom sa tunel po každom štarte bota spustí': '. Ezután az alagút a bot minden indításakor elindul',
    '. Pridaj Browser Source': '. Adj hozzá Browser Source-t',
    '. Pripojenie platformy v kategórii 🔌 Setup ju zapne automaticky.': '. Egy platform csatlakoztatása a 🔌 Setup kategóriában automatikusan bekapcsolja.',
    '. Shoutout bot pošle hneď sám, výber hry a vlastný príkaz sa zaznamenajú nižšie, aby si ich vybavil.': '. A shoutoutot a bot azonnal elküldi magától, a játékválasztás és a saját parancs alább rögzül, hogy elintézd őket.',
    '.env': '.env',
    '.panel{display:grid}aside .tab{display:none}': '.panel{display:grid}aside .tab{display:none}',
    '0 mien': '0 név',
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
    'Akcia': 'Művelet',
    'Ako to funguje na platformách:': 'Hogyan működik a platformokon:',
    'Aktivita sa počíta za posledných (minút)': 'Az aktivitás az utolsó (perc) alapján számít',
    'Aktualizovať': 'Frissítés',
    'Aktualizácia zlyhala, stará verzia beží ďalej.': 'A frissítés sikertelen, a régi verzió tovább fut.',
    'Aktualizácie: appka po štarte sama skontroluje GitHub a ak je novšia verzia, hore vyskočí banner s tlačidlom Aktualizovať. Nastavenia a body ostanú zachované. Keď appka beží v tray, otvoríš ju kliknutím na ikonu N1GHT pri hodinách, tam ju vieš aj ukončiť.': 'Frissítések: az alkalmazás indítás után magától ellenőrzi a GitHubot, és ha újabb verzió van, fent megjelenik egy banner Frissítés gombbal. A beállítások és a pontok megmaradnak. Amikor az alkalmazás a tálcán fut, az óra melletti N1GHT ikonra kattintva nyithatod meg, ott be is zárhatod.',
    'Aktívni diváci v chate dostávajú pravidelne body navyše (platformy zoznam divákov botovi nedávajú, preto sa počíta aktivita v chate). Úroveň si divák pozrie cez': 'A csevegésben aktív nézők rendszeresen extra pontokat kapnak (a platformok nem adnak a botnak nézőlistát, ezért a csevegési aktivitás számít). A szintjét a néző ezzel nézi meg:',
    'Aplikácia: dev.twitch.tv/console (bot účet). Twitch vyžaduje HTTPS, preto Redirect URI nastav presne na': 'Alkalmazás: dev.twitch.tv/console (bot fiók). A Twitch HTTPS-t igényel, ezért a Redirect URI-t pontosan erre állítsd:',
    'Aplikácia: kick.com → Settings → Developer. Redirect URI nastav presne na': 'Alkalmazás: kick.com → Settings → Developer. A Redirect URI-t pontosan erre állítsd:',
    'Appka má všetky funkcie, staré aj nové. Tvoje osobné pripojenia (Kick/Twitch, heslo, ngrok doména) a body sú ale len v starom priečinku bota. Sem vlož cestu k starému priečinku (napr.': 'Az alkalmazásnak minden funkciója megvan, a régiek és az újak is. A személyes csatlakozásaid (Kick/Twitch, jelszó, ngrok domain) és pontjaid azonban csak a bot régi mappájában vannak. Ide illeszd be a régi mappa elérési útját (pl.',
    'Authorized redirect URIs': 'Authorized redirect URIs',
    'BOT': 'BOT',
    'Battle animácia pre OBS:': 'Csata animáció OBS-hez:',
    'Beží len keď beží táto appka na PC': 'Csak akkor fut, amikor ez az alkalmazás fut a PC-n',
    'Blokovať CAPS': 'CAPS blokkolása',
    'Blokovať cudzie linky': 'Idegen linkek blokkolása',
    'Blokovať spam (opakované správy)': 'Spam blokkolása (ismétlődő üzenetek)',
    'Body za interval': 'Pontok intervallumonként',
    'Bot': 'Bot',
    'Brať počet z API platformy (keď sa dá)': 'Szám lekérése a platform API-jából (amikor lehet)',
    'C:\\Users\\tvoje-meno\\Desktop\\N1GHT Bot\\n1ght-stream-bot': 'C:\\Users\\a-neved\\Desktop\\N1GHT Bot\\n1ght-stream-bot',
    'CAPS: min. dĺžka správy': 'CAPS: min. üzenethossz',
    'CAPS: podiel veľkých písmen (0–1)': 'CAPS: nagybetűk aránya (0–1)',
    'Cena': 'Nyeremény',
    'Cena zvuku (body)': 'Hang ára (pontok)',
    'Cena: shoutout': 'Ár: shoutout',
    'Cena: vlastny-prikaz': 'Ár: vlastny-prikaz',
    'Cena: vyber-hry': 'Ár: vyber-hry',
    'Cesta k priečinku widgetu (prázdne = nájsť automaticky vedľa priečinka bota)': 'A widget mappa elérési útja (üres = automatikus keresés a bot mappája mellett)',
    'Cesta k starému priečinku bota': 'A régi bot mappa elérési útja',
    'Choď na': 'Menj ide:',
    'Cieľ': 'Követő',
    'Cieľ followerov': 'Követőcél',
    'Cooldown (s)': 'Cooldown (mp)',
    'Cooldown medzi shoutoutmi (s)': 'Cooldown a shoutoutok között (mp)',
    'Cooldown medzi uvítaniami (sekundy)': 'Cooldown az üdvözlések között (másodperc)',
    'Cooldown medzi zvukmi (s)': 'Cooldown a hangok között (mp)',
    'Cooldown na diváka (s)': 'Cooldown nézőnként (mp)',
    'Cooldown na toho istého človeka (s)': 'Cooldown ugyanarra a személyre (mp)',
    'Credentials → Create credentials → OAuth client ID': 'Credentials → Create credentials → OAuth client ID',
    'Dashboard vieš ovládať aj z telefónu cez tunelovú adresu. Na počítači heslo netreba,': 'A dashboardot telefonról is kezelheted az alagút címén keresztül. A számítógépen nincs szükség jelszóra,',
    'Detail (voliteľné)': 'Részlet (opcionális)',
    'Discord': 'Discord',
    'Discord Application ID': 'Discord Application ID',
    'Discord bot token': 'Discord bot token',
    'Discord modul zapnutý': 'Discord modul bekapcsolva',
    'Diváci kupujú cez': 'A nézők ezzel vásárolnak:',
    'Divák napíše': 'A néző beírja:',
    'Dostupné zvuky:': 'Elérhető hangok:',
    'Filmové titulky na záver streamu – bot si počas streamu zaznamenáva follow/sub/gift z Kicku a Twitchu a na konci ich prehrá v OBS. Pridaj Browser Source': 'Filmszerű stáblista a stream végére – a bot stream közben rögzíti a follow/sub/gift eseményeket Kickről és Twitchről, és a végén lejátssza őket OBS-ben. Adj hozzá Browser Source-t',
    'Follow': 'Follow',
    'Follow shoutout zapnutý': 'Follow shoutout bekapcsolva',
    'Fronta je prázdna.': 'A sor üres.',
    'Gift sub': 'Gift sub',
    'Giveaway': 'Giveaway',
    'Heslo chráni prístup cez tunel (mobil). Na tomto počítači ho zadávať netreba a súčasné heslo tu pri zmene nevyplňuj – stačí nové. Zmena hesla odhlási všetky prihlásené mobily.': 'A jelszó az alagúton keresztüli hozzáférést védi (mobil). Ezen a számítógépen nem kell beírnod, és módosításkor a jelenlegi jelszót itt ne töltsd ki – elég az új. A jelszó módosítása kijelentkezteti az összes bejelentkezett telefont.',
    'Hlasitosť (0–1)': 'Hangerő (0–1)',
    'Hry a body': 'Játékok és pontok',
    'Hry zapnuté (!kocky, !coinflip, !duel, !kviz, !loteria, !body, !topbody, !obchod)': 'Játékok bekapcsolva (!kocky, !coinflip, !duel, !kviz, !loteria, !body, !topbody, !obchod)',
    'ID kanála z výpisu vyššie': 'Csatornaazonosító a fenti listából',
    'ID roly': 'Szerepazonosító',
    'ID roly (Discord: Nastavenia servera → Roly → pravý klik → Kopírovať ID, treba Developer Mode)': 'Szerepazonosító (Discord: Szerverbeállítások → Szerepek → jobb kattintás → Azonosító másolása, Developer Mode szükséges)',
    'Importovať nastavenia': 'Beállítások importálása',
    'Interval (minúty)': 'Intervallum (perc)',
    'Interval prepínania (sekundy)': 'Váltási intervallum (másodperc)',
    'KICKs': 'KICKs',
    'Kanál oznámení (ID)': 'Bejelentések csatornája (azonosító)',
    'Kanál oznámení nastavený, nezabudni Uložiť nastavenia.': 'A bejelentések csatornája beállítva, ne felejtsd el Menteni a beállításokat.',
    'Kanál uvítania (ID)': 'Üdvözlő csatorna (azonosító)',
    'Kanál uvítania nastavený, nezabudni Uložiť nastavenia.': 'Az üdvözlő csatorna beállítva, ne felejtsd el Menteni a beállításokat.',
    'Každý': 'Mindenki',
    'Keď divák prvýkrát napíše do chatu (Kick, Twitch aj YouTube), bot ho raz privíta @menom. Uvítaní si pamätá aj po reštarte, moderátori a ty sa nevítajú. Cooldown chráni chat pred spamom, keď raid prinesie veľa nových ľudí naraz.': 'Amikor egy néző először ír a csevegésbe (Kick, Twitch és YouTube), a bot egyszer @névvel üdvözli. Az üdvözölteket újraindítás után is megjegyzi, a moderátorokat és téged nem üdvözöl. A cooldown védi a csevegést a spamtől, amikor egy raid sok új embert hoz egyszerre.',
    'Keď niekto dá follow (Twitch EventSub, Kick webhook), bot poďakuje v chate a dá odkaz na jeho kanál. Cooldowny chránia chat pred spamom pri follow botting vlne aj opakovanom follow/unfollow.': 'Amikor valaki followt ad (Twitch EventSub, Kick webhook), a bot megköszöni a csevegésben, és linket ad a csatornájára. A cooldownok védik a csevegést a spamtől followbot-hullám és ismételt follow/unfollow esetén.',
    'Keď príde raid, bot poďakuje v chate a dá odkaz na kanál raidera. Funguje na Twitchi (EventSub); Kick oficiálny raid webhook neposiela, tam sa raid automaticky zistiť nedá.': 'Amikor raid érkezik, a bot megköszöni a csevegésben, és linket ad a raider csatornájára. Twitch-en működik (EventSub); a Kick nem küld hivatalos raid webhookot, ott a raid nem észlelhető automatikusan.',
    'Kick': 'Kick',
    'Kick / Twitch / YouTube kanálov a zapni platformy, ktoré používaš.': 'Kick / Twitch / YouTube csatornák, és kapcsold be a használt platformokat.',
    'Kick a YouTube': 'Kick és YouTube',
    'Kick posiela chat a udalosti na verejnú HTTPS adresu, tvoj PC ju sám nemá – preto treba tunel.': 'A Kick nyilvános HTTPS-címre küldi a csevegést és az eseményeket, a PC-dnek önmagában nincs ilyen – ezért kell alagút.',
    'Kick webhooky (príjem správ z Kicku)': 'Kick webhookok (üzenetek fogadása Kickről)',
    'Kontrola aktualizácií zlyhala.': 'A frissítés ellenőrzése sikertelen.',
    'Kto môže použiť': 'Ki használhatja',
    'Kľúčové slovo': 'Kulcsszó',
    'Len moderátori': 'Csak moderátorok',
    'Len pre subov/členov': 'Csak suboknak/tagoknak',
    'Live oznámenia zapnuté': 'Élő bejelentések bekapcsolva',
    'Logy': 'Logok',
    'Loyalty zapnuté': 'Loyalty bekapcsolva',
    'Max. piesní na používateľa': 'Max. dal felhasználónként',
    'Max. piesní vo fronte': 'Max. dal a sorban',
    'Max. stávka': 'Max. tét',
    'Max. stávka (body)': 'Max. tét (pontok)',
    'Meno / handle': 'Név / handle',
    'Message Content Intent': 'Message Content Intent',
    'Min. stávka': 'Min. tét',
    'Min. stávka (body)': 'Min. tét (pontok)',
    'Minihry:': 'Minijátékok:',
    'Minimálne body (0 = bez podmienky)': 'Minimális pontok (0 = nincs feltétel)',
    'Moderovanie': 'Moderálás',
    'Moderácia zapnutá': 'Moderáció bekapcsolva',
    'Máš najnovšiu verziu': 'A legújabb verziód van',
    'N1GHT': 'N1GHT',
    'N1GHT Bot je zadarmo pre každého streamera. Tokeny a heslá ostávajú len na tvojom PC v súbore': 'A N1GHT Bot minden streamer számára ingyenes. A tokenek és jelszavak csak a PC-den maradnak ebben a fájlban:',
    'Na tej istej stránke zapni': 'Ugyanazon az oldalon kapcsold be',
    'Najprv v Setupe vyplň Discord Application ID a ulož.': 'Először a Setupban töltsd ki a Discord Application ID-t, és ments.',
    'Najprv vlož cestu k starému priečinku.': 'Először írd be a régi mappa elérési útját.',
    'Najprv vyplň ID kanála oznámení.': 'Először töltsd ki a bejelentések csatornájának azonosítóját.',
    'Najvernejší diváci': 'Leghűségesebb nézők',
    'Nastavenie Spotify': 'Spotify beállítások',
    'Nastaviť / zmeniť heslo': 'Jelszó beállítása / módosítása',
    'Načítavam adresu tunela…': 'Alagút címének betöltése…',
    'Načítavam servery…': 'Szerverek betöltése…',
    'Načítavam…': 'Betöltés…',
    'Načítať servery a kanály': 'Szerverek és csatornák betöltése',
    'Nepodarilo sa uložiť': 'Nem sikerült menteni',
    'Nepodarilo sa začať pripojenie.': 'Nem sikerült elindítani a csatlakozást.',
    'Neskôr': 'Később',
    'New Application': 'New Application',
    'Nižšie klikni': 'Lent kattints',
    'Nižšie v Setupe vyplň ID zo svojich developer aplikácií a pripoj vlastné účty. Odporúčame samostatný bot účet a dať mu v kanáli moderátora.': 'Lent a Setupban töltsd ki az azonosítókat a fejlesztői alkalmazásaidból, és csatlakoztasd a saját fiókjaidat. Külön bot fiókot ajánlunk, és adj neki moderátort a csatornán.',
    'Notifikácie': 'Értesítések',
    'Nové heslo (aspoň 8 znakov)': 'Új jelszó (legalább 8 karakter)',
    'Nové heslo ešte raz': 'Új jelszó még egyszer',
    'Now playing pre OBS – Browser Source': 'Now playing OBS-hez – Browser Source',
    'Nákupy': 'Vásárlások',
    'Návod krok za krokom:': 'Lépésről lépésre útmutató:',
    'OAuth consent screen': 'OAuth consent screen',
    'Odhlásiť sa': 'Kijelentkezés',
    'Odporúčaný ngrok (pevná adresa):': 'Ajánlott ngrok (fix cím):',
    'Otvoriť widget': 'Widget megnyitása',
    'Pingnúť rolu pri live': 'Szerep pingelése élő adáskor',
    'Platforma': 'Platform',
    'Platforma musí byť': 'A platformnak ennek kell lennie:',
    'Popisok': 'Felirat',
    'Posielať aj na Discord (webhook z env)': 'Küldés Discordra is (webhook env-ből)',
    'Posielať odkaz na klip aj na Discord webhook (treba zapnúť aj v Notifikáciách)': 'Klip linkjének küldése Discord webhookra is (az Értesítésekben is be kell kapcsolni)',
    'Posielať varovnú správu do chatu': 'Figyelmeztető üzenet küldése a csevegésbe',
    'Poslať testovaciu správu do kanála oznámení': 'Tesztüzenet küldése a bejelentések csatornájára',
    'Posledné:': 'Legutóbbi:',
    'Potvrdzovať prihlásenie v chate': 'Nevezések megerősítése a csevegésben',
    'Povolené domény (oddeľ čiarkou)': 'Engedélyezett domainek (vesszővel elválasztva)',
    'Pozvať bota na server': 'Bot meghívása a szerverre',
    'Pre Twitch webhooky a mobilné ovládanie si vytvor vlastnú ngrok statickú doménu a vyplň ju v Setupe.': 'A Twitch webhookokhoz és a mobil vezérléshez hozz létre saját ngrok statikus domaint, és töltsd ki a Setupban.',
    'Prefix príkazov': 'Parancs prefix',
    'Prehľad': 'Áttekintés',
    'Prelosovať': 'Újrasorsolás',
    'Pridať do titulkov': 'Hozzáadás a stáblistához',
    'Pridať ručne (donate a pod.) – meno': 'Kézi hozzáadás (donate stb.) – név',
    'Priečinok:': 'Mappa:',
    'Pripojiť Kick': 'Kick csatlakoztatása',
    'Pripojiť Twitch': 'Twitch csatlakoztatása',
    'Pripojiť YouTube': 'YouTube csatlakoztatása',
    'Progres bar do OBS. Pridaj Browser Source': 'Folyamatsáv OBS-hez. Adj hozzá Browser Source-t',
    'Príkazy': 'Parancsok',
    'Príkazy zapnuté (!ping, !help + vlastné príkazy)': 'Parancsok bekapcsolva (!ping, !help + saját parancsok)',
    'Príkazy, časované správy a texty si uprav v dashboarde podľa seba. Ak prechádzaš zo starého priečinka bota, použi import nastavení nižšie.': 'A parancsokat, időzített üzeneteket és szövegeket a dashboardon szabd magadra. Ha a régi bot mappából költözöl, használd az alábbi beállításimportot.',
    'Raid shoutout zapnutý': 'Raid shoutout bekapcsolva',
    'Reset Token': 'Reset Token',
    'Reset zoznamu': 'Lista visszaállítása',
    'Reštartujem appku…': 'Alkalmazás újraindítása…',
    'Rovnaká šanca pre všetkých': 'Egyenlő esély mindenkinek',
    'Rozumiem': 'Értem',
    'Ručný aktuálny počet (záloha)': 'Kézi aktuális szám (tartalék)',
    'Server Members Intent': 'Server Members Intent',
    'Servery načítané, vyber kanály tlačidlami.': 'Szerverek betöltve, válaszd ki a csatornákat a gombokkal.',
    'Setup': 'Setup',
    'Setup / Pripojenie': 'Setup / Csatlakozás',
    'Skontrolovať aktualizácie': 'Frissítések ellenőrzése',
    'Song request': 'Song request',
    'Spam: max. opakovaní': 'Spam: max. ismétlések',
    'Spam: okno (sekundy)': 'Spam: ablak (másodperc)',
    'Spustiť': 'Indítás',
    'Spustiť N1GHT Bot automaticky po prihlásení do Windows': 'N1GHT Bot automatikus indítása Windowsba bejelentkezés után',
    '⚙️ Nastavenia aplikácie': '⚙️ Alkalmazás beállításai',
    'Upozornenia na aktualizáciu (banner, keď je novšia verzia)': 'Frissítési értesítések (banner, ha újabb verzió van)',
    'Pri zavretí okna (X) nechať appku bežať na pozadí v tray': 'Ablak bezárásakor (X) az alkalmazás fusson tovább a háttérben a tálcán',
    'Nastavenia aplikácie uložené.': 'Alkalmazás beállításai mentve.',
    'Spustiť giveaway': 'Giveaway indítása',
    'Spustiť tunel': 'Alagút indítása',
    'Spustiť tunel automaticky po štarte bota': 'Alagút automatikus indítása a bot indítása után',
    'Spúšťať Spotify widget spolu s botom': 'Spotify widget indítása a bottal együtt',
    'Stav platforiem': 'Platformok állapota',
    'Stav tunela:': 'Alagút állapota:',
    'Stav:': 'Állapot:',
    'Sub': 'Sub',
    'Sub a jeho tier sa pozná z odznaku v chate; pri účastníkovi nižšie vieš tier nastaviť aj ručne (—/T1/T2/T3) a suba prepnúť ⭐. Pri šanciach podľa tieru majú subovia v battle animácii zlaté brnenie a viac životov podľa váhy tieru, pri rovnakej šanci vyzerajú všetci rovnako. Nastavenie šancí sa ukladá a pri ďalšom otvorení dashboardu sa obnoví.': 'A subot és tierjét a csevegésben lévő jelvényről ismeri fel; az alábbi résztvevőnél a tiert kézzel is beállíthatod (—/T1/T2/T3), a subot pedig ⭐-val kapcsolhatod. Tier szerinti esélyeknél a suboknak arany páncéljuk és a tier súlya szerint több életük van a csataanimációban, egyenlő esélynél mindenki ugyanúgy néz ki. Az esélybeállítás mentődik, és a dashboard következő megnyitásakor visszaáll.',
    'Subovia/členovia + moderátori': 'Subok/tagok + moderátorok',
    'Súčasné heslo (len pri zmene z mobilu)': 'Jelenlegi jelszó (csak mobilról történő módosításkor)',
    'Sťahujem aktualizáciu…': 'Frissítés letöltése…',
    'Test user': 'Test user',
    'Text ({channel}, {platform}, {url}, {title})': 'Szöveg ({channel}, {platform}, {url}, {title})',
    'Text ({user} = follower, {url} = odkaz na jeho kanál)': 'Szöveg ({user} = követő, {url} = link a csatornájára)',
    'Text ({user} = označenie člena)': 'Szöveg ({user} = tag megjelölése)',
    'Text shoutoutu ({user} = raider, {viewers} = počet divákov, {url} = odkaz na jeho kanál)': 'Shoutout szövege ({user} = raider, {viewers} = nézők száma, {url} = link a csatornájára)',
    'Text správy': 'Üzenet szövege',
    'Text uvítania ({user} = meno diváka)': 'Üdvözlés szövege ({user} = néző neve)',
    'Tier 1': 'Tier 1',
    'Tier 2': 'Tier 2',
    'Tier 3': 'Tier 3',
    'Timeout (sekundy)': 'Timeout (másodperc)',
    'Trvanie prihlasovania (minúty, 0 = bez limitu)': 'Jelentkezés időtartama (perc, 0 = nincs limit)',
    'Tu zapni modul, klikni': 'Itt kapcsold be a modult, kattints',
    'Twitch': 'Twitch',
    'Twitch:': 'Twitch:',
    'Ukladám Setup a spúšťam tunel…': 'Setup mentése és alagút indítása…',
    'Ukončiť': 'Befejezés',
    'Uložené': 'Mentve',
    'Uložené lokálne ✅': 'Helyben mentve ✅',
    'Uložené ✅': 'Mentve ✅',
    'Uložiť Setup': 'Setup mentése',
    'Uložiť nastavenia': 'Beállítások mentése',
    'Uvítanie zapnuté': 'Üdvözlés bekapcsolva',
    'V kategórii': 'Kategóriában',
    'Varovná správa ({user} = meno)': 'Figyelmeztető üzenet ({user} = név)',
    'Vlastný Discord bot pre tvoj server: uvítanie nových členov, live oznámenia pre tvoje Kick/Twitch/YouTube kanály a príkazy (': 'Saját Discord bot a szerveredhez: új tagok üdvözlése, élő bejelentések a Kick/Twitch/YouTube csatornáidhoz és parancsok (',
    'Vymazať zoznam outro titulkov?': 'Törlöd az outro stáblista listáját?',
    'Vyplň ID zo svojich developer aplikácií, ulož a klikni Pripojiť. Tokeny sa uložia len do súboru': 'Töltsd ki az azonosítókat a fejlesztői alkalmazásaidból, ments, és kattints a Csatlakoztatásra. A tokenek csak ebbe a fájlba mentődnek:',
    'Váhy tierov suba (× šanca oproti ostatným)': 'Sub tier súlyok (× esély a többiekhez képest)',
    'Výnimka pre subov/členov': 'Kivétel suboknak/tagoknak',
    'Vľavo': 'Bal oldalt',
    'Web application': 'Web application',
    'Widget do OBS, ktorý strieda tvoje siete s ikonami a': 'OBS widget, amely ikonokkal váltogatja a közösségi felületeidet és',
    'Widget zapnutý': 'Widget bekapcsolva',
    'Widgety': 'Widgetek',
    'Widgety sa vedia spúšťať': 'A widgetek elindulhatnak',
    'YouTube': 'YouTube',
    'YouTube (odberatelia)': 'YouTube (feliratkozók)',
    'YouTube Data API v3': 'YouTube Data API v3',
    'Zakázané slová (oddeľ čiarkou)': 'Tiltott szavak (vesszővel elválasztva)',
    'Zapnuté (!predpoved, !tip, !anketa, !hlas – spúšťa moderátor)': 'Bekapcsolva (!predpoved, !tip, !anketa, !hlas – moderátor indítja)',
    'Zapnuté (!sr, !fronta, !skip pre moderátorov)': 'Bekapcsolva (!sr, !fronta, !skip moderátoroknak)',
    'Zapnúť zvuky (meče, dav, fanfáry)': 'Hangok bekapcsolása (kardok, tömeg, fanfárok)',
    'Zaregistrovať webhooky': 'Webhookok regisztrálása',
    'Zastaviť': 'Leállítás',
    'Zatiaľ nikto.': 'Még senki.',
    'Zatiaľ žiadne novinky.': 'Még nincsenek hírek.',
    'Zatiaľ žiadne nákupy.': 'Még nincsenek vásárlások.',
    'Zatiaľ žiadne zaznamenané udalosti.': 'Még nincsenek rögzített események.',
    'Zatiaľ žiadny víťaz – čaká sa na losovanie.': 'Még nincs nyertes – sorsolásra vár.',
    'Zavrieť': 'Bezárás',
    'Zvuk battle animácie': 'Csataanimáció hangja',
    'Zvukové alerty zapnuté': 'Hangriasztások bekapcsolva',
    'a': 'és',
    'a klikni': 'és kattints',
    'a nič netreba znova nastavovať. Ak widget už beží, bot druhú kópiu nespustí.': 'és semmit sem kell újra beállítani. Ha a widget már fut, a bot nem indít második példányt.',
    'a pri jeho vypnutí sa ukončia spolu s ním. Každý widget zostáva samostatný vo vlastnom priečinku – funguje aj bez bota cez jeho': 'és kikapcsolásakor vele együtt leállnak. Minden widget önálló marad a saját mappájában – a bot nélkül is működik a saját',
    'a token skopíruj.': 'és másold le a tokent.',
    'beží': 'fut',
    'beží (mimo bota)': 'fut (boton kívül)',
    'cez oficiálne API, po aktualizácii treba v Setupe znova kliknúť': 'hivatalos API-n keresztül, frissítés után a Setupban újra kattintani kell',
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
    'https://tvoja-domena/oauth/twitch': 'https://a-domained/oauth/twitch',
    'https://tvoja-domena/webhook/kick': 'https://a-domained/webhook/kick',
    'kick zaškrtnutý': 'kick bejelölve',
    'kick: zapnutý · pripravený': 'kick: bekapcsolva · kész',
    'len raz. Potom klikni': 'csak egyszer. Ezután kattints',
    'mazanie a dočasný ban v live chate dovoľuje len moderátorovi chatu – ak bot moderátor nie je, správa ostane a v Logoch uvidíš, že zmazanie zlyhalo. Moderátori a majiteľ kanála majú výnimku vždy.': 'az élő csevegésben a törlést és az ideiglenes bant csak a csevegés moderátorának engedi – ha a bot nem moderátor, az üzenet megmarad, és a Logokban látod, hogy a törlés sikertelen volt. A moderátorok és a csatorna tulajdonosa mindig kivételt képeznek.',
    'mobilom načítaj QR kód,': 'telefonnal olvasd be a QR-kódot,',
    'napr. 10 €': 'pl. 10 €',
    'napr. AnonymnyHrdina': 'pl. NevtelenHos',
    'napr. C:\\Users\\...\\spotify-widget': 'pl. C:\\Users\\...\\spotify-widget',
    'napr. Steam kľúč / 10 €': 'pl. Steam kulcs / 10 €',
    'nastav si heslo (karta 🔐 pod týmto),': 'állíts be jelszót (🔐 kártya ez alatt),',
    'nebeží': 'nem fut',
    'nenájdený': 'nem található',
    'nepripojený': 'nincs csatlakoztatva',
    'ngrok authtoken': 'ngrok authtoken',
    'ngrok statickú doménu': 'ngrok statikus domaint',
    'nižšie. Postup:': 'lent. Lépések:',
    'oficiálne clip API pre botov nemajú – bot to v chate zrozumiteľne povie a klip sa robí tlačidlom na stránke.': 'nincs hivatalos clip API-juk botok számára – a bot ezt érthetően elmondja a csevegésben, a klip pedig az oldalon lévő gombbal készül.',
    'ovládanie pre Kick · Twitch · YouTube': 'vezérlés Kick · Twitch · YouTube számára',
    'poďakovanie': 'köszönet',
    'pridaj Browser Source': 'adj hozzá Browser Source-t',
    'prihlasovanie ešte ${Math.ceil(a.seconds_left/60)} min': 'jelentkezés még ${Math.ceil(a.seconds_left/60)} perc',
    'prihlasovanie otvorené': 'jelentkezés nyitva',
    'prihlasovanie uzavreté': 'jelentkezés lezárva',
    'prihlás sa a pridaj si stránku na plochu ako appku (Android Chrome: menu ⋮ → Pridať na plochu; iPhone Safari: Zdieľať → Pridať na plochu). Bot aj tunel musia na PC bežať.': 'jelentkezz be, és add hozzá az oldalt a kezdőképernyőhöz alkalmazásként (Android Chrome: ⋮ menü → Hozzáadás a kezdőképernyőhöz; iPhone Safari: Megosztás → Hozzáadás a kezdőképernyőhöz). A botnak és az alagútnak futnia kell a PC-n.',
    'pripojený': 'csatlakoztatva',
    'rovnaká šanca pre všetkých': 'egyenlő esély mindenkinek',
    'si nastav vlastný socials handle a v Setupe heslo dashboardu pre mobil.': 'állítsd be a saját socials handle-ödet és a Setupban a dashboard jelszavát mobilra.',
    'sounds': 'sounds',
    'start-windows.bat': 'start-windows.bat',
    'sub': 'sub',
    'subovia majú ${fmtWeight(a.sub_weight)}× väčšiu šancu': 'a suboknak ${fmtWeight(a.sub_weight)}× nagyobb esélyük van',
    'svojich': 'saját',
    'sám': 'magától',
    'v mobile sa prihlásiš heslom': 'mobilon jelszóval jelentkezel be',
    'vedia správu zmazať aj dať timeout, bot musí byť moderátor kanála.': 'törölhetik az üzenetet és timeoutot adhatnak, a botnak a csatorna moderátorának kell lennie.',
    'vedľa aplikácie a samy sa obnovujú. Nikdy ich neposielaj do chatu.': 'az alkalmazás mellett, és maguktól frissülnek. Soha ne küldd őket a csevegésbe.',
    'vedľa aplikácie, nikam sa neposielajú.': 'az alkalmazás mellett, sehová sem küldődnek.',
    'vedľa appky, názov súboru bez prípony je názov zvuku. Zoznam pre divákov:': 'mappa az alkalmazás mellett, a kiterjesztés nélküli fájlnév a hang neve. Lista nézőknek:',
    'vedľa appky.': 'az alkalmazás mellett.',
    'vlož': 'írd be',
    'vlož presne': 'írd be pontosan',
    'vyplň názvy': 'töltsd ki a neveket:',
    'vytvorí klip a pošle odkaz do chatu.': 'klipet készít, és linket küld a csevegésbe.',
    'vyššie vyplň': 'fent töltsd ki',
    'zatiaľ nikto': 'még senki',
    'zaškrtnutá': 'bejelölve',
    'zároveň s botom': 'a bottal együtt',
    'Úrovne (jeden riadok: Názov = body)': 'Szintek (egy sor: Név = pontok)',
    'Účastníci (${entrants.length}) – ⭐ prepne suba,': 'Résztvevők (${entrants.length}) – ⭐ átkapcsolja a subot,',
    'Časované správy': 'Időzített üzenetek',
    'Šance podľa tieru suba': 'Esélyek sub tier szerint',
    'Šance pri losovaní': 'Sorsolási esélyek',
    'Štartovné body': 'Kezdő pontok',
    'šance podľa tieru suba (T1': 'esélyek sub tier szerint (T1',
    'Žiadna giveaway nebeží.': 'Nem fut giveaway.',
    'Žiadny server – skontroluj token a či je bot pozvaný na server.': 'Nincs szerver – ellenőrizd a tokent, és hogy a bot meg van-e hívva a szerverre.',
    '– bez toho bot príkazy ignoruje (registrácia webhookov ho zapne automaticky). V kategórii 📊 Prehľad (Stav platforiem) musí svietiť': '– enélkül a bot figyelmen kívül hagyja a parancsokat (a webhookok regisztrálása automatikusan bekapcsolja). A 📊 Áttekintés kategóriában (Platformok állapota) ennek kell világítania:',
    '– keď appku zavrieš, Discord bot bude offline. Token ostáva len lokálne v': '– amikor bezárod az alkalmazást, a Discord bot offline lesz. A token csak helyben marad ebben:',
    '•••••• (prázdne = ponechať)': '•••••• (üres = megtartás)',
    '…': '…',
    '→': '→',
    '→ External, vyplň názov a svoj e-mail, seba pridaj ako': '→ External, töltsd ki a nevet és az e-mailedet, magadat add hozzá mint',
    '→ typ': '→ típus',
    '→ vytvor projekt. 2.': '→ projekt létrehozása. 2.',
    '→ zapni': '→ kapcsold be',
    '⏰': '⏰',
    '⏰ Časované správy': '⏰ Időzített üzenetek',
    '▶️ Otestovať zvuk fanfara': '▶️ fanfara hang tesztelése',
    '⚔️': '⚔️',
    '⚔️ Aréna battle animácie': '⚔️ Csataanimáció arénája',
    '⚔️ Battle prelosovať': '⚔️ Csata újrasorsolása',
    '⚔️ Spustiť battle animáciu': '⚔️ Csataanimáció indítása',
    '⚠️ Heslo ešte nie je nastavené – najprv si ho nastav v karte 🔐 nižšie, inak sa z mobilu neprihlásiš.': '⚠️ A jelszó még nincs beállítva – először állítsd be az alábbi 🔐 kártyán, különben mobilról nem tudsz bejelentkezni.',
    '⚡ Rýchle akcie': '⚡ Gyors műveletek',
    '✅ Heslo je nastavené – mobilom načítaj QR kód a prihlás sa.': '✅ A jelszó be van állítva – telefonnal olvasd be a QR-kódot, és jelentkezz be.',
    '✕': '✕',
    '❄️ Zimná (sneh)': '❄️ Téli (hó)',
    '⭐ Loyalty úrovne': '⭐ Loyalty szintek',
    '🆕 Novinky': '🆕 Újdonságok',
    '🌋 Lávová (žeravé pukliny)': '🌋 Lávás (izzó repedések)',
    '🌐 Platformy': '🌐 Platformok',
    '🌙 Nočná (mesiac, fakle)': '🌙 Éjszakai (hold, fáklyák)',
    '🎁': '🎁',
    '🎁 Giveaway': '🎁 Giveaway',
    '🎉 Čo je nové': '🎉 Mi az új',
    '🎉 Čo je nové vo verzii': '🎉 Mi az új a verzióban',
    '🎬 Clip príkaz': '🎬 Clip parancs',
    '🎬 Outro titulky': '🎬 Outro stáblista',
    '🎬 Prehrať outro': '🎬 Outro lejátszása',
    '🎮': '🎮',
    '🎮 Hry o body': '🎮 Pontjátékok',
    '🎮 Príkazy': '🎮 Parancsok',
    '🎯 Cieľ followerov': '🎯 Követőcél',
    '🎵': '🎵',
    '🎵 Song request': '🎵 Song request',
    '🎵 Spotify widget': '🎵 Spotify widget',
    '🏆 Losovať výhercu': '🏆 Nyertes sorsolása',
    '🏆 Panel víťaza': '🏆 Nyertes panel',
    '🏆 Víťaz giveaway': '🏆 Giveaway nyertese',
    '🏟️ Gladiátorská (piesok, západ slnka)': '🏟️ Gladiátor (homok, naplemente)',
    '👋 Prvé spustenie – nastavenie krok za krokom': '👋 Első indítás – beállítás lépésről lépésre',
    '👋 Uvítanie nových divákov': '👋 Új nézők üdvözlése',
    '👋 Uvítanie nových členov': '👋 Új tagok üdvözlése',
    '💜 Shoutout pri followe': '💜 Shoutout follow esetén',
    '💬': '💬',
    '💬 Discord modul': '💬 Discord modul',
    '💬 Príkazy': '💬 Parancsok',
    '📊': '📊',
    '📊 Prehľad': '📊 Áttekintés',
    '📊 Stav platforiem': '📊 Platformok állapota',
    '📋': '📋',
    '📋 Logy': '📋 Logok',
    '📜 Zobraziť patch notes': '📜 Patch notes megjelenítése',
    '📥 Import nastavení zo starého priečinka': '📥 Beállítások importálása a régi mappából',
    '📱 Mobil / Setup': '📱 Mobil / Setup',
    '📱 Ovládanie z mobilu': '📱 Vezérlés mobilról',
    '📲 Pridať na plochu ako appku': '📲 Hozzáadás a kezdőképernyőhöz alkalmazásként',
    '🔄 Dostupná aktualizácia': '🔄 Frissítés érhető el',
    '🔊 Zvukové alerty za body': '🔊 Hangriasztások pontokért',
    '🔌': '🔌',
    '🔌 Setup – pripojenie platforiem': '🔌 Setup – platformok csatlakoztatása',
    '🔐 Heslo dashboardu (pre mobil)': '🔐 Dashboard jelszó (mobilra)',
    '🔔': '🔔',
    '🔔 Kick notifikácie': '🔔 Kick értesítések',
    '🔗 Socials rotátor': '🔗 Socials rotátor',
    '🔮 Predpovede a ankety': '🔮 Előrejelzések és szavazások',
    '🔴 Live oznámenia': '🔴 Élő bejelentések',
    '🖥️ Aplikácia': '🖥️ Alkalmazás',
    '🚨 Shoutout pri raide': '🚨 Shoutout raid esetén',
    '🛒 Obchod za body': '🛒 Pontbolt',
    '🛡️': '🛡️',
    '🛡️ Moderácia': '🛡️ Moderáció',
    '🧩': '🧩',
    '🧩 Widgety': '🧩 Widgetek',
    'N1GHT Bot – ovládanie': 'N1GHT Bot – vezérlés',
    'ovládanie': 'vezérlés',
    'Kanál': 'Csatorna',
    'Príkaz (bez !)': 'Parancs (! nélkül)',
    'Odpoveď': 'Válasz',
    'Zapnutý': 'Bekapcsolva',
    'Zmazať': 'Törlés',
    'Názov': 'Név',
    'Správa': 'Üzenet',
    'Text odpovede': 'Válasz szövege',
    'novy': 'uj',
    'novy-casovac': 'novy-casovac',
    'Vitaj v N1GHT komunite, @{user}! 🌙': 'Üdv a N1GHT közösségben, @{user}! 🌙',
    'Vitaj na serveri, {user}! 🌙': 'Üdv a szerveren, {user}! 🌙',
    'Uložené {time}': 'Mentve {time}',
    'zapnutý': 'bekapcsolva',
    'vypnutý': 'kikapcsolva',
    'pripravený': 'kész',
    'online': 'online',
    'offline': 'offline',
    '⚠️ {platform} je pripojený, ale': '⚠️ {platform} csatlakoztatva van, de',
    '– bot jeho príkazy ignoruje. Zaškrtni ho v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '– a bot figyelmen kívül hagyja a parancsait. Jelöld be a 📊 Áttekintés kategóriában (Platformok szakasz), és kattints a Beállítások mentésére.',
    '⚠️ {platform} je pripojený, ale vypnutý – bot jeho príkazy ignoruje. Zaškrtni ho v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '⚠️ {platform} csatlakoztatva van, de ki van kapcsolva – a bot figyelmen kívül hagyja a parancsait. Jelöld be a 📊 Áttekintés kategóriában (Platformok szakasz), és kattints a Beállítások mentésére.',
    'Verzia bota:': 'Bot verzió:',
    'Verzia bota: {version}': 'Bot verzió: {version}',
    'beží na {url}': 'fut itt: {url}',
    'nebeží – {error}': 'nem fut – {error}',
    'Fronta: {queue}': 'Sor: {queue}',
    'Zatiaľ žiadne logy.': 'Még nincsenek logok.',
    '{price} bodov': '{price} pont',
    'bodov': 'pont',
    'vybavené': 'elintézve',
    'Označiť ako vybavené': 'Megjelölés elintézettként',
    'Importujem…': 'Importálás…',
    'Import zlyhal.': 'Az import sikertelen.',
    'Máš najnovšiu verziu {version}.': 'A legújabb verziód van: {version}.',
    'Je dostupná nová verzia': 'Új verzió érhető el',
    'vyplnené': 'kitöltve',
    'Kick Client ID': 'Kick Client ID',
    'Kick Client Secret': 'Kick Client Secret',
    'Verejná HTTPS URL pre webhooky (tunel)': 'Nyilvános HTTPS URL webhookokhoz (alagút)',
    'ngrok statická doména (napr. nieco.ngrok-free.app)': 'ngrok statikus domain (pl. valami.ngrok-free.app)',
    'Twitch Client ID': 'Twitch Client ID',
    'Twitch Client Secret': 'Twitch Client Secret',
    'Twitch ID tvojho kanála (doplní sa samo)': 'Csatornád Twitch ID-ja (magától kitöltődik)',
    'YouTube (Google) Client ID': 'YouTube (Google) Client ID',
    'YouTube (Google) Client Secret': 'YouTube (Google) Client Secret',
    'Discord webhook URL (clip/oznámenia)': 'Discord webhook URL (klipek/bejelentések)',
    'Discord Application ID (pre invite link)': 'Discord Application ID (meghívó linkhez)',
    'Discord bot token (modul, len lokálne)': 'Discord bot token (modul, csak helyben)',
    'Redirect URI nižšie idú cez pevnú verejnú (ngrok) adresu. Pred kliknutím na Pripojiť musí bežať tunel (Spustiť tunel nižšie).': 'Az alábbi Redirect URI-k a fix nyilvános (ngrok) címen mennek keresztül. A Csatlakoztatásra kattintás előtt az alagútnak futnia kell (Alagút indítása lent).',
    'Redirect URI nižšie sú lokálne. Pre Twitch (vyžaduje HTTPS) najprv vyššie vyplň ngrok statickú doménu a authtoken, ulož Setup a spusti tunel – adresa sa potom zmení na verejnú.': 'Az alábbi Redirect URI-k helyiek. Twitch-hez (HTTPS-t igényel) először fent töltsd ki az ngrok statikus domaint és az authtokent, mentsd a Setupot, és indítsd el az alagutat – a cím ezután nyilvánosra változik.',
    'Priečinok: {path}': 'Mappa: {path}',
    '{count} meno': '{count} név',
    '{count} mien': '{count} név',
    'meno': 'név',
    'mien': 'név',
    'Posledné: {items}': 'Legutóbbi: {items}',
    'resub': 'resub',
    'kľúčové slovo': 'kulcsszó',
    '· kľúčové slovo': '· kulcsszó',
    'prihlasovanie ešte {minutes} min': 'jelentkezés még {minutes} perc',
    'subovia majú {weight}× väčšiu šancu': 'a suboknak {weight}× nagyobb esélyük van',
    'šance podľa tieru suba (T1 {tier1}× · T2 {tier2}× · T3 {tier3}×)': 'esélyek sub tier szerint (T1 {tier1}× · T2 {tier2}× · T3 {tier3}×)',
    'Účastníci ({count}) – ⭐ prepne suba, tier nastavíš výberom —/T1/T2/T3:': 'Résztvevők ({count}) – ⭐ átkapcsolja a subot, a tiert a —/T1/T2/T3 választóval állítod be:',
    'tier nastavíš výberom —/T1/T2/T3:': 'a tiert a —/T1/T2/T3 választóval állítod be:',
    'Prepnúť suba': 'Sub átkapcsolása',
    'Nastaviť tier účastníka': 'Résztvevő tierjének beállítása',
    '— bez tieru': '— tier nélkül',
    'váha': 'súly',
    '· váha': '· súly',
    'cena:': 'nyeremény:',
    '· cena:': '· nyeremény:',
    'Správy víťaza z chatu (najnovšie dole):': 'A nyertes csevegőüzenetei (legújabbak lent):',
    'Víťaz zatiaľ do chatu nič nenapísal.': 'A nyertes még semmit sem írt a csevegésbe.',
    'História výhercov:': 'Nyertesek története:',
    'prelosované': 'újrasorsolva',
    '· prelosované': '· újrasorsolva',
    'QR kód na otvorenie dashboardu v mobile': 'QR-kód a dashboard mobilon való megnyitásához',
    'Adresa pre mobil:': 'Mobil cím:',
    'Adresa pre mobil: {url}': 'Mobil cím: {url}',
    '⚠️ Tunelová adresa zatiaľ nie je nastavená – vyššie vyplň ngrok statickú doménu a authtoken, ulož Setup a klikni Spustiť tunel.': '⚠️ Az alagút címe még nincs beállítva – fent töltsd ki az ngrok statikus domaint és az authtokent, mentsd a Setupot, és kattints az Alagút indítására.',
    'Dostupné zvuky: {sounds}': 'Elérhető hangok: {sounds}',
    'vlastný súbor': 'saját fájl',
    ', vlastný súbor': ', saját fájl',
    '({price} b.)': '({price} pont)',
    '({price} b., vlastný súbor)': '({price} pont, saját fájl)',
    'použiť pre oznámenia': 'használat bejelentésekhez',
    'použiť pre uvítanie': 'használat üdvözléshez',
    'Verzia {version}': '{version} verzió',
    '📜 Patch notes': '📜 Patch notes',
    '🎉 Čo je nové vo verzii {version}': '🎉 Mi az új a(z) {version} verzióban',
    'Jazyk': 'Nyelv',
    'Jazyk aplikácie': 'Alkalmazás nyelve',
    'Jazyk dashboardu': 'Dashboard nyelve',
    'Jazyk bota': 'Bot nyelve',
    'Jazyk správ bota': 'Bot üzeneteinek nyelve',
    'Rovnaký ako jazyk appky': 'Ugyanaz, mint az alkalmazás nyelve',
    'Slovenčina': 'Slovenčina',
    'English': 'English',
    '🌐 Jazyk': '🌐 Nyelv',
    'Jazyk aplikácie prepne celý dashboard. Jazyk správ bota určuje, v akom jazyku bot odpovedá v chate; tvoje vlastné texty sa nemenia.': 'Az alkalmazás nyelve az egész dashboardot átkapcsolja. A bot üzeneteinek nyelve határozza meg, milyen nyelven válaszol a bot a csevegésben; a saját szövegeid nem változnak.',
    'Jazyk správ bota do chatu': 'Bot csevegőüzeneteinek nyelve',
    'Rovnaký ako jazyk aplikácie': 'Ugyanaz, mint az alkalmazás nyelve',
    'Jazyk / Language': 'Nyelv / Language',
    '🎨 Téma vzhľadu': '🎨 Megjelenési téma',
    'Téma vzhľadu': 'Megjelenési téma',
    'Vyber si vzhľad celého dashboardu. Voľba sa uloží a ostane aj po reštarte či aktualizácii.': 'Válaszd ki az egész dashboard megjelenését. A választás mentődik, és újraindítás vagy frissítés után is megmarad.',
    'Moderný tmavý': 'Modern sötét',
    'Gaming neón': 'Gaming neon',
    'Čistý minimalistický': 'Tiszta minimalista',
    'Stream kokpit': 'Stream kokpit',
    'Tmavý dashboard v N1GHT farbách': 'Sötét dashboard N1GHT színekben',
    'Tmavomodrý neónový gaming štýl': 'Sötétkék neon gaming stílus',
    'Svetlý a vzdušný dizajn': 'Világos és levegős dizájn',
    'Gradient sidebar a veľké karty': 'Gradiens oldalsáv és nagy kártyák',
    'Aktualizácia appky: pomocný skript teraz počká, kým sa stará appka úplne vypne, až potom nahradí súbor a novú verziu sám znova spustí.': 'Alkalmazásfrissítés: a segédszkript most megvárja, amíg a régi alkalmazás teljesen leáll, csak ezután cseréli le a fájlt, és magától újraindítja az új verziót.',
    'Témy vzhľadu dashboardu: Moderný tmavý, Gaming neón, Čistý minimalistický a Stream kokpit. Prepneš ich v hlavičke alebo v Setupe a voľba sa pamätá aj po aktualizácii.': 'Dashboard megjelenési témák: Modern sötét, Gaming neon, Tiszta minimalista és Stream kokpit. A fejlécben vagy a Setupban kapcsolhatod őket, és a választás frissítés után is megmarad.',
    '🌐': '🌐',
    '🎨': '🎨',
    '✨ Pridané': '✨ Hozzáadva',
    '🛠️ Opravené': '🛠️ Javítva',
    '🔄 Zmenené': '🔄 Módosítva',
    '🗑️ Odstránené': '🗑️ Eltávolítva',
    'Prepínanie jazyka: angličtina sa už naozaj prepne. Slovník prekladov chýbal v zabalenej appke, takže prepnutie do angličtiny nič nespravilo.': 'Nyelvváltás: az angol most már tényleg átkapcsol. A fordítási szótár hiányzott a csomagolt alkalmazásból, ezért az angolra váltás semmit sem csinált.',
    'Aktualizácia appky: appka si už neponúka vlastnú verziu ako aktualizáciu donekonečna. Prechodové vydania 1.1.0 až 1.1.2 sa správne porovnávajú so sémantickými verziami a od tejto verzie idú aktualizácie normálne.': 'Alkalmazásfrissítés: az alkalmazás már nem kínálja fel végtelenül a saját verzióját frissítésként. Az átmeneti 1.1.0–1.1.2 kiadások helyesen hasonlítódnak össze a szemantikus verziókkal, és ettől a verziótól a frissítések normálisan mennek.',
    'Štart appky na Windowse: okno appky teraz beží oddelene od bota, takže ak sa okno nepodarí otvoriť, dashboard sa otvorí v prehliadači a bot zostáva bežať.': 'Alkalmazás indítása Windowson: az alkalmazás ablaka most külön fut a bottól, így ha az ablak nem nyitható meg, a dashboard a böngészőben nyílik meg, és a bot tovább fut.',
    'Štart appky na Windowse: ak sa natívne okno zavrie hneď po štarte, dashboard sa otvorí v prehliadači a bot zostáva bežať, namiesto tichého vypnutia. Chyby pri štarte sa zapisujú do logu.': 'Alkalmazás indítása Windowson: ha a natív ablak közvetlenül indítás után bezárul, a dashboard a böngészőben nyílik meg, és a bot tovább fut, ahelyett hogy csendben kilépne. Az indítási hibák a logba íródnak.',
    'Nastavenia aplikácie v Setupe: upozornenia na aktualizáciu zapnúť/vypnúť, pri zavretí okna (X) nechať appku bežať na pozadí v tray a autostart po prihlásení do Windows a tlačidlo Skontrolovať aktualizácie na manuálnu kontrolu.': 'Alkalmazás beállításai a Setupban: frissítési értesítések be-/kikapcsolása, ablak bezárásakor (X) az alkalmazás fusson tovább a háttérben a tálcán, automatikus indítás Windowsba bejelentkezés után, és Frissítések ellenőrzése gomb a kézi ellenőrzéshez.',
    'Nové číslovanie verzií: táto verzia je 1.1.0, predchádzajúca vydaná appka je 1.0.0.': 'Új verziószámozás: ez a verzió 1.1.0, az előző kiadott alkalmazás 1.0.0.',
    'Ikona appky je naše N1GHT logo.': 'Az alkalmazás ikonja a N1GHT logónk.',
    'Prepínanie jazyka slovenčina/angličtina: appka aj správy bota, prepínač v dashboarde a v Setupe.': 'Szlovák/angol nyelvváltás: az alkalmazás és a bot üzenetei, kapcsoló a dashboardon és a Setupban.',
    'Discord modul: vlastný Discord bot v appke (uvítanie členov, live oznámenia, !ping a vlastné príkazy), sprievodca v kategórii Discord. Predvolene je vypnutý.': 'Discord modul: saját Discord bot az alkalmazásban (tagok üdvözlése, élő bejelentések, !ping és saját parancsok), útmutató a Discord kategóriában. Alapértelmezetten ki van kapcsolva.',
    'Zvukové alerty za body: !zvuk <meno> a zoznam !zvuky, OBS widget /sound-alerts, vstavané aj vlastné zvuky z priečinka sounds.': 'Hangriasztások pontokért: !zvuk <név> és !zvuky lista, OBS widget /sound-alerts, beépített és saját hangok a sounds mappából.',
    'Príkaz !clip: na Twitchi vytvorí klip cez API a pošle odkaz do chatu (po aktualizácii treba v Setupe znova Pripojiť Twitch); na Kicku a YouTube bot zrozumiteľne povie, že clip API pre botov nemajú.': '!clip parancs: Twitch-en API-n keresztül klipet készít, és linket küld a csevegésbe (frissítés után a Setupban újra csatlakoztatni kell a Twitch-t); Kicken és YouTube-on a bot érthetően elmondja, hogy nincs clip API-juk botok számára.',
    'Cieľ followerov: OBS widget /follower-goal s progresom, počet z API platformy alebo ručne z dashboardu.': 'Követőcél: OBS widget /follower-goal előrehaladással, szám a platform API-jából vagy kézzel a dashboardról.',
    'Automatický shoutout pri followe s odkazom na kanál a ochranou proti spamu.': 'Automatikus shoutout follow esetén csatornalinkkel és spamvédelemmel.',
    'Loyalty úrovne: body za aktivitu v chate, príkaz !uroven a prehľad najvernejších divákov v dashboarde.': 'Loyalty szintek: pontok csevegési aktivitásért, !uroven parancs és a leghűségesebb nézők áttekintése a dashboardon.',
    'Okno „Čo je nové“ po aktualizácii: po prvom spustení novej verzie ukáže, čo bolo pridané, opravené, zmenené alebo odstránené. Neskôr ho otvoríš v Prehľade v karte Novinky.': '„Mi az új” ablak frissítés után: az új verzió első indításakor megmutatja, mi lett hozzáadva, javítva, módosítva vagy eltávolítva. Később az Áttekintésben, az Újdonságok kártyán nyithatod meg.',
    'YouTube: nový člen a Super Chat sa ohlásia v chate.': 'YouTube: az új tag és a Super Chat bejelentésre kerül a csevegésben.',
    'Moderovanie: timeout už posiela správne ID používateľa na všetkých platformách.': 'Moderálás: a timeout most minden platformon a helyes felhasználóazonosítót küldi.',
    'YouTube live chat: bot ignoruje vlastné správy a históriu chatu po pripojení, príkazy sa nevykonajú spätne.': 'YouTube élő csevegés: a bot figyelmen kívül hagyja a saját üzeneteit és a csatlakoztatás utáni csevegéstörténetet, a parancsok nem hajtódnak végre visszamenőleg.',
    'YouTube: podrobný Google Cloud sprievodca priamo v Setupe.': 'YouTube: részletes Google Cloud útmutató közvetlenül a Setupban.',
    'Moderovanie: v dashboarde sa dajú nastaviť povolené domény, CAPS a spam prahy, výnimka pre subov/členov a varovná správa.': 'Moderálás: a dashboardon beállíthatók az engedélyezett domainek, a CAPS és spam küszöbök, a sub/tag kivétel és a figyelmeztető üzenet.',
    'Plnohodnotná Windows aplikácia N1GHT-Bot.exe s vlastným oknom.': 'Teljes értékű Windows alkalmazás, N1GHT-Bot.exe, saját ablakkal.',
    'Aktualizácie cez GitHub: banner „Dostupná aktualizácia“, stiahnutie, overenie checksumu a reštart appky.': 'Frissítések GitHubon keresztül: „Frissítés érhető el” banner, letöltés, checksum ellenőrzése és alkalmazás újraindítása.',
    'Import nastavení zo starého priečinka v Setupe.': 'Beállítások importálása a régi mappából a Setupban.',
    'Sprievodca „Prvé spustenie“ a autostart po prihlásení do Windowsu.': '„Első indítás” útmutató és automatikus indítás Windowsba bejelentkezés után.',
    'Predvolené nastavenia sú neutrálne, appku môže používať každý streamer s vlastnými účtami.': 'Az alapértelmezett beállítások semlegesek, az alkalmazást minden streamer használhatja a saját fiókjaival.',
    'Minihry o body: !duel, !kviz a !loteria.': 'Pontos minijátékok: !duel, !kviz és !loteria.',
    'Obchod za body: !obchod a !kupit, nákupy vidno v dashboarde.': 'Pontbolt: !obchod és !kupit, a vásárlások láthatók a dashboardon.',
    'Príkaz !help so zoznamom príkazov pre divákov.': '!help parancs a nézők parancslistájával.',
    'Najprv nastav heslo': 'Először állíts be jelszót',
    'Ovládanie z mobilu ešte nie je zapnuté. Na počítači otvor dashboard, v kategórii 🔌 Setup / Pripojenie nájdi 📱 Ovládanie z mobilu a nastav si heslo. Potom načítaj QR kód znova a prihlás sa.': 'A mobil vezérlés még nincs bekapcsolva. A számítógépen nyisd meg a dashboardot, a 🔌 Setup / Csatlakozás kategóriában keresd meg a 📱 Mobil vezérlést, és állíts be jelszót. Ezután olvasd be újra a QR-kódot, és jelentkezz be.',
    'Vytvor si heslo': 'Hozz létre jelszót',
    'Dashboard beží nonstop a je dostupný cez internet, preto potrebuje heslo. Zadaj jednorazový setup kód, ktorý ti dal Jozif, a zvol si vlastné heslo.': 'A dashboard folyamatosan fut, és interneten keresztül elérhető, ezért jelszóra van szüksége. Írd be az egyszeri setup kódot, amelyet Joziftól kaptál, és válassz saját jelszót.',
    'Setup kód': 'Setup kód',
    'Heslo ešte raz': 'Jelszó még egyszer',
    'Nastaviť heslo a prihlásiť sa': 'Jelszó beállítása és bejelentkezés',
    'Prihlásenie': 'Bejelentkezés',
    'Zadaj heslo dashboardu N1GHT Bot.': 'Írd be a N1GHT Bot dashboard jelszavát.',
    'Heslo': 'Jelszó',
    'Prihlásiť sa': 'Bejelentkezés',
    'Nepodarilo sa.': 'Nem sikerült.',
    'Server neodpovedá, skús znova.': 'A szerver nem válaszol, próbáld újra.',
    'Pripojené ✅': 'Csatlakoztatva ✅',
    'Nepodarilo sa ❌': 'Nem sikerült ❌',
    'Späť do aplikácie N1GHT Bot': 'Vissza a N1GHT Bot alkalmazáshoz',
    'Platforma vrátila chybu: {error}': 'A platform hibát adott vissza: {error}',
    'chýba autorizačný kód': 'hiányzó engedélyezési kód',
    'Platforma vrátila chybu: chýba autorizačný kód': 'A platform hibát adott vissza: hiányzó engedélyezési kód',
    'Prihlás sa prosím.': 'Kérlek, jelentkezz be.',
    'Outro widget funguje len lokálne na tomto počítači.': 'Az outro widget csak helyben működik ezen a számítógépen.',
    'Socials widget funguje len lokálne na tomto počítači.': 'A socials widget csak helyben működik ezen a számítógépen.',
    'Battle widget funguje len lokálne na tomto počítači.': 'A battle widget csak helyben működik ezen a számítógépen.',
    'Zvukové alerty fungujú len lokálne na tomto počítači.': 'A hangriasztások csak helyben működnek ezen a számítógépen.',
    'Len lokálne.': 'Csak helyben.',
    'Zvuk sa nenašiel.': 'A hang nem található.',
    'Follower widget funguje len lokálne na tomto počítači.': 'A követő widget csak helyben működik ezen a számítógépen.',
    'Tunelová adresa nie je nastavená.': 'Az alagút címe nincs beállítva.',
    'Chýba bezpečnostná hlavička.': 'Hiányzó biztonsági fejléc.',
    'Toto sa dá nastaviť len lokálne na počítači.': 'Ez csak helyben, a számítógépen állítható be.',
    'Najprv klikni Spustiť tunel – OAuth redirect ide cez verejnú tunelovú adresu a bez bežiaceho tunela by sa pripojenie nemalo kam vrátiť.': 'Először kattints az Alagút indítására – az OAuth átirányítás a nyilvános alagútcímen megy keresztül, és futó alagút nélkül a csatlakozásnak nem lenne hová visszatérnie.',
    ' Platforma {platform} je zároveň zapnutá v kategórii 📊 Prehľad (sekcia Platformy).': ' A(z) {platform} platform egyúttal be van kapcsolva a 📊 Áttekintés kategóriában (Platformok szakasz).',
    ' Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': ' A kick platform egyúttal be van kapcsolva a 📊 Áttekintés kategóriában (enélkül a bot figyelmen kívül hagyja a parancsokat).',
    'Šance giveaway sa nepodarilo uložiť do configu: {error}': 'A giveaway esélyeket nem sikerült a configba menteni: {error}',
    'Šance giveaway sa nepodarilo uložiť: {error}': 'A giveaway esélyeket nem sikerült menteni: {error}',
    'Aréna battle animácie: 🏟️ Gladiátorská, zvuk zapnutý.': 'Csataanimáció arénája: 🏟️ Gladiátor, hang bekapcsolva.',
    'Aréna battle animácie: 🏟️ Gladiátorská, zvuk vypnutý.': 'Csataanimáció arénája: 🏟️ Gladiátor, hang kikapcsolva.',
    'Aréna battle animácie: 🌙 Nočná, zvuk zapnutý.': 'Csataanimáció arénája: 🌙 Éjszakai, hang bekapcsolva.',
    'Aréna battle animácie: 🌙 Nočná, zvuk vypnutý.': 'Csataanimáció arénája: 🌙 Éjszakai, hang kikapcsolva.',
    'Aréna battle animácie: ❄️ Zimná, zvuk zapnutý.': 'Csataanimáció arénája: ❄️ Téli, hang bekapcsolva.',
    'Aréna battle animácie: ❄️ Zimná, zvuk vypnutý.': 'Csataanimáció arénája: ❄️ Téli, hang kikapcsolva.',
    'Aréna battle animácie: 🌋 Lávová, zvuk zapnutý.': 'Csataanimáció arénája: 🌋 Lávás, hang bekapcsolva.',
    'Aréna battle animácie: 🌋 Lávová, zvuk vypnutý.': 'Csataanimáció arénája: 🌋 Lávás, hang kikapcsolva.',
    '🏟️ Gladiátorská': '🏟️ Gladiátor',
    '🌙 Nočná': '🌙 Éjszakai',
    '❄️ Zimná': '❄️ Téli',
    '🌋 Lávová': '🌋 Lávás',
    'Šance giveaway: rovnaká šanca pre všetkých.': 'Giveaway esélyek: egyenlő esély mindenkinek.',
    'Šance giveaway podľa tieru suba: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×.': 'Giveaway esélyek sub tier szerint: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×.',
    'Tier musí byť 0–3 (0 = bez tieru).': 'A tiernek 0–3-nak kell lennie (0 = tier nélkül).',
    ' (Backend zatiaľ nepozná tiery, uložené len ako sub/nie sub.)': ' (A backend még nem ismeri a tiereket, csak sub/nem subként mentve.)',
    '{message} (Backend zatiaľ nepozná tiery, uložené len ako sub/nie sub.)': '{message} (A backend még nem ismeri a tiereket, csak sub/nem subként mentve.)',
    'Nastavenie tieru nie je dostupné.': 'A tier beállítása nem érhető el.',
    'Neznáma akcia.': 'Ismeretlen művelet.',
    ' ⚠️ Pozor: žiadna platforma nie je zapnutá (kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu prihlásiť.': ' ⚠️ Figyelem: egyetlen platform sincs bekapcsolva (📊 Áttekintés kategória, Platformok szakasz), a nézők még nem tudnak jelentkezni.',
    '{message} ⚠️ Pozor: žiadna platforma nie je zapnutá (kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu prihlásiť.': '{message} ⚠️ Figyelem: egyetlen platform sincs bekapcsolva (📊 Áttekintés kategória, Platformok szakasz), a nézők még nem tudnak jelentkezni.',
    'Battle animácia spustená ({seconds} s), výherca @{winner} sa oznámi po nej.': 'Csataanimáció elindítva ({seconds} mp), a nyertes @{winner} utána lesz bejelentve.',
    'Nákup označený ako vybavený.': 'Vásárlás elintézettként megjelölve.',
    'Nákup sa nenašiel.': 'A vásárlás nem található.',
    '🌙 Test z N1GHT Bot appky – Discord modul funguje!': '🌙 Teszt a N1GHT Bot alkalmazásból – a Discord modul működik!',
    'Testovacia správa odoslaná na Discord.': 'Tesztüzenet elküldve Discordra.',
    'Test zlyhal – skontroluj token, ID kanála a oprávnenia bota (pozri Logy).': 'A teszt sikertelen – ellenőrizd a tokent, a csatornaazonosítót és a bot jogosultságait (lásd a Logokat).',
    'Zvuk {name} zaradený do widgetu.': '{name} hang sorba állítva a widgetben.',
    'Zvuk sa nepodarilo zaradiť: neznámy zvuk': 'A hangot nem sikerült sorba állítani: ismeretlen hang',
    'Zvuk sa nepodarilo zaradiť: zvuky majú cooldown, skús o {wait} s': 'A hangot nem sikerült sorba állítani: a hangoknak cooldownjuk van, próbáld {wait} mp múlva',
    'Zvuk sa nepodarilo zaradiť: tvoj ďalší zvuk bude možný o {wait} s': 'A hangot nem sikerült sorba állítani: a következő hangod {wait} mp múlva lesz lehetséges',
    'Zvuk sa nepodarilo zaradiť: {reason}': 'A hangot nem sikerült sorba állítani: {reason}',
    'Vypnutie je povolené len lokálne z tohto počítača.': 'A kikapcsolás csak helyben, erről a számítógépről engedélyezett.',
    'Bot sa vypína.': 'A bot kikapcsol.',
    'Heslo ešte nie je nastavené.': 'A jelszó még nincs beállítva.',
    'Príliš veľa zlých pokusov. Skús znova o {seconds} s.': 'Túl sok sikertelen próbálkozás. Próbáld újra {seconds} mp múlva.',
    'Nesprávne heslo.': 'Helytelen jelszó.',
    'Heslo už je nastavené, prihlás sa.': 'A jelszó már be van állítva, jelentkezz be.',
    'Vytvorenie hesla je dostupné len v server režime.': 'A jelszó létrehozása csak szerver módban érhető el.',
    'Nesprávny setup kód.': 'Helytelen setup kód.',
    'Heslá sa nezhodujú.': 'A jelszavak nem egyeznek.',
    'Súčasné heslo nesedí.': 'A jelenlegi jelszó nem egyezik.',
    'Nové heslá sa nezhodujú.': 'Az új jelszavak nem egyeznek.',
    'Setup uložený lokálne do .env.': 'Setup helyben mentve a .env fájlba.',
    'Import nastavení zo starého priečinka: {files}': 'Beállítások importálása a régi mappából: {files}',
    'Vypínam bota (stop-windows.bat).': 'Bot kikapcsolása (stop-windows.bat).',
    'Prihlásenie do dashboardu.': 'Bejelentkezés a dashboardra.',
    'Neúspešný pokus o prihlásenie do dashboardu.': 'Sikertelen bejelentkezési kísérlet a dashboardra.',
    'Heslo dashboardu vytvorené cez setup kód.': 'Dashboard jelszó létrehozva setup kóddal.',
    'Heslo dashboardu zmenené.': 'Dashboard jelszó módosítva.',
    '[kick] webhook {event} odmietnutý: neplatný podpis.': '[kick] {event} webhook elutasítva: érvénytelen aláírás.',
    '[kick] webhook prijatý: chat správa od @{user}: {content}': '[kick] webhook fogadva: csevegőüzenet @{user} felhasználótól: {content}',
    '[kick] webhook prijatý: {event}': '[kick] webhook fogadva: {event}',
    '[kick] spracovanie webhooku {event} zlyhalo: {error}': '[kick] a(z) {event} webhook feldolgozása sikertelen: {error}',
    'N1GHT Bot aplikácia: http://{host}:{port}  (Ctrl+C = koniec)': 'N1GHT Bot alkalmazás: http://{host}:{port}  (Ctrl+C = vége)',
    'Heslo musí mať aspoň {length} znakov.': 'A jelszónak legalább {length} karakteresnek kell lennie.',
    'Heslo musí mať aspoň 8 znakov.': 'A jelszónak legalább 8 karakteresnek kell lennie.',
    'Heslo dashboardu je nastavené.': 'A dashboard jelszó be van állítva.',
    'Autostart je dostupný len vo Windowse.': 'Az automatikus indítás csak Windowson érhető el.',
    'Autostart sa nepodarilo nastaviť: {error}': 'Az automatikus indítást nem sikerült beállítani: {error}',
    'Appka sa spustí sama po prihlásení do Windows.': 'Az alkalmazás magától elindul Windowsba bejelentkezés után.',
    'Autostart po prihlásení je vypnutý.': 'A bejelentkezés utáni automatikus indítás ki van kapcsolva.',
    'Neznáma platforma {platform}.': 'Ismeretlen platform: {platform}.',
    'Najprv vyplň a ulož {platform} Client ID a Client Secret.': 'Először töltsd ki és mentsd a(z) {platform} Client ID-t és Client Secretet.',
    'Autorizácia vypršala alebo nesedí – skús Pripojiť znova.': 'Az engedélyezés lejárt vagy nem egyezik – próbáld újra a Csatlakoztatást.',
    'Výmena kódu zlyhala (HTTP {status}). Skontroluj Client ID/Secret a redirect URI v nastaveniach aplikácie.': 'A kódbecserélés sikertelen (HTTP {status}). Ellenőrizd a Client ID/Secretet és a redirect URI-t az alkalmazás beállításaiban.',
    '{platform} je pripojený. Tokeny sú uložené lokálne a budú sa samy obnovovať.': '{platform} csatlakoztatva van. A tokenek helyben vannak tárolva, és maguktól frissülnek.',
    '{platform} je pripojený. Tokeny sú uložené lokálne a budú sa samy obnovovať. Platforma {platform2} je zároveň zapnutá v kategórii 📊 Prehľad (sekcia Platformy).': '{platform} csatlakoztatva van. A tokenek helyben vannak tárolva, és maguktól frissülnek. A(z) {platform2} platform egyúttal be van kapcsolva a 📊 Áttekintés kategóriában (Platformok szakasz).',
    'Najprv pripoj Kick (tlačidlo Pripojiť Kick).': 'Először csatlakoztasd a Kicket (Kick csatlakoztatása gomb).',
    'Chýba verejná HTTPS URL. Spusti tunel nižšie alebo vlož vlastnú URL a ulož – bez nej Kick nevie, kam posielať správy.': 'Hiányzik a nyilvános HTTPS URL. Indítsd el lent az alagutat, vagy írj be saját URL-t és ments – nélküle a Kick nem tudja, hová küldje az üzeneteket.',
    'Webhooky zaregistrované.': 'Webhookok regisztrálva.',
    ' Kick potvrdil odbery: {events}.': ' A Kick megerősítette a feliratkozásokat: {events}.',
    ' Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': ' Ne felejtsd el a Kick Developer alkalmazás beállításaiban bekapcsolni a webhookokat, és az URL-t erre állítani: {url}/webhook/kick',
    'Webhooky zaregistrované. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': 'Webhookok regisztrálva. Ne felejtsd el a Kick Developer alkalmazás beállításaiban bekapcsolni a webhookokat, és az URL-t erre állítani: {url}/webhook/kick',
    'Webhooky zaregistrované. Kick potvrdil odbery: {events}. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': 'Webhookok regisztrálva. A Kick megerősítette a feliratkozásokat: {events}. Ne felejtsd el a Kick Developer alkalmazás beállításaiban bekapcsolni a webhookokat, és az URL-t erre állítani: {url}/webhook/kick',
    'Webhooky zaregistrované. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': 'Webhookok regisztrálva. Ne felejtsd el a Kick Developer alkalmazás beállításaiban bekapcsolni a webhookokat, és az URL-t erre állítani: {url}/webhook/kick A kick platform egyúttal be van kapcsolva a 📊 Áttekintés kategóriában (enélkül a bot figyelmen kívül hagyja a parancsokat).',
    'Webhooky zaregistrované. Kick potvrdil odbery: {events}. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': 'Webhookok regisztrálva. A Kick megerősítette a feliratkozásokat: {events}. Ne felejtsd el a Kick Developer alkalmazás beállításaiban bekapcsolni a webhookokat, és az URL-t erre állítani: {url}/webhook/kick A kick platform egyúttal be van kapcsolva a 📊 Áttekintés kategóriában (enélkül a bot figyelmen kívül hagyja a parancsokat).',
    'Registrácia webhookov zlyhala (HTTP {status}). Skontroluj, či má aplikácia zapnuté webhooky a scope events:subscribe.': 'A webhookok regisztrálása sikertelen (HTTP {status}). Ellenőrizd, hogy az alkalmazásban be vannak-e kapcsolva a webhookok, és megvan-e az events:subscribe scope.',
    'ngrok statická doména nie je platná. Vlož len doménu z ngrok dashboardu, napr. nieco.ngrok-free.app (bez cesty /webhook/kick).': 'Az ngrok statikus domain nem érvényes. Csak az ngrok dashboardról származó domaint írd be, pl. valami.ngrok-free.app (a /webhook/kick útvonal nélkül).',
    'Tunel už beží na pevnej adrese {url}. Webhook URL sa po reštarte nemení.': 'Az alagút már fut a fix {url} címen. A webhook URL újraindítás után nem változik.',
    'Tunel už beží: {url}': 'Az alagút már fut: {url}',
    'ngrok nie je nainštalovaný alebo ho aplikácia nevie nájsť. Vo Windowse ho nainštaluj príkazom `winget install ngrok -s msstore` (alebo z ngrok.com/download/windows), reštartuj N1GHT Bot a skús znova. Ak chceš zatiaľ cloudflared, vymaž pole ngrok statická doména a ulož Setup.': 'Az ngrok nincs telepítve, vagy az alkalmazás nem találja. Windowson telepítsd ezzel a paranccsal: `winget install ngrok -s msstore` (vagy az ngrok.com/download/windows oldalról), indítsd újra a N1GHT Botot, és próbáld újra. Ha egyelőre cloudflaredet szeretnél, töröld az ngrok statikus domain mezőt, és mentsd a Setupot.',
    'cloudflared nie je nainštalovaný. Stiahni ho z developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads alebo vyplň ngrok statickú doménu a authtoken v Setupe.': 'A cloudflared nincs telepítve. Töltsd le innen: developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads, vagy töltsd ki az ngrok statikus domaint és az authtokent a Setupban.',
    'Chýba ngrok authtoken. Skopíruj ho z dashboard.ngrok.com (Your Authtoken), vlož ho do Setupu a ulož. Nikdy ho neposielaj do chatu.': 'Hiányzik az ngrok authtoken. Másold le a dashboard.ngrok.com oldalról (Your Authtoken), illeszd be a Setupba, és ments. Soha ne küldd a csevegésbe.',
    'Tunel ({provider}) sa nepodarilo spustiť: {error}': 'Az alagutat ({provider}) nem sikerült elindítani: {error}',
    'Tunel beží na pevnej adrese {url} – webhook URL {url2}/webhook/kick nastav v Kick Developer aplikácii len raz a potom klikni Zaregistrovať webhooky. Po reštarte bota sa tunel spustí sám, URL sa nezmení.': 'Az alagút a fix {url} címen fut – a {url2}/webhook/kick webhook URL-t csak egyszer állítsd be a Kick Developer alkalmazásban, ezután kattints a Webhookok regisztrálására. A bot újraindítása után az alagút magától elindul, az URL nem változik.',
    'Tunel beží: {url} – túto URL nastav v Kick Developer aplikácii ako webhook URL + /webhook/kick a potom klikni Zaregistrovať webhooky.': 'Az alagút fut: {url} – ezt az URL-t állítsd be a Kick Developer alkalmazásban webhook URL + /webhook/kick formában, ezután kattints a Webhookok regisztrálására.',
    'ngrok tunel sa nepodarilo spustiť. Skontroluj, či statická doména a authtoken patria k tomu istému ngrok účtu a či už doménu nepoužíva iný ngrok proces.': 'Az ngrok alagutat nem sikerült elindítani. Ellenőrizd, hogy a statikus domain és az authtoken ugyanahhoz az ngrok fiókhoz tartozik-e, és hogy a domaint nem használja-e már másik ngrok folyamat.',
    ' ngrok hlási: {detail}': ' az ngrok jelenti: {detail}',
    'ngrok tunel sa nepodarilo spustiť. Skontroluj, či statická doména a authtoken patria k tomu istému ngrok účtu a či už doménu nepoužíva iný ngrok proces. ngrok hlási: {detail}': 'Az ngrok alagutat nem sikerült elindítani. Ellenőrizd, hogy a statikus domain és az authtoken ugyanahhoz az ngrok fiókhoz tartozik-e, és hogy a domaint nem használja-e már másik ngrok folyamat. az ngrok jelenti: {detail}',
    'Tunel sa nepodarilo spustiť (URL neprišla). Skontroluj pripojenie a skús znova.': 'Az alagutat nem sikerült elindítani (nem érkezett URL). Ellenőrizd a kapcsolatot, és próbáld újra.',
    'Kontrola aktualizácií zlyhala: {error}': 'A frissítés ellenőrzése sikertelen: {error}',
    'Dostupná aktualizácia {version} (aktuálna {current}).': 'Elérhető frissítés: {version} (jelenlegi: {current}).',
    'Aktualizácia jedným kliknutím funguje len v nainštalovanej appke (N1GHT-Bot.exe).': 'Az egykattintásos frissítés csak a telepített alkalmazásban működik (N1GHT-Bot.exe).',
    'Aktualizácia už prebieha.': 'Frissítés már folyamatban van.',
    'Žiadna novšia verzia nie je dostupná.': 'Nincs újabb verzió.',
    'Sťahujem aktualizáciu {version}…': '{version} frissítés letöltése…',
    'Stiahnutý súbor nesedí s checksumom, aktualizáciu som zrušil. Stará verzia beží ďalej.': 'A letöltött fájl nem egyezik a checksummal, megszakítottam a frissítést. A régi verzió tovább fut.',
    'Aktualizácia {version} stiahnutá a overená, appka sa reštartuje.': 'A(z) {version} frissítés letöltve és ellenőrizve, az alkalmazás újraindul.',
    'Aktualizácia {version} je stiahnutá. Appka sa teraz reštartuje.': 'A(z) {version} frissítés letöltve. Az alkalmazás most újraindul.',
    'Aktualizácia zlyhala': 'A frissítés sikertelen',
    'Aktualizácia zlyhala: {error}. Stará verzia beží ďalej.': 'A frissítés sikertelen: {error}. A régi verzió tovább fut.',
    'Zadaj cestu k starému priečinku bota.': 'Írd be a régi bot mappa elérési útját.',
    'Priečinok {path} neexistuje. Skontroluj cestu.': 'A(z) {path} mappa nem létezik. Ellenőrizd az elérési utat.',
    'To je priečinok tejto appky, nie starý priečinok. Vyber priečinok starého bota.': 'Ez ennek az alkalmazásnak a mappája, nem a régi mappa. Válaszd ki a régi bot mappáját.',
    'V tom priečinku som nenašiel žiadne nastavenia (.env, config.json, points.json). Vyber priečinok, kde bol starý bot.': 'Ebben a mappában nem találtam beállításokat (.env, config.json, points.json). Válaszd ki azt a mappát, ahol a régi bot volt.',
    'Importované: {files}. Teraz appku zavri a znova otvor, aby sa pripojenia načítali. Potom môžeš starý priečinok pokojne vymazať.': 'Importálva: {files}. Most zárd be az alkalmazást, és nyisd meg újra, hogy a csatlakozások betöltődjenek. Ezután nyugodtan törölheted a régi mappát.',
    'nepripojený – vyplň Setup a klikni Pripojiť Kick': 'nincs csatlakoztatva – töltsd ki a Setupot, és kattints a Kick csatlakoztatására',
    'pripojený, ale chýba verejná URL pre webhooky (Setup)': 'csatlakoztatva, de hiányzik a webhookok nyilvános URL-je (Setup)',
    'pripojený (EventSub, chat beží)': 'csatlakoztatva (EventSub, a csevegés fut)',
    'pripojený (EventSub), ale odber chatu zlyhal – pozri Logy': 'csatlakoztatva (EventSub), de a csevegés feliratkozása sikertelen – lásd a Logokat',
    'pripojený, dopĺňam ID kanála/bota – ak to trvá, pozri Logy': 'csatlakoztatva, a csatorna/bot azonosítóját töltöm ki – ha sokáig tart, lásd a Logokat',
    'nepripojený – vyplň Setup a klikni Pripojiť Twitch': 'nincs csatlakoztatva – töltsd ki a Setupot, és kattints a Twitch csatlakoztatására',
    'nepripojený – vyplň Setup a klikni Pripojiť YouTube': 'nincs csatlakoztatva – töltsd ki a Setupot, és kattints a YouTube csatlakoztatására',
    'pripojený, čaká na livestream (liveChatId nájde sám)': 'csatlakoztatva, élő adásra vár (a liveChatId-t magától megtalálja)',
    'pripravený (live chat beží)': 'kész (az élő csevegés fut)',
    '[kick] správa neodoslaná – chýba token (pripoj Kick v Setup).': '[kick] üzenet nem elküldve – hiányzik a token (csatlakoztasd a Kicket a Setupban).',
    '[kick] správa neodoslaná – nepoznám ID kanála {channel} (broadcaster_user_id). Skontroluj názov kanála v kategórii 📊 Prehľad (sekcia Platformy) a pripojenie Kicku.': '[kick] üzenet nem elküldve – nem ismerem a(z) {channel} csatorna azonosítóját (broadcaster_user_id). Ellenőrizd a csatorna nevét a 📊 Áttekintés kategóriában (Platformok szakasz) és a Kick csatlakozást.',
    '[kick] odoslanie správy ZLYHALO: HTTP {status}, is_sent={sent}, broadcaster_user_id={broadcaster}, odpoveď Kick API: {detail}': '[kick] az üzenet elküldése SIKERTELEN: HTTP {status}, is_sent={sent}, broadcaster_user_id={broadcaster}, Kick API válasz: {detail}',
    '[kick] zmazanie správy zlyhalo: HTTP {status}, odpoveď Kick API: {detail}': '[kick] az üzenet törlése sikertelen: HTTP {status}, Kick API válasz: {detail}',
    '[kick] ID kanála {channel} sa nepodarilo overiť cez API (HTTP {status}: {detail}); použijem uložené ID {saved}.': '[kick] a(z) {channel} csatorna azonosítóját nem sikerült API-n keresztül ellenőrizni (HTTP {status}: {detail}); a mentett {saved} azonosítót használom.',
    '[kick] ID kanála {channel} opravené na {resolved} (predtým uložené {saved} – to bolo pravdepodobne ID bot účtu, správy chodili do jeho chatu).': '[kick] a(z) {channel} csatorna azonosítója javítva erre: {resolved} (korábban mentve: {saved} – ez valószínűleg a bot fiók azonosítója volt, az üzenetek az ő csevegésébe mentek).',
    '[kick] ID kanála z webhooku: {webhook} (uložené bolo {saved}) – opravujem, odpovede pôjdu do tohto kanála.': '[kick] csatornaazonosító a webhookból: {webhook} (mentve volt: {saved}) – javítom, a válaszok erre a csatornára mennek.',
    'nič': 'semmi',
    '[twitch] správa neodoslaná – chýba token (pripoj Twitch v Setupe).': '[twitch] üzenet nem elküldve – hiányzik a token (csatlakoztasd a Twitch-t a Setupban).',
    '[twitch] správa neodoslaná – nepoznám ID kanála {channel} alebo ID bota. Pozri Logy vyššie.': '[twitch] üzenet nem elküldve – nem ismerem a(z) {channel} csatorna azonosítóját vagy a bot azonosítóját. Lásd a Logokat fent.',
    '[twitch] odoslanie správy ZLYHALO: HTTP {status}, is_sent={sent}, odpoveď Twitch API: {detail}': '[twitch] az üzenet elküldése SIKERTELEN: HTTP {status}, is_sent={sent}, Twitch API válasz: {detail}',
    '[twitch] zmazanie správy zlyhalo: HTTP {status}, {detail}': '[twitch] az üzenet törlése sikertelen: HTTP {status}, {detail}',
    '[twitch] ID bot účtu sa nepodarilo zistiť (HTTP {status}: {detail}). Skús znova Pripojiť Twitch v Setupe.': '[twitch] a bot fiók azonosítóját nem sikerült megállapítani (HTTP {status}: {detail}). Próbáld újra a Twitch csatlakoztatását a Setupban.',
    '[twitch] ID kanála {channel} sa nepodarilo zistiť (HTTP {status}: {detail}). Skontroluj názov Twitch kanála v kategórii 📊 Prehľad (sekcia Platformy).': '[twitch] a(z) {channel} csatorna azonosítóját nem sikerült megállapítani (HTTP {status}: {detail}). Ellenőrizd a Twitch csatorna nevét a 📊 Áttekintés kategóriában (Platformok szakasz).',
    '[twitch] ID bot účtu doplnené: {id} ({login}).': '[twitch] bot fiók azonosítója kitöltve: {id} ({login}).',
    '[twitch] ID kanála {channel} doplnené: {id} (predtým uložené {saved}).': '[twitch] a(z) {channel} csatorna azonosítója kitöltve: {id} (korábban mentve: {saved}).',
    '[twitch] čakám na pripojenie v Setupe (chýba token/Client ID).': '[twitch] csatlakozásra várok a Setupban (hiányzik a token/Client ID).',
    '[twitch] čakám na ID kanála/bota – bez nich EventSub chat nebeží a príkazy nefungujú. Dôvod je v Logoch vyššie.': '[twitch] csatorna/bot azonosítóra várok – nélkülük az EventSub csevegés nem fut, és a parancsok nem működnek. Az ok a fenti Logokban van.',
    '[twitch] EventSub pripojený, chat kanála {channel} beží – príkazy ako !discord majú fungovať.': '[twitch] EventSub csatlakoztatva, a(z) {channel} csatorna csevegése fut – az olyan parancsoknak, mint a !discord, működniük kell.',
    '[twitch] EventSub žiada reconnect – prepájam sa.': '[twitch] az EventSub újracsatlakozást kér – újracsatlakozom.',
    '[twitch] EventSub odber {type} zaregistrovaný (HTTP {status}).': '[twitch] EventSub feliratkozás {type} regisztrálva (HTTP {status}).',
    '[twitch] EventSub odber chatu ZLYHAL: HTTP {status}, odpoveď Twitch API: {detail}. Príkazy nebudú fungovať. Skontroluj: bot je moderátor kanála {channel} (alebo kanál autorizoval aplikáciu), pripojenie v Setupe je ako bot účet a má scope user:read:chat – pri pochybnostiach klikni znova Pripojiť Twitch.': '[twitch] az EventSub csevegés feliratkozása SIKERTELEN: HTTP {status}, Twitch API válasz: {detail}. A parancsok nem fognak működni. Ellenőrizd: a bot a(z) {channel} csatorna moderátora (vagy a csatorna engedélyezte az alkalmazást), a Setupban a csatlakozás bot fiókként van, és megvan a user:read:chat scope – kétség esetén kattints újra a Twitch csatlakoztatására.',
    '[twitch] voliteľný EventSub odber {type} neprešiel: HTTP {status}, {detail}. Chat a príkazy tým nie sú dotknuté.': '[twitch] az opcionális EventSub feliratkozás {type} nem ment át: HTTP {status}, {detail}. A csevegést és a parancsokat ez nem érinti.',
    '[twitch] odber {type} bol zrušený ({status}). Ak ide o chat, skús znova Pripojiť Twitch a skontroluj moderátora bota.': '[twitch] a(z) {type} feliratkozást visszavonták ({status}). Ha a csevegésről van szó, próbáld újra a Twitch csatlakoztatását, és ellenőrizd a bot moderátorát.',
    '[youtube] správa neodoslaná – chýba token alebo nebeží livestream.': '[youtube] üzenet nem elküldve – hiányzik a token, vagy nem fut élő adás.',
    '[youtube] livestream nájdený, live chat beží – príkazy majú fungovať.': '[youtube] élő adás megtalálva, az élő csevegés fut – a parancsoknak működniük kell.',
    '[youtube] live chat nedostupný (HTTP {status}) – čakám na livestream. Ak stream beží, skontroluj pripojenie YouTube v Setupe a kvótu API.': '[youtube] az élő csevegés nem érhető el (HTTP {status}) – élő adásra várok. Ha a stream fut, ellenőrizd a YouTube csatlakozást a Setupban és az API kvótát.',
    'nepripojený – vlož Discord bot token v Setupe': 'nincs csatlakoztatva – írd be a Discord bot tokent a Setupba',
    'vypnutý (zapni ho v kategórii Discord)': 'kikapcsolva (kapcsold be a Discord kategóriában)',
    'pripojený ako {user}': 'csatlakoztatva mint {user}',
    'token Discord odmietol (HTTP {status})': 'a Discord elutasította a tokent (HTTP {status})',
    'chyba: token Discord odmietol (HTTP {status})': 'hiba: a Discord elutasította a tokent (HTTP {status})',
    'chyba: {error}': 'hiba: {error}',
    'pripája sa…': 'csatlakozik…',
    '[discord] správa sa nepodarilo odoslať (HTTP {status}: {detail}). Skontroluj ID kanála a oprávnenia bota.': '[discord] az üzenetet nem sikerült elküldeni (HTTP {status}: {detail}). Ellenőrizd a csatornaazonosítót és a bot jogosultságait.',
    '[discord] modul pripojený ako {user} ({count} serverov).': '[discord] modul csatlakoztatva mint {user} ({count} szerver).',
    '[discord] uvítaný nový člen {user}.': '[discord] új tag üdvözölve: {user}.',
    '[discord] live oznámenie odoslané ({platform}: {channel}).': '[discord] élő bejelentés elküldve ({platform}: {channel}).',
    '[discord] gateway chyba: {error} – reconnect o 15 s.': '[discord] gateway hiba: {error} – újracsatlakozás 15 mp múlva.',
    '[discord] live kontrola zlyhala: {error}': '[discord] élő ellenőrzés sikertelen: {error}',
    '🔴 {channel} je práve live na {platform}!': '🔴 {channel} éppen élő adásban van itt: {platform}!',
    '🏓 Pong! N1GHT Bot beží.': '🏓 Pong! A N1GHT Bot fut.',
    '🎮 Príkazy: {prefix}ping': '🎮 Parancsok: {prefix}ping',
    'Now playing pre OBS – Browser Source http://127.0.0.1:8888/ (520×140).': 'Now playing OBS-hez – Browser Source http://127.0.0.1:8888/ (520×140).',
    'Widgety sú v server režime vypnuté – Spotify widget beží na tvojom PC pri OBS a spúšťa ho lokálna aplikácia bota.': 'A widgetek szerver módban ki vannak kapcsolva – a Spotify widget a PC-den fut az OBS mellett, és a helyi bot alkalmazás indítja.',
    'beží (spustený botom) na {url}': 'fut (a bot indította) itt: {url}',
    'spúšťa sa…': 'indul…',
    'beží na {url} (spustený mimo bota – bot druhú kópiu nespustí)': 'fut itt: {url} (boton kívül indítva – a bot nem indít második példányt)',
    '{name}: nastavená cesta „{path}“ neobsahuje {script}. Oprav ju v dashboarde v kategórii 🧩 Widgety.': '{name}: a beállított „{path}” elérési út nem tartalmazza ezt: {script}. Javítsd a dashboardon a 🧩 Widgetek kategóriában.',
    '{name} sa nenašiel – priečinok {names} má byť vedľa priečinka bota (alebo cestu nastav v dashboarde v kategórii 🧩 Widgety).': '{name} nem található – a(z) {names} mappának a bot mappája mellett kell lennie (vagy állítsd be az elérési utat a dashboardon a 🧩 Widgetek kategóriában).',
    '{name} už beží (spustený botom).': '{name} már fut (a bot indította).',
    '{name}: nenašiel sa Python na spustenie widgetu. Nainštaluj Python 3 z python.org a zaškrtni „Add python.exe to PATH“.': '{name}: nem található Python a widget indításához. Telepítsd a Python 3-at a python.org oldalról, és jelöld be az „Add python.exe to PATH” lehetőséget.',
    '{name} sa nepodarilo spustiť: {error}': '{name} indítása sikertelen: {error}',
    '{name} zastavený.': '{name} leállítva.',
    '{name} spustený z {path} – {url}': '{name} elindítva innen: {path} – {url}',
    'Neznámy widget.': 'Ismeretlen widget.',
    '{name} už beží (spustený mimo bota), bot ho nechá tak a sleduje.': '{name} már fut (boton kívül indítva), a bot békén hagyja és figyeli.',
    '{name} už beží (spustený mimo bota), bot druhú kópiu nespustí a len ho sleduje.': '{name} már fut (boton kívül indítva), a bot nem indít második példányt, csak figyeli.',
    '{name} beží mimo bota – bot ho už nebude sledovať ani reštartovať. Zastavíš ho zatvorením jeho okna.': '{name} boton kívül fut – a bot már nem figyeli és nem indítja újra. Az ablakának bezárásával állíthatod le.',
    '{name} nebeží.': '{name} nem fut.',
    'Autostart widgetu: {message}': 'Widget automatikus indítása: {message}',
    '{name} prestal bežať, bot ho spúšťa znova.': '{name} leállt, a bot újraindítja.',
    '{name} opakovane padá (kód {code}), bot ho už neskúša reštartovať. Pozri logy vyššie.': '{name} ismételten összeomlik (kód: {code}), a bot már nem próbálja újraindítani. Lásd a fenti logokat.',
    '{name} skončil (kód {code})': '{name} befejeződött (kód: {code})',
    '{name} skončil (kód {code}) – reštart {restarts}/{max} o {delay} s.': '{name} befejeződött (kód: {code}) – újraindítás {restarts}/{max} {delay} mp múlva.',
    '{name} skončil (kód {code}): {tail} – reštart {restarts}/{max} o {delay} s.': '{name} befejeződött (kód: {code}): {tail} – újraindítás {restarts}/{max} {delay} mp múlva.',
    ' – reštart {restarts}/{max} o {delay} s.': ' – újraindítás {restarts}/{max} {delay} mp múlva.',
    '{name} beží na {url}': '{name} fut itt: {url}',
    'Konfigurácia načítaná znova z dashboardu.': 'Konfiguráció újratöltve a dashboardról.',
    'Platforma {platform} zapnutá (kategória 📊 Prehľad, sekcia Platformy).': 'A(z) {platform} platform bekapcsolva (📊 Áttekintés kategória, Platformok szakasz).',
    '{name}: nastavenia uložené, widget beží.': '{name}: beállítások mentve, a widget fut.',
    '{name}: autostart vypnutý. Bežiaci widget zostáva bežať, zastavíš ho tlačidlom Zastaviť.': '{name}: automatikus indítás kikapcsolva. A futó widget tovább fut, a Leállítás gombbal állíthatod le.',
    'Tunel beží, po štarte bota sa spustí sám.': 'Az alagút fut, a bot indítása után magától elindul.',
    'Automatické spúšťanie tunela zapnuté – tunel sa spúšťa (ak je v Setupe ngrok doména + authtoken).': 'Az alagút automatikus indítása bekapcsolva – az alagút indul (ha a Setupban van ngrok domain + authtoken).',
    'Automatické spúšťanie tunela vypnuté. Bežiaci tunel zostáva bežať do vypnutia bota.': 'Az alagút automatikus indítása kikapcsolva. A futó alagút a bot kikapcsolásáig tovább fut.',
    'N1GHT Bot beží. Pripojenie platforiem: kategória 🔌 Setup v aplikácii.': 'A N1GHT Bot fut. Platformok csatlakoztatása: 🔌 Setup kategória az alkalmazásban.',
    'Tunel sa sám nespustí – v kategórii 🔌 Setup chýba ngrok doména alebo authtoken. Po vyplnení sa spustí sám.': 'Az alagút nem indul el magától – a 🔌 Setup kategóriában hiányzik az ngrok domain vagy az authtoken. Kitöltés után magától elindul.',
    '[{platform}] časovaná správa odoslaná': '[{platform}] időzített üzenet elküldve',
    'Loyalty: body pripísané {count} aktívnym divákom.': 'Loyalty: pontok jóváírva {count} aktív nézőnek.',
    '[{platform}] príkaz od @{user} ignorovaný – platforma {platform2} je vypnutá. Zapni ju v dashboarde v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '[{platform}] parancs @{user} felhasználótól figyelmen kívül hagyva – a(z) {platform2} platform ki van kapcsolva. Kapcsold be a dashboardon a 📊 Áttekintés kategóriában (Platformok szakasz), és kattints a Beállítások mentésére.',
    '[{platform}] moderácia {action} @{user}: {reason}': '[{platform}] moderáció {action} @{user}: {reason}',
    '[{platform}] zmazanie správy @{user} sa nepodarilo (bot musí byť moderátor; YouTube mazanie vyžaduje moderátora live chatu).': '[{platform}] @{user} üzenetének törlése sikertelen (a botnak moderátornak kell lennie; a YouTube törlés élő csevegés moderátort igényel).',
    '[{platform}] timeout @{user} sa nepodarilo (chýba ID používateľa alebo oprávnenie moderátora).': '[{platform}] @{user} timeoutja sikertelen (hiányzik a felhasználóazonosító vagy a moderátori jogosultság).',
    '[{platform}] uvítaný nový divák @{user}': '[{platform}] új néző üdvözölve: @{user}',
    '[{platform}] uvítanie @{user} sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] @{user} üdvözlését nem sikerült elküldeni (lásd a Logokat fent).',
    '[{platform}] príkaz od @{user} -> odpoveď odoslaná': '[{platform}] parancs @{user} felhasználótól -> válasz elküldve',
    '[{platform}] príkaz od @{user} prijatý, ale odoslanie odpovede zlyhalo (pozri Logy / HTTP chybu vyššie). Skontroluj pripojenie platformy v Setup.': '[{platform}] parancs @{user} felhasználótól fogadva, de a válasz elküldése sikertelen (lásd a Logokat / HTTP hibát fent). Ellenőrizd a platform csatlakozását a Setupban.',
    '[{platform}] príkaz od @{user} prijatý, ale bez odpovede (neznámy príkaz, cooldown alebo vypnutý príkaz pre túto platformu).': '[{platform}] parancs @{user} felhasználótól fogadva, de válasz nélkül (ismeretlen parancs, cooldown vagy kikapcsolt parancs ehhez a platformhoz).',
    '[{platform}] udalosť {event} ignorovaná – platforma je vypnutá (kategória 📊 Prehľad v dashboarde).': '[{platform}] {event} esemény figyelmen kívül hagyva – a platform ki van kapcsolva (📊 Áttekintés kategória a dashboardon).',
    'Udalosť {event}: @{user}': '{event} esemény: @{user}',
    '[{platform}] raid shoutout odoslaný': '[{platform}] raid shoutout elküldve',
    '[{platform}] raid shoutout sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] raid shoutoutot nem sikerült elküldeni (lásd a Logokat fent).',
    '[{platform}] follow shoutout odoslaný': '[{platform}] follow shoutout elküldve',
    '[{platform}] follow shoutout sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] follow shoutoutot nem sikerült elküldeni (lásd a Logokat fent).',
    '🎬 Nový klip od @{user}: {url}': '🎬 Új klip @{user} felhasználótól: {url}',
    'ručne': 'kézzel',
    '🎺 Fanfára': '🎺 Fanfár',
    '🥁 Bubny (drumroll)': '🥁 Dobok (drumroll)',
    '🔔 Zvonček': '🔔 Csengő',
    '🪙 Minca (coin)': '🪙 Érme (coin)',
    '👏 Potlesk': '👏 Taps',
    'neznámy zvuk': 'ismeretlen hang',
    'zvuky majú cooldown, skús o {wait} s': 'a hangoknak cooldownjuk van, próbáld {wait} mp múlva',
    'tvoj ďalší zvuk bude možný o {wait} s': 'a következő hangod {wait} mp múlva lesz lehetséges',
    'klipy môžu vytvárať len moderátori': 'klipeket csak moderátorok készíthetnek',
    'klipy môžu vytvárať len subovia/členovia a moderátori': 'klipeket csak subok/tagok és moderátorok készíthetnek',
    '@{user}, ďalší klip bude možný o {left} s.': '@{user}, a következő klip {left} mp múlva lesz lehetséges.',
    '@{user}, Kick zatiaľ nemá oficiálne API na tvorbu klipov pre botov, klip sprav tlačidlom Clip priamo na stránke streamu. 🎬': '@{user}, a Kicknek még nincs hivatalos API-ja klipek készítésére botok számára, a klipet a Clip gombbal készítsd el közvetlenül a stream oldalán. 🎬',
    '@{user}, YouTube nemá API na tvorbu klipov pre botov, klip sprav tlačidlom ✂️ pod videom. 🎬': '@{user}, a YouTube-nak nincs API-ja klipek készítésére botok számára, a klipet a videó alatti ✂️ gombbal készítsd el. 🎬',
    '@{user}, Twitch nie je pripojený, klip sa nedá vytvoriť.': '@{user}, a Twitch nincs csatlakoztatva, a klip nem készíthető el.',
    '🎬 Klip vytvorený, @{user}! {url} (chvíľu môže trvať, kým sa spracuje)': '🎬 Klip elkészült, @{user}! {url} (eltarthat egy ideig, amíg feldolgozódik)',
    '@{user}, klip sa nepodarilo vytvoriť: botovmu Twitch tokenu chýba oprávnenie clips:edit. Streamer musí v Setupe znova kliknúť Pripojiť Twitch a povoliť ho.': '@{user}, a klipet nem sikerült elkészíteni: a bot Twitch tokenjéből hiányzik a clips:edit jogosultság. A streamernek a Setupban újra a Twitch csatlakoztatására kell kattintania, és engedélyeznie kell.',
    '@{user}, klip sa nedá vytvoriť – kanál práve nie je live alebo nemá VOD.': '@{user}, a klip nem készíthető el – a csatorna éppen nincs élő adásban, vagy nincs VOD-ja.',
    '@{user}, klip sa nepodarilo vytvoriť (Twitch HTTP {status}{detail}).': '@{user}, a klipet nem sikerült elkészíteni (Twitch HTTP {status}{detail}).',
    'N1GHT Bot – cieľ followerov': 'N1GHT Bot – követőcél',
    'followerov': 'követő',
    'N1GHT Bot – zvukové alerty': 'N1GHT Bot – hangriasztások',
    '🔊 fanfara': '🔊 fanfár',
    '🔊 bubon': '🔊 dob',
    '🔊 zvon': '🔊 csengő',
    '🔊 minca': '🔊 érme',
    '🔊 laser': '🔊 lézer',
    '🔊 potlesk': '🔊 taps',
    'N1GHT Socials rotátor': 'N1GHT Socials rotátor',
    'N1GHT Outro titulky': 'N1GHT Outro stáblista',
    'ĎAKUJEM ZA DNEŠNÝ STREAM': 'KÖSZÖNÖM A MAI STREAMET',
    'Donaty': 'Donatek',
    'Darované suby': 'Ajándékozott subok',
    'KICKs a bits': 'KICKs és bitsek',
    'Noví subovia': 'Új subok',
    'Obnovené suby': 'Megújított subok',
    'Noví followeri': 'Új követők',
    'Špeciálne poďakovanie': 'Külön köszönet',
    'Ďakujem každému, kto dnes pozeral, písal do chatu a bol tu so mnou. ❤️': 'Köszönöm mindenkinek, aki ma nézte, írt a csevegésbe, és itt volt velem. ❤️',
    'Vidíme sa nabudúce!': 'Találkozunk legközelebb!',
    '@celá N1GHT komunita': '@az egész N1GHT közösség',
    'ÚSKOK!': 'KITÉRÉS!',
    'BLOK!': 'BLOKK!',
    'KOMBO ×{combo}!': 'KOMBO ×{combo}!',
    '⭐ Subovia: tier 1 {tier1}× · tier 2 {tier2}× · tier 3 {tier3}× (zlaté brnenie)': '⭐ Subok: tier 1 {tier1}× · tier 2 {tier2}× · tier 3 {tier3}× (arany páncél)',
    '⭐ Subovia majú {weight}× väčšiu šancu (zlaté brnenie podľa tieru)': '⭐ A suboknak {weight}× nagyobb esélyük van (arany páncél tier szerint)',
    'Prihlasovanie uzavreté – losujeme čoskoro! ⚔️': 'Jelentkezés lezárva – hamarosan sorsolunk! ⚔️',
    'Prihlás sa napísaním {keyword} do chatu!': 'Jelentkezz a(z) {keyword} csevegésbe írásával!',
    '👥 Účastníkov: {count}': '👥 Résztvevők: {count}',
    'Aréna čaká na bojovníkov…': 'Az aréna harcosokra vár…',
    '+{count} ďalších bojovníkov čaká mimo záberu': '+{count} további harcos vár a képen kívül',
    '+{count} ďalších bojovníkov padlo mimo záberu': '+{count} további harcos esett el a képen kívül',
    'Finálový duel – vyhráva posledný zostávajúci!': 'Döntő párbaj – az utolsó állva maradó nyer!',
    '{count} bojovníkov vstupuje do arény – vyhráva posledný zostávajúci!': '{count} harcos lép az arénába – az utolsó állva maradó nyer!',
    '🏆 Výherca!': '🏆 Nyertes!',
    '⚔️ Zostáva: {count}': '⚔️ Marad: {count}',
    'BOJUJTE!': 'HARC!',
    '🏆 VÝHERCA 🏆': '🏆 NYERTES 🏆',
    'vyhráva 🎁 {prize}': 'nyer 🎁 {prize}',
    'vyhráva 🎁 Steam kľúč (ukážka)': 'nyer 🎁 Steam kulcsot (bemutató)',
    '🏆 Finále! {attacker} vs {victim} – kto vyhrá?': '🏆 Döntő! {attacker} vs {victim} – ki nyer?',
    '⚔️ {attacker} ide po {victim}!': '⚔️ {attacker} {victim} után megy!',
    '💀 {attacker} vyradil {victim}! Zostáva {left} bojovníkov': '💀 {attacker} kiejtette {victim} harcost! {left} harcos marad',
    '💀 {attacker} poslal k zemi {victim}! Zostáva {left} bojovníkov': '💀 {attacker} földre küldte {victim} harcost! {left} harcos marad',
    '💀 {attacker} knokautoval {victim}! Zostáva {left} bojovníkov': '💀 {attacker} kiütötte {victim} harcost! {left} harcos marad',
    '💀 {attacker} vyhodil z arény {victim}! Zostáva {left} bojovníkov': '💀 {attacker} kidobta az arénából {victim} harcost! {left} harcos marad',
    '💀 {attacker} rozsekal {victim}! Zostáva {left} bojovníkov': '💀 {attacker} felaprította {victim} harcost! {left} harcos marad',
    '💀 {attacker} odpálil {victim}! Zostáva {left} bojovníkov': '💀 {attacker} felrobbantotta {victim} harcost! {left} harcos marad',
    '💀 {attacker} poslal spať {victim}! Zostáva {left} bojovníkov': '💀 {attacker} elaltatta {victim} harcost! {left} harcos marad',
    '🏆 {attacker} vyradil {victim} a vyhráva!': '🏆 {attacker} kiejtette {victim} harcost, és nyer!',
    '🏆 {attacker} poslal k zemi {victim} a vyhráva!': '🏆 {attacker} földre küldte {victim} harcost, és nyer!',
    '🏆 {attacker} knokautoval {victim} a vyhráva!': '🏆 {attacker} kiütötte {victim} harcost, és nyer!',
    '🏆 {attacker} vyhodil z arény {victim} a vyhráva!': '🏆 {attacker} kidobta az arénából {victim} harcost, és nyer!',
    '🏆 {attacker} rozsekal {victim} a vyhráva!': '🏆 {attacker} felaprította {victim} harcost, és nyer!',
    '🏆 {attacker} odpálil {victim} a vyhráva!': '🏆 {attacker} felrobbantotta {victim} harcost, és nyer!',
    '🏆 {attacker} poslal spať {victim} a vyhráva!': '🏆 {attacker} elaltatta {victim} harcost, és nyer!',
    'Token {platform} obnovený cez refresh token.': '{platform} token frissítve refresh tokennel.',
    'Obnovenie tokenu {platform} zlyhalo (HTTP {status}).': 'A(z) {platform} token frissítése sikertelen (HTTP {status}).',
    'Kontrola tokenu {platform} zlyhala: {error}': 'A(z) {platform} token ellenőrzése sikertelen: {error}',
    'Doplnenie ID po pripojení {platform} zlyhalo: {error}': 'Az azonosító kitöltése {platform} csatlakoztatása után sikertelen: {error}',
    'ID Kick kanála {channel} sa nepodarilo zistiť (HTTP {status}) – doplní sa z prvého webhooku.': 'A(z) {channel} Kick csatorna azonosítóját nem sikerült megállapítani (HTTP {status}) – az első webhookból töltődik ki.',
    'ID Twitch kanála {channel} sa nepodarilo zistiť (HTTP {status}) – adaptér to skúsi znova pri štarte.': 'A(z) {channel} Twitch csatorna azonosítóját nem sikerült megállapítani (HTTP {status}) – az adapter indításkor újrapróbálja.',
    'Kick webhook: verejný kľúč nedostupný, udalosť odmietnutá.': 'Kick webhook: a nyilvános kulcs nem érhető el, az esemény elutasítva.',
    'Kick verejný kľúč sa nepodarilo spracovať: {error}': 'A Kick nyilvános kulcsát nem sikerült feldolgozni: {error}',
    'pywebview chýba, dashboard otvorím v prehliadači.': 'hiányzik a pywebview, a dashboardot a böngészőben nyitom meg.',
    'Natívne okno zlyhalo, skúsim prehliadač.': 'A natív ablak sikertelen, megpróbálom a böngészőt.',
    'WS handshake odmietnutý': 'WS handshake elutasítva',
    'WS uzavreté': 'WS lezárva',
    '[kick] odoslanie správy: HTTP {status}, is_sent={sent}, message_id={message}, type=user, broadcaster_user_id={broadcaster} (kanál {channel}).': '[kick] üzenet küldése: HTTP {status}, is_sent={sent}, message_id={message}, type=user, broadcaster_user_id={broadcaster} (csatorna: {channel}).',
    '[twitch] odoslanie správy: HTTP {status}, is_sent={sent}, message_id={message} (kanál {channel}).': '[twitch] üzenet küldése: HTTP {status}, is_sent={sent}, message_id={message} (csatorna: {channel}).',
    '# N1GHT Bot – lokálne tajomstvá. NIKDY nezdieľaj ani neposielaj do chatu!': '# N1GHT Bot – helyi titkok. SOHA ne oszd meg, és ne küldd a csevegésbe!',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Výhra +{bet} bodov! Zostatok: {balance}.': '🎲 @{user} dobott {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Nyereség +{bet} pont! Egyenleg: {balance}.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Prehra -{bet} bodov. Zostatok: {balance}.': '🎲 @{user} dobott {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Veszteség -{bet} pont. Egyenleg: {balance}.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Remíza, stávka sa vracia. Zostatok: {balance}.': '🎲 @{user} dobott {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Döntetlen, a tét visszajár. Egyenleg: {balance}.',
    '⚔️ Losovanie giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ Giveaway sorsolás {prize} nyereményért BATTLE ROYALE-ként! {count} harcos lép az arénába, az utolsó állva maradó nyer! 🏆',
    '⚔️ Prelosovanie giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ Giveaway újrasorsolás {prize} nyereményért BATTLE ROYALE-ként! {count} harcos lép az arénába, az utolsó állva maradó nyer! 🏆',
    '🏆 @{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '🏆 @{user} nyeri a giveawayt, a nyeremény: {prize}! Gratulálunk, jelentkezz 2 percen belül, különben újra sorsolunk.',
    '🏆 Prelosované! @{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '🏆 Újrasorsolva! @{user} nyeri a giveawayt, a nyeremény: {prize}! Gratulálunk, jelentkezz 2 percen belül, különben újra sorsolunk.',
    '⏭️ Preskočené: {title}. Ďalšia: {next_title} (@{next_user}).': '⏭️ Kihagyva: {title}. Következő: {next_title} (@{next_user}).',
    '⏭️ Preskočené: {title}. Fronta je prázdna.': '⏭️ Kihagyva: {title}. A sor üres.',
    '🎵 Fronta: {listing} (+{count} ďalších)': '🎵 Sor: {listing} (+{count} további)',
    '@{user}, zadaj stávku v bodoch, napr. !kocky 50': '@{user}, add meg a tétet pontokban, pl. !kocky 50',
    '@{user}, stávka musí byť {low}–{high} bodov.': '@{user}, a tétnek {low}–{high} pontnak kell lennie.',
    '@{user}, máš len {balance} bodov, toľko staviť nemôžeš.': '@{user}, csak {balance} pontod van, ennyit nem tehetsz fel.',
    '@{user}, máš len {balance} bodov.': '@{user}, csak {balance} pontod van.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}.': '🎲 @{user} dobott {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}.',
    '{head} Výhra +{bet} bodov! Zostatok: {balance}.': '{head} Nyereség +{bet} pont! Egyenleg: {balance}.',
    '{head} Prehra -{bet} bodov. Zostatok: {balance}.': '{head} Veszteség -{bet} pont. Egyenleg: {balance}.',
    '{head} Remíza, stávka sa vracia. Zostatok: {balance}.': '{head} Döntetlen, a tét visszajár. Egyenleg: {balance}.',
    '@{user}, použi !coinflip hlava 50 alebo !coinflip znak 50': '@{user}, használd: !coinflip hlava 50 (fej) vagy !coinflip znak 50 (írás)',
    'hlava': 'fej',
    'znak': 'írás',
    '🪙 Padla {landed}! @{user} vyhráva +{bet} bodov. Zostatok: {balance}.': '🪙 {landed} lett! @{user} nyer +{bet} pontot. Egyenleg: {balance}.',
    '🪙 Padla {landed}. @{user} prehráva -{bet} bodov. Zostatok: {balance}.': '🪙 {landed} lett. @{user} veszít -{bet} pontot. Egyenleg: {balance}.',
    '@{user}, máš {balance} bodov (úroveň: {level}).': '@{user}, {balance} pontod van (szint: {level}).',
    'Zatiaľ nikto nemá body. Skús !kocky 50 🎲': 'Még senkinek sincs pontja. Próbáld: !kocky 50 🎲',
    '🏆 Top body: {listing}': '🏆 Top pontok: {listing}',
    '@{user}, použi !duel @meno <stavka>, napr. !duel @kamos 100': '@{user}, használd: !duel @név <tét>, pl. !duel @barat 100',
    '@{user}, sám so sebou duelovať nemôžeš. 😄': '@{user}, magaddal nem párbajozhatsz. 😄',
    '@{user}, už máš čakajúcu výzvu, počkaj na odpoveď.': '@{user}, már van függő kihívásod, várj a válaszra.',
    '@{user}, @{target} už má čakajúcu výzvu.': '@{user}, @{target} felhasználónak már van függő kihívása.',
    '⚔️ @{user} vyzýva @{target} na duel o {bet} bodov! @{target}, prijmi cez !prijat alebo odmietni cez !odmietnut (máš {timeout} s).': '⚔️ @{user} párbajra hívja @{target} felhasználót {bet} pontért! @{target}, fogadd el !prijat paranccsal, vagy utasítsd el !odmietnut paranccsal ({timeout} mp-ed van).',
    '@{user}, nikto ťa práve nevyzýva na duel.': '@{user}, éppen senki sem hív párbajra.',
    '@{user}, výzva už vypršala, @{challenger} dostal stávku späť.': '@{user}, a kihívás már lejárt, @{challenger} visszakapta a tétjét.',
    '@{user}, na duel potrebuješ {bet} bodov, máš len {balance}.': '@{user}, a párbajhoz {bet} pont kell, csak {balance} pontod van.',
    '⚔️ Duel @{challenger} vs @{user} o {bet} bodov vyhráva @{winner} a berie bank {bank} bodov! Zostatok víťaza: {balance}.': '⚔️ A @{challenger} vs @{user} párbajt {bet} pontért @{winner} nyeri, és viszi a {bank} pontos bankot! A nyertes egyenlege: {balance}.',
    '⚔️ @{user} odmietol duel, @{challenger} dostáva {bet} bodov späť.': '⚔️ @{user} elutasította a párbajt, @{challenger} visszakap {bet} pontot.',
    '⚔️ Duelová výzva pre @{target} vypršala, @{challenger} dostáva {bet} bodov späť.': '⚔️ A @{target} felhasználónak szóló párbajkihívás lejárt, @{challenger} visszakap {bet} pontot.',
    '@{user}, kvíz už beží, odpovedaj v chate!': '@{user}, a kvíz már fut, válaszolj a csevegésben!',
    '@{user}, ďalší kvíz bude možný o {wait} s (moderátor ho môže spustiť hneď).': '@{user}, a következő kvíz {wait} mp múlva lesz lehetséges (a moderátor azonnal elindíthatja).',
    '🧠 KVÍZ o {reward} bodov: {question} Odpovedaj v chate, máš {seconds} s. Prvý správny vyhráva!': '🧠 KVÍZ {reward} pontért: {question} Válaszolj a csevegésben, {seconds} mp-ed van. Az első helyes nyer!',
    '🧠 Správne, @{user}! Vyhrávaš {reward} bodov. Zostatok: {balance}.': '🧠 Helyes, @{user}! Nyered a {reward} pontot. Egyenleg: {balance}.',
    '🧠 Kvíz skončil bez víťaza. Správna odpoveď: {answer}.': '🧠 A kvíz nyertes nélkül ért véget. Helyes válasz: {answer}.',
    '@{user}, lotéria bola pred chvíľou, skús o minútu.': '@{user}, a lottó az előbb volt, próbáld egy perc múlva.',
    '🎟️ LOTÉRIA o bank! @{user} zakladá lotériu so stávkou {bet} bodov. Prihlás sa cez !loteria (rovnaká stávka), žrebuje sa o {seconds} s. Jeden vstup na meno.': '🎟️ LOTTÓ a bankért! @{user} lottót indít {bet} pontos téttel. Jelentkezz !loteria paranccsal (ugyanaz a tét), sorsolás {seconds} mp múlva. Egy nevezés névenként.',
    '@{user}, lotéria sa práve žrebuje, počkaj na výsledok.': '@{user}, a lottót éppen sorsolják, várj az eredményre.',
    '@{user}, v lotérii už si, jeden vstup na meno.': '@{user}, már benne vagy a lottóban, egy nevezés névenként.',
    '@{user}, vstup do lotérie stojí {bet} bodov, máš len {balance}.': '@{user}, a lottóba lépés {bet} pontba kerül, csak {balance} pontod van.',
    '🎟️ @{user} je v lotérii! Bank: {bank} bodov ({count} hráčov).': '🎟️ @{user} benne van a lottóban! Bank: {bank} pont ({count} játékos).',
    '🎟️ Lotéria skončila bez žrebovania (len jeden hráč), @{user} dostáva {bet} bodov späť.': '🎟️ A lottó sorsolás nélkül ért véget (csak egy játékos), @{user} visszakap {bet} pontot.',
    '🎟️ LOTÉRIU vyhráva @{user} a berie bank {bank} bodov! Zostatok: {balance}. Gratulujeme!': '🎟️ A LOTTÓT @{user} nyeri, és viszi a {bank} pontos bankot! Egyenleg: {balance}. Gratulálunk!',
    '!kupit {key} – {price} b.': '!kupit {key} – {price} pont.',
    '🛒 Obchod za body (máš {balance}): {listing}': '🛒 Pontbolt ({balance} pontod van): {listing}',
    '@{user}, použi !kupit shoutout / vyber-hry / vlastny-prikaz. Ceny ukáže !obchod.': '@{user}, használd: !kupit shoutout / vyber-hry / vlastny-prikaz. Az árakat a !obchod mutatja.',
    '@{user}, napíš aj čo má príkaz robiť, napr. !kupit vlastny-prikaz !ahoj = pozdrav pre mňa': '@{user}, írd le azt is, mit csináljon a parancs, pl. !kupit vlastny-prikaz !szia = üdvözlés nekem',
    '@{user}, napíš aj akú hru chceš, napr. !kupit vyber-hry Minecraft': '@{user}, írd le azt is, milyen játékot szeretnél, pl. !kupit vyber-hry Minecraft',
    '@{user}, {item} stojí {price} bodov, máš len {balance}. Nič sa ti nestrhlo.': '@{user}, a(z) {item} {price} pontba kerül, csak {balance} pontod van. Semmit sem vontunk le.',
    '📣 SHOUTOUT pre @{user}! Ďakujeme, že si tu s nami v N1GHT komunite, choďte ho podporiť! 🔥 (Zostatok: {balance} bodov.)': '📣 SHOUTOUT @{user} felhasználónak! Köszönjük, hogy itt vagy velünk a N1GHT közösségben, menjetek támogatni! 🔥 (Egyenleg: {balance} pont.)',
    '🛒 @{user}, kúpené: {item} za {price} bodov. Jay to uvidí v dashboarde a vybaví. Zostatok: {balance} bodov.': '🛒 @{user}, megvásárolva: {item} {price} pontért. Jay látni fogja a dashboardon, és elintézi. Egyenleg: {balance} pont.',
    '🎮 Príkazy: !kocky <stavka> · !coinflip hlava|znak <stavka> · !duel @meno <stavka> (!prijat/!odmietnut) · !kviz · !loteria <stavka> · !body · !topbody · !obchod · !kupit <polozka> · !zvuk <meno> (!zvuky) · !uroven · !clip · !sr <pieseň> · !discord · !socials': '🎮 Parancsok: !kocky <tét> · !coinflip hlava|znak <tét> · !duel @név <tét> (!prijat/!odmietnut) · !kviz · !loteria <tét> · !body · !topbody · !obchod · !kupit <tétel> · !zvuk <név> (!zvuky) · !uroven · !clip · !sr <dal> · !discord · !socials',
    '📣 Shoutout v chate (bot ťa hneď pochváli pred všetkými)': '📣 Shoutout a csevegésben (a bot azonnal megdicsér mindenki előtt)',
    '🎮 Výber hry (Jay si žiadosť pozrie v dashboarde)': '🎮 Játékválasztás (Jay megnézi a kérést a dashboardon)',
    '✏️ Vlastný príkaz (napíš za položku, čo má robiť)': '✏️ Saját parancs (írd a tétel után, mit csináljon)',
    '@{user}, predpoveď môže spustiť len moderátor.': '@{user}, előrejelzést csak moderátor indíthat.',
    'Už beží predpoveď, najprv ju ukonči cez !predpoved-koniec <číslo>.': 'Már fut egy előrejelzés, először fejezd be !predpoved-koniec <szám> paranccsal.',
    'Použi: !predpoved Otázka? | možnosť 1 | možnosť 2 (2–5 možností)': 'Használd: !predpoved Kérdés? | 1. lehetőség | 2. lehetőség (2–5 lehetőség)',
    '🎯 Predpoveď: {question} Možnosti: {listing}. Tipuj cez !tip <číslo> <body>.': '🎯 Előrejelzés: {question} Lehetőségek: {listing}. Tippelj !tip <szám> <pontok> paranccsal.',
    '@{user}, práve nebeží žiadna predpoveď.': '@{user}, éppen nem fut előrejelzés.',
    '@{user}, použi !tip <číslo možnosti> <body>, napr. !tip 1 100': '@{user}, használd: !tip <lehetőség száma> <pontok>, pl. !tip 1 100',
    '@{user}, možnosť musí byť 1–{count}.': '@{user}, a lehetőségnek 1–{count} között kell lennie.',
    '@{user}, už si tipoval, tip sa nedá meniť.': '@{user}, már tippeltél, a tipp nem módosítható.',
    '🎯 @{user} tipuje {bet} bodov na „{option}“.': '🎯 @{user} {bet} pontot tesz erre: „{option}”.',
    'Práve nebeží žiadna predpoveď.': 'Éppen nem fut előrejelzés.',
    '{i}. {option}: {total} b.': '{i}. {option}: {total} pont.',
    '🎯 {question} Bank: {pool} bodov ({count} tipov). {listing}': '🎯 {question} Bank: {pool} pont ({count} tipp). {listing}',
    '@{user}, predpoveď môže ukončiť len moderátor.': '@{user}, az előrejelzést csak moderátor fejezheti be.',
    'Zadaj číslo víťaznej možnosti 1–{count}.': 'Add meg a nyertes lehetőség számát: 1–{count}.',
    '🎯 Správna možnosť: „{option}“. Nikto netipoval správne, stávky sa vracajú.': '🎯 Helyes lehetőség: „{option}”. Senki sem tippelt helyesen, a tétek visszajárnak.',
    '🎯 Správna možnosť: „{option}“. Bank {pool} bodov si delia: {payouts}': '🎯 Helyes lehetőség: „{option}”. A {pool} pontos bankot megosztják: {payouts}',
    '@{user}, anketu môže spustiť len moderátor.': '@{user}, szavazást csak moderátor indíthat.',
    'Už beží anketa, najprv ju ukonči cez !anketa-koniec.': 'Már fut egy szavazás, először fejezd be !anketa-koniec paranccsal.',
    'Použi: !anketa Otázka? | možnosť 1 | možnosť 2 (2–5 možností)': 'Használd: !anketa Kérdés? | 1. lehetőség | 2. lehetőség (2–5 lehetőség)',
    '📊 Anketa: {question} Možnosti: {listing}. Hlasuj cez !hlas <číslo>.': '📊 Szavazás: {question} Lehetőségek: {listing}. Szavazz !hlas <szám> paranccsal.',
    '@{user}, práve nebeží žiadna anketa.': '@{user}, éppen nem fut szavazás.',
    '@{user}, hlasuj číslom 1–{count}, napr. !hlas 1': '@{user}, szavazz 1–{count} közötti számmal, pl. !hlas 1',
    'Práve nebeží žiadna anketa.': 'Éppen nem fut szavazás.',
    '📊 {question} Hlasov: {count}. {listing}': '📊 {question} Szavazatok: {count}. {listing}',
    '@{user}, anketu môže ukončiť len moderátor.': '@{user}, a szavazást csak moderátor fejezheti be.',
    '📊 Anketa skončila: {question} Vyhráva „{winners}“ ({best} hlasov). {listing}': '📊 A szavazás véget ért: {question} Nyertes: „{winners}” ({best} szavazat). {listing}',
    '@{user}, použi !sr <YouTube link alebo názov piesne>': '@{user}, használd: !sr <YouTube link vagy dalcím>',
    '@{user}, fronta je plná ({max} piesní).': '@{user}, a sor tele van ({max} dal).',
    '@{user}, vo fronte už máš {mine} piesní (max {max}).': '@{user}, a sorban már {mine} dalod van (max. {max}).',
    '@{user}, beriem len YouTube linky alebo názov piesne.': '@{user}, csak YouTube linkeket vagy dalcímet fogadok el.',
    '@{user}, táto pieseň už vo fronte je.': '@{user}, ez a dal már a sorban van.',
    '🎵 @{user}, pridané do fronty na pozíciu {position}: {title}': '🎵 @{user}, hozzáadva a sorhoz a(z) {position}. pozícióra: {title}',
    '🎵 Fronta je prázdna. Pridaj pieseň cez !sr <link alebo názov>.': '🎵 A sor üres. Adj hozzá dalt !sr <link vagy cím> paranccsal.',
    ' (+{count} ďalších)': ' (+{count} további)',
    '🎵 Fronta: {listing}{more}': '🎵 Sor: {listing}{more}',
    '@{user}, preskočiť pieseň môže len moderátor.': '@{user}, dalt csak moderátor ugorhat át.',
    '🎵 Fronta je prázdna, nie je čo preskočiť.': '🎵 A sor üres, nincs mit átugrani.',
    ' Ďalšia: {title} (@{user}).': ' Következő: {title} (@{user}).',
    ' Fronta je prázdna.': ' A sor üres.',
    '⏭️ Preskočené: {title}.{next}': '⏭️ Kihagyva: {title}.{next}',
    '{name} ({price} b.)': '{name} ({price} pont)',
    '🔊 Zvuky za body (!zvuk <meno>): {listing}': '🔊 Hangok pontokért (!zvuk <név>): {listing}',
    '@{user}, zvuk „{name}“ nepoznám. Zoznam ukáže !zvuky.': '@{user}, a(z) „{name}” hangot nem ismerem. A listát a !zvuky mutatja.',
    '@{user}, zvuk {name} stojí {price} bodov, máš len {balance}. Nič sa ti nestrhlo.': '@{user}, a(z) {name} hang {price} pontba kerül, csak {balance} pontod van. Semmit sem vontunk le.',
    '@{user}, {reason}. Body sa ti nestrhli.': '@{user}, {reason}. Pontokat nem vontunk le.',
    '@{user}, na zvuk {name} ti chýbajú body.': '@{user}, a(z) {name} hanghoz hiányoznak a pontjaid.',
    '🔊 @{user} púšťa zvuk {name} za {price} bodov! Zostatok: {balance}.': '🔊 @{user} lejátssza a(z) {name} hangot {price} pontért! Egyenleg: {balance}.',
    '🔫 Laser': '🔫 Lézer',
    '⭐ @{user}, úroveň {level} ({balance} bodov). Do úrovne {next_level} ti chýba {missing} bodov.': '⭐ @{user}, {level}. szint ({balance} pont). A(z) {next_level}. szinthez még {missing} pont hiányzik.',
    '⭐ @{user}, úroveň {level} ({balance} bodov) – najvyššia úroveň! 🏆': '⭐ @{user}, {level}. szint ({balance} pont) – a legmagasabb szint! 🏆',
    'Nový divák': 'Új néző',
    'Pravidelný divák': 'Rendszeres néző',
    'Verný fanúšik': 'Hűséges rajongó',
    'Legenda N1GHT': 'N1GHT Legenda',
    'Divák': 'Néző',
    'Zadaj cenu giveaway.': 'Add meg a giveaway nyereményét.',
    'Kľúčové slovo musí byť jedno slovo, napr. !giveaway.': 'A kulcsszónak egy szónak kell lennie, pl. !giveaway.',
    'len pre subov/členov': 'csak suboknak/tagoknak',
    'všetci majú rovnakú šancu': 'mindenkinek egyenlő esélye van',
    'subovia majú väčšiu šancu: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×': 'a suboknak nagyobb esélyük van: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×',
    'minimálne {points} bodov': 'legalább {points} pont',
    ' Prihlasovanie beží {minutes} minút.': ' A jelentkezés {minutes} percig tart.',
    '🎁 GIVEAWAY o {prize}!{suffix} Prihlás sa napísaním {keyword} do chatu.{duration} Veľa šťastia! 🍀': '🎁 GIVEAWAY, a nyeremény: {prize}!{suffix} Jelentkezz a(z) {keyword} csevegésbe írásával.{duration} Sok szerencsét! 🍀',
    'Žiadna giveaway práve nebeží.': 'Éppen nem fut giveaway.',
    '🎁 Giveaway o {prize} ukončená. Účastníkov: {count}.': '🎁 A(z) {prize} giveaway véget ért. Résztvevők: {count}.',
    '🎁 Prihlasovanie do giveaway o {prize} je uzavreté. Účastníkov: {count}. Losujeme čoskoro! 🍀': '🎁 A(z) {prize} giveaway jelentkezése lezárult. Résztvevők: {count}. Hamarosan sorsolunk! 🍀',
    '@{user}, prihlasovanie do giveaway je už uzavreté.': '@{user}, a giveaway jelentkezése már lezárult.',
    '@{user}, táto giveaway je len pre subov/členov. Ďakujeme za podporu! 💜': '@{user}, ez a giveaway csak suboknak/tagoknak szól. Köszönjük a támogatást! 💜',
    '@{user}, na giveaway treba aspoň {points} bodov, máš {balance}.': '@{user}, a giveawayhez legalább {points} pont kell, neked {balance} pontod van.',
    '@{user}, meno {user} už je v giveaway prihlásené (z platformy {platform}), jedno meno = jedno prihlásenie.': '@{user}, a(z) {user} név már jelentkezett a giveawayre (a(z) {platform} platformról), egy név = egy jelentkezés.',
    '🎁 @{user} je v hre o {prize}! (účastníkov: {count})': '🎁 @{user} játékban van a(z) {prize} nyereményért! (résztvevők: {count})',
    'Tier musí byť číslo 0–3.': 'A tiernek 0–3 közötti számnak kell lennie.',
    'Taký účastník v giveaway nie je.': 'Ilyen résztvevő nincs a giveawayben.',
    'Tier {tier} ⭐': 'Tier {tier} ⭐',
    'sub ⭐': 'sub ⭐',
    'nie sub': 'nem sub',
    '@{user} označený ako {label}.': '@{user} megjelölve mint {label}.',
    'Zatiaľ sa nikto neprihlásil, nie je koho losovať.': 'Még senki sem jelentkezett, nincs kit sorsolni.',
    'Všetci účastníci už boli vylosovaní. Spusti novú giveaway, ak chceš losovať znova.': 'Minden résztvevőt már kisorsoltak. Indíts új giveawayt, ha újra sorsolni szeretnél.',
    '🏆 Prelosované! ': '🏆 Újrasorsolva! ',
    '{prefix}@{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '{prefix}@{user} nyeri a giveawayt, a nyeremény: {prize}! Gratulálunk, jelentkezz 2 percen belül, különben újra sorsolunk.',
    'Na battle animáciu treba aspoň 2 účastníkov. S jedným použi klasické losovanie.': 'A csataanimációhoz legalább 2 résztvevő kell. Eggyel használd a klasszikus sorsolást.',
    'Losovanie': 'Sorsolás',
    'Prelosovanie': 'Újrasorsolás',
    '⚔️ {verb} giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ {verb} giveaway, a nyeremény: {prize}, BATTLE ROYALE-ként! {count} harcos lép az arénába, az utolsó állva maradó nyer! 🏆',
    'zakázané slovo: {word}': 'tiltott szó: {word}',
    'nepovolený link': 'nem engedélyezett link',
    'priveľa veľkých písmen': 'túl sok nagybetű',
    'spam (opakované správy)': 'spam (ismétlődő üzenetek)',
    'Pridaj sa na náš Discord! Odkaz nájdeš v popise streamu.': 'Csatlakozz a Discordunkhoz! A linket a stream leírásában találod.',
    'Moje sociálne siete nájdeš v popise streamu.': 'A közösségi felületeimet a stream leírásában találod.',
    'Setup nájdeš v popise streamu a na Discorde v kanáli odkazy.': 'A setupot a stream leírásában és Discordon a linkek csatornán találod.',
    '🔴 Pridaj sa do našej komunity na Discorde! Odkaz je v popise streamu.': '🔴 Csatlakozz a közösségünkhöz Discordon! A link a stream leírásában van.',
    '@{user}, prosím dodržiavaj pravidlá chatu.': '@{user}, kérlek, tartsd be a csevegés szabályait.',
    'Ďakujeme za follow, @{user}! Vitaj v N1GHT 🎮': 'Köszönjük a followt, @{user}! Üdv a N1GHT-ban 🎮',
    'Ďakujeme za sub, @{user}! 🔥': 'Köszönjük a subot, @{user}! 🔥',
    '@{user} daroval sub pre @{target}! Ďakujeme! 🎁': '@{user} subot ajándékozott @{target} felhasználónak! Köszönjük! 🎁',
    '🚨 RAID! Ďakujeme @{user} za raid s {viewers} divákmi! Choďte ho podporiť: {url} 🔥': '🚨 RAID! Köszönjük @{user} felhasználónak a raidet {viewers} nézővel! Menjetek támogatni: {url} 🔥',
    '💜 Ďakujeme za follow, @{user}! Choďte ho podporiť: {url}': '💜 Köszönjük a followt, @{user}! Menjetek támogatni: {url}',
    'Udalosť {event_type}: @{user}': '{event_type} esemény: @{user}',
    '@{user}, {reason}.': '@{user}, {reason}.',
    'Nastavenia': 'Beállítások',
    'Pripojenie platforiem': 'Platformok csatlakoztatása',
    '⚙️ Aplikácia a mobil': '⚙️ Alkalmazás és mobil',
    'Modrý oceán': 'Kék óceán',
    'Hlboká modrá s tyrkysovým akcentom': 'Mélykék türkiz akcentussal',
    'Lesná zelená': 'Erdei zöld',
    'Tmavozelený pokojný vzhľad': 'Nyugodt sötétzöld megjelenés',
    'Západ slnka': 'Naplemente',
    'Oranžovo-ružový gradient': 'Narancs-rózsaszín gradiens',
    'Retro béžová': 'Retro bézs',
    'Svetlý retro papierový štýl': 'Világos retro papírstílus',
    'Nová kategória Nastavenia: jazyk, téma vzhľadu, nastavenia aplikácie, ovládanie z mobilu a heslo dashboardu sú teraz prehľadne na jednom mieste. V Pripojení platforiem ostalo len pripojenie Kicku, Twitchu, YouTube a tunela.': 'Új Beállítások kategória: a nyelv, a megjelenési téma, az alkalmazás beállításai, a mobil vezérlés és a dashboard jelszó most átláthatóan egy helyen vannak. A Platformok csatlakoztatásában csak a Kick, Twitch, YouTube és az alagút csatlakoztatása maradt.',
    'Dva nové jazyky: čeština a nemčina pre dashboard aj správy bota do chatu, popri slovenčine a angličtine.': 'Két új nyelv: cseh és német a dashboardhoz és a bot csevegőüzeneteihez, a szlovák és az angol mellett.',
    'Štyri nové témy vzhľadu: Modrý oceán, Lesná zelená, Západ slnka a Retro béžová.': 'Négy új megjelenési téma: Kék óceán, Erdei zöld, Naplemente és Retro bézs.',
    'Deutsch': 'Deutsch',
    'Čeština': 'Čeština',
    '⚙️': '⚙️',
}

# 1.3.0: analytika, planovac, zaloha, diagnostika, demo
TRANSLATIONS.update({'Analytika': 'Elemzés',
 'Cooldown na toho istého raidera (s)': 'Cooldown ugyanarra a raiderre (mp)',
 'Diváci, followeri, najaktívnejší ľudia v chate a najpoužívanejšie príkazy. Dáta sa ukladajú len lokálne na tvojom PC.': 'Nézők, '
                                                                                                                          'követők, '
                                                                                                                          'a '
                                                                                                                          'legaktívabb '
                                                                                                                          'emberek '
                                                                                                                          'a '
                                                                                                                          'csevegésben '
                                                                                                                          'és '
                                                                                                                          'a '
                                                                                                                          'leggyakrabban '
                                                                                                                          'használt '
                                                                                                                          'parancsok. '
                                                                                                                          'Az '
                                                                                                                          'adatok '
                                                                                                                          'csak '
                                                                                                                          'helyben, '
                                                                                                                          'a '
                                                                                                                          'számítógépeden '
                                                                                                                          'tárolódnak.',
 'Dátum a čas': 'Dátum és idő',
 'Jedným kliknutím si stiahneš zálohu nastavení, bodov a príkazov do jedného súboru. Tokeny a heslá v zálohe nie sú, tie ostávajú len na tvojom PC.': 'Egy '
                                                                                                                                                      'kattintással '
                                                                                                                                                      'letöltheted '
                                                                                                                                                      'a '
                                                                                                                                                      'beállítások, '
                                                                                                                                                      'pontok '
                                                                                                                                                      'és '
                                                                                                                                                      'parancsok '
                                                                                                                                                      'biztonsági '
                                                                                                                                                      'mentését '
                                                                                                                                                      'egy '
                                                                                                                                                      'fájlba. '
                                                                                                                                                      'Tokenek '
                                                                                                                                                      'és '
                                                                                                                                                      'jelszavak '
                                                                                                                                                      'nincsenek '
                                                                                                                                                      'a '
                                                                                                                                                      'mentésben; '
                                                                                                                                                      'azok '
                                                                                                                                                      'csak '
                                                                                                                                                      'a '
                                                                                                                                                      'számítógépeden '
                                                                                                                                                      'maradnak.',
 'Magyar': 'Magyar',
 'Min. počet divákov raidu': 'Raid min. nézőszáma',
 'Naplánuj stream a bot pred ním pošle oznámenie do chatu a do Discord modulu (60 a 15 minút pred začiatkom).': 'Ütemezz '
                                                                                                                'be '
                                                                                                                'egy '
                                                                                                                'streamet, '
                                                                                                                'és '
                                                                                                                'a '
                                                                                                                'bot '
                                                                                                                'bejelentést '
                                                                                                                'küld '
                                                                                                                'a '
                                                                                                                'csevegésbe '
                                                                                                                'és '
                                                                                                                'a '
                                                                                                                'Discord '
                                                                                                                'modulba '
                                                                                                                '(60 '
                                                                                                                'és '
                                                                                                                '15 '
                                                                                                                'perccel '
                                                                                                                'a '
                                                                                                                'kezdés '
                                                                                                                'előtt).',
 'Názov streamu': 'Stream címe',
 'Obdobie (dni)': 'Időszak (nap)',
 'Obnoviť': 'Frissítés',
 'Obnoviť zo zálohy (súbor)': 'Visszaállítás mentésből (fájl)',
 'Plánovač': 'Ütemező',
 'Polski': 'Polski',
 'Skontroluje Twitch token a povolenie na klipy, ngrok tunel, Spotify widget a Discord modul. Tokeny sa nikdy nezobrazujú.': 'Ellenőrzi '
                                                                                                                             'a '
                                                                                                                             'Twitch '
                                                                                                                             'tokent '
                                                                                                                             'és '
                                                                                                                             'a '
                                                                                                                             'klipengedélyt, '
                                                                                                                             'az '
                                                                                                                             'ngrok '
                                                                                                                             'tunnelt, '
                                                                                                                             'a '
                                                                                                                             'Spotify '
                                                                                                                             'widgetet '
                                                                                                                             'és '
                                                                                                                             'a '
                                                                                                                             'Discord '
                                                                                                                             'modult. '
                                                                                                                             'A '
                                                                                                                             'tokenek '
                                                                                                                             'soha '
                                                                                                                             'nem '
                                                                                                                             'jelennek '
                                                                                                                             'meg.',
 'Stíšiť uvítania po raide (sekundy, 0 = vypnuté)': 'Üdvözlések elnémítása raid után (másodperc, 0 '
                                                    '= kikapcsolva)',
 'Veľké tlačidlá počas streamu: giveaway, anketa a zvuky. PC aj tunel musia bežať.': 'Nagy gombok '
                                                                                     'stream '
                                                                                     'közben: '
                                                                                     'giveaway, '
                                                                                     'szavazás és '
                                                                                     'hangok. A '
                                                                                     'számítógépnek '
                                                                                     'és a '
                                                                                     'tunnelnek '
                                                                                     'futnia kell.',
 'Vlastná farba akcentu (podľa tvojho kanála)': 'Saját kiemelő szín (a csatornádhoz illően)',
 'Vyskúšaj zvukové alerty, follower goal, follow shoutout a loyalty úrovne bez živého streamu. Demo nič neposiela do chatu divákom.': 'Próbáld '
                                                                                                                                      'ki '
                                                                                                                                      'a '
                                                                                                                                      'hangjelzéseket, '
                                                                                                                                      'a '
                                                                                                                                      'követési '
                                                                                                                                      'célt, '
                                                                                                                                      'a '
                                                                                                                                      'follow '
                                                                                                                                      'shoutoutot '
                                                                                                                                      'és '
                                                                                                                                      'a '
                                                                                                                                      'loyalty '
                                                                                                                                      'szinteket '
                                                                                                                                      'élő '
                                                                                                                                      'stream '
                                                                                                                                      'nélkül. '
                                                                                                                                      'A '
                                                                                                                                      'demó '
                                                                                                                                      'semmit '
                                                                                                                                      'nem '
                                                                                                                                      'küld '
                                                                                                                                      'a '
                                                                                                                                      'nézőknek '
                                                                                                                                      'a '
                                                                                                                                      'csevegésbe.',
 'Zrušiť vlastnú farbu': 'Saját szín törlése',
 'napr. GTA RP večer': 'pl. GTA RP este',
 '⏹️ Stop giveaway': '⏹️ Giveaway leállítása',
 '➕ Pridať stream': '➕ Stream hozzáadása',
 '⬆️ Obnoviť zálohu': '⬆️ Mentés visszaállítása',
 '⬇️ Stiahnuť zálohu': '⬇️ Mentés letöltése',
 '⭐ Test loyalty úrovne': '⭐ Loyalty szint tesztje',
 '🎁 Štart giveaway': '🎁 Giveaway indítása',
 '🎯 Test follower goal': '🎯 Követési cél tesztje',
 '🏆 Losovať': '🏆 Sorsolás',
 '💜 Test follow shoutoutu': '💜 Follow shoutout tesztje',
 '💬 Test Discord modulu': '💬 Discord modul tesztje',
 '💾 Záloha a obnova nastavení': '💾 Beállítások mentése és visszaállítása',
 '📈': '📈',
 '📈 Analytika streamu': '📈 Stream elemzés',
 '📊 Nová anketa': '📊 Új szavazás',
 '📊 Ukončiť anketu': '📊 Szavazás befejezése',
 '📱 Rýchle akcie z mobilu': '📱 Gyors műveletek mobilról',
 '🔊 Fanfára': '🔊 Fanfár',
 '🔊 Test zvuku': '🔊 Hang tesztje',
 '🗓️': '🗓️',
 '🗓️ Plánovač streamov': '🗓️ Stream ütemező',
 '🧪 Testovací režim bez streamu': '🧪 Tesztmód stream nélkül',
 '🩺 Diagnostika pripojenia': '🩺 Kapcsolat diagnosztika',
 '🩺 Skontrolovať pripojenie': '🩺 Kapcsolat ellenőrzése',
 'Diagnostika pripojenia v Pripojení platforiem: kontrola Twitch tokenu a povolenia na klipy, ngrok tunela, Spotify widgetu a Discord modulu s presným postupom opravy.': 'Kapcsolat '
                                                                                                                                                                          'diagnosztika '
                                                                                                                                                                          'a '
                                                                                                                                                                          'Platform '
                                                                                                                                                                          'kapcsolatokban: '
                                                                                                                                                                          'ellenőrzi '
                                                                                                                                                                          'a '
                                                                                                                                                                          'Twitch '
                                                                                                                                                                          'tokent '
                                                                                                                                                                          'és '
                                                                                                                                                                          'a '
                                                                                                                                                                          'klipengedélyt, '
                                                                                                                                                                          'az '
                                                                                                                                                                          'ngrok '
                                                                                                                                                                          'tunnelt, '
                                                                                                                                                                          'a '
                                                                                                                                                                          'Spotify '
                                                                                                                                                                          'widgetet '
                                                                                                                                                                          'és '
                                                                                                                                                                          'a '
                                                                                                                                                                          'Discord '
                                                                                                                                                                          'modult, '
                                                                                                                                                                          'pontos '
                                                                                                                                                                          'javítási '
                                                                                                                                                                          'lépésekkel.',
 'Testovací režim bez streamu: zvukové alerty, follower goal, follow shoutout, loyalty úrovne a Discord modul sa dajú vyskúšať z dashboardu.': 'Tesztmód '
                                                                                                                                               'stream '
                                                                                                                                               'nélkül: '
                                                                                                                                               'a '
                                                                                                                                               'hangjelzések, '
                                                                                                                                               'a '
                                                                                                                                               'követési '
                                                                                                                                               'cél, '
                                                                                                                                               'a '
                                                                                                                                               'follow '
                                                                                                                                               'shoutout, '
                                                                                                                                               'a '
                                                                                                                                               'loyalty '
                                                                                                                                               'szintek '
                                                                                                                                               'és '
                                                                                                                                               'a '
                                                                                                                                               'Discord '
                                                                                                                                               'modul '
                                                                                                                                               'kipróbálhatók '
                                                                                                                                               'a '
                                                                                                                                               'dashboardról.',
 'Záloha a obnova nastavení jedným kliknutím v Nastaveniach (bez tokenov a hesiel).': 'Beállítások '
                                                                                      'mentése és '
                                                                                      'visszaállítása '
                                                                                      'egy '
                                                                                      'kattintással '
                                                                                      'a '
                                                                                      'Beállításokban '
                                                                                      '(tokenek és '
                                                                                      'jelszavak '
                                                                                      'nélkül).',
 'Nová kategória Analytika: diváci, followeri, najaktívnejší v chate a najpoužívanejšie príkazy.': 'Új '
                                                                                                   'Elemzés '
                                                                                                   'kategória: '
                                                                                                   'nézők, '
                                                                                                   'követők, '
                                                                                                   'a '
                                                                                                   'legaktívabbak '
                                                                                                   'a '
                                                                                                   'csevegésben '
                                                                                                   'és '
                                                                                                   'a '
                                                                                                   'leggyakrabban '
                                                                                                   'használt '
                                                                                                   'parancsok.',
 'Dva nové jazyky: poľština a maďarčina pre dashboard aj správy bota do chatu.': 'Két új nyelv: '
                                                                                 'lengyel és '
                                                                                 'magyar a '
                                                                                 'dashboardhoz és '
                                                                                 'a bot '
                                                                                 'csevegőüzeneteihez.',
 'Vlastná farba akcentu podľa tvojho kanála v Nastaveniach, popri ôsmich témach vzhľadu.': 'Saját '
                                                                                           'kiemelő '
                                                                                           'szín a '
                                                                                           'csatornádhoz '
                                                                                           'illően '
                                                                                           'a '
                                                                                           'Beállításokban, '
                                                                                           'a '
                                                                                           'nyolc '
                                                                                           'megjelenési '
                                                                                           'téma '
                                                                                           'mellett.',
 'Mobilné rýchle akcie v Prehľade: giveaway, anketa a zvuky veľkými tlačidlami.': 'Mobil gyors '
                                                                                  'műveletek az '
                                                                                  'Áttekintésben: '
                                                                                  'giveaway, '
                                                                                  'szavazás és '
                                                                                  'hangok nagy '
                                                                                  'gombokkal.',
 'Plánovač streamov: oznámenia pred streamom do chatu a Discord modulu.': 'Stream ütemező: '
                                                                          'bejelentések a stream '
                                                                          'előtt a csevegésbe és a '
                                                                          'Discord modulba.',
 'Automatické obnovenie Twitch a Kick tokenov s jasným upozornením v dashboarde, keď obnova zlyhá a treba sa pripojiť znova.': 'Automatikus '
                                                                                                                               'Twitch '
                                                                                                                               'és '
                                                                                                                               'Kick '
                                                                                                                               'tokenmegújítás '
                                                                                                                               'egyértelmű '
                                                                                                                               'dashboard '
                                                                                                                               'figyelmeztetéssel, '
                                                                                                                               'ha '
                                                                                                                               'a '
                                                                                                                               'megújítás '
                                                                                                                               'sikertelen '
                                                                                                                               'és '
                                                                                                                               'újra '
                                                                                                                               'kell '
                                                                                                                               'csatlakozni.',
 'Spotify widget sa nájde aj vo vnorenom priečinku, server.py už nemusí byť priamo v nastavenej ceste.': 'A '
                                                                                                         'Spotify '
                                                                                                         'widget '
                                                                                                         'most '
                                                                                                         'beágyazott '
                                                                                                         'mappában '
                                                                                                         'is '
                                                                                                         'megtalálható; '
                                                                                                         'a '
                                                                                                         'server.py '
                                                                                                         'fájlnak '
                                                                                                         'már '
                                                                                                         'nem '
                                                                                                         'kell '
                                                                                                         'közvetlenül '
                                                                                                         'a '
                                                                                                         'beállított '
                                                                                                         'útvonalon '
                                                                                                         'lennie.',
 'Shoutouty a uvítania: minimálny počet divákov raidu, cooldown na raidera a stíšenie individuálnych uvítaní po raide.': 'Shoutoutok '
                                                                                                                         'és '
                                                                                                                         'üdvözlések: '
                                                                                                                         'raid '
                                                                                                                         'minimális '
                                                                                                                         'nézőszáma, '
                                                                                                                         'raider '
                                                                                                                         'cooldown '
                                                                                                                         'és '
                                                                                                                         'az '
                                                                                                                         'egyéni '
                                                                                                                         'üdvözlések '
                                                                                                                         'elnémítása '
                                                                                                                         'raid '
                                                                                                                         'után.'})

# 1.3.0 rozlozenie
TRANSLATIONS.update({'🧭 Rozloženie aplikácie': '🧭 Alkalmazás elrendezése',
 'Vyber si vzhľad a rozloženie dashboardu. Téma a farby sa nastavujú nezávisle nižšie, takže každé rozloženie funguje s každou témou vrátane svetlých.': 'Válaszd '
                                                                                                                                                         'ki '
                                                                                                                                                         'a '
                                                                                                                                                         'dashboard '
                                                                                                                                                         'megjelenését '
                                                                                                                                                         'és '
                                                                                                                                                         'elrendezését. '
                                                                                                                                                         'A '
                                                                                                                                                         'téma '
                                                                                                                                                         'és '
                                                                                                                                                         'a '
                                                                                                                                                         'színek '
                                                                                                                                                         'alább '
                                                                                                                                                         'függetlenül '
                                                                                                                                                         'állíthatók, '
                                                                                                                                                         'így '
                                                                                                                                                         'minden '
                                                                                                                                                         'elrendezés '
                                                                                                                                                         'minden '
                                                                                                                                                         'témával '
                                                                                                                                                         'működik, '
                                                                                                                                                         'a '
                                                                                                                                                         'világosakkal '
                                                                                                                                                         'is.',
 'Moderný sidebar': 'Modern oldalsáv',
 'Bočné menu a karty ako v návrhu 1': 'Oldalsó menü és kártyák, mint az 1. tervben',
 'Stream kokpit': 'Stream pilótafülke',
 'Horné menu a veľké tlačidlá ako v návrhu 2': 'Felső menü és nagy gombok, mint a 2. tervben',
 'Minimalistický': 'Minimalista',
 'Čisté horné menu a vzdušné karty ako v návrhu 3': 'Tiszta felső menü és szellős kártyák, mint a '
                                                    '3. tervben',
 'Gaming widgety': 'Gaming widgetek',
 'Úzky ikonový pás a widget karty ako v návrhu 4': 'Keskeny ikonsáv és widget kártyák, mint a 4. '
                                                   'tervben',
 'Štyri rozloženia aplikácie v Nastaveniach: Moderný sidebar, Stream kokpit, Minimalistický a Gaming widgety. Rozloženie sa kombinuje s každou témou a farbami vrátane svetlých.': 'Négy '
                                                                                                                                                                                   'alkalmazás-elrendezés '
                                                                                                                                                                                   'a '
                                                                                                                                                                                   'Beállításokban: '
                                                                                                                                                                                   'Modern '
                                                                                                                                                                                   'oldalsáv, '
                                                                                                                                                                                   'Stream '
                                                                                                                                                                                   'pilótafülke, '
                                                                                                                                                                                   'Minimalista '
                                                                                                                                                                                   'és '
                                                                                                                                                                                   'Gaming '
                                                                                                                                                                                   'widgetek. '
                                                                                                                                                                                   'Az '
                                                                                                                                                                                   'elrendezés '
                                                                                                                                                                                   'minden '
                                                                                                                                                                                   'témával '
                                                                                                                                                                                   'és '
                                                                                                                                                                                   'színnel '
                                                                                                                                                                                   'kombinálható, '
                                                                                                                                                                                   'a '
                                                                                                                                                                                   'világosakkal '
                                                                                                                                                                                   'is.'})
TRANSLATIONS.update({'Naše N1GHT logo v hlavičke, bočnom paneli, prihlasovacej stránke a ikonách aplikácie vo všetkých rozloženiach a témach.': 'A '
                                                                                                                            'N1GHT '
                                                                                                                            'logónk '
                                                                                                                            'a '
                                                                                                                            'fejlécben, '
                                                                                                                            'az '
                                                                                                                            'oldalsávban, '
                                                                                                                            'a '
                                                                                                                            'bejelentkezési '
                                                                                                                            'oldalon '
                                                                                                                            'és '
                                                                                                                            'az '
                                                                                                                            'alkalmazás '
                                                                                                                            'ikonjaiban '
                                                                                                                            'minden '
                                                                                                                            'elrendezésben '
                                                                                                                            'és '
                                                                                                                            'témában.'})
TRANSLATIONS.update({'N1GHT Bot': 'N1GHT Bot', 'N1GHT logo': 'N1GHT logo'})
