# N1GHT Bot

## Pre nových používateľov

N1GHT Bot je zadarmo (licencia MIT) pre každého streamera, nielen pre autora.
Stiahni si `N1GHT-Bot.exe` z [Releases](https://github.com/WanderingAdventurer88/n1ght-bot/releases),
daj ho do vlastného priečinka (napr. `C:\N1GHT Bot`) a spusti. Dáta a nastavenia
sa ukladajú vedľa .exe.

Prvé nastavenie krok za krokom ťa prevedie karta **👋 Prvé spustenie** v kategórii
Setup / Pripojenie. Budeš potrebovať:

- názvy svojich Kick / Twitch / YouTube kanálov,
- vlastné developer aplikácie a ideálne samostatný bot účet na Kicku/Twitchi
  (botovi daj v kanáli moderátora),
- vlastnú ngrok statickú doménu pre Twitch webhooky a mobilné ovládanie.

Tokeny a heslá ostávajú len na tvojom PC v súbore `.env` vedľa aplikácie.
Nikdy ich neposielaj do chatu ani ich nedávaj do verejného repozitára.
Predvolené nastavenia sú neutrálne, kanály, handle aj texty príkazov si nastavíš
na svoje v dashboarde.

Desktopová aplikácia pre Windows: vlastné príkazy, časované správy,
moderácia (spam, CAPS, linky, zakázané slová), Kick follow/sub/gift
notifikácie, hry o body, predpovede a ankety, song request, giveaway
losovanie a ovládací dashboard.

## Jazyk / Language

Aplikácia je v slovenčine, angličtine, češtine, nemčine, poľštine a maďarčine. Jazyk prepneš prepínačom
**🌐** hore v dashboarde alebo v kategórii **🔌 Setup / Pripojenie**
v karte **🌐 Jazyk**; voľba sa uloží a prežije aktualizáciu aj
import nastavení. V Setupe si vieš nastaviť aj samostatný jazyk
správ bota do chatu (predvolene rovnaký ako jazyk aplikácie) –
napríklad dashboard po slovensky a chat po anglicky. Tvoje vlastné
texty príkazov a správ sa prekladom nemenia. Ďalší jazyk sa dá
pridať jedným slovníkom v `n1ght_stream_bot/locales/`.

The app is available in Slovak, English, Czech, German, Polish and Hungarian. Switch the language
with the **🌐** selector at the top of the dashboard or in
**🔌 Setup / Connection → 🌐 Language**; the choice is saved and
survives updates and settings import. In Setup you can also set a
separate language for the bot's chat messages (by default the same
as the app language) – for example a Slovak dashboard with an
English chat. Your own command and message texts are never changed
by translation. Another language can be added with a single
dictionary in `n1ght_stream_bot/locales/`.

## Vzhľad a rozloženie

V kategórii **⚙️ Nastavenia** si vyberieš rozloženie aplikácie
(Moderný sidebar, Stream kokpit, Minimalistický, Gaming widgety)
a nezávisle od neho tému/farby vrátane svetlých tém a vlastnej
farby akcentu. Každé rozloženie funguje s každou témou a jazykom.

## Windows aplikácia (odporúčané)

N1GHT Bot je plnohodnotná Windows aplikácia `N1GHT-Bot.exe` –
dashboard sa otvára v jej vlastnom okne, nie v prehliadači.
Aktualizácie idú cez GitHub Releases tohto repozitára: po štarte
appka skontroluje novú verziu a v okne vyskočí banner
„Dostupná aktualizácia“ s tlačidlom **Aktualizovať**. Po kliknutí
si appka stiahne novú verziu, overí checksum, reštartuje sa a
nastavenia aj body ostanú zachované. Po prvom spustení novej
verzie vyskočí okno „Čo je nové“ s patch notes (pridané,
opravené, zmenené, odstránené); neskôr ho nájdeš v Prehľade
v karte Novinky.

### Inštalácia

1. Z [Releases](https://github.com/WanderingAdventurer88/n1ght-bot/releases)
   stiahni `N1GHT-Bot.exe` z najnovšieho releasu.
2. Vytvor si priečinok, napr. `C:\N1GHT Bot`, a daj doň stiahnutý
   `N1GHT-Bot.exe`. Dáta appky (`.env`, `config.json`,
   `points.json`, `giveaway-history.json`, `shop-purchases.json`,
   `welcomed-users.json`, `logs/`) sa ukladajú **vedľa .exe**
   v tom istom priečinku.
3. Dvojklikni na `N1GHT-Bot.exe`. Otvorí sa okno appky
   s dashboardom. Zavretie okna appku vypne.
4. **Import nastavení zo starého priečinka:** appka má všetky
   funkcie, staré aj nové, ale osobné pripojenia (Kick/Twitch
   tokeny, heslo, ngrok doména) a body sú len v starom priečinku.
   V kategórii **🔌 Setup / Pripojenie** v karte
   **📥 Import nastavení zo starého priečinka** vlož cestu
   k starému priečinku bota a klikni **Importovať nastavenia**.
   Appka si skopíruje `.env`, `config.json`, `points.json` a ďalšie
   dátové súbory vedľa .exe. Potom appku zavri a znova otvor –
   pripojenia fungujú ďalej, nič netreba pripájať znova a starý
   priečinok môžeš vymazať. Starého bota predtým vypni
   (`VYPNUT.bat`), aby nebežali dvaja naraz.
5. Autostart po prihlásení do Windows zapneš v kategórii
   **🔌 Setup / Pripojenie** v karte **🖥️ Aplikácia**.

OBS widgety (giveaway, socials, outro) bežia ďalej na lokálnych
adresách `http://127.0.0.1:8765/…` a mobilné ovládanie cez tunel
funguje ako doteraz – appka musí bežať, okno môžeš nechať
minimalizované.

## Tri tlačidlá v priečinku (starý spôsob zo zdrojákov)

V priečinku bota sú tri jasné súbory – ostatné .bat sú len pomocné:

- **`ZAPNUT.bat`** – zapne bota skryto (bez CMD okna) aj s tunelom
  a Spotify widgetom. Dashboard otvoríš zástupcom na ploche alebo na
  http://127.0.0.1:8765.
- **`VYPNUT.bat`** – vypne bota aj s tunelom a Spotify widgetom.
- **`AKTUALIZOVAT.bat`** – jedno tlačidlo na všetko: stiahni nový
  `n1ght-stream-bot.zip` (nechaj ho v Stiahnutých, alebo ho daj vedľa
  bota) a dvojklikni na `AKTUALIZOVAT.bat`. Sám si nájde zip, potom
  v troch krokoch: 1. vypne bežiaceho bota (ak nejaký beží) a počká,
  kým je úplne vypnutý, 2. zálohuje nastavenia (`.env`, `config.json`,
  `points.json` – záloha zostane v priečinku `zaloha-…`), rozbalí
  novú verziu cez starý priečinok a nastavenia obnoví, 3. zapne
  nového bota a overí, že dashboard odpovedá novou verziou. Tokeny,
  nastavenia ani body sa nestratia a nič netreba rozbaľovať ručne
  ani bota vopred vypínať. Okno aktualizácie zostane otvorené, kým
  nestlačíš Enter – aj pri chybe tam uvidíš, čo sa stalo, a celý
  priebeh sa zapíše do súboru `aktualizacia.log` v priečinku bota.
  Verziu bežiaceho bota vidíš aj v dashboarde v ľavom paneli pod
  stavom platforiem.

## Ako to spustiť (najjednoduchšie)

1. Rozbaľ zip a dvojklikni na **`ZAPNUT.bat`** (potrebuje
   Python 3 z python.org so zaškrtnutým „Add python.exe to PATH“).
   Bot sa spustí **skryto, bez CMD okna** (cez `pythonw`) a dashboard
   sa sám otvorí v prehliadači na http://127.0.0.1:8765. Ak bot už
   beží, druhé spustenie len otvorí dashboard bežiaceho bota.
   - Vypnutie: dvojklik na **`VYPNUT.bat`** (vypne bota aj
     tunel a Spotify widget).
   - Logy: kategória **📋 Logy** v dashboarde a súbor
     `logs/n1ght-bot.log` vedľa aplikácie.
   - Voliteľné .exe: `build-windows.bat` vyrobí `N1GHT-Bot.exe`
     (tiež bez konzolového okna); potom Python netreba.
3. V kategórii **🔌 Setup / Pripojenie** vyplň Client ID a Client Secret z developer
   aplikácií, ulož a klikni **Pripojiť** pri každej platforme.
   Prehliadač ťa presmeruje na platformu, potvrdíš a hotovo – tokeny
   sa uložia lokálne do `.env` vedľa aplikácie a samy sa obnovujú
   (refresh tokeny). **Nikdy ich neposielaj do chatu.**

Dashboard má vľavo kategórie (📊 Prehľad, 💬 Príkazy, ⏰ Časované
správy, 🛡️ Moderovanie, 🎮 Hry a body, 🎵 Song request,
🔔 Notifikácie, 🎁 Giveaway, 🧩 Widgety, 🔌 Setup / Pripojenie, 📋 Logy);
na úzkom okne sú hore ako taby. Stav platforiem vidíš vždy
v hlavičke aj v bočnom paneli.

Dáta (`.env`, `config.json`, `points.json`, `giveaway-history.json`)
sa ukladajú vedľa aplikácie, takže prežijú reštart aj presun priečinka.

## Autostart po zapnutí PC (Windows)

Aby si nemusel nič spúšťať ručne – zapneš PC, prihlásiš sa a bot,
tunel aj Spotify widget bežia sami:

1. Dvojklikni na **`install-autostart.bat`**. Skript:
   - vytvorí zástupcu v priečinku **Po spustení** (`shell:startup`),
     takže bot štartuje sám po prihlásení do Windows, skryto a bez
     otvárania prehliadača;
   - vytvorí na **ploche zástupcu „N1GHT Bot“**, ktorý otvorí
     dashboard ako aplikáciu (Chrome/Edge v režime `--app`, bez
     adresného riadku);
   - ak bot práve nebeží, rovno ho spustí na pozadí.
2. V dashboarde v kategórii **🔌 Setup** nechaj zaškrtnuté
   **„Spúšťať tunel automaticky po štarte bota“** (predvolene
   zapnuté) a vyplnenú ngrok doménu + authtoken – tunel potom po
   štarte nabehne sám, klikať **Spustiť tunel** už netreba. Po páde
   sa tunel skúša spustiť znova sám.
3. Spotify widget sa spúšťa spolu s botom (kategória **🧩 Widgety**,
   predvolene zapnuté), takže po prihlásení beží aj ten.
4. Dashboard ako aplikáciu si vieš pridať aj ručne: otvor
   http://127.0.0.1:8765 v Chrome/Edge → **⋮ → Ďalšie nástroje →
   Vytvoriť odkaz…** (zaškrtni „Otvoriť ako okno“), prípadne
   **Inštalovať aplikáciu**, ak ju prehliadač ponúkne. Zástupca
   z kroku 1 robí to isté jedným dvojklikom.
5. Odstránenie: **`uninstall-autostart.bat`** zmaže zástupcu
   z Po spustení aj z plochy (bežiaceho bota nevypne – na to je
   `stop-windows.bat`). Autostart vieš vypnúť aj vo Windowse:
   Nastavenia → Aplikácie → Po spustení → N1GHT Bot.

Poznámka: autostart zástupca ukazuje na priečinok bota. Ak priečinok
presunieš alebo premenuješ, spusti `install-autostart.bat` znova
z nového miesta.

## Pripojenie platforiem

Presnú Redirect URI pre každú platformu ukazuje dashboard v kategórii
**🔌 Setup / Pripojenie** pri tlačidle Pripojiť – tú skopíruj do
developer konzoly. Ak je v Setupe vyplnená ngrok statická doména,
redirect ide cez pevnú verejnú HTTPS adresu
`https://tvoja-domena/oauth/<platforma>` (kick / twitch / youtube)
a pred kliknutím na **Pripojiť** musí bežať tunel. Twitch totiž
odmieta `http://127.0.0.1` („Redirect URIs must use HTTPS protocol“).
Bez ngrok domény sa použije lokálna adresa
`http://127.0.0.1:8765/oauth/<platforma>` (pre Twitch
`http://localhost:8765/oauth/twitch`).

### Kick
1. kick.com → Settings → Developer → tvoja aplikácia **N1GHTBot**
   (Client ID a Secret skopíruj do Setupu). Redirect URI nastav na
   adresu, ktorú ukazuje dashboard (s ngrok doménou
   `https://tvoja-domena/oauth/kick`, bez nej
   `http://127.0.0.1:8765/oauth/kick`). Už pripojeného Kicku sa zmena
   nedotkne; novú adresu treba nastaviť, až keď budeš Kick pripájať
   znova.
2. V aplikácii klikni **Pripojiť Kick** a potvrď v prehliadači.
3. **Webhooky (príjem chatu a udalostí):** Kick posiela správy na
   verejnú HTTPS adresu, tvoj PC ju sám nemá – treba tunel.
   Odporúčaný je **ngrok so statickou doménou zadarmo**, lebo adresa
   zostáva rovnaká aj po reštarte a webhook URL v Kicku nastavíš len raz:
   1. Zaregistruj sa zadarmo na [ngrok.com/signup](https://ngrok.com/signup).
   2. V ngrok dashboarde otvor
      [Your Authtoken](https://dashboard.ngrok.com/get-started/your-authtoken)
      a skopíruj si authtoken. Je to tajomstvo – nikomu ho neposielaj
      ani ho nepíš do chatu.
   3. V ngrok dashboarde choď do **Gateway → Domains** a nájdi svoju
      pridelenú statickú (dev) doménu, napr. `nieco.ngrok-free.app`
      alebo `nieco.ngrok-free.dev`. Skopíruj ju presne tak, ako je tam
      uvedená – pri bezplatnom účte si názov nevyberáš, pridelí ti ho ngrok.
   4. Nainštaluj ngrok na Windows. Najjednoduchšie v PowerShelli:
      `winget install ngrok -s msstore`. Alternatívne si ho stiahni z
      [ngrok.com/download/windows](https://ngrok.com/download/windows).
      Po inštalácii reštartuj N1GHT Bot, aby aplikácia ngrok našla.
   5. V N1GHT Bote v kategórii **🔌 Setup / Pripojenie** vyplň polia
      **ngrok statická doména** (len doménu, bez `/webhook/kick`) a
      **ngrok authtoken**, potom klikni **Spustiť tunel** (Setup sa uloží
      sám; authtoken sa uloží len lokálne do `.env` a v GUI sa zobrazuje
      len ako „vyplnené“).
   6. V Kick Developer aplikácii zapni webhooky a nastav webhook URL na
      `https://tvoja-domena/webhook/kick`, potom v dashboarde klikni
      **Zaregistrovať webhooky**.
   7. Po ďalšom reštarte N1GHT Bota sa tunel spustí **sám**
      (prepínač „Spúšťať tunel automaticky po štarte bota“ v Setupe,
      predvolene zapnutý) a adresa bude rovnaká, takže webhook URL
      v Kicku už nemusíš meniť ani webhooky znova registrovať.
      Tlačidlo **Spustiť tunel** zostáva na ručné spustenie.

   Ak polia pre ngrok necháš prázdne, aplikácia použije pôvodný
   [cloudflared](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/)
   quick tunnel. Ten funguje tiež, ale po každom spustení má inú URL,
   takže webhook URL v Kicku treba zakaždým aktualizovať.
4. **Platforma musí byť zapnutá:** v kategórii **📊 Prehľad**
   (sekcia Platformy) musí byť **kick zaškrtnutý** a klikni
   **Uložiť nastavenia** (pripojenie
   aj registrácia webhookov ho zapnú automaticky). V kategórii Prehľad
   (Stav platforiem) musí byť Kick **pripojený** a **zapnutý** – ak je
   vypnutý, bot príkazy ignoruje, aj keď webhooky chodia. Stav
   Kick/Twitch/YouTube/Discord/tunel je prehľadne v Prehľade aj
   v Pripojení platforiem vrátane toho, čo treba spraviť, a tlačidiel
   na pripojenie a diagnostiku. Príchod
   webhookov a dôvod prípadného ignorovania vidíš v kategórii **📋 Logy**.
   Podpis webhookov aplikácia overuje (RSA SHA-256 verejným kľúčom Kicku).
   Bez tunela bot na Kicku vie len odosielať, nie čítať chat.
5. **Bot účet:** ak chceš, aby správy chodili ako Bot, klikni
   **Pripojiť Kick** prihlásený ako bot účet. Odpovede bot posiela
   do kanála nastaveného v kategórii Prehľad (sekcia Platformy) (streamer) – ID kanála
   si overí podľa názvu a z webhookov, nie podľa pripojeného účtu.
   Každé odoslanie vidíš v Logoch vrátane HTTP statusu a odpovede
   Kick API (is_sent, message_id, prípadne dôvod odmietnutia).

### Twitch
1. Samostatný bot účet (napr. N1GHTBot) + aplikácia na
   dev.twitch.tv/console. Twitch vyžaduje HTTPS redirect, preto najprv
   v Setupe vyplň ngrok statickú doménu a authtoken (pozri časť Kick –
   Webhooky) a ulož – tunel sa spustí sám, prípadne klikni
   **Spustiť tunel**. Potom v Twitch konzole
   nastav Redirect URI presne na adresu z dashboardu, teda
   `https://tvoja-domena/oauth/twitch`.
2. Client ID/Secret do kategórie Setup, klikni **Pripojiť Twitch** prihlásený
   ako bot účet (tunel musí bežať, callback sa vracia cez ngrok adresu).
   V tvojom kanáli daj botovi moderátora (`/mod Bot`) – bez toho
   Twitch odber chatu odmietne. ID kanála (TWITCH_BROADCASTER_ID) aj ID
   bota sa doplnia samy podľa názvu kanála z kategórie Prehľad
   (sekcia Platformy), ručne ich vypĺňať netreba.
3. Na príjem chatu verejná URL netreba (EventSub WebSocket), tunel
   treba len na OAuth pripojenie. Či chat beží, vidíš v kategórii
   Logy: po pripojení tam má byť „EventSub odber
   channel.chat.message zaregistrovaný“ a „chat kanála … beží“.
   Ak tam je chyba, log obsahuje aj odpoveď Twitch API a čo skontrolovať.
   V kategórii Prehľad musí byť twitch zaškrtnutý (po pripojení sa
   zapne sám).

### YouTube
1. Google Cloud Console → projekt → zapni **YouTube Data API v3** →
   OAuth klient, redirect nastav na adresu z dashboardu (s ngrok
   doménou `https://tvoja-domena/oauth/youtube`, bez nej
   `http://127.0.0.1:8765/oauth/youtube`).
2. Client ID/Secret do kategórie Setup, klikni **Pripojiť YouTube**.
   liveChatId si aplikácia nájde sama, keď začneš vysielať.
3. Kvóta: denný limit 10 000 jednotiek ≈ 5,5 h live denne pri
   pollingu každých ~10 s; aplikácia rešpektuje interval od API.

### YouTube modul (komentáre a videá, voliteľné)
V kategórii **▶️ YouTube** sa dá zapnúť modul, ktorý cez YouTube Data
API v3 kontroluje nové komentáre pod videami kanála (vrátane
podržaných a pravdepodobného spamu), vie ich schváliť, podržať na
kontrolu alebo skryť (aj s blokovaním autora), upozorní na nové
komentáre a nové videá a voliteľne moderuje spam automaticky podľa
zakázaných slov/odkazov. Zmazať cez API ide len vlastný komentár,
cudzí sa skrýva. Predvolene je modul aj automatické moderovanie
vypnuté. Potrebuje to isté Google pripojenie ako live chat, ale
účet **majiteľa kanála** – presný postup je priamo v kategórii
YouTube. Kvóta sa zdieľa s live chatom (10 000 jednotiek denne,
kontrola typicky ~6, moderovanie 50).

**Strike/copyright:** Data API majiteľovi kanála neposkytuje zoznam
strike-ov, Content ID nárokov, dôvodov ani lehôt na odvolanie
(auditDetails vyžaduje špeciálne partnerské oprávnenie len počas
auditu), preto ich appka nevie zobraziť ani na ne upozorniť. Ukáže
len stav dlhých videí (longUploadsStatus) ako nepriamy signál a pri
zamietnutom videu dôvod zamietnutia podľa API (napr. copyright).
Skutočný stav je len v YouTube Studio.

### Discord notifikácie (voliteľné)
V Discorde vytvor webhook (Nastavenia kanála → Integrácie → Webhooky),
URL vlož v kategórii Setup a v dashboarde zapni „Posielať aj na Discord“.

### Discord modul (1.1.0, voliteľné)
Vlastný Discord bot pre tvoj server priamo v appke: uvítanie nových
členov, live oznámenia pre tvoje Kick/Twitch/YouTube kanály (embed,
voliteľný ping roly) a príkazy `!ping`, `!help` + tvoje vlastné
príkazy zo stream bota. Beží len keď beží appka na PC. Návod krok za
krokom (vytvorenie bot aplikácie, token, invite link, výber kanálov)
je v dashboarde v kategórii 💬 Discord; token sa ukladá len lokálne
do `.env` a nikdy sa neloguje.

## Funkcie v chate

- **Uvítanie nových divákov:** keď divák prvýkrát napíše do chatu
  (Kick/Twitch/YouTube), bot ho raz privíta @menom („Vitaj v N1GHT
  komunite, @meno! 🌙“). Uvítaní sa pamätajú vo `welcomed-users.json`
  vedľa aplikácie, takže po reštarte sa nikto nevíta znova; moderátori
  a majiteľ kanála sa nevítajú. Text, zapnutie a cooldown proti spamu
  nastavíš v dashboarde v kategórii 🔔 Notifikácie.
- **Shoutout pri raide:** keď na Twitch príde raid, bot poďakuje
  v chate a dá odkaz na kanál raidera (text aj vypnutie v kategórii
  🔔 Notifikácie). Kick oficiálny raid/host webhook neposiela, takže
  na Kicku sa raid automaticky zistiť nedá.
- **Príkazy:** `!discord`, `!socials`, `!setup` + vlastné z dashboardu.
  Odpoveď na príkaz začína označením toho, kto príkaz napísal
  (napr. `@Streamer Pridaj sa…`); časované správy a alerty sú bez neho.
- **Hry o body:** `!kocky <stavka>`, `!coinflip hlava|znak <stavka>`,
  `!body`, `!topbody`, zoznam príkazov `!help`. Štart 100 bodov,
  stávky 10–1000, zostatky v `points.json`.
- **Minihry (0.9.0):** `!duel @meno <stavka>` – vyzvaný prijme
  cez `!prijat` alebo odmietne cez `!odmietnut`, výzva po minúte
  vyprší a stávka sa vráti, víťaz berie bank (férová 50/50).
  `!kviz` – otázka o 100 bodov (40 slovenských otázok, bez opakovania
  dokola), odpovedá sa obyčajnou správou v chate, prvý správny
  vyhráva; spustiť môže ktokoľvek raz za 5 minút, moderátor hneď.
  `!loteria <stavka>` – prihlasovanie minútu cez `!loteria`, jeden
  vstup na meno naprieč platformami, víťaz berie bank.
- **Obchod za body (0.9.0):** `!obchod` ukáže ceny,
  `!kupit <polozka>` kúpi: `shoutout` 250 bodov (bot ho pošle hneď
  sám), `vyber-hry` 1000 bodov a `vlastny-prikaz` 2000 bodov
  (napíš za položku, čo chceš – žiadosť sa zaznamená do
  `shop-purchases.json` a vidíš ju v dashboarde v kategórii
  🎮 Hry a body, kde ju označíš ako vybavenú; tam sa dajú meniť
  aj ceny). Pri nedostatku bodov sa nič nestrhne.
- **Predpovede:** moderátor `!predpoved Otázka? | a | b`, diváci
  `!tip <číslo> <body>`, koniec `!predpoved-koniec <číslo>`.
- **Ankety:** moderátor `!anketa Otázka? | a | b`, diváci `!hlas <číslo>`.
- **Song request:** `!sr <YouTube link alebo názov>`, `!fronta`,
  `!skip` (moderátor).
- **Giveaway:** v dashboarde kategória 🎁 Giveaway – zadaj cenu, kľúčové
  slovo (predvolene `!giveaway`), trvanie prihlasovania a podmienky
  (minimálne body, len subovia/členovia; follower sa z chatu overiť
  nedá). Diváci sa prihlásia kľúčovým slovom na Kicku/Twitchi/YouTube,
  zoznam účastníkov vidíš v dashboarde. Jedno meno = jedno
  prihlásenie naprieč platformami – rovnaké meno z inej platformy
  (Kick/Twitch/YouTube) sa neprijme. Počas prihlasovania OBS widget
  `/giveaway-battle` ukazuje arénu a účastníci do nej postupne
  vstupujú bránami (menovky s ikonkou platformy, počítadlo a čas do
  konca); po spustení battle pokračujú tie isté postavičky.
  **Losovať výhercu** vyberie
  náhodne a oznámi do chatu, **Prelosovať** vyberie niekoho iného
  (ak výherca nereaguje). História výhercov sa ukladá do
  `giveaway-history.json`.
  - **Šance:** predvolene šance podľa tieru suba – bežný divák 1×,
    Tier 1 1,2×, Tier 2 1,4×, Tier 3 1,6× (čísla vieš v dashboarde
    upraviť, alebo prepnúť na rovnakú šancu pre všetkých). Sub sa
    pozná z odznaku v chate; platformy tier v chate neposielajú,
    takže Tier 2/3 nastavíš účastníkovi ručne v dashboarde
    (select —/T1/T2/T3 pri mene). Subovia majú v aréne zlaté
    brnenie a viac životov podľa tieru, ale nie sú neporaziteľní.
  - **🏆 Panel víťaza:** v kategórii 🎁 Giveaway sa po výhre ukáže
    víťaz a naživo správy, ktoré píše do chatu (čas, platforma,
    text) – nemusíš ich hľadať v chate. Panel sa vyčistí pri novej
    giveaway a prelosovaní.
  - **⚔️ Battle royale animácia:** tlačidlo **Spustiť battle animáciu**
    vylosuje výhercu podľa šancí a v OBS widgete sa odohrá bitka
    postavičiek (rytier, ninja, mág, robot…) – posledný zostávajúci
    je vylosovaný výherca, animácia je len vizualizácia. Postavičky
    voľne pobehujú po aréne a bojujú medzi sebou (mená majú malé
    menovky nad hlavou, aby neprekrývali postavičku ani zbraň;
    dole beží komentár, hore počítadlo zostávajúcich). Do OBS pridaj
    Browser Source `http://127.0.0.1:8765/giveaway-battle`,
    veľkosť **1280×720**, pozadie priehľadné (mimo bitky neviditeľný).
    Celý vizuál je temný pixel art (detailné postavičky so
    svietiacimi očami a zbraňami aj arény, HUD a menovky ostré,
    pri mene ikonka platformy, výherca výrazne aj s ikonkou).
    Ukážka: `http://127.0.0.1:8765/giveaway-battle?demo=12`,
    ukážka prihlasovania: `...?demo=12&signup=1`,
    voliteľne `?scale=1.2`, `?sound=1`, `?bg=full` (celé pozadie
    arény vrátane oblohy) alebo `?bg=none` (bez výplne arény).
    Predvolene je pozadie mimo arény priehľadné.
    - **Arény a zvuk:** v dashboarde v kategórii 🎁 Giveaway vyberieš
      arénu – 🏟️ Gladiátorská (piesok, slnko počas boja zapadá),
      🌙 Nočná (mesiac, hviezdy, silné fakle), ❄️ Zimná (sneh, cencúle)
      alebo 🌋 Lávová (žeravé pukliny, uhlíky) – a zapneš/vypneš zvuky
      (rinčanie mečov, dav, fanfáry; generované, bez súborov).
      Nastavenie sa uloží a platí pre ďalšie bitky; v ukážke ho vieš
      prepísať parametrami `&arena=night|winter|lava` a `&sound=1`.
      Bojovníci sa uhýbajú, blokujú, robia kombá, odlietavajú pri
      zásahoch, každá trieda útočí inak (mág blesk/oheň, lukostrelec
      šípy, ninja shurikeny, robot laser, duch strašenie), zranení
      krívajú a majú poškodené brnenie, diváci hádžu kvety a kamera
      sa pri finále priblíži so spomaleným víťazným úderom.
    - **OBS scéna pre giveaway** (`n1ght-giveaway-scene.webm`/`.png`,
      1920×1080): kamera dole (pozícia x=1350, y=168, veľkosť
      516×290), nad ňou scéna (0,0, 1920×1080; výrez na kameru je
      priehľadný) a navrchu battle Browser Source (pozícia x=40,
      y=162, veľkosť 1240×697). Pri zvýhodnení subov majú
    subovia zlaté brnenie a viac životov; pri rovnakej šanci vyzerajú
    všetci rovnako. Výherca sa do chatu oznámi až po skončení animácie
    správou „🏆 @meno vyhráva giveaway o [cena]! Gratulujeme, ozvi sa
    do 2 minút, inak losujeme znova.“ na všetky zapnuté platformy
    (duel ~15 s, s počtom účastníkov max ~80 s).
- **🎬 Outro titulky:** bot si počas streamu zaznamenáva follow/sub/
  gift/KICKs z Kicku a Twitchu (do `outro-events.json`). Na záver
  streamu v dashboarde v kategórii 🧩 Widgety klikni **Prehrať outro**
  a v OBS sa nad ending scénou prehrajú filmové rolujúce titulky
  s menami a akciami. Do OBS pridaj Browser Source
  `http://127.0.0.1:8765/outro`, veľkosť **1920×1080**, pozadie
  priehľadné (mimo prehrávania neviditeľný). Ukážka:
  `http://127.0.0.1:8765/outro?demo=1`. Donate alebo poďakovanie,
  ktoré neprišlo cez bota, pridáš v dashboarde ručne; pred ďalším
  streamom zoznam vymaž tlačidlom **Reset zoznamu**.
- **🔗 Socials rotátor:** widget do OBS, ktorý strieda tvoje siete
  (Kick, YouTube, TikTok, Instagram, Discord) s ikonami a
  **@Streamer**. Do OBS pridaj Browser Source
  `http://127.0.0.1:8765/socials`, veľkosť **460×120**, pozadie
  priehľadné. Ktoré siete a ako často sa striedajú, nastavíš
  v dashboarde v kategórii 🧩 Widgety (zmena sa prejaví sama).
- **Moderácia:** spam, CAPS, cudzie linky, zakázané slová, varovanie,
  mazanie a timeout cez API platforiem; moderátori a majiteľ sú vyňatí.
  Od 1.1.0 sa dajú v dashboarde nastaviť povolené domény,
  CAPS prahy, spam limity, výnimka pre subov/členov a vypnutie
  varovnej správy. YouTube mazanie/ban vyžaduje moderátora live chatu.
- **Zvukové alerty (1.1.0):** `!zvuk <meno>` strhne body a
  zvuk zaznie v OBS widgete `http://127.0.0.1:8765/sound-alerts`
  (800×300). Vstavané: fanfara, bubon, zvon, minca, laser, potlesk;
  vlastné .mp3/.wav/.ogg vlož do priečinka `sounds` vedľa appky.
  Zoznam pre divákov `!zvuky`, cena/cooldowny/hlasitosť v dashboarde.
- **Clip (1.1.0):** `!clip` vytvorí klip na Twitchi cez
  oficiálne API a pošle odkaz do chatu (po aktualizácii treba znova
  Pripojiť Twitch kvôli oprávneniu clips:edit; kanál musí byť live).
  Kick a YouTube clip API pre botov nemajú – bot to v chate povie.
- **Loyalty úrovne (1.1.0):** aktívni diváci v chate
  dostávajú pravidelne body, úrovne podľa bodov, `!uroven` a prehľad
  najvernejších v dashboarde.
- **Shoutout pri followe (1.1.0):** poďakovanie s odkazom na
  kanál followera (Twitch/Kick) s ochranou proti spamu.
- **Cieľ followerov (1.1.0):** OBS widget
  `http://127.0.0.1:8765/follower-goal` (520×120), počet z API
  platformy alebo ručne z dashboardu.

Všetko sa dá zapnúť/vypnúť per platforma a nastaviť v dashboarde;
po uložení sa bot prečíta sám, reštart netreba.

## Widgety (Spotify)

Spotify now-playing widget sa vie spúšťať **zároveň s botom** – netreba
ho štartovať zvlášť a pri vypnutí bota skončí spolu s ním. Widget
zostáva samostatný vo vlastnom priečinku (vlastné nastavenie a tokeny,
funguje aj bez bota cez jeho `start-windows.bat`), bot ho len spustí
a sleduje.

1. Priečinok `spotify-widget` nechaj **vedľa priečinka bota**
   (napr. `...\n1ght-stream-bot` a `...\spotify-widget`). Ak je inde,
   cestu k nemu vyplň v dashboarde v kategórii **🧩 Widgety**.
2. V kategórii **🧩 Widgety** je zaškrtnuté „Spúšťať Spotify widget
   spolu s botom“ (predvolene zapnuté) – zapnutie widget rovno spustí.
3. Stav widgetu vidíš v kategórii 🧩 Widgety, v bočnom paneli aj
   v hlavičke; tlačidlami **Spustiť / Zastaviť** ho ovládaš ručne.
   Vypnutie autostartu bežiaci widget nezastaví.
4. Ak widget už beží (spustený ručne), bot druhú kópiu nespustí – len
   ho sleduje a keby spadol, spustí ho znova. Po páde widgetu ho bot
   skúša reštartovať (max 5×), výstup widgetu nájdeš v Logoch.
5. V OBS sa nič nemení: Browser Source `http://127.0.0.1:8888/`
   (520×140). Nastavenie Spotify je na `http://127.0.0.1:8888/setup`,
   odkaz je aj v kategórii 🧩 Widgety.

## Ovládanie z mobilu

Dashboard vieš ovládať aj z telefónu – giveaway, panel víťaza, stav
platforiem aj logy. Bot aj tunel musia na PC bežať (tunel sa po štarte
bota spúšťa sám, ak je to v Setupe zapnuté).

1. Na PC otvor dashboard → kategória **🔌 Setup / Pripojenie** →
   **📱 Ovládanie z mobilu**.
2. V karte **🔐 Heslo dashboardu** si nastav heslo (aspoň 8 znakov).
   Na PC ho potom zadávať netreba – pýta sa len v mobile.
3. Mobilom načítaj **QR kód** v karte 📱 (alebo otvor tunelovú adresu
   pod ním) a prihlás sa heslom. Prihlásenie platí 30 dní.
4. Pridaj si stránku na plochu ako appku: Android Chrome menu **⋮ →
   Pridať na plochu** (alebo tlačidlo v karte 📱), iPhone Safari
   **Zdieľať → Pridať na plochu**.

Bezpečnosť: cez tunel sa bez hesla nedá dostať nikam (po 5 zlých
pokusoch sa prihlasovanie na 5 minút zamkne), prvé heslo sa dá
nastaviť len lokálne na PC, Setup s tokenmi a pripájanie platforiem
fungujú len na PC a scenár giveaway battle (s výhercom) sa cez tunel
nevydáva vôbec. Keď heslo zabudneš, na PC v karte 🔐 si jednoducho
nastav nové (súčasné netreba) – mobily sa tým odhlásia.

## Nonstop prevádzka (server režim)

Bot vie bežať nonstop na serveri/VM a dashboard ovládaš cez web
chránený heslom (prvé heslo si vytvoríš cez jednorazový setup kód),
vrátane pridania na plochu ako aplikácie (PWA). Spotify widget
zostáva na PC pri OBS. Postup, limity tunelov a dôležité zistenie,
prečo z Jozifovho počítača zadarmo tunel von nefunguje, je
v [NAVOD-SERVER.md](NAVOD-SERVER.md).

## Testy

```
python -m unittest discover -s tests
```

## Poznámky

- Lokálne na PC beží aplikácia len na 127.0.0.1 a dashboard nie je
  verejný; verejný je len tunel pre Kick webhooky. V server režime
  (nonstop) dashboard chráni heslo – pozri NAVOD-SERVER.md.
- Windows .exe sa musí vyrobiť na Windowse (`build-windows.bat`) –
  PyInstaller nevie krížovo kompilovať z Linuxu. Balenie je overené
  buildom rovnakej špecifikácie (`n1ght-bot.spec`) na Linuxe.
- Tokeny expirujú, ale aplikácia ich obnovuje cez refresh tokeny;
  ak by pripojenie prestalo fungovať, klikni v kategórii Setup znova Pripojiť.

## Patch notes 1.4.0

Len nové a zmenené v tejto verzii:

### ✨ Pridané

- Plnohodnotný Prehľad: sumár streamov a štatistiky s kartami a grafmi followerov, správ, príkazov, bodov a giveaway. Čo je nové nájdeš teraz v Nastaveniach.
- Stav platforiem poriadne: Kick, Twitch, YouTube, Discord a tunel so stavom, čo treba spraviť a tlačidlami na pripojenie a diagnostiku.
- YouTube modul: kontrola nových komentárov a videí, moderovanie spamu a upozornenia. Strike a copyright nároky YouTube API neposkytuje, detail je v YouTube Studio.
- Chat Kick a Twitch v jednom okne v appke, s označením platformy a filtrom.
- Kompaktné rozloženie pre malý monitor, vlastné pozadie aplikácie a dve nové témy Fialová a Červená N1GHT.
- Klávesové skratky na rýchle akcie a notifikácie do Windows pri followe, sube a raide.
- Automatická záloha nastavení každý týždeň do priečinka backups, bez tokenov a hesiel.
- Testovací stream režim: follow, sub, raid, chat, giveaway, anketa aj zvuk bez živého streamu, nič sa neposiela do reálneho chatu.
- Dva nové jazyky: španielčina a francúzština pre dashboard aj správy bota do chatu, vrátane kvízu.

## Patch notes 1.3.0

Len nové a zmenené v tejto verzii:

### ✨ Pridané

- Diagnostika pripojenia v Pripojení platforiem: kontrola Twitch tokenu a povolenia na klipy, ngrok tunela, Spotify widgetu a Discord modulu s presným postupom opravy.
- Testovací režim bez streamu: zvukové alerty, follower goal, follow shoutout, loyalty úrovne a Discord modul sa dajú vyskúšať z dashboardu.
- Záloha a obnova nastavení jedným kliknutím v Nastaveniach (bez tokenov a hesiel).
- Nová kategória Analytika: diváci, followeri, najaktívnejší v chate a najpoužívanejšie príkazy.
- Dva nové jazyky: poľština a maďarčina pre dashboard aj správy bota do chatu.
- Vlastná farba akcentu podľa tvojho kanála v Nastaveniach, popri ôsmich témach vzhľadu.
- Mobilné rýchle akcie v Prehľade: giveaway, anketa a zvuky veľkými tlačidlami.
- Plánovač streamov: oznámenia pred streamom do chatu a Discord modulu.
- Naše N1GHT logo v hlavičke, bočnom paneli, prihlasovacej stránke a ikonách aplikácie vo všetkých rozloženiach a témach.
- Štyri rozloženia aplikácie v Nastaveniach: Moderný sidebar, Stream kokpit, Minimalistický a Gaming widgety. Rozloženie sa kombinuje s každou témou a farbami vrátane svetlých.

### 🛠️ Opravené

- Automatické obnovenie Twitch a Kick tokenov s jasným upozornením v dashboarde, keď obnova zlyhá a treba sa pripojiť znova.
- Spotify widget sa nájde aj vo vnorenom priečinku, server.py už nemusí byť priamo v nastavenej ceste.

### 🔄 Zmenené

- Shoutouty a uvítania: minimálny počet divákov raidu, cooldown na raidera a stíšenie individuálnych uvítaní po raide.

## Patch notes 1.2.0

Len nové a zmenené v tejto verzii:

### ✨ Pridané

- Nová kategória Nastavenia: jazyk, téma vzhľadu, nastavenia aplikácie, ovládanie z mobilu a heslo dashboardu sú teraz prehľadne na jednom mieste. V Pripojení platforiem ostalo len pripojenie Kicku, Twitchu, YouTube a tunela.
- Dva nové jazyky: čeština a nemčina pre dashboard aj správy bota do chatu, popri slovenčine a angličtine.
- Štyri nové témy vzhľadu: Modrý oceán, Lesná zelená, Západ slnka a Retro béžová.

### 🛠️ Opravené

- Prepínanie jazyka: angličtina sa už naozaj prepne. Slovník prekladov chýbal v zabalenej appke, takže prepnutie do angličtiny nič nespravilo.

## Patch notes 1.1.3

Len nové a zmenené v tejto verzii:

### 🛠️ Opravené

- Aktualizácia appky: appka si už neponúka vlastnú verziu ako aktualizáciu donekonečna. Prechodové vydania 1.1.0 až 1.1.2 sa správne porovnávajú so sémantickými verziami a od tejto verzie idú aktualizácie normálne.

## Patch notes 1.1.2

Len nové a zmenené v tejto verzii:

### 🛠️ Opravené

- Štart appky na Windowse: okno appky teraz beží oddelene od bota, takže ak sa okno nepodarí otvoriť, dashboard sa otvorí v prehliadači a bot zostáva bežať.

## Patch notes 1.1.1

Len nové a zmenené v tejto verzii:

### 🛠️ Opravené

- Aktualizácia appky: pomocný skript teraz počká, kým sa stará appka úplne vypne, až potom nahradí súbor a novú verziu sám znova spustí.
- Štart appky na Windowse: ak sa natívne okno zavrie hneď po štarte, dashboard sa otvorí v prehliadači a bot zostáva bežať, namiesto tichého vypnutia. Chyby pri štarte sa zapisujú do logu.

## Patch notes 1.1.0

Len nové a zmenené v tejto verzii:

### ✨ Pridané

- Nastavenia aplikácie v Setupe: upozornenia na aktualizáciu zapnúť/vypnúť, pri zavretí okna (X) nechať appku bežať na pozadí v tray a autostart po prihlásení do Windows a tlačidlo Skontrolovať aktualizácie na manuálnu kontrolu.
- Témy vzhľadu dashboardu: Moderný tmavý, Gaming neón, Čistý minimalistický a Stream kokpit. Prepneš ich v hlavičke alebo v Setupe a voľba sa pamätá aj po aktualizácii.
- Prepínanie jazyka slovenčina/angličtina: appka aj správy bota, prepínač v dashboarde a v Setupe.
- Discord modul: vlastný Discord bot v appke (uvítanie členov, live oznámenia, !ping a vlastné príkazy), sprievodca v kategórii Discord. Predvolene je vypnutý.
- Zvukové alerty za body: !zvuk <meno> a zoznam !zvuky, OBS widget /sound-alerts, vstavané aj vlastné zvuky z priečinka sounds.
- Príkaz !clip: na Twitchi vytvorí klip cez API a pošle odkaz do chatu (po aktualizácii treba v Setupe znova Pripojiť Twitch); na Kicku a YouTube bot zrozumiteľne povie, že clip API pre botov nemajú.
- Cieľ followerov: OBS widget /follower-goal s progresom, počet z API platformy alebo ručne z dashboardu.
- Automatický shoutout pri followe s odkazom na kanál a ochranou proti spamu.
- Loyalty úrovne: body za aktivitu v chate, príkaz !uroven a prehľad najvernejších divákov v dashboarde.
- Okno „Čo je nové“ po aktualizácii: po prvom spustení novej verzie ukáže, čo bolo pridané, opravené, zmenené alebo odstránené. Neskôr ho otvoríš v Prehľade v karte Novinky.
- YouTube: nový člen a Super Chat sa ohlásia v chate.

### 🛠️ Opravené

- Moderovanie: timeout už posiela správne ID používateľa na všetkých platformách.
- YouTube live chat: bot ignoruje vlastné správy a históriu chatu po pripojení, príkazy sa nevykonajú spätne.

### 🔄 Zmenené

- Nové číslovanie verzií: táto verzia je 1.1.0, predchádzajúca vydaná appka je 1.0.0.
- Ikona appky je naše N1GHT logo.
- YouTube: podrobný Google Cloud sprievodca priamo v Setupe.
- Moderovanie: v dashboarde sa dajú nastaviť povolené domény, CAPS a spam prahy, výnimka pre subov/členov a varovná správa.
