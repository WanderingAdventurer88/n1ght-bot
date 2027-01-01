"""English translations for the dashboard UI (static/index.html).

Key = Slovak source text (or a template with {placeholders}),
value = English translation. Sentence fragments split by inline
tags (<b>, <code>, ...) are translated so the reassembled sentence
reads correctly; the frontend preserves surrounding whitespace.
"""

TRANSLATIONS: dict[str, str] = {
    '!body': '!body',
    '!clip': '!clip',
    '!clip zapnutý': '!clip enabled',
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
    "${escHtml(h.time)} · ${escHtml(h.prize)} · 🏆 @${escHtml(h.winner)} (${escHtml(h.platform)})${h.redraw?' · prelosované':''}": "${escHtml(h.time)} · ${escHtml(h.prize)} · 🏆 @${escHtml(h.winner)} (${escHtml(h.platform)})${h.redraw?' · redrawn':''}",
    '&arena=night|winter|lava': '&arena=night|winter|lava',
    '&sound=1': '&sound=1',
    '(520×140).': '(520×140).',
    '(General Information) a': '(General Information) and',
    '(Setup sa uloží sám), v Kick Developer aplikácii zapni webhooky a nastav webhook URL na': '(Setup saves itself), in your Kick Developer app enable webhooks and set the webhook URL to',
    '(arénu ukážky vieš prepnúť aj parametrom': '(you can also switch the demo arena with the',
    '(bez nich nefunguje uvítanie a príkazy).': "(without them, welcomes and commands won't work).",
    '(cez ngrok doménu, ak ju máš vyplnenú vyššie – adresa sa tu sama prepíše). 6. Client ID a Client Secret vlož do polí vyššie, ulož a klikni Pripojiť YouTube. Bot potom sám nájde live chat tvojho vysielania; príkazy fungujú, keď stream beží. Poznámka: YouTube API má dennú kvótu, pri veľmi dlhých streamoch môže chat ku koncu dňa prestať odpovedať – v Logoch to uvidíš.': "(via your ngrok domain if you filled it in above – the address here will update itself). 6. Enter the Client ID and Client Secret in the fields above, save, and click Connect YouTube. The bot will then find your stream's live chat by itself; commands work while the stream is running. Note: the YouTube API has a daily quota, so on very long streams chat may stop responding towards the end of the day – you'll see it in the Logs.",
    '(follower sa z chatu overiť nedá, platformy to neposielajú)': "(followers can't be verified from chat, the platforms don't send that)",
    '(nové oprávnenie clips:edit) a kanál musí byť live.': '(new clips:edit permission) and the channel must be live.',
    '(otázka o body, prvý správny v chate vyhráva, cooldown 5 minút, moderátor hneď),': '(a question for points, first correct answer in chat wins, 5-minute cooldown, moderators can start it right away),',
    '(pozadie je priehľadné). Zmeny sa vo widgete prejavia samy do pár sekúnd.': '(transparent background). Changes show up in the widget by themselves within a few seconds.',
    '(pozadie je priehľadné, mimo bitky je widget neviditeľný). Ukážka bez giveaway:': '(transparent background, the widget is invisible outside the battle). Demo without a giveaway:',
    '(pozadie priehľadné). Počet sa berie z API platformy, kde to ide (Twitch/Kick/YouTube), inak z ručného počtu nižšie.': '(transparent background). The count comes from the platform API where possible (Twitch/Kick/YouTube), otherwise from the manual count below.',
    '(pozadie priehľadné). Vstavané zvuky: fanfara, bubon, zvon, minca, laser, potlesk. Vlastné zvuky: vlož .mp3/.wav/.ogg do priečinka': '(transparent background). Built-in sounds: fanfara, bubon, zvon, minca, laser, potlesk. Custom sounds: put .mp3/.wav/.ogg files into the',
    '(prepínač nižšie) a URL sa nezmení – klikať už netreba. Ak ngrok polia necháš prázdne, použije sa cloudflared quick tunnel, ale jeho URL sa po každom spustení mení a v Kicku ju treba aktualizovať. Nakoniec skontroluj, že v kategórii': "(toggle below) and the URL won't change – no more clicking needed. If you leave the ngrok fields empty, a cloudflared quick tunnel is used instead, but its URL changes on every start and has to be updated in Kick. Finally, check that under",
    '(prihlasovanie minútu, jeden vstup na meno, víťaz berie bank). Zoznam príkazov pre divákov:': '(entries open for a minute, one entry per name, winner takes the pot). Command list for viewers:',
    '(prijatie !prijat, odmietnutie !odmietnut, výzva vyprší po minúte a stávka sa vráti),': '(accept with !prijat, decline with !odmietnut, the challenge expires after a minute and the bet is refunded),',
    '(sekcia Platformy) je': '(Platforms section)',
    '), klikni Importovať, appku zavri a znova otvor. Potom môžeš starý priečinok vymazať.': '), click Import, close the app and reopen it. Then you can delete the old folder.',
    '). Výherca sa losuje vopred podľa šancí, animácia je len vizualizácia – posledný zostávajúci bojovník je vylosovaný výherca a do chatu sa oznámi až po skončení animácie.': '). The winner is drawn in advance based on the chances; the animation is just a visualization – the last fighter standing is the drawn winner, announced in chat only after the animation ends.',
    '+ Pridať príkaz': '+ Add command',
    '+ Pridať časovač': '+ Add timer',
    '+ tvoje vlastné príkazy zo stream bota).': '+ your own custom commands from the stream bot).',
    ', ceny ukáže': ', prices are shown by',
    ', inak bot jej príkazy a udalosti ignoruje (aj keď je pripojená v kategórii 🔌 Setup). Po zmene klikni': ", otherwise the bot ignores its commands and events (even if it's connected under 🔌 Setup). After changing it, click",
    ', klikni': ', click',
    ', nad ending scénu (pozadie je priehľadné, mimo prehrávania je widget neviditeľný). Ukážka:': ', above your ending scene (transparent background, the widget is invisible when not playing). Demo:',
    ', pomenuj ju napr. N1GHT Bot.': ', name it e.g. N1GHT Bot.',
    ', strhnú sa mu body a zvuk zaznie v OBS widgete. Pridaj Browser Source': ', points are deducted and the sound plays in the OBS widget. Add a Browser Source',
    ', ulož.': ', and save.',
    ', veľkosť': ', size',
    ', vyber kanály a klikni': ', pick the channels and click',
    ', vyber svoj server a potvrď oprávnenia.': ', pick your server and confirm the permissions.',
    ', zostatok a úroveň ukáže aj': ', balance and level are also shown by',
    ', zvuk parametrom': ', sound with the',
    '.': '.',
    '. 3.': '. 3.',
    '. 4.': '. 4.',
    '. 5. Do': '. 5. In',
    '. Botovi daj v kanáli moderátora.': '. Give the bot moderator in your channel.',
    '. Potom sa tunel po každom štarte bota spustí': '. After that, on every bot start the tunnel starts',
    '. Pridaj Browser Source': '. Add a Browser Source',
    '. Pripojenie platformy v kategórii 🔌 Setup ju zapne automaticky.': '. Connecting a platform under 🔌 Setup enables it automatically.',
    '. Shoutout bot pošle hneď sám, výber hry a vlastný príkaz sa zaznamenajú nižšie, aby si ich vybavil.': '. The bot sends the shoutout right away by itself; game picks and custom commands are recorded below for you to handle.',
    '.env': '.env',
    '.panel{display:grid}aside .tab{display:none}': '.panel{display:grid}aside .tab{display:none}',
    '0 mien': '0 names',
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
    'Akcia': 'Action',
    'Ako to funguje na platformách:': 'How it works on each platform:',
    'Aktivita sa počíta za posledných (minút)': 'Activity counts over the last (minutes)',
    'Aktualizovať': 'Update',
    'Aktualizácia zlyhala, stará verzia beží ďalej.': 'Update failed, the old version keeps running.',
    'Aktualizácie: appka po štarte sama skontroluje GitHub a ak je novšia verzia, hore vyskočí banner s tlačidlom Aktualizovať. Nastavenia a body ostanú zachované. Keď appka beží v tray, otvoríš ju kliknutím na ikonu N1GHT pri hodinách, tam ju vieš aj ukončiť.': 'Updates: after starting, the app checks GitHub by itself and if a newer version exists, a banner with an Update button appears at the top. Settings and points are kept. When the app runs in the tray, open it by clicking the N1GHT icon by the clock, where you can also quit it.',
    'Aktívni diváci v chate dostávajú pravidelne body navyše (platformy zoznam divákov botovi nedávajú, preto sa počíta aktivita v chate). Úroveň si divák pozrie cez': "Active viewers in chat regularly earn extra points (platforms don't give the bot a viewer list, so chat activity is what counts). Viewers check their level with",
    'Aplikácia: dev.twitch.tv/console (bot účet). Twitch vyžaduje HTTPS, preto Redirect URI nastav presne na': 'App: dev.twitch.tv/console (bot account). Twitch requires HTTPS, so set the Redirect URI to exactly',
    'Aplikácia: kick.com → Settings → Developer. Redirect URI nastav presne na': 'App: kick.com → Settings → Developer. Set the Redirect URI to exactly',
    'Appka má všetky funkcie, staré aj nové. Tvoje osobné pripojenia (Kick/Twitch, heslo, ngrok doména) a body sú ale len v starom priečinku bota. Sem vlož cestu k starému priečinku (napr.': 'The app has all features, old and new. But your personal connections (Kick/Twitch, password, ngrok domain) and points only exist in the old bot folder. Enter the path to the old folder here (e.g.',
    'Authorized redirect URIs': 'Authorized redirect URIs',
    'BOT': 'BOT',
    'Battle animácia pre OBS:': 'Battle animation for OBS:',
    'Beží len keď beží táto appka na PC': 'Only runs while this app runs on your PC',
    'Blokovať CAPS': 'Block CAPS',
    'Blokovať cudzie linky': 'Block external links',
    'Blokovať spam (opakované správy)': 'Block spam (repeated messages)',
    'Body za interval': 'Points per interval',
    'Bot': 'Bot',
    'Brať počet z API platformy (keď sa dá)': 'Take the count from the platform API (when possible)',
    'C:\\Users\\tvoje-meno\\Desktop\\N1GHT Bot\\n1ght-stream-bot': 'C:\\Users\\your-name\\Desktop\\N1GHT Bot\\n1ght-stream-bot',
    'CAPS: min. dĺžka správy': 'CAPS: min. message length',
    'CAPS: podiel veľkých písmen (0–1)': 'CAPS: share of uppercase letters (0–1)',
    'Cena': 'Prize',
    'Cena zvuku (body)': 'Sound price (points)',
    'Cena: shoutout': 'Price: shoutout',
    'Cena: vlastny-prikaz': 'Price: vlastny-prikaz',
    'Cena: vyber-hry': 'Price: vyber-hry',
    'Cesta k priečinku widgetu (prázdne = nájsť automaticky vedľa priečinka bota)': 'Path to the widget folder (empty = find automatically next to the bot folder)',
    'Cesta k starému priečinku bota': 'Path to the old bot folder',
    'Choď na': 'Go to',
    'Cieľ': 'Goal',
    'Cieľ followerov': 'Follower goal',
    'Cooldown (s)': 'Cooldown (s)',
    'Cooldown medzi shoutoutmi (s)': 'Cooldown between shoutouts (s)',
    'Cooldown medzi uvítaniami (sekundy)': 'Cooldown between welcomes (seconds)',
    'Cooldown medzi zvukmi (s)': 'Cooldown between sounds (s)',
    'Cooldown na diváka (s)': 'Per-viewer cooldown (s)',
    'Cooldown na toho istého človeka (s)': 'Cooldown for the same person (s)',
    'Credentials → Create credentials → OAuth client ID': 'Credentials → Create credentials → OAuth client ID',
    'Dashboard vieš ovládať aj z telefónu cez tunelovú adresu. Na počítači heslo netreba,': 'You can also control the dashboard from your phone via the tunnel address. No password is needed on this computer,',
    'Detail (voliteľné)': 'Detail (optional)',
    'Discord': 'Discord',
    'Discord Application ID': 'Discord Application ID',
    'Discord bot token': 'Discord bot token',
    'Discord modul zapnutý': 'Discord module enabled',
    'Diváci kupujú cez': 'Viewers buy with',
    'Divák napíše': 'A viewer types',
    'Dostupné zvuky:': 'Available sounds:',
    'Filmové titulky na záver streamu – bot si počas streamu zaznamenáva follow/sub/gift z Kicku a Twitchu a na konci ich prehrá v OBS. Pridaj Browser Source': 'Movie-style credits at the end of the stream – during the stream the bot records follows/subs/gifts from Kick and Twitch and plays them in OBS at the end. Add a Browser Source',
    'Follow': 'Follow',
    'Follow shoutout zapnutý': 'Follow shoutout enabled',
    'Fronta je prázdna.': 'The queue is empty.',
    'Gift sub': 'Gift sub',
    'Giveaway': 'Giveaway',
    'Heslo chráni prístup cez tunel (mobil). Na tomto počítači ho zadávať netreba a súčasné heslo tu pri zmene nevyplňuj – stačí nové. Zmena hesla odhlási všetky prihlásené mobily.': "The password protects access via the tunnel (mobile). You don't need to enter it on this computer, and don't fill in the current password here when changing it – the new one is enough. Changing the password logs out all signed-in phones.",
    'Hlasitosť (0–1)': 'Volume (0–1)',
    'Hry a body': 'Games & points',
    'Hry zapnuté (!kocky, !coinflip, !duel, !kviz, !loteria, !body, !topbody, !obchod)': 'Games enabled (!kocky, !coinflip, !duel, !kviz, !loteria, !body, !topbody, !obchod)',
    'ID kanála z výpisu vyššie': 'Channel ID from the list above',
    'ID roly': 'Role ID',
    'ID roly (Discord: Nastavenia servera → Roly → pravý klik → Kopírovať ID, treba Developer Mode)': 'Role ID (Discord: Server Settings → Roles → right-click → Copy ID, Developer Mode required)',
    'Importovať nastavenia': 'Import settings',
    'Interval (minúty)': 'Interval (minutes)',
    'Interval prepínania (sekundy)': 'Switch interval (seconds)',
    'KICKs': 'KICKs',
    'Kanál oznámení (ID)': 'Announcements channel (ID)',
    'Kanál oznámení nastavený, nezabudni Uložiť nastavenia.': "Announcements channel set, don't forget to Save settings.",
    'Kanál uvítania (ID)': 'Welcome channel (ID)',
    'Kanál uvítania nastavený, nezabudni Uložiť nastavenia.': "Welcome channel set, don't forget to Save settings.",
    'Každý': 'Everyone',
    'Keď divák prvýkrát napíše do chatu (Kick, Twitch aj YouTube), bot ho raz privíta @menom. Uvítaní si pamätá aj po reštarte, moderátori a ty sa nevítajú. Cooldown chráni chat pred spamom, keď raid prinesie veľa nových ľudí naraz.': 'When a viewer writes in chat for the first time (Kick, Twitch and YouTube), the bot welcomes them once with an @mention. It remembers welcomed viewers even after a restart; moderators and you are not welcomed. The cooldown protects chat from spam when a raid brings lots of new people at once.',
    'Keď niekto dá follow (Twitch EventSub, Kick webhook), bot poďakuje v chate a dá odkaz na jeho kanál. Cooldowny chránia chat pred spamom pri follow botting vlne aj opakovanom follow/unfollow.': 'When someone follows (Twitch EventSub, Kick webhook), the bot thanks them in chat and links their channel. Cooldowns protect chat from spam during follow-bot waves and repeated follow/unfollow.',
    'Keď príde raid, bot poďakuje v chate a dá odkaz na kanál raidera. Funguje na Twitchi (EventSub); Kick oficiálny raid webhook neposiela, tam sa raid automaticky zistiť nedá.': "When a raid comes in, the bot thanks them in chat and links the raider's channel. Works on Twitch (EventSub); Kick doesn't send an official raid webhook, so raids can't be detected automatically there.",
    'Kick': 'Kick',
    'Kick / Twitch / YouTube kanálov a zapni platformy, ktoré používaš.': 'Kick / Twitch / YouTube channels and enable the platforms you use.',
    'Kick a YouTube': 'Kick and YouTube',
    'Kick posiela chat a udalosti na verejnú HTTPS adresu, tvoj PC ju sám nemá – preto treba tunel.': "Kick sends chat and events to a public HTTPS address, which your PC doesn't have on its own – that's why a tunnel is needed.",
    'Kick webhooky (príjem správ z Kicku)': 'Kick webhooks (receiving messages from Kick)',
    'Kontrola aktualizácií zlyhala.': 'Update check failed.',
    'Kto môže použiť': 'Who can use it',
    'Kľúčové slovo': 'Keyword',
    'Len moderátori': 'Moderators only',
    'Len pre subov/členov': 'Subs/members only',
    'Live oznámenia zapnuté': 'Live announcements enabled',
    'Logy': 'Logs',
    'Loyalty zapnuté': 'Loyalty enabled',
    'Max. piesní na používateľa': 'Max. songs per user',
    'Max. piesní vo fronte': 'Max. songs in queue',
    'Max. stávka': 'Max. bet',
    'Max. stávka (body)': 'Max. bet (points)',
    'Meno / handle': 'Name / handle',
    'Message Content Intent': 'Message Content Intent',
    'Min. stávka': 'Min. bet',
    'Min. stávka (body)': 'Min. bet (points)',
    'Minihry:': 'Minigames:',
    'Minimálne body (0 = bez podmienky)': 'Minimum points (0 = no requirement)',
    'Moderovanie': 'Moderation',
    'Moderácia zapnutá': 'Moderation enabled',
    'Máš najnovšiu verziu': 'You have the latest version',
    'N1GHT': 'N1GHT',
    'N1GHT Bot je zadarmo pre každého streamera. Tokeny a heslá ostávajú len na tvojom PC v súbore': 'N1GHT Bot is free for every streamer. Tokens and passwords stay only on your PC in the file',
    'Na tej istej stránke zapni': 'On the same page, enable',
    'Najprv v Setupe vyplň Discord Application ID a ulož.': 'First fill in the Discord Application ID in Setup and save.',
    'Najprv vlož cestu k starému priečinku.': 'First enter the path to the old folder.',
    'Najprv vyplň ID kanála oznámení.': 'First fill in the announcements channel ID.',
    'Najvernejší diváci': 'Most loyal viewers',
    'Nastavenie Spotify': 'Spotify settings',
    'Nastaviť / zmeniť heslo': 'Set / change password',
    'Načítavam adresu tunela…': 'Loading tunnel address…',
    'Načítavam servery…': 'Loading servers…',
    'Načítavam…': 'Loading…',
    'Načítať servery a kanály': 'Load servers and channels',
    'Nepodarilo sa uložiť': 'Failed to save',
    'Nepodarilo sa začať pripojenie.': 'Failed to start connecting.',
    'Neskôr': 'Later',
    'New Application': 'New Application',
    'Nižšie klikni': 'Below, click',
    'Nižšie v Setupe vyplň ID zo svojich developer aplikácií a pripoj vlastné účty. Odporúčame samostatný bot účet a dať mu v kanáli moderátora.': 'Below in Setup, fill in the IDs from your developer apps and connect your own accounts. We recommend a separate bot account and giving it moderator in your channel.',
    'Notifikácie': 'Notifications',
    'Nové heslo (aspoň 8 znakov)': 'New password (at least 8 characters)',
    'Nové heslo ešte raz': 'New password again',
    'Now playing pre OBS – Browser Source': 'Now playing for OBS – Browser Source',
    'Nákupy': 'Purchases',
    'Návod krok za krokom:': 'Step-by-step guide:',
    'OAuth consent screen': 'OAuth consent screen',
    'Odhlásiť sa': 'Log out',
    'Odporúčaný ngrok (pevná adresa):': 'Recommended ngrok (fixed address):',
    'Otvoriť widget': 'Open widget',
    'Pingnúť rolu pri live': 'Ping a role when live',
    'Platforma': 'Platform',
    'Platforma musí byť': 'The platform must be',
    'Popisok': 'Label',
    'Posielať aj na Discord (webhook z env)': 'Also send to Discord (webhook from env)',
    'Posielať odkaz na klip aj na Discord webhook (treba zapnúť aj v Notifikáciách)': 'Also send the clip link to the Discord webhook (must also be enabled in Notifications)',
    'Posielať varovnú správu do chatu': 'Send a warning message to chat',
    'Poslať testovaciu správu do kanála oznámení': 'Send a test message to the announcements channel',
    'Posledné:': 'Latest:',
    'Potvrdzovať prihlásenie v chate': 'Confirm entries in chat',
    'Povolené domény (oddeľ čiarkou)': 'Allowed domains (comma-separated)',
    'Pozvať bota na server': 'Invite the bot to your server',
    'Pre Twitch webhooky a mobilné ovládanie si vytvor vlastnú ngrok statickú doménu a vyplň ju v Setupe.': 'For Twitch webhooks and mobile control, create your own ngrok static domain and fill it in in Setup.',
    'Prefix príkazov': 'Command prefix',
    'Prehľad': 'Overview',
    'Prelosovať': 'Redraw',
    'Pridať do titulkov': 'Add to credits',
    'Pridať ručne (donate a pod.) – meno': 'Add manually (donate etc.) – name',
    'Priečinok:': 'Folder:',
    'Pripojiť Kick': 'Connect Kick',
    'Pripojiť Twitch': 'Connect Twitch',
    'Pripojiť YouTube': 'Connect YouTube',
    'Progres bar do OBS. Pridaj Browser Source': 'Progress bar for OBS. Add a Browser Source',
    'Príkazy': 'Commands',
    'Príkazy zapnuté (!ping, !help + vlastné príkazy)': 'Commands enabled (!ping, !help + custom commands)',
    'Príkazy, časované správy a texty si uprav v dashboarde podľa seba. Ak prechádzaš zo starého priečinka bota, použi import nastavení nižšie.': "Adjust commands, timed messages and texts in the dashboard to your liking. If you're moving from the old bot folder, use the settings import below.",
    'Raid shoutout zapnutý': 'Raid shoutout enabled',
    'Reset Token': 'Reset Token',
    'Reset zoznamu': 'Reset list',
    'Reštartujem appku…': 'Restarting the app…',
    'Rovnaká šanca pre všetkých': 'Equal chance for everyone',
    'Rozumiem': 'Got it',
    'Ručný aktuálny počet (záloha)': 'Manual current count (backup)',
    'Server Members Intent': 'Server Members Intent',
    'Servery načítané, vyber kanály tlačidlami.': 'Servers loaded, pick channels with the buttons.',
    'Setup': 'Setup',
    'Setup / Pripojenie': 'Setup / Connection',
    'Skontrolovať aktualizácie': 'Check for updates',
    'Song request': 'Song request',
    'Spam: max. opakovaní': 'Spam: max. repeats',
    'Spam: okno (sekundy)': 'Spam: window (seconds)',
    'Spustiť': 'Start',
    'Spustiť N1GHT Bot automaticky po prihlásení do Windows': 'Start N1GHT Bot automatically after signing in to Windows',
    '⚙️ Nastavenia aplikácie': '⚙️ App settings',
    'Upozornenia na aktualizáciu (banner, keď je novšia verzia)': 'Update notifications (banner when a newer version is available)',
    'Pri zavretí okna (X) nechať appku bežať na pozadí v tray': 'Keep the app running in the tray when closing the window (X)',
    'Nastavenia aplikácie uložené.': 'App settings saved.',
    'Spustiť giveaway': 'Start giveaway',
    'Spustiť tunel': 'Start tunnel',
    'Spustiť tunel automaticky po štarte bota': 'Start the tunnel automatically when the bot starts',
    'Spúšťať Spotify widget spolu s botom': 'Launch the Spotify widget together with the bot',
    'Stav platforiem': 'Platform status',
    'Stav tunela:': 'Tunnel status:',
    'Stav:': 'Status:',
    'Sub': 'Sub',
    'Sub a jeho tier sa pozná z odznaku v chate; pri účastníkovi nižšie vieš tier nastaviť aj ručne (—/T1/T2/T3) a suba prepnúť ⭐. Pri šanciach podľa tieru majú subovia v battle animácii zlaté brnenie a viac životov podľa váhy tieru, pri rovnakej šanci vyzerajú všetci rovnako. Nastavenie šancí sa ukladá a pri ďalšom otvorení dashboardu sa obnoví.': 'A sub and their tier are recognized from their chat badge; for an entrant below you can also set the tier manually (—/T1/T2/T3) and toggle sub status with ⭐. With tier-based chances, subs get golden armor and more health in the battle animation based on the tier weight; with equal chances everyone looks the same. The chance settings are saved and restored the next time you open the dashboard.',
    'Subovia/členovia + moderátori': 'Subs/members + moderators',
    'Súčasné heslo (len pri zmene z mobilu)': 'Current password (only when changing from mobile)',
    'Sťahujem aktualizáciu…': 'Downloading update…',
    'Test user': 'Test user',
    'Text ({channel}, {platform}, {url}, {title})': 'Text ({channel}, {platform}, {url}, {title})',
    'Text ({user} = follower, {url} = odkaz na jeho kanál)': 'Text ({user} = follower, {url} = link to their channel)',
    'Text ({user} = označenie člena)': 'Text ({user} = member mention)',
    'Text shoutoutu ({user} = raider, {viewers} = počet divákov, {url} = odkaz na jeho kanál)': 'Shoutout text ({user} = raider, {viewers} = viewer count, {url} = link to their channel)',
    'Text správy': 'Message text',
    'Text uvítania ({user} = meno diváka)': 'Welcome text ({user} = viewer name)',
    'Tier 1': 'Tier 1',
    'Tier 2': 'Tier 2',
    'Tier 3': 'Tier 3',
    'Timeout (sekundy)': 'Timeout (seconds)',
    'Trvanie prihlasovania (minúty, 0 = bez limitu)': 'Entry duration (minutes, 0 = no limit)',
    'Tu zapni modul, klikni': 'Here, enable the module, click',
    'Twitch': 'Twitch',
    'Twitch:': 'Twitch:',
    'Ukladám Setup a spúšťam tunel…': 'Saving Setup and starting the tunnel…',
    'Ukončiť': 'End',
    'Uložené': 'Saved',
    'Uložené lokálne ✅': 'Saved locally ✅',
    'Uložené ✅': 'Saved ✅',
    'Uložiť Setup': 'Save Setup',
    'Uložiť nastavenia': 'Save settings',
    'Uvítanie zapnuté': 'Welcome enabled',
    'V kategórii': 'Under',
    'Varovná správa ({user} = meno)': 'Warning message ({user} = name)',
    'Vlastný Discord bot pre tvoj server: uvítanie nových členov, live oznámenia pre tvoje Kick/Twitch/YouTube kanály a príkazy (': 'Your own Discord bot for your server: welcoming new members, live announcements for your Kick/Twitch/YouTube channels, and commands (',
    'Vymazať zoznam outro titulkov?': 'Delete the outro credits list?',
    'Vyplň ID zo svojich developer aplikácií, ulož a klikni Pripojiť. Tokeny sa uložia len do súboru': 'Fill in the IDs from your developer apps, save, and click Connect. Tokens are stored only in the file',
    'Váhy tierov suba (× šanca oproti ostatným)': 'Sub tier weights (× chance vs. others)',
    'Výnimka pre subov/členov': 'Exempt subs/members',
    'Vľavo': 'On the left,',
    'Web application': 'Web application',
    'Widget do OBS, ktorý strieda tvoje siete s ikonami a': 'An OBS widget that rotates your socials with icons and',
    'Widget zapnutý': 'Widget enabled',
    'Widgety': 'Widgets',
    'Widgety sa vedia spúšťať': 'Widgets can launch',
    'YouTube': 'YouTube',
    'YouTube (odberatelia)': 'YouTube (subscribers)',
    'YouTube Data API v3': 'YouTube Data API v3',
    'Zakázané slová (oddeľ čiarkou)': 'Banned words (comma-separated)',
    'Zapnuté (!predpoved, !tip, !anketa, !hlas – spúšťa moderátor)': 'Enabled (!predpoved, !tip, !anketa, !hlas – started by a moderator)',
    'Zapnuté (!sr, !fronta, !skip pre moderátorov)': 'Enabled (!sr, !fronta, !skip for moderators)',
    'Zapnúť zvuky (meče, dav, fanfáry)': 'Enable sounds (swords, crowd, fanfares)',
    'Zaregistrovať webhooky': 'Register webhooks',
    'Zastaviť': 'Stop',
    'Zatiaľ nikto.': 'Nobody yet.',
    'Zatiaľ žiadne novinky.': 'No news yet.',
    'Zatiaľ žiadne nákupy.': 'No purchases yet.',
    'Zatiaľ žiadne zaznamenané udalosti.': 'No recorded events yet.',
    'Zatiaľ žiadny víťaz – čaká sa na losovanie.': 'No winner yet – waiting for the draw.',
    'Zavrieť': 'Close',
    'Zvuk battle animácie': 'Battle animation sound',
    'Zvukové alerty zapnuté': 'Sound alerts enabled',
    'a': 'and',
    'a klikni': 'and click',
    'a nič netreba znova nastavovať. Ak widget už beží, bot druhú kópiu nespustí.': "and nothing needs setting up again. If the widget is already running, the bot won't start a second copy.",
    'a pri jeho vypnutí sa ukončia spolu s ním. Každý widget zostáva samostatný vo vlastnom priečinku – funguje aj bez bota cez jeho': 'and shut down together with it when it stops. Each widget stays standalone in its own folder – it also works without the bot via its',
    'a token skopíruj.': 'and copy the token.',
    'beží': 'running',
    'beží (mimo bota)': 'running (outside the bot)',
    'cez oficiálne API, po aktualizácii treba v Setupe znova kliknúť': 'via the official API; after updating, in Setup click',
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
    'https://tvoja-domena/oauth/twitch': 'https://your-domain/oauth/twitch',
    'https://tvoja-domena/webhook/kick': 'https://your-domain/webhook/kick',
    'kick zaškrtnutý': 'kick is checked',
    'kick: zapnutý · pripravený': 'kick: enabled · ready',
    'len raz. Potom klikni': 'just once. Then click',
    'mazanie a dočasný ban v live chate dovoľuje len moderátorovi chatu – ak bot moderátor nie je, správa ostane a v Logoch uvidíš, že zmazanie zlyhalo. Moderátori a majiteľ kanála majú výnimku vždy.': "only allows deleting and temporarily banning in live chat for chat moderators – if the bot isn't a moderator, the message stays and you'll see in the Logs that deleting failed. Moderators and the channel owner are always exempt.",
    'mobilom načítaj QR kód,': 'scan the QR code with your phone,',
    'napr. 10 €': 'e.g. €10',
    'napr. AnonymnyHrdina': 'e.g. AnonymousHero',
    'napr. C:\\Users\\...\\spotify-widget': 'e.g. C:\\Users\\...\\spotify-widget',
    'napr. Steam kľúč / 10 €': 'e.g. Steam key / €10',
    'nastav si heslo (karta 🔐 pod týmto),': 'set your password (the 🔐 card below this one),',
    'nebeží': 'not running',
    'nenájdený': 'not found',
    'nepripojený': 'not connected',
    'ngrok authtoken': 'ngrok authtoken',
    'ngrok statickú doménu': 'ngrok static domain',
    'nižšie. Postup:': 'below. Steps:',
    'oficiálne clip API pre botov nemajú – bot to v chate zrozumiteľne povie a klip sa robí tlačidlom na stránke.': "don't have an official clip API for bots – the bot will say so clearly in chat, and clips are made with the button on the page.",
    'ovládanie pre Kick · Twitch · YouTube': 'controls for Kick · Twitch · YouTube',
    'poďakovanie': 'thank-you',
    'pridaj Browser Source': 'add a Browser Source',
    'prihlasovanie ešte ${Math.ceil(a.seconds_left/60)} min': 'entries open for another ${Math.ceil(a.seconds_left/60)} min',
    'prihlasovanie otvorené': 'entries open',
    'prihlasovanie uzavreté': 'entries closed',
    'prihlás sa a pridaj si stránku na plochu ako appku (Android Chrome: menu ⋮ → Pridať na plochu; iPhone Safari: Zdieľať → Pridať na plochu). Bot aj tunel musia na PC bežať.': 'log in and add the page to your home screen as an app (Android Chrome: menu ⋮ → Add to Home screen; iPhone Safari: Share → Add to Home Screen). The bot and tunnel must be running on your PC.',
    'pripojený': 'connected',
    'rovnaká šanca pre všetkých': 'equal chance for everyone',
    'si nastav vlastný socials handle a v Setupe heslo dashboardu pre mobil.': 'set your own socials handle and, in Setup, the dashboard password for mobile.',
    'sounds': 'sounds',
    'start-windows.bat': 'start-windows.bat',
    'sub': 'sub',
    'subovia majú ${fmtWeight(a.sub_weight)}× väčšiu šancu': 'subs have a ${fmtWeight(a.sub_weight)}× better chance',
    'svojich': 'your',
    'sám': 'by itself',
    'v mobile sa prihlásiš heslom': 'on mobile you log in with the password',
    'vedia správu zmazať aj dať timeout, bot musí byť moderátor kanála.': 'can delete messages and time users out; the bot must be a channel moderator.',
    'vedľa aplikácie a samy sa obnovujú. Nikdy ich neposielaj do chatu.': 'next to the app and refresh themselves. Never send them to chat.',
    'vedľa aplikácie, nikam sa neposielajú.': 'next to the app and are never sent anywhere.',
    'vedľa appky, názov súboru bez prípony je názov zvuku. Zoznam pre divákov:': 'folder next to the app; the file name without extension is the sound name. List for viewers:',
    'vedľa appky.': 'next to the app.',
    'vlož': 'enter',
    'vlož presne': 'enter exactly',
    'vyplň názvy': 'fill in the names of',
    'vytvorí klip a pošle odkaz do chatu.': 'creates a clip and posts the link in chat.',
    'vyššie vyplň': 'above, fill in the',
    'zatiaľ nikto': 'nobody yet',
    'zaškrtnutá': 'checked',
    'zároveň s botom': 'together with the bot',
    'Úrovne (jeden riadok: Názov = body)': 'Levels (one per line: Name = points)',
    'Účastníci (${entrants.length}) – ⭐ prepne suba,': 'Entrants (${entrants.length}) – ⭐ toggles sub status,',
    'Časované správy': 'Timed messages',
    'Šance podľa tieru suba': 'Chances by sub tier',
    'Šance pri losovaní': 'Draw chances',
    'Štartovné body': 'Starting points',
    'šance podľa tieru suba (T1': 'sub tier chances (T1',
    'Žiadna giveaway nebeží.': 'No giveaway is running.',
    'Žiadny server – skontroluj token a či je bot pozvaný na server.': 'No server – check the token and whether the bot is invited to the server.',
    '– bez toho bot príkazy ignoruje (registrácia webhookov ho zapne automaticky). V kategórii 📊 Prehľad (Stav platforiem) musí svietiť': '– without that, the bot ignores commands (registering webhooks enables it automatically). Under 📊 Overview (Platform status) it must show',
    '– keď appku zavrieš, Discord bot bude offline. Token ostáva len lokálne v': '– when you close the app, the Discord bot goes offline. The token stays only locally in',
    '•••••• (prázdne = ponechať)': '•••••• (empty = keep)',
    '…': '…',
    '→': '→',
    '→ External, vyplň názov a svoj e-mail, seba pridaj ako': '→ External, fill in a name and your email, and add yourself as a',
    '→ typ': '→ type',
    '→ vytvor projekt. 2.': '→ create a project. 2.',
    '→ zapni': '→ enable',
    '⏰': '⏰',
    '⏰ Časované správy': '⏰ Timed messages',
    '▶️ Otestovať zvuk fanfara': '▶️ Test the fanfara sound',
    '⚔️': '⚔️',
    '⚔️ Aréna battle animácie': '⚔️ Battle animation arena',
    '⚔️ Battle prelosovať': '⚔️ Redraw battle',
    '⚔️ Spustiť battle animáciu': '⚔️ Start battle animation',
    '⚠️ Heslo ešte nie je nastavené – najprv si ho nastav v karte 🔐 nižšie, inak sa z mobilu neprihlásiš.': "⚠️ No password set yet – set it first in the 🔐 card below, otherwise you won't be able to log in from mobile.",
    '⚡ Rýchle akcie': '⚡ Quick actions',
    '✅ Heslo je nastavené – mobilom načítaj QR kód a prihlás sa.': '✅ Password is set – scan the QR code with your phone and log in.',
    '✕': '✕',
    '❄️ Zimná (sneh)': '❄️ Winter (snow)',
    '⭐ Loyalty úrovne': '⭐ Loyalty levels',
    '🆕 Novinky': "🆕 What's new",
    '🌋 Lávová (žeravé pukliny)': '🌋 Lava (glowing cracks)',
    '🌐 Platformy': '🌐 Platforms',
    '🌙 Nočná (mesiac, fakle)': '🌙 Night (moon, torches)',
    '🎁': '🎁',
    '🎁 Giveaway': '🎁 Giveaway',
    '🎉 Čo je nové': "🎉 What's new",
    '🎉 Čo je nové vo verzii': "🎉 What's new in version",
    '🎬 Clip príkaz': '🎬 Clip command',
    '🎬 Outro titulky': '🎬 Outro credits',
    '🎬 Prehrať outro': '🎬 Play outro',
    '🎮': '🎮',
    '🎮 Hry o body': '🎮 Points games',
    '🎮 Príkazy': '🎮 Commands',
    '🎯 Cieľ followerov': '🎯 Follower goal',
    '🎵': '🎵',
    '🎵 Song request': '🎵 Song request',
    '🎵 Spotify widget': '🎵 Spotify widget',
    '🏆 Losovať výhercu': '🏆 Draw winner',
    '🏆 Panel víťaza': '🏆 Winner panel',
    '🏆 Víťaz giveaway': '🏆 Giveaway winner',
    '🏟️ Gladiátorská (piesok, západ slnka)': '🏟️ Gladiator (sand, sunset)',
    '👋 Prvé spustenie – nastavenie krok za krokom': '👋 First launch – step-by-step setup',
    '👋 Uvítanie nových divákov': '👋 Welcoming new viewers',
    '👋 Uvítanie nových členov': '👋 Welcoming new members',
    '💜 Shoutout pri followe': '💜 Follow shoutout',
    '💬': '💬',
    '💬 Discord modul': '💬 Discord module',
    '💬 Príkazy': '💬 Commands',
    '📊': '📊',
    '📊 Prehľad': '📊 Overview',
    '📊 Stav platforiem': '📊 Platform status',
    '📋': '📋',
    '📋 Logy': '📋 Logs',
    '📜 Zobraziť patch notes': '📜 Show patch notes',
    '📥 Import nastavení zo starého priečinka': '📥 Import settings from the old folder',
    '📱 Mobil / Setup': '📱 Mobile / Setup',
    '📱 Ovládanie z mobilu': '📱 Mobile control',
    '📲 Pridať na plochu ako appku': '📲 Add to home screen as an app',
    '🔄 Dostupná aktualizácia': '🔄 Update available',
    '🔊 Zvukové alerty za body': '🔊 Sound alerts for points',
    '🔌': '🔌',
    '🔌 Setup – pripojenie platforiem': '🔌 Setup – connecting platforms',
    '🔐 Heslo dashboardu (pre mobil)': '🔐 Dashboard password (for mobile)',
    '🔔': '🔔',
    '🔔 Kick notifikácie': '🔔 Kick notifications',
    '🔗 Socials rotátor': '🔗 Socials rotator',
    '🔮 Predpovede a ankety': '🔮 Predictions & polls',
    '🔴 Live oznámenia': '🔴 Live announcements',
    '🖥️ Aplikácia': '🖥️ App',
    '🚨 Shoutout pri raide': '🚨 Raid shoutout',
    '🛒 Obchod za body': '🛒 Points shop',
    '🛡️': '🛡️',
    '🛡️ Moderácia': '🛡️ Moderation',
    '🧩': '🧩',
    '🧩 Widgety': '🧩 Widgets',
    # Dynamic strings from the dashboard <script> (concatenations,
    # status labels, templates) not covered by the extraction.
    'N1GHT Bot – ovládanie': 'N1GHT Bot – controls',
    'ovládanie': 'controls',
    'Kanál': 'Channel',
    'Príkaz (bez !)': 'Command (without !)',
    'Odpoveď': 'Response',
    'Zapnutý': 'Enabled',
    'Zmazať': 'Delete',
    'Názov': 'Name',
    'Správa': 'Message',
    'Text odpovede': 'Response text',
    'novy': 'new',
    'novy-casovac': 'new-timer',
    'Vitaj v N1GHT komunite, @{user}! 🌙': 'Welcome to the N1GHT community, @{user}! 🌙',
    'Vitaj na serveri, {user}! 🌙': 'Welcome to the server, {user}! 🌙',
    'Uložené {time}': 'Saved {time}',
    'zapnutý': 'enabled',
    'vypnutý': 'disabled',
    'pripravený': 'ready',
    'online': 'online',
    'offline': 'offline',
    '⚠️ {platform} je pripojený, ale': '⚠️ {platform} is connected but',
    '– bot jeho príkazy ignoruje. Zaškrtni ho v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '– the bot ignores its commands. Check it under 📊 Overview (Platforms section) and click Save settings.',
    '⚠️ {platform} je pripojený, ale vypnutý – bot jeho príkazy ignoruje. Zaškrtni ho v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '⚠️ {platform} is connected but disabled – the bot ignores its commands. Check it under 📊 Overview (Platforms section) and click Save settings.',
    'Verzia bota:': 'Bot version:',
    'Verzia bota: {version}': 'Bot version: {version}',
    'beží na {url}': 'running at {url}',
    'nebeží – {error}': 'not running – {error}',
    'Fronta: {queue}': 'Queue: {queue}',
    'Zatiaľ žiadne logy.': 'No logs yet.',
    '{price} bodov': '{price} points',
    'bodov': 'points',
    'vybavené': 'done',
    'Označiť ako vybavené': 'Mark as done',
    'Importujem…': 'Importing…',
    'Import zlyhal.': 'Import failed.',
    'Máš najnovšiu verziu {version}.': 'You have the latest version {version}.',
    'Je dostupná nová verzia': 'A new version is available',
    'vyplnené': 'filled in',
    'Kick Client ID': 'Kick Client ID',
    'Kick Client Secret': 'Kick Client Secret',
    'Verejná HTTPS URL pre webhooky (tunel)': 'Public HTTPS URL for webhooks (tunnel)',
    'ngrok statická doména (napr. nieco.ngrok-free.app)': 'ngrok static domain (e.g. something.ngrok-free.app)',
    'Twitch Client ID': 'Twitch Client ID',
    'Twitch Client Secret': 'Twitch Client Secret',
    'Twitch ID tvojho kanála (doplní sa samo)': 'Twitch ID of your channel (filled in automatically)',
    'YouTube (Google) Client ID': 'YouTube (Google) Client ID',
    'YouTube (Google) Client Secret': 'YouTube (Google) Client Secret',
    'Discord webhook URL (clip/oznámenia)': 'Discord webhook URL (clips/announcements)',
    'Discord Application ID (pre invite link)': 'Discord Application ID (for the invite link)',
    'Discord bot token (modul, len lokálne)': 'Discord bot token (module, local only)',
    'Redirect URI nižšie idú cez pevnú verejnú (ngrok) adresu. Pred kliknutím na Pripojiť musí bežať tunel (Spustiť tunel nižšie).': 'The Redirect URIs below go through the fixed public (ngrok) address. The tunnel must be running before you click Connect (Start tunnel below).',
    'Redirect URI nižšie sú lokálne. Pre Twitch (vyžaduje HTTPS) najprv vyššie vyplň ngrok statickú doménu a authtoken, ulož Setup a spusti tunel – adresa sa potom zmení na verejnú.': 'The Redirect URIs below are local. For Twitch (which requires HTTPS), first fill in the ngrok static domain and authtoken above, save Setup, and start the tunnel – the address will then change to the public one.',
    'Priečinok: {path}': 'Folder: {path}',
    '{count} meno': '{count} name',
    '{count} mien': '{count} names',
    'meno': 'name',
    'mien': 'names',
    'Posledné: {items}': 'Latest: {items}',
    'resub': 'resub',
    'kľúčové slovo': 'keyword',
    '· kľúčové slovo': '· keyword',
    'prihlasovanie ešte {minutes} min': 'entries open for another {minutes} min',
    'subovia majú {weight}× väčšiu šancu': 'subs have a {weight}× better chance',
    'šance podľa tieru suba (T1 {tier1}× · T2 {tier2}× · T3 {tier3}×)': 'sub tier chances (T1 {tier1}× · T2 {tier2}× · T3 {tier3}×)',
    'Účastníci ({count}) – ⭐ prepne suba, tier nastavíš výberom —/T1/T2/T3:': 'Entrants ({count}) – ⭐ toggles sub status, set the tier with the —/T1/T2/T3 selector:',
    'tier nastavíš výberom —/T1/T2/T3:': 'set the tier with the —/T1/T2/T3 selector:',
    'Prepnúť suba': 'Toggle sub status',
    'Nastaviť tier účastníka': 'Set entrant tier',
    '— bez tieru': '— no tier',
    'váha': 'weight',
    '· váha': '· weight',
    'cena:': 'prize:',
    '· cena:': '· prize:',
    'Správy víťaza z chatu (najnovšie dole):': "Winner's chat messages (newest at the bottom):",
    'Víťaz zatiaľ do chatu nič nenapísal.': "The winner hasn't written anything in chat yet.",
    'História výhercov:': 'Winner history:',
    'prelosované': 'redrawn',
    '· prelosované': '· redrawn',
    'QR kód na otvorenie dashboardu v mobile': 'QR code to open the dashboard on mobile',
    'Adresa pre mobil:': 'Mobile address:',
    'Adresa pre mobil: {url}': 'Mobile address: {url}',
    '⚠️ Tunelová adresa zatiaľ nie je nastavená – vyššie vyplň ngrok statickú doménu a authtoken, ulož Setup a klikni Spustiť tunel.': "⚠️ The tunnel address isn't set up yet – fill in the ngrok static domain and authtoken above, save Setup, and click Start tunnel.",
    'Dostupné zvuky: {sounds}': 'Available sounds: {sounds}',
    'vlastný súbor': 'custom file',
    ', vlastný súbor': ', custom file',
    '({price} b.)': '({price} pts)',
    '({price} b., vlastný súbor)': '({price} pts, custom file)',
    'použiť pre oznámenia': 'use for announcements',
    'použiť pre uvítanie': 'use for welcome',
    'Verzia {version}': 'Version {version}',
    '📜 Patch notes': '📜 Patch notes',
    '🎉 Čo je nové vo verzii {version}': "🎉 What's new in version {version}",
    'Jazyk': 'Language',
    'Jazyk aplikácie': 'App language',
    'Jazyk dashboardu': 'Dashboard language',
    'Jazyk bota': 'Bot language',
    'Jazyk správ bota': 'Bot message language',
    'Rovnaký ako jazyk appky': 'Same as the app language',
    'Slovenčina': 'Slovenčina',
    'English': 'English',
    '🌐 Jazyk': '🌐 Language',
    'Jazyk aplikácie prepne celý dashboard. Jazyk správ bota určuje, v akom jazyku bot odpovedá v chate; tvoje vlastné texty sa nemenia.': 'The app language switches the whole dashboard. The bot message language sets which language the bot replies in chat; your own texts stay unchanged.',
    'Jazyk správ bota do chatu': 'Bot chat message language',
    'Rovnaký ako jazyk aplikácie': 'Same as the app language',
    'Jazyk / Language': 'Jazyk / Language',
    '🎨 Téma vzhľadu': '🎨 Appearance theme',
    'Téma vzhľadu': 'Appearance theme',
    'Vyber si vzhľad celého dashboardu. Voľba sa uloží a ostane aj po reštarte či aktualizácii.': 'Pick the look of the whole dashboard. Your choice is saved and stays after a restart or update.',
    'Moderný tmavý': 'Modern dark',
    'Gaming neón': 'Gaming neon',
    'Čistý minimalistický': 'Clean minimal',
    'Stream kokpit': 'Stream cockpit',
    'Tmavý dashboard v N1GHT farbách': 'Dark dashboard in N1GHT colours',
    'Tmavomodrý neónový gaming štýl': 'Dark blue neon gaming style',
    'Svetlý a vzdušný dizajn': 'Light and airy design',
    'Gradient sidebar a veľké karty': 'Gradient sidebar and large cards',
    'Aktualizácia appky: pomocný skript teraz počká, kým sa stará appka úplne vypne, až potom nahradí súbor a novú verziu sám znova spustí.': 'App update: the helper script now waits until the old app fully exits, only then replaces the file and relaunches the new version by itself.',
    'Témy vzhľadu dashboardu: Moderný tmavý, Gaming neón, Čistý minimalistický a Stream kokpit. Prepneš ich v hlavičke alebo v Setupe a voľba sa pamätá aj po aktualizácii.': 'Dashboard appearance themes: Modern dark, Gaming neon, Clean minimal and Stream cockpit. Switch them in the header or in Setup; your choice is remembered after updates too.',
    "🌐": "🌐",
    "🎨": "🎨",
}

# 1.3.0: analytika, planovac, zaloha, diagnostika, demo
TRANSLATIONS.update({'Analytika': 'Analytics',
 'Cooldown na toho istého raidera (s)': 'Cooldown for the same raider (s)',
 'Diváci, followeri, najaktívnejší ľudia v chate a najpoužívanejšie príkazy. Dáta sa ukladajú len lokálne na tvojom PC.': 'Viewers, '
                                                                                                                          'followers, '
                                                                                                                          'the '
                                                                                                                          'most '
                                                                                                                          'active '
                                                                                                                          'people '
                                                                                                                          'in '
                                                                                                                          'chat '
                                                                                                                          'and '
                                                                                                                          'the '
                                                                                                                          'most '
                                                                                                                          'used '
                                                                                                                          'commands. '
                                                                                                                          'Data '
                                                                                                                          'is '
                                                                                                                          'stored '
                                                                                                                          'only '
                                                                                                                          'locally '
                                                                                                                          'on '
                                                                                                                          'your '
                                                                                                                          'PC.',
 'Dátum a čas': 'Date and time',
 'Jedným kliknutím si stiahneš zálohu nastavení, bodov a príkazov do jedného súboru. Tokeny a heslá v zálohe nie sú, tie ostávajú len na tvojom PC.': 'Download '
                                                                                                                                                      'a '
                                                                                                                                                      'backup '
                                                                                                                                                      'of '
                                                                                                                                                      'settings, '
                                                                                                                                                      'points '
                                                                                                                                                      'and '
                                                                                                                                                      'commands '
                                                                                                                                                      'into '
                                                                                                                                                      'one '
                                                                                                                                                      'file '
                                                                                                                                                      'with '
                                                                                                                                                      'one '
                                                                                                                                                      'click. '
                                                                                                                                                      'Tokens '
                                                                                                                                                      'and '
                                                                                                                                                      'passwords '
                                                                                                                                                      'are '
                                                                                                                                                      'not '
                                                                                                                                                      'in '
                                                                                                                                                      'the '
                                                                                                                                                      'backup; '
                                                                                                                                                      'they '
                                                                                                                                                      'stay '
                                                                                                                                                      'only '
                                                                                                                                                      'on '
                                                                                                                                                      'your '
                                                                                                                                                      'PC.',
 'Magyar': 'Magyar',
 'Min. počet divákov raidu': 'Min. raid viewers',
 'Naplánuj stream a bot pred ním pošle oznámenie do chatu a do Discord modulu (60 a 15 minút pred začiatkom).': 'Schedule '
                                                                                                                'a '
                                                                                                                'stream '
                                                                                                                'and '
                                                                                                                'the '
                                                                                                                'bot '
                                                                                                                'will '
                                                                                                                'announce '
                                                                                                                'it '
                                                                                                                'in '
                                                                                                                'chat '
                                                                                                                'and '
                                                                                                                'in '
                                                                                                                'the '
                                                                                                                'Discord '
                                                                                                                'module '
                                                                                                                '(60 '
                                                                                                                'and '
                                                                                                                '15 '
                                                                                                                'minutes '
                                                                                                                'before '
                                                                                                                'it '
                                                                                                                'starts).',
 'Názov streamu': 'Stream title',
 'Obdobie (dni)': 'Period (days)',
 'Obnoviť': 'Refresh',
 'Obnoviť zo zálohy (súbor)': 'Restore from backup (file)',
 'Plánovač': 'Scheduler',
 'Polski': 'Polski',
 'Skontroluje Twitch token a povolenie na klipy, ngrok tunel, Spotify widget a Discord modul. Tokeny sa nikdy nezobrazujú.': 'Checks '
                                                                                                                             'the '
                                                                                                                             'Twitch '
                                                                                                                             'token '
                                                                                                                             'and '
                                                                                                                             'clip '
                                                                                                                             'permission, '
                                                                                                                             'the '
                                                                                                                             'ngrok '
                                                                                                                             'tunnel, '
                                                                                                                             'the '
                                                                                                                             'Spotify '
                                                                                                                             'widget '
                                                                                                                             'and '
                                                                                                                             'the '
                                                                                                                             'Discord '
                                                                                                                             'module. '
                                                                                                                             'Tokens '
                                                                                                                             'are '
                                                                                                                             'never '
                                                                                                                             'shown.',
 'Stíšiť uvítania po raide (sekundy, 0 = vypnuté)': 'Quiet welcomes after a raid (seconds, 0 = '
                                                    'off)',
 'Veľké tlačidlá počas streamu: giveaway, anketa a zvuky. PC aj tunel musia bežať.': 'Big buttons '
                                                                                     'during the '
                                                                                     'stream: '
                                                                                     'giveaway, '
                                                                                     'poll and '
                                                                                     'sounds. The '
                                                                                     'PC and '
                                                                                     'tunnel must '
                                                                                     'be running.',
 'Vlastná farba akcentu (podľa tvojho kanála)': 'Custom accent colour (matching your channel)',
 'Vyskúšaj zvukové alerty, follower goal, follow shoutout a loyalty úrovne bez živého streamu. Demo nič neposiela do chatu divákom.': 'Try '
                                                                                                                                      'sound '
                                                                                                                                      'alerts, '
                                                                                                                                      'the '
                                                                                                                                      'follower '
                                                                                                                                      'goal, '
                                                                                                                                      'follow '
                                                                                                                                      'shoutout '
                                                                                                                                      'and '
                                                                                                                                      'loyalty '
                                                                                                                                      'levels '
                                                                                                                                      'without '
                                                                                                                                      'a '
                                                                                                                                      'live '
                                                                                                                                      'stream. '
                                                                                                                                      'The '
                                                                                                                                      'demo '
                                                                                                                                      'sends '
                                                                                                                                      'nothing '
                                                                                                                                      'to '
                                                                                                                                      'viewers '
                                                                                                                                      'in '
                                                                                                                                      'chat.',
 'Zrušiť vlastnú farbu': 'Remove custom colour',
 'napr. GTA RP večer': 'e.g. GTA RP evening',
 '⏹️ Stop giveaway': '⏹️ Stop giveaway',
 '➕ Pridať stream': '➕ Add stream',
 '⬆️ Obnoviť zálohu': '⬆️ Restore backup',
 '⬇️ Stiahnuť zálohu': '⬇️ Download backup',
 '⭐ Test loyalty úrovne': '⭐ Test loyalty level',
 '🎁 Štart giveaway': '🎁 Start giveaway',
 '🎯 Test follower goal': '🎯 Test follower goal',
 '🏆 Losovať': '🏆 Draw winner',
 '💜 Test follow shoutoutu': '💜 Test follow shoutout',
 '💬 Test Discord modulu': '💬 Test Discord module',
 '💾 Záloha a obnova nastavení': '💾 Backup and restore settings',
 '📈': '📈',
 '📈 Analytika streamu': '📈 Stream analytics',
 '📊 Nová anketa': '📊 New poll',
 '📊 Ukončiť anketu': '📊 End poll',
 '📱 Rýchle akcie z mobilu': '📱 Quick actions from your phone',
 '🔊 Fanfára': '🔊 Fanfare',
 '🔊 Test zvuku': '🔊 Test sound',
 '🗓️': '🗓️',
 '🗓️ Plánovač streamov': '🗓️ Stream scheduler',
 '🧪 Testovací režim bez streamu': '🧪 Test mode without a stream',
 '🩺 Diagnostika pripojenia': '🩺 Connection diagnostics',
 '🩺 Skontrolovať pripojenie': '🩺 Check connection',
 'Diagnostika pripojenia v Pripojení platforiem: kontrola Twitch tokenu a povolenia na klipy, ngrok tunela, Spotify widgetu a Discord modulu s presným postupom opravy.': 'Connection '
                                                                                                                                                                          'diagnostics '
                                                                                                                                                                          'in '
                                                                                                                                                                          'Platform '
                                                                                                                                                                          'connections: '
                                                                                                                                                                          'checks '
                                                                                                                                                                          'the '
                                                                                                                                                                          'Twitch '
                                                                                                                                                                          'token '
                                                                                                                                                                          'and '
                                                                                                                                                                          'clip '
                                                                                                                                                                          'permission, '
                                                                                                                                                                          'the '
                                                                                                                                                                          'ngrok '
                                                                                                                                                                          'tunnel, '
                                                                                                                                                                          'the '
                                                                                                                                                                          'Spotify '
                                                                                                                                                                          'widget '
                                                                                                                                                                          'and '
                                                                                                                                                                          'the '
                                                                                                                                                                          'Discord '
                                                                                                                                                                          'module, '
                                                                                                                                                                          'with '
                                                                                                                                                                          'exact '
                                                                                                                                                                          'fix '
                                                                                                                                                                          'steps.',
 'Testovací režim bez streamu: zvukové alerty, follower goal, follow shoutout, loyalty úrovne a Discord modul sa dajú vyskúšať z dashboardu.': 'Test '
                                                                                                                                               'mode '
                                                                                                                                               'without '
                                                                                                                                               'a '
                                                                                                                                               'stream: '
                                                                                                                                               'sound '
                                                                                                                                               'alerts, '
                                                                                                                                               'follower '
                                                                                                                                               'goal, '
                                                                                                                                               'follow '
                                                                                                                                               'shoutout, '
                                                                                                                                               'loyalty '
                                                                                                                                               'levels '
                                                                                                                                               'and '
                                                                                                                                               'the '
                                                                                                                                               'Discord '
                                                                                                                                               'module '
                                                                                                                                               'can '
                                                                                                                                               'be '
                                                                                                                                               'tried '
                                                                                                                                               'from '
                                                                                                                                               'the '
                                                                                                                                               'dashboard.',
 'Záloha a obnova nastavení jedným kliknutím v Nastaveniach (bez tokenov a hesiel).': 'Backup and '
                                                                                      'restore '
                                                                                      'settings '
                                                                                      'with one '
                                                                                      'click in '
                                                                                      'Settings '
                                                                                      '(without '
                                                                                      'tokens and '
                                                                                      'passwords).',
 'Nová kategória Analytika: diváci, followeri, najaktívnejší v chate a najpoužívanejšie príkazy.': 'New '
                                                                                                   'Analytics '
                                                                                                   'category: '
                                                                                                   'viewers, '
                                                                                                   'followers, '
                                                                                                   'the '
                                                                                                   'most '
                                                                                                   'active '
                                                                                                   'people '
                                                                                                   'in '
                                                                                                   'chat '
                                                                                                   'and '
                                                                                                   'the '
                                                                                                   'most '
                                                                                                   'used '
                                                                                                   'commands.',
 'Dva nové jazyky: poľština a maďarčina pre dashboard aj správy bota do chatu.': 'Two new '
                                                                                 'languages: '
                                                                                 'Polish and '
                                                                                 'Hungarian for '
                                                                                 'the dashboard '
                                                                                 'and the bot chat '
                                                                                 'messages.',
 'Vlastná farba akcentu podľa tvojho kanála v Nastaveniach, popri ôsmich témach vzhľadu.': 'Custom '
                                                                                           'accent '
                                                                                           'colour '
                                                                                           'matching '
                                                                                           'your '
                                                                                           'channel '
                                                                                           'in '
                                                                                           'Settings, '
                                                                                           'alongside '
                                                                                           'the '
                                                                                           'eight '
                                                                                           'appearance '
                                                                                           'themes.',
 'Mobilné rýchle akcie v Prehľade: giveaway, anketa a zvuky veľkými tlačidlami.': 'Mobile quick '
                                                                                  'actions in the '
                                                                                  'Overview: '
                                                                                  'giveaway, poll '
                                                                                  'and sounds with '
                                                                                  'big buttons.',
 'Plánovač streamov: oznámenia pred streamom do chatu a Discord modulu.': 'Stream scheduler: '
                                                                          'announcements before '
                                                                          'the stream to chat and '
                                                                          'the Discord module.',
 'Automatické obnovenie Twitch a Kick tokenov s jasným upozornením v dashboarde, keď obnova zlyhá a treba sa pripojiť znova.': 'Automatic '
                                                                                                                               'Twitch '
                                                                                                                               'and '
                                                                                                                               'Kick '
                                                                                                                               'token '
                                                                                                                               'renewal '
                                                                                                                               'with '
                                                                                                                               'a '
                                                                                                                               'clear '
                                                                                                                               'dashboard '
                                                                                                                               'warning '
                                                                                                                               'when '
                                                                                                                               'renewal '
                                                                                                                               'fails '
                                                                                                                               'and '
                                                                                                                               'you '
                                                                                                                               'need '
                                                                                                                               'to '
                                                                                                                               'reconnect.',
 'Spotify widget sa nájde aj vo vnorenom priečinku, server.py už nemusí byť priamo v nastavenej ceste.': 'The '
                                                                                                         'Spotify '
                                                                                                         'widget '
                                                                                                         'is '
                                                                                                         'now '
                                                                                                         'found '
                                                                                                         'in '
                                                                                                         'a '
                                                                                                         'nested '
                                                                                                         'folder '
                                                                                                         'too; '
                                                                                                         'server.py '
                                                                                                         'no '
                                                                                                         'longer '
                                                                                                         'has '
                                                                                                         'to '
                                                                                                         'be '
                                                                                                         'directly '
                                                                                                         'in '
                                                                                                         'the '
                                                                                                         'configured '
                                                                                                         'path.',
 'Shoutouty a uvítania: minimálny počet divákov raidu, cooldown na raidera a stíšenie individuálnych uvítaní po raide.': 'Shoutouts '
                                                                                                                         'and '
                                                                                                                         'welcomes: '
                                                                                                                         'minimum '
                                                                                                                         'raid '
                                                                                                                         'viewers, '
                                                                                                                         'a '
                                                                                                                         'raider '
                                                                                                                         'cooldown '
                                                                                                                         'and '
                                                                                                                         'quieting '
                                                                                                                         'individual '
                                                                                                                         'welcomes '
                                                                                                                         'after '
                                                                                                                         'a '
                                                                                                                         'raid.'})

# 1.3.0 rozlozenie
TRANSLATIONS.update({'🧭 Rozloženie aplikácie': '🧭 App layout',
 'Vyber si vzhľad a rozloženie dashboardu. Téma a farby sa nastavujú nezávisle nižšie, takže každé rozloženie funguje s každou témou vrátane svetlých.': 'Choose '
                                                                                                                                                         'the '
                                                                                                                                                         'dashboard '
                                                                                                                                                         'look '
                                                                                                                                                         'and '
                                                                                                                                                         'layout. '
                                                                                                                                                         'Theme '
                                                                                                                                                         'and '
                                                                                                                                                         'colours '
                                                                                                                                                         'are '
                                                                                                                                                         'set '
                                                                                                                                                         'independently '
                                                                                                                                                         'below, '
                                                                                                                                                         'so '
                                                                                                                                                         'every '
                                                                                                                                                         'layout '
                                                                                                                                                         'works '
                                                                                                                                                         'with '
                                                                                                                                                         'every '
                                                                                                                                                         'theme '
                                                                                                                                                         'including '
                                                                                                                                                         'light '
                                                                                                                                                         'ones.',
 'Moderný sidebar': 'Modern sidebar',
 'Bočné menu a karty ako v návrhu 1': 'Side menu and cards as in design 1',
 'Stream kokpit': 'Stream cockpit',
 'Horné menu a veľké tlačidlá ako v návrhu 2': 'Top menu and big buttons as in design 2',
 'Minimalistický': 'Minimalist',
 'Čisté horné menu a vzdušné karty ako v návrhu 3': 'Clean top menu and airy cards as in design 3',
 'Gaming widgety': 'Gaming widgets',
 'Úzky ikonový pás a widget karty ako v návrhu 4': 'Narrow icon rail and widget cards as in design '
                                                   '4',
 'Štyri rozloženia aplikácie v Nastaveniach: Moderný sidebar, Stream kokpit, Minimalistický a Gaming widgety. Rozloženie sa kombinuje s každou témou a farbami vrátane svetlých.': 'Four '
                                                                                                                                                                                   'app '
                                                                                                                                                                                   'layouts '
                                                                                                                                                                                   'in '
                                                                                                                                                                                   'Settings: '
                                                                                                                                                                                   'Modern '
                                                                                                                                                                                   'sidebar, '
                                                                                                                                                                                   'Stream '
                                                                                                                                                                                   'cockpit, '
                                                                                                                                                                                   'Minimalist '
                                                                                                                                                                                   'and '
                                                                                                                                                                                   'Gaming '
                                                                                                                                                                                   'widgets. '
                                                                                                                                                                                   'Layout '
                                                                                                                                                                                   'combines '
                                                                                                                                                                                   'with '
                                                                                                                                                                                   'every '
                                                                                                                                                                                   'theme '
                                                                                                                                                                                   'and '
                                                                                                                                                                                   'colours '
                                                                                                                                                                                   'including '
                                                                                                                                                                                   'light '
                                                                                                                                                                                   'ones.'})
TRANSLATIONS.update({'Naše N1GHT logo v hlavičke, bočnom paneli, prihlasovacej stránke a ikonách aplikácie vo všetkých rozloženiach a témach.': 'Our '
                                                                                                                            'N1GHT '
                                                                                                                            'logo '
                                                                                                                            'in '
                                                                                                                            'the '
                                                                                                                            'header, '
                                                                                                                            'sidebar, '
                                                                                                                            'login '
                                                                                                                            'page '
                                                                                                                            'and '
                                                                                                                            'app '
                                                                                                                            'icons '
                                                                                                                            'in '
                                                                                                                            'every '
                                                                                                                            'layout '
                                                                                                                            'and '
                                                                                                                            'theme.'})
TRANSLATIONS.update({'N1GHT Bot': 'N1GHT Bot', 'N1GHT logo': 'N1GHT logo'})
