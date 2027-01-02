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

# 1.4.0: kompaktne rozlozenie, pozadie, skratky, Windows
# notifikacie, chat, auto zaloha, nove temy, test stream, sumar
TRANSLATIONS.update({
 'Adresa obrázka (https, bez otáznika)': 'Image URL (https, no question mark)',
 'Alebo nahraj obrázok z počítača (PNG, JPG, WebP, GIF, max 5 MB)': 'Or upload an image from your computer (PNG, JPG, WebP, GIF, max 5 MB)',
 'Alt + A': 'Alt + A',
 'Alt + C': 'Alt + C',
 'Alt + D': 'Alt + D',
 'Alt + E': 'Alt + E',
 'Alt + F': 'Alt + F',
 'Alt + G': 'Alt + G',
 'Alt + L': 'Alt + L',
 'Alt + O': 'Alt + O',
 'Alt + P': 'Alt + P',
 'Alt + S': 'Alt + S',
 'Appka sama raz za týždeň uloží zálohu nastavení do priečinka backups vedľa appky. Tokeny ani heslá v zálohe nie sú. Staré automatické zálohy sa samy mažú podľa počtu nižšie.': 'Once a week the app saves a settings backup into the backups folder next to the app. The backup contains no tokens or passwords. Old automatic backups are deleted based on the count below.',
 'Automaticky obnovovať chat': 'Automatically refresh chat',
 'Automatická týždenná záloha zapnutá': 'Automatic weekly backup on',
 'Chat': 'Chat',
 'Druh pozadia': 'Background type',
 'Druhá farba gradientu': 'Second gradient colour',
 'Fialová': 'Purple',
 'Kompaktné': 'Compact',
 'Koľko automatických záloh si nechať': 'How many automatic backups to keep',
 'Len Kick': 'Kick only',
 'Len Twitch': 'Twitch only',
 'Losovať giveaway': 'Draw giveaway',
 'Malé karty a úzke menu pre malý monitor': 'Small cards and a narrow menu for a small monitor',
 'Nastav si vlastný gradient alebo obrázok ako pozadie celého dashboardu. Obrázok môžeš nahrať z počítača (uloží sa vedľa appky) alebo vložiť https adresu obrázka bez tokenu, teda bez otáznika v adrese.': 'Set your own gradient or image as the background of the whole dashboard. Upload an image from your computer (saved next to the app) or paste an https image URL without a token, meaning no question mark in the address.',
 'Notifikácia pri followe': 'Notification on follow',
 'Notifikácia pri raide': 'Notification on raid',
 'Notifikácia pri sube': 'Notification on sub',
 'Nová anketa': 'New poll',
 'Obdobie': 'Period',
 'Otvoriť Logy': 'Open Logs',
 'Otvoriť Prehľad': 'Open Overview',
 'Otvoriť prehľad chatu': 'Open chat overview',
 'Posledných 30 dní': 'Last 30 days',
 'Posledných 7 dní': 'Last 7 days',
 'Posledných 90 dní': 'Last 90 days',
 'Pozadie témy (bez vlastného)': 'Theme background (no custom)',
 'Prehľad tvojich streamov, followerov, chatu, bodov a giveaway z dát, ktoré má appka uložené lokálne na tvojom PC.': 'An overview of your streams, followers, chat, points and giveaways from data the app stores locally on your PC.',
 'Pri followe, sube a raide sa ti na Windowse ukáže toast notifikácia v rohu obrazovky, aj keď máš appku minimalizovanú. Mimo Windowsu sa notifikácia zapíše len do logu.': 'On follow, sub and raid, Windows shows a toast notification in the corner of the screen, even when the app is minimised. Outside Windows the notification is only written to the log.',
 'Prvá farba gradientu': 'First gradient colour',
 'Rýchle akcie počas streamu bez klikania. Skratky fungujú v okne appky a neblokujú písanie do polí, pri písaní textu sa nespustia.': 'Quick actions during the stream without clicking. Shortcuts work in the app window and do not block typing in fields; they do not trigger while you type text.',
 'Správy z oboch platforiem na jednom mieste, každá označená platformou. Je to len prehľad na čítanie, z appky sa do chatu nič neposiela. Správy sa držia len v pamäti appky, po reštarte sa prehľad plní znova.': 'Messages from both platforms in one place, each labelled with its platform. It is read-only; nothing is sent to chat from the app. Messages are kept only in the app memory; after a restart the overview fills up again.',
 'Stop giveaway': 'Stop giveaway',
 'Tmavofialová téma s ružovým akcentom': 'Dark purple theme with a pink accent',
 'Uhol gradientu (stupne)': 'Gradient angle (degrees)',
 'Ukončiť anketu': 'End poll',
 'Uložiť pozadie': 'Save background',
 'Vlastný gradient': 'Custom gradient',
 'Vlastný obrázok': 'Custom image',
 'Vyskúšaj si všetko bez živého streamu: simulovaný follow, sub, raid, chat, giveaway, anketu aj zvuk. Všetko je jasne označené ako TEST a nič sa neposiela do reálneho chatu, body ani história giveaway sa nemenia.': 'Try everything without a live stream: simulated follow, sub, raid, chat, giveaway, poll and sound. Everything is clearly marked as TEST and nothing is sent to the real chat; points and giveaway history do not change.',
 'Všetko': 'All',
 'Windows notifikácie zapnuté': 'Windows notifications on',
 'Zatiaľ žiadne správy. Keď niekto napíše do chatu na Kicku alebo Twitchi, správa sa ukáže tu.': 'No messages yet. When someone writes in the Kick or Twitch chat, the message will appear here.',
 'Zrušiť vlastné pozadie': 'Remove custom background',
 'Zvuk fanfára': 'Fanfare sound',
 'Zvuk potlesk': 'Applause sound',
 'https://priklad.sk/obrazok.jpg': 'https://example.com/image.jpg',
 'Červená N1GHT': 'N1GHT Red',
 'Čierno-červená téma v N1GHT farbách': 'Black and red theme in N1GHT colours',
 'Ďalšie testy bez streamu: follower goal, follow shoutout, loyalty úrovne a Discord modul.': 'More tests without a stream: follower goal, follow shoutout, loyalty levels and the Discord module.',
 'Štart giveaway': 'Start giveaway',
 '⌨️ Klávesové skratky': '⌨️ Keyboard shortcuts',
 '▶️ Spustiť celý testovací stream': '▶️ Run the full test stream',
 '🎁 Test giveaway': '🎁 Test giveaway',
 '💜 Test follow': '💜 Test follow',
 '💾 Zálohovať teraz do priečinka backups': '💾 Back up now to the backups folder',
 '📈 Sumár streamov a štatistiky': '📈 Stream summary and statistics',
 '📊 Test anketa': '📊 Test poll',
 '🔄 Obnoviť sumár': '🔄 Refresh summary',
 '🔔 Poslať testovaciu notifikáciu': '🔔 Send a test notification',
 '🔥 Test sub': '🔥 Test sub',
 '🖼️ Vlastné pozadie aplikácie': '🖼️ Custom app background',
 '🗓️ Automatická záloha každý týždeň': '🗓️ Automatic backup every week',
 '🗨️': '🗨️',
 '🗨️ Chat Kick + Twitch v jednom okne': '🗨️ Kick + Twitch chat in one window',
 '🗨️ Test chat': '🗨️ Test chat',
 '🚨 Test raid': '🚨 Test raid',
 '🧪 Testovací stream režim': '🧪 Test stream mode',
 '🧹 Vymazať prehľad': '🧹 Clear overview',
 '🪟 Notifikácie do Windows': '🪟 Windows notifications',
 'Obrázok je príliš veľký (max 5 MB).': 'The image is too large (max 5 MB).',
 'Pozadie sa nepodarilo uložiť.': 'Could not save the background.',
 'Nastavenie sa nepodarilo uložiť.': 'Could not save the setting.',
 'Posielam test…': 'Sending test…',
 'Test notifikácie zlyhal.': 'The notification test failed.',
 'Posledná automatická záloha: {date} · záloh v priečinku backups: {count}': 'Last automatic backup: {date} · backups in the backups folder: {count}',
 'Automatická záloha zatiaľ neprebehla, prvá sa vytvorí pri najbližšej kontrole appky.': "No automatic backup has run yet; the first one will be created at the app's next check.",
 'Zálohujem…': 'Backing up…',
 'Zálohu sa nepodarilo uložiť.': 'Could not save the backup.',
 'Prehľad chatu vymazaný.': 'Chat overview cleared.',
 'Zatiaľ tu nie sú žiadne štatistiky.': 'There are no statistics here yet.',
 'Keď bot zaznamená správy z chatu, followerov, giveaway alebo si naplánuješ stream v Plánovači, sumár sa ukáže tu. Videá z platforiem appka zatiaľ neťahá.': 'When the bot records chat messages, followers or a giveaway, or you schedule a stream in the Planner, the summary will appear here. The app does not fetch platform videos yet.',
 'Správy v chate': 'Chat messages',
 'Unikátni diváci v chate': 'Unique chatters',
 'Followeri spolu': 'Followers total',
 'Nové followy': 'New follows',
 'Nové suby': 'New subs',
 'Raidy': 'Raids',
 'Max. divákov': 'Max viewers',
 'Body v obehu': 'Points in circulation',
 'za {days} dní': 'in {days} days',
 'zmena {delta}': 'change {delta}',
 '{count} divákov s bodmi': '{count} viewers with points',
 'spolu {count}': 'total {count}',
 '💬 Aktivita chatu po dňoch': '💬 Chat activity by day',
 'Správy v chate za jednotlivé dni.': 'Chat messages per day.',
 '💜 Followeri po dňoch': '💜 Followers by day',
 'Zatiaľ žiadne dáta o followeroch.': 'No follower data yet.',
 'Počet followerov podľa denných záznamov.': 'Follower count from daily records.',
 '🎬 Posledné a plánované streamy': '🎬 Recent and planned streams',
 'Stream bez názvu': 'Untitled stream',
 'plánovaný': 'planned',
 'prebehol': 'finished',
 'Zatiaľ tu nie sú žiadne streamy ani videá. Naplánuj si stream v kategórii Plánovač a ukáže sa tu. Videá z platforiem appka zatiaľ neťahá.': 'There are no streams or videos here yet. Schedule a stream in the Planner category and it will appear here. The app does not fetch platform videos yet.',
 '🎁 Posledné giveaway': '🎁 Recent giveaways',
 'vyhral @{user} ({platform}), účastníkov: {count} · {time}': 'won by @{user} ({platform}), entrants: {count} · {time}',
 '⭐ Najviac bodov': '⭐ Most points',
 'Sumár sa nepodarilo načítať.': 'Could not load the summary.',
 '🏆 Losujem giveaway': '🏆 Drawing giveaway',
 '📊 Anketa ukončená': '📊 Poll ended',
 '🗨️ Prehľad chatu': '🗨️ Chat overview',
 'Pozadie aplikácie uložené.': 'App background saved.',
 'Obrázok pozadia musí byť https URL bez tokenu (bez otáznika v adrese) alebo nahraný lokálny súbor.': 'The background image must be an https URL without a token (no question mark in the address) or an uploaded local file.',
 'Obrázok pozadia sa nenašiel.': 'Background image not found.',
 'Obrázok sa nepodarilo prečítať.': 'Could not read the image.',
 'Obrázok je prázdny.': 'The image is empty.',
 'Podporované sú len obrázky PNG, JPG, WebP a GIF.': 'Only PNG, JPG, WebP and GIF images are supported.',
 'Obrázok pozadia uložený.': 'Background image saved.',
 'Nastavenie notifikácií uložené.': 'Notification settings saved.',
 'Testovacia notifikácia zobrazená vo Windowse.': 'Test notification shown in Windows.',
 'Appka nebeží na Windowse, test sa zapísal len do logu. Na Windowse sa ukáže toast notifikácia.': 'The app is not running on Windows, so the test was only written to the log. On Windows a toast notification will appear.',
 'Testovacia notifikácia odoslaná.': 'Test notification sent.',
 'Notifikáciu sa nepodarilo zobraziť: {detail}': 'Could not show the notification: {detail}',
 'Pozor: notifikácie sú v nastaveniach vypnuté.': 'Note: notifications are turned off in the settings.',
 '💜 Nový follow': '💜 New follow',
 '🔥 Nový sub': '🔥 New sub',
 '🚨 Raid': '🚨 Raid',
 '🔔 N1GHT Bot – test': '🔔 N1GHT Bot – test',
 'Testovacia notifikácia z N1GHT Bot appky. Funguje! 🎉': 'Test notification from the N1GHT Bot app. It works! 🎉',
 'Nastavenie automatickej zálohy uložené.': 'Automatic backup settings saved.',
 'Záloha uložená do priečinka backups: {file}': 'Backup saved to the backups folder: {file}',
 'Zálohu sa nepodarilo uložiť: {error}': 'Could not save the backup: {error}',
 '🧪 TESTOVACÍ STREAM: follow, sub, raid, chat, giveaway, anketa aj zvuk prebehli ako simulácia. Nič sa neposlalo do reálneho chatu.': '🧪 TEST STREAM: follow, sub, raid, chat, giveaway, poll and sound ran as a simulation. Nothing was sent to the real chat.',
 'Neznámy test. Vyber follow, sub, raid, chat, giveaway, anketu alebo zvuk.': 'Unknown test. Choose follow, sub, raid, chat, giveaway, poll or sound.',
 '🧪 TEST follow: {text} Nič sa neposlalo do reálneho chatu.': '🧪 TEST follow: {text} Nothing was sent to the real chat.',
 '🧪 TEST sub: {text} Nič sa neposlalo do reálneho chatu.': '🧪 TEST sub: {text} Nothing was sent to the real chat.',
 '🧪 TEST raid: {text} Nič sa neposlalo do reálneho chatu.': '🧪 TEST raid: {text} Nothing was sent to the real chat.',
 '🧪 TEST chat: dve správy (Kick + Twitch) nájdeš v kategórii 🗨️ Chat označené ako TEST. Do reálneho chatu sa nič neposlalo.': '🧪 TEST chat: you will find two messages (Kick + Twitch) in the 🗨️ Chat category marked as TEST. Nothing was sent to the real chat.',
 '🧪 TEST giveaway: {count} testovacích účastníkov, {text} Reálna giveaway, body ani história sa nezmenili.': '🧪 TEST giveaway: {count} test entrants, {text} The real giveaway, points and history did not change.',
 '🧪 TEST anketa: {text} Hlasovali len testovací diváci, do reálneho chatu sa nič neposlalo.': '🧪 TEST poll: {text} Only test viewers voted; nothing was sent to the real chat.',
 '🧪 TEST zvuk: {text} Body sa nikomu nestrhli.': '🧪 TEST sound: {text} No points were deducted from anyone.',
})

# Stav platforiem + YouTube modul (1.4.0)
TRANSLATIONS.update({
 'Kick, Twitch, YouTube, Discord aj tunel na jednom mieste: či sú pripojené, čo nefunguje a čo treba spraviť. Tlačidlom sa dostaneš rovno na pripojenie alebo diagnostiku.': 'Kick, Twitch, YouTube, Discord and the tunnel in one place: whether they are connected, what is not working and what to do. The buttons take you straight to connecting or diagnostics.',
 'Prehľad pripojenia Kick, Twitch, YouTube, Discord a tunela. Pri každom riadku je napísané, čo treba spraviť, a tlačidlá na pripojenie a diagnostiku.': 'Overview of the Kick, Twitch, YouTube, Discord and tunnel connections. Each row says what to do and has connect and diagnostics buttons.',
 '🆕 Čo je nové': '🆕 What is new',
 'História zmien aplikácie. Po aktualizácii sa okno „Čo je nové“ ukáže raz samo, tu si ho vieš otvoriť kedykoľvek aj s celou históriou.': 'App change history. After an update, the “What is new” window shows once by itself; here you can open it any time with the full history.',
 'Español': 'Español',
 'Français': 'Français',
 '▶️': '▶️',
 '▶️ YouTube modul': '▶️ YouTube module',
 'Kontroluje nové komentáre pod tvojimi videami, vie ich moderovať, upozorní na nové komentáre a nové videá. Používa to isté Google pripojenie ako YouTube live chat, token ostáva len lokálne na tvojom PC.': 'Checks new comments under your videos, can moderate them and alerts you about new comments and new videos. It uses the same Google connection as the YouTube live chat; the token stays only on your PC.',
 '🔄 Skontrolovať teraz': '🔄 Check now',
 '🔌 Pripojiť YouTube': '🔌 Connect YouTube',
 'Otvoriť YouTube Studio': 'Open YouTube Studio',
 '⚙️ Nastavenia YouTube modulu': '⚙️ YouTube module settings',
 'YouTube modul zapnutý (pravidelná kontrola komentárov a videí)': 'YouTube module on (regular comment and video checks)',
 'Kontrola každých (minút)': 'Check every (minutes)',
 'Koľko posledných videí sledovať': 'How many recent videos to watch',
 'Upozorniť na nové komentáre (Windows notifikácia a Logy)': 'Alert about new comments (Windows notification and Logs)',
 'Upozorniť na nové videá': 'Alert about new videos',
 '🛡️ Automatické moderovanie spamu': '🛡️ Automatic spam moderation',
 'Keď je zapnuté, komentáre, ktoré YouTube označí ako pravdepodobný spam, alebo ktoré obsahujú tvoje zakázané slová či odkazy, sa samy podržia na kontrolu alebo skryjú. Predvolene je vypnuté, nič sa nemaže samo.': 'When on, comments that YouTube flags as likely spam, or that contain your banned words or links, are held for review or hidden automatically. It is off by default; nothing is deleted automatically.',
 'Automatické moderovanie zapnuté': 'Automatic moderation on',
 'Čo spraviť so spamom': 'What to do with spam',
 'Podržať na kontrolu (odporúčané)': 'Hold for review (recommended)',
 'Skryť z videa': 'Hide from the video',
 'napr. zadarmo, výplata': 'e.g. free money, payout',
 'Komentáre s odkazom považovať za spam': 'Treat comments with a link as spam',
 'Uložiť nastavenia YouTube modulu': 'Save YouTube module settings',
 '💬 Komentáre pod videami': '💬 Comments under videos',
 'Najnovšie komentáre zo všetkých videí kanála vrátane podržaných a pravdepodobného spamu. Schváliť, podržať aj skryť vie majiteľ kanála cez YouTube API. Zmazať sa cez API dá len vlastný komentár, cudzí sa skrýva – z videa zmizne rovnako.': 'The newest comments from all channel videos, including held ones and likely spam. The channel owner can approve, hold and hide via the YouTube API. Only your own comment can be deleted via the API; someone else’s is hidden, which removes it from the video just the same.',
 'Zatiaľ žiadne komentáre. Pripoj YouTube, zapni modul a klikni Skontrolovať teraz.': 'No comments yet. Connect YouTube, turn the module on and click Check now.',
 '🎬 Posledné videá': '🎬 Recent videos',
 'Zatiaľ žiadne videá. Po prvej kontrole sa tu ukážu posledné videá kanála.': 'No videos yet. After the first check, the channel’s recent videos will show here.',
 '🔌 Ako pripojiť YouTube (presný postup)': '🔌 How to connect YouTube (exact steps)',
 'Choď do kategórie Pripojenie platforiem a nájdi kartu YouTube.': 'Go to the Platform connections category and find the YouTube card.',
 'Ak ešte nemáš Google projekt, postupuj podľa návodu v tej karte: vytvor projekt na console.cloud.google.com, zapni YouTube Data API v3, nastav OAuth consent screen a vytvor OAuth client ID typu Web application.': 'If you do not have a Google project yet, follow the guide in that card: create a project at console.cloud.google.com, enable YouTube Data API v3, set up the OAuth consent screen and create an OAuth client ID of type Web application.',
 'Do Authorized redirect URIs vlož presne adresu, ktorá je v karte YouTube uvedená, Client ID a Client Secret vlož do Setupu a ulož.': 'Put exactly the address shown in the YouTube card into Authorized redirect URIs, enter the Client ID and Client Secret in Setup and save.',
 'Klikni Pripojiť YouTube a prihlás sa Google účtom, ktorý je majiteľom tvojho YouTube kanála. Bez účtu majiteľa moderovanie komentárov API nedovolí.': 'Click Connect YouTube and sign in with the Google account that owns your YouTube channel. Without the owner account, the API does not allow comment moderation.',
 'Po návrate do appky tu zapni YouTube modul, ulož nastavenia a klikni Skontrolovať teraz. Prvá kontrola len nastaví východiskový stav, staré komentáre a videá nehlási.': 'Back in the app, turn the YouTube module on here, save the settings and click Check now. The first check only sets the starting point; it does not report old comments and videos.',
 'Kvóta: YouTube Data API má predvolene 10 000 jednotiek denne pre projekt a zdieľa sa s live chatom. Jedna kontrola modulu stojí typicky asi 6 jednotiek, moderovanie jedného komentára 50 jednotiek.': 'Quota: the YouTube Data API defaults to 10,000 units per day per project and is shared with the live chat. One module check typically costs about 6 units; moderating one comment costs 50 units.',
 '⚠️ Strike a copyright upozornenia – čo API nevie': '⚠️ Strike and copyright alerts – what the API cannot do',
 'YouTube Data API majiteľovi kanála neposkytuje zoznam strike-ov, Content ID nárokov, dôvodov ani lehôt na odvolanie, preto ich appka nevie zobraziť ani na ne upozorniť. Údaje o dobrom stave kanála (auditDetails) vyžadujú špeciálne partnerské oprávnenie, ktoré Google udeľuje len počas auditu a potom ho ruší, takže sa na trvalé sledovanie nehodí a appka ho zámerne nežiada.': 'The YouTube Data API does not give the channel owner a list of strikes, Content ID claims, reasons or appeal deadlines, so the app cannot show them or alert about them. Channel good-standing data (auditDetails) requires a special partner permission that Google grants only during an audit and then revokes, so it is not suitable for permanent monitoring and the app deliberately does not request it.',
 'Čo appka ukáže: stav dlhých videí kanála (longUploadsStatus) ako nepriamy signál a pri zamietnutom videu dôvod zamietnutia podľa API, napríklad copyright alebo claim. Nie je to dôkaz strike-u. Skutočný stav kanála, strike-y a odvolania nájdeš len v YouTube Studio.': 'What the app does show: the channel long-uploads status (longUploadsStatus) as an indirect signal and, for a rejected video, the rejection reason from the API, for example copyright or claim. That is not proof of a strike. The real channel status, strikes and appeals are only in YouTube Studio.',
 'chyba': 'error',
 'Pripojiť': 'Connect',
 'Zapnúť': 'Turn on',
 'Diagnostika': 'Diagnostics',
 'Otvoriť kategóriu Discord': 'Open the Discord category',
 'Tunel (ngrok)': 'Tunnel (ngrok)',
 'Stav platforiem sa nepodarilo načítať.': 'Could not load the platform status.',
 'Schváliť': 'Approve',
 'Podržať na kontrolu': 'Hold for review',
 'Skryť': 'Hide',
 'Skryť a blokovať autora': 'Hide and block the author',
 'Otvoriť video': 'Open video',
 'vlastný komentár': 'own comment',
 'zverejnený': 'published',
 'podržaný na kontrolu': 'held for review',
 'pravdepodobný spam': 'likely spam',
 'skrytý': 'hidden',
 'Posledná kontrola': 'Last check',
 'Kvóta použitá od štartu appky (odhad)': 'Quota used since app start (estimate)',
 'Dôvod zamietnutia podľa API': 'Rejection reason from the API',
 'Dôvod zlyhania nahrávania': 'Upload failure reason',
 'dlhé videá povolené': 'long videos allowed',
 'dlhé videá po overení účtu': 'long videos after account verification',
 'dlhé videá nepovolené (môže ísť aj o strike, over v YouTube Studio)': 'long videos not allowed (could also be a strike, check in YouTube Studio)',
 'stav dlhých videí API neposkytlo': 'the API did not provide the long-uploads status',
 'Kontrolujem YouTube…': 'Checking YouTube…',
 'Nastavenie YouTube modulu sa nepodarilo uložiť.': 'Could not save the YouTube module settings.',
 'Kontrola YouTube zlyhala.': 'YouTube check failed.',
 'Moderovanie komentára zlyhalo.': 'Comment moderation failed.',
 'Zmazanie komentára zlyhalo.': 'Deleting the comment failed.',
 'Skryť komentár a zablokovať autora?': 'Hide the comment and block the author?',
 'Skryť komentár z videa?': 'Hide the comment from the video?',
 'Zmazať vlastný komentár?': 'Delete your own comment?',
 'Znova klikni Pripojiť {label} v Pripojení platforiem a potvrď oprávnenia.': 'Click Connect {label} again in Platform connections and confirm the permissions.',
 '{label} zatiaľ nie je pripojený.': '{label} is not connected yet.',
 'Vyplň {label} Client ID a Secret v Pripojení platforiem, ulož Setup a klikni Pripojiť {label}.': 'Fill in the {label} Client ID and Secret in Platform connections, save Setup and click Connect {label}.',
 'Spusti tunel v Pripojení platforiem a zaregistruj Kick webhooky, inak Kick správy do bota neprídu.': 'Start the tunnel in Platform connections and register the Kick webhooks, otherwise Kick messages will not reach the bot.',
 'Otvor diagnostiku v Pripojení platforiem a pozri Logy; často pomôže znova kliknúť Pripojiť {label} a dať botovi moderátora v kanáli.': 'Open diagnostics in Platform connections and check the Logs; clicking Connect {label} again and making the bot a channel moderator often helps.',
 '{label} je pripojený.': '{label} is connected.',
 '{label} je pripojený, ale vypnutý – bot jeho príkazy ignoruje. Zapni ho tlačidlom Zapnúť.': '{label} is connected but turned off – the bot ignores its commands. Turn it on with the Turn on button.',
 'refresh {label} tokenu zlyhal – znova klikni Pripojiť {label} v Setupe': 'refreshing the {label} token failed – click Connect {label} in Setup again',
 'Discord modul je pripojený.': 'The Discord module is connected.',
 'Skontroluj Discord bot token v Pripojení platforiem a či je bot pozvaný na server (kategória Discord).': 'Check the Discord bot token in Platform connections and whether the bot is invited to the server (Discord category).',
 'Discord modul nemá bot token.': 'The Discord module has no bot token.',
 'Vlož Discord Application ID a bot token v Pripojení platforiem podľa návodu v kategórii Discord.': 'Enter the Discord Application ID and bot token in Platform connections following the guide in the Discord category.',
 'Discord modul je vypnutý.': 'The Discord module is turned off.',
 'Zapni Discord modul v kategórii Discord a ulož nastavenia.': 'Turn the Discord module on in the Discord category and save the settings.',
 'Discord modul sa pripája…': 'The Discord module is connecting…',
 'Ak to trvá dlhšie, skontroluj token a pozvanie bota na server v kategórii Discord.': 'If it takes longer, check the token and the bot server invite in the Discord category.',
 'Tunel beží.': 'The tunnel is running.',
 'Skontroluj ngrok statickú doménu a authtoken v Pripojení platforiem a skús tunel spustiť znova.': 'Check the ngrok static domain and authtoken in Platform connections and try starting the tunnel again.',
 'Tunel nebeží a ngrok nie je nastavený.': 'The tunnel is not running and ngrok is not set up.',
 'Pre Kick webhooky a mobilné ovládanie vyplň ngrok statickú doménu a authtoken v Pripojení platforiem, alebo spusti tunel ručne tlačidlom.': 'For Kick webhooks and mobile control, fill in the ngrok static domain and authtoken in Platform connections, or start the tunnel manually with the button.',
 'Tunel nebeží (automatické spúšťanie je vypnuté).': 'The tunnel is not running (automatic start is off).',
 'Spusti tunel tlačidlom, alebo zapni automatické spúšťanie v Pripojení platforiem.': 'Start the tunnel with the button, or turn on automatic start in Platform connections.',
 'Tunel zatiaľ nebeží, appka ho skúša spustiť sama.': 'The tunnel is not running yet; the app is trying to start it itself.',
 'Ak nenabehne, klikni Spustiť tunel a pozri Logy.': 'If it does not come up, click Start tunnel and check the Logs.',
 'YouTube modul čaká na Google pripojenie (Pripojiť YouTube v Pripojení platforiem).': 'The YouTube module is waiting for the Google connection (Connect YouTube in Platform connections).',
 'YouTube modul je pripojený, ale vypnutý – zapni ho v kategórii YouTube.': 'The YouTube module is connected but turned off – turn it on in the YouTube category.',
 'YouTube modul sleduje komentáre a nové videá.': 'The YouTube module watches comments and new videos.',
 'YouTube nie je pripojený. Najprv v Pripojení platforiem vyplň YouTube (Google) Client ID a Secret, ulož Setup a klikni Pripojiť YouTube svojím Google účtom majiteľa kanála.': 'YouTube is not connected. First fill in the YouTube (Google) Client ID and Secret in Platform connections, save Setup and click Connect YouTube with the Google account that owns the channel.',
 'YouTube modul je vypnutý.': 'The YouTube module is turned off.',
 'Kontrola YouTube práve beží.': 'A YouTube check is already running.',
 'Kontrola YouTube hotová: nových komentárov {comments}, nových videí {videos}, automaticky moderovaných {moderated}. Chyba: {error}': 'YouTube check done: {comments} new comments, {videos} new videos, {moderated} auto-moderated. Error: {error}',
 'Kontrola YouTube hotová: nových komentárov {comments}, nových videí {videos}, automaticky moderovaných {moderated}.': 'YouTube check done: {comments} new comments, {videos} new videos, {moderated} auto-moderated.',
 'Kontrola YouTube hotová: nových komentárov {comments}, nových videí {videos}. Chyba: {error}': 'YouTube check done: {comments} new comments, {videos} new videos. Error: {error}',
 'Kontrola YouTube hotová: nových komentárov {comments}, nových videí {videos}.': 'YouTube check done: {comments} new comments, {videos} new videos.',
 'YouTube API kvóta na dnes je vyčerpaná (zdieľa sa s live chatom). Kontrola sa obnoví po resete kvóty o polnoci Pacific Time.': 'Today’s YouTube API quota is used up (it is shared with the live chat). Checks resume after the quota reset at midnight Pacific Time.',
 'Google pripojenie YouTube už neplatí – znova klikni Pripojiť YouTube v Pripojení platforiem.': 'The Google YouTube connection is no longer valid – click Connect YouTube in Platform connections again.',
 'YouTube API požiadavku odmietlo (HTTP 403, {reason}). Skontroluj, či je pripojený účet majiteľom kanála a či má YouTube Data API v3 zapnuté.': 'The YouTube API rejected the request (HTTP 403, {reason}). Check that the connected account owns the channel and that YouTube Data API v3 is enabled.',
 'YouTube API požiadavku odmietlo (HTTP 403). Skontroluj, či je pripojený účet majiteľom kanála a či má YouTube Data API v3 zapnuté.': 'The YouTube API rejected the request (HTTP 403). Check that the connected account owns the channel and that YouTube Data API v3 is enabled.',
 'YouTube API vrátilo HTTP {status} ({reason}).': 'The YouTube API returned HTTP {status} ({reason}).',
 'YouTube API vrátilo HTTP {status}.': 'The YouTube API returned HTTP {status}.',
 'Pripojený Google účet nemá YouTube kanál. Pripoj účet, ktorý je majiteľom tvojho kanála.': 'The connected Google account has no YouTube channel. Connect the account that owns your channel.',
 '▶️ Nové YouTube video': '▶️ New YouTube video',
 '⚠️ YouTube video zamietnuté': '⚠️ YouTube video rejected',
 '{title} – dôvod podľa API: {reason}. Detail a odvolanie nájdeš v YouTube Studio.': '{title} – reason from the API: {reason}. Details and appeal are in YouTube Studio.',
 'neuvedený': 'not given',
 '💬 Nový YouTube komentár': '💬 New YouTube comment',
 '💬 Nové YouTube komentáre': '💬 New YouTube comments',
 'Prišlo {count} nových komentárov, pozri kategóriu YouTube v appke.': '{count} new comments arrived; see the YouTube category in the app.',
 'Neznáma akcia moderovania.': 'Unknown moderation action.',
 'Chýba ID komentára.': 'Comment ID is missing.',
 'YouTube nie je pripojený – najprv klikni Pripojiť YouTube v Pripojení platforiem.': 'YouTube is not connected – first click Connect YouTube in Platform connections.',
 'Komentár schválený.': 'Comment approved.',
 'Komentár podržaný na kontrolu.': 'Comment held for review.',
 'Komentár skrytý.': 'Comment hidden.',
 'Komentár skrytý. Autor je zároveň zablokovaný.': 'Comment hidden. The author is blocked as well.',
 'Cudzí komentár YouTube API zmazať nedovolí (mazať vie len autor). Použi Skryť – komentár zmizne z videa rovnako.': 'The YouTube API does not allow deleting someone else’s comment (only the author can delete). Use Hide – the comment disappears from the video just the same.',
 'Komentár zmazaný.': 'Comment deleted.',
 'YouTube zmazanie odmietlo – mazať sa dajú len vlastné komentáre. Cudzí komentár skry tlačidlom Skryť.': 'YouTube refused the deletion – only your own comments can be deleted. Hide someone else’s comment with the Hide button.',
 'Nastavenie YouTube modulu uložené.': 'YouTube module settings saved.',
})

# 1.4.0 patch notes
TRANSLATIONS.update({
 'Plnohodnotný Prehľad: sumár streamov a štatistiky s kartami a grafmi followerov, správ, príkazov, bodov a giveaway. Čo je nové nájdeš teraz v Nastaveniach.': "A full Overview: stream summary and statistics with cards and charts of followers, messages, commands, points and giveaways. What's new is now in Settings.",
 'Stav platforiem poriadne: Kick, Twitch, YouTube, Discord a tunel so stavom, čo treba spraviť a tlačidlami na pripojenie a diagnostiku.': 'Proper platform status: Kick, Twitch, YouTube, Discord and tunnel with their state, what to do and buttons for connection and diagnostics.',
 'YouTube modul: kontrola nových komentárov a videí, moderovanie spamu a upozornenia. Strike a copyright nároky YouTube API neposkytuje, detail je v YouTube Studio.': 'YouTube module: checks new comments and videos, moderates spam and sends alerts. YouTube API does not provide strikes and copyright claims; details are in YouTube Studio.',
 'Chat Kick a Twitch v jednom okne v appke, s označením platformy a filtrom.': 'Kick and Twitch chat in one window in the app, with platform labels and a filter.',
 'Kompaktné rozloženie pre malý monitor, vlastné pozadie aplikácie a dve nové témy Fialová a Červená N1GHT.': 'Compact layout for a small monitor, custom app background and two new themes Purple and Red N1GHT.',
 'Klávesové skratky na rýchle akcie a notifikácie do Windows pri followe, sube a raide.': 'Keyboard shortcuts for quick actions and Windows notifications for follows, subs and raids.',
 'Automatická záloha nastavení každý týždeň do priečinka backups, bez tokenov a hesiel.': 'Automatic weekly settings backup to the backups folder, without tokens or passwords.',
 'Testovací stream režim: follow, sub, raid, chat, giveaway, anketa aj zvuk bez živého streamu, nič sa neposiela do reálneho chatu.': 'Test stream mode: follow, sub, raid, chat, giveaway, poll and sound without going live; nothing is sent to real chat.',
 'Dva nové jazyky: španielčina a francúzština pre dashboard aj správy bota do chatu, vrátane kvízu.': 'Two new languages: Spanish and French for the dashboard and bot chat messages, including the quiz.',
 'Inštalátor: stiahnutý N1GHT-Bot.exe sa pri prvom spustení opýta, kam appku nainštalovať (disk C, D a podobne), vytvorí priečinok N1GHT Bot, ikonku na ploche a v ponuke Štart a odinštalovanie vo Windows. Portable verzia funguje ďalej, nastavenia zostávajú vedľa exe a aktualizácie jedným kliknutím.': 'Installer: on first run the downloaded N1GHT-Bot.exe asks where to install the app (drive C, D, etc.), creates a N1GHT Bot folder, a desktop and Start menu icon and Windows uninstall. Portable use still works, settings stay beside the exe and updates are one click.',
})

TRANSLATIONS.update({
    'Appka je zadarmo. Ak chceš, zapni si tlačidlo podpory s vlastným Ko-fi alebo Patreon odkazom. Predvolene je vypnuté a bez účtu, nič sa samo nenastaví.': 'The app is free. If you want, enable a support button with your own Ko-fi or Patreon link. It is off by default with no account, nothing is set up automatically.',
    'Automatický klip od počtu divákov raidu': 'Automatic clip from raid viewer count',
    'Automatický klip pri raide (len Twitch, treba otestovať naživo)': 'Automatic clip on raid (Twitch only, test it live)',
    'Automatický klip pri raide a TikTok: otestovať až pri živom streame.': 'Automatic clip on raid and TikTok: test during a live stream.',
    'Discord modul: vlastný bot token, pozvanie na server a testovacia správa.': 'Discord module: your own bot token, server invite and test message.',
    'História zmien je v appke nižšie v karte Čo je nové a zároveň verejne na GitHube pre používateľov.': 'The changelog is in the What is new card below and publicly on GitHub for users.',
    'Ko-fi odkaz': 'Ko-fi link',
    'Mobilná aplikácia: pripomenúť a riešiť, keď budeš pri PC.': 'Mobile app: remind and handle it when you are at your PC.',
    'Nahraj vlastný zvuk (.mp3, .wav alebo .ogg, max 10 MB) priamo z appky. Uloží sa do priečinka sounds vedľa appky a diváci ho použijú cez !zvuk názov-súboru.': 'Upload your own sound (.mp3, .wav or .ogg, max 10 MB) right from the app. It is saved to the sounds folder next to the app and viewers use it with !zvuk file-name.',
    'Našiel si chybu alebo máš nápad? Otvor GitHub issues a prilož export logu. Export neobsahuje tokeny ani heslá, citlivé riadky sú skryté.': 'Found a bug or have an idea? Open GitHub issues and attach the log export. The export contains no tokens or passwords, sensitive lines are hidden.',
    'Patreon odkaz': 'Patreon link',
    'Spotify widget: skontrolovať zdroj v OBS a či hrá aktuálna skladba.': 'Spotify widget: check the OBS source and that the current song plays.',
    'Tieto body treba dokončiť pri počítači a otestovať naživo, appka ich sama nevie overiť:': 'These items must be finished at your computer and tested live, the app cannot verify them itself:',
    'TikTok meno (bez @)': 'TikTok name (without @)',
    'TikTok nemá oficiálne live-chat API pre botov, preto bot zatiaľ nevie čítať ani písať do TikTok live chatu. Tu si pripravíš účet a odkazy; skutočné pripojenie bude možné až s oficiálnym API a treba ho otestovať naživo pri streame.': 'TikTok has no official live-chat API for bots, so the bot cannot read or write TikTok live chat yet. Prepare your account and links here; a real connection will need an official API and live testing.',
    'TikTok príprava zapnutá': 'TikTok preparation enabled',
    'Tlačidlo podpory zapnuté': 'Support button enabled',
    'Twitch a ngrok: znova Pripojiť Twitch (povolenie clips:edit) a skontrolovať ngrok doménu a authtoken.': 'Twitch and ngrok: reconnect Twitch (clips:edit permission) and check the ngrok domain and authtoken.',
    'Uložiť TikTok': 'Save TikTok',
    'Uložiť podporu': 'Save support',
    'YouTube pripojenie: Google projekt, Client ID a Secret, Pripojiť YouTube účtom majiteľa kanála.': 'YouTube connection: Google project, Client ID and Secret, connect YouTube with the channel owner account.',
    'Zvukový súbor': 'Sound file',
    'https://ko-fi.com/tvoje-meno': 'https://ko-fi.com/your-name',
    'https://www.patreon.com/tvoje-meno': 'https://www.patreon.com/your-name',
    'tvoje.meno': 'your.name',
    '⬆️ Nahrať vlastný zvuk': '⬆️ Upload your own sound',
    '⬇️ Stiahnuť export logu': '⬇️ Download log export',
    '🎧 Vlastné zvuky a alerty': '🎧 Your own sounds and alerts',
    '🎵 TikTok live': '🎵 TikTok live',
    '🐞 Nahlásiť chybu na GitHube': '🐞 Report a bug on GitHub',
    '🐞 Spätná väzba a hlásenie chýb': '🐞 Feedback and bug reports',
    '💜 Dobrovoľná podpora': '💜 Voluntary support',
    '📜 Changelog': '📜 Changelog',
    '📰 Novinky a changelog': '📰 News and changelog',
    '📰 Vydania na GitHube': '📰 Releases on GitHub',
    '🖥️ Kontrolný zoznam pri PC': '🖥️ Checklist at your PC',
    'Dobrovoľná podpora v Nastaveniach: vlastný Ko-fi alebo Patreon odkaz, predvolene vypnuté a bez účtu.': 'Voluntary support in Settings: your own Ko-fi or Patreon link, off by default with no account.',
    'Spätná väzba priamo z appky: odkaz na GitHub issues a export logu bez tokenov a hesiel.': 'Feedback right from the app: GitHub issues link and log export without tokens or passwords.',
    'Novinky a changelog verejne na GitHube, odkazy v Nastaveniach.': 'News and changelog publicly on GitHub, links in Settings.',
    'TikTok príprava v Pripojení platforiem: nastavenie účtu a odkazy. TikTok nemá oficiálne live-chat API pre botov, skutočné pripojenie treba otestovať naživo.': 'TikTok preparation in Platform connections: account settings and links. TikTok has no official live-chat API for bots, a real connection needs live testing.',
    'Štatistiky YouTube videí v Prehľade: odberatelia, zobrazenia a posledné videá po pripojení YouTube.': 'YouTube video statistics in Overview: subscribers, views and latest videos after connecting YouTube.',
    'Vlastné zvuky a alerty: nahranie a zmazanie vlastného zvuku priamo z dashboardu.': 'Your own sounds and alerts: upload and delete your own sound right from the dashboard.',
    'Automatický klip pri raide na Twitchi, predvolene vypnutý, treba otestovať naživo.': 'Automatic clip on Twitch raid, off by default, test it live.',
    'Kontrolný zoznam pri PC v Pripojení platforiem: YouTube, Twitch a ngrok, Discord, Spotify a mobilná aplikácia.': 'Checklist at your PC in Platform connections: YouTube, Twitch and ngrok, Discord, Spotify and the mobile app.',
    ', vyber kanály a roly zo zoznamov a klikni': ', pick channels and roles from the lists and click',
    '. Staré nastavenie zo samostatného priečinka sa pri aktualizácii prenesie samo, pripojenie ostane funkčné.': '. Your old setting from the separate folder is carried over automatically on update, the connection keeps working.',
    '30 dní': '30 days',
    '7 dní': '7 days',
    '90 dní': '90 days',
    'Automaticky posúvať nadol': 'Auto-scroll down',
    'Automatická rola novému členovi': 'Automatic role for new members',
    'Automatická rola potrebuje oprávnenie Manage Roles a rola bota musí byť v zozname rolí nad prideľovanou rolou.': 'The automatic role needs the Manage Roles permission and the bot role must be above the assigned role in the role list.',
    'Blokovať linky': 'Block links',
    'Cooldown medzi poďakovaniami (s)': 'Cooldown between thank-yous (s)',
    'Cooldown oznámení tej istej platformy (minúty)': 'Cooldown for announcements of the same platform (minutes)',
    'Cooldown príkazov na človeka (sekundy)': 'Command cooldown per person (seconds)',
    'Detailné štatistiky: aktivita chatu, príkazy, followeri, diváci, najaktívnejší ľudia a porovnanie s predchádzajúcim obdobím. Dáta sa ukladajú len lokálne na tvojom PC. Rýchly sumár nájdeš v Prehľade.': 'Detailed statistics: chat activity, commands, followers, viewers, most active people and comparison with the previous period. Data is stored only locally on your PC. The quick summary is in Overview.',
    'Farba embedu': 'Embed colour',
    'Farba embedu (prázdne = farba platformy)': 'Embed colour (empty = platform colour)',
    'Hlavné čísla na jednom mieste. Detailné grafy a rebríčky sú v kategórii Analytika.': 'The main numbers in one place. Detailed charts and rankings are in the Analytics category.',
    'Hľadať v logoch…': 'Search logs…',
    'ID kanála': 'Channel ID',
    'ID kanála (prázdne = kanál uvítania)': 'Channel ID (empty = welcome channel)',
    'ID roly (prázdne = žiadna)': 'Role ID (empty = none)',
    'Kanál oznámení': 'Announcement channel',
    'Kanál rozlúčky': 'Goodbye channel',
    'Kanál uvítania': 'Welcome channel',
    'Keď niekto dá follow (Twitch EventSub, Kick webhook), bot mu v chate len poďakuje – bez odkazu na jeho kanál. Cooldowny chránia chat pred spamom pri follow botting vlne aj opakovanom follow/unfollow.': 'When someone follows (Twitch EventSub, Kick webhook), the bot only thanks them in chat – without a link to their channel. Cooldowns protect chat from spam during follow-bot waves and repeated follow/unfollow.',
    'Kopírovať logy': 'Copy logs',
    'Len chyby': 'Errors only',
    'Logy sa zobrazujú v jazyku, ktorý máš nastavený v appke. Mená divákov a názvy streamov sa neprekladajú.': 'Logs are shown in the language you have set in the app. Viewer names and stream titles are not translated.',
    'Moderácia zapnutá (predvolene vypnutá)': 'Moderation enabled (off by default)',
    'Nadpis embedu': 'Embed title',
    'Nastavenie Spotify je v priečinku bota v': 'Spotify settings are in the bot folder in',
    'Návod na vytvorenie Discord bota': 'Guide to creating a Discord bot',
    'Označiť autora v odpovedi': 'Mention the author in the reply',
    'Poslať ako embed (karta s nadpisom a farbou)': 'Send as embed (card with title and colour)',
    'Poslať novému členovi aj súkromnú správu (DM)': 'Also send the new member a direct message (DM)',
    'Poslať testovacie live oznámenie': 'Send a test live announcement',
    'Poslať testovacie uvítanie': 'Send a test welcome',
    'Použiť vlastnú farbu': 'Use a custom colour',
    'Povolené kanály pre príkazy (ID oddelené čiarkou, prázdne = všetky)': 'Allowed channels for commands (IDs separated by commas, empty = all)',
    'Poďakovanie pri followe zapnuté': 'Follow thank-you enabled',
    'Pätička embedu': 'Embed footer',
    'Rozlúčka zapnutá': 'Goodbye enabled',
    'Správa porušujúca pravidlá sa zmaže a autor dostane upozornenie. Treba oprávnenie Manage Messages.': 'A message breaking the rules is deleted and the author gets a warning. Manage Messages permission is required.',
    'Text ({username}, {server})': 'Text ({username}, {server})',
    'Text ({user} = follower)': 'Text ({user} = follower)',
    'Text ({user}, {username}, {server}, {member_count})': 'Text ({user}, {username}, {server}, {member_count})',
    'Text DM ({username}, {server})': 'DM text ({username}, {server})',
    'Text upozornenia ({user}, {username})': 'Warning text ({user}, {username})',
    'Vlastný Discord bot pre tvoj server: uvítanie a rozlúčka členov, live oznámenia pre tvoje Kick/Twitch/YouTube kanály, príkazy a jednoduchá moderácia.': 'Your own Discord bot for your server: member welcomes and goodbyes, live announcements for your Kick/Twitch/YouTube channels, commands and simple moderation.',
    'Všetko je súčasťou jednej inštalácie N1GHT Bot a žije priamo v priečinku bota – Spotify widget je zabudovaný v appke, netreba nič sťahovať, rozbaľovať ani nastavovať cestu. Widgety sa spúšťajú': 'Everything is part of one N1GHT Bot installation and lives right in the bot folder – the Spotify widget is built into the app, nothing to download, unzip or set a path for. Widgets start',
    'Všetky logy': 'All logs',
    'Zmazať príkazovú správu po odpovedi (treba Manage Messages)': 'Delete the command message after replying (Manage Messages required)',
    'a pri jeho vypnutí sa ukončia spolu s ním.': 'and stop together with it when it shuts down.',
    'napr. 123456789, 987654321': 'e.g. 123456789, 987654321',
    'spotify-widget': 'spotify-widget',
    '👋 Rozlúčka pri odchode člena': '👋 Goodbye when a member leaves',
    '💜 Poďakovanie pri followe': '💜 Follow thank-you',
    '🔄 Obnoviť': '🔄 Refresh',
    '🛡️ Moderácia Discordu': '🛡️ Discord moderation',
    'Discord časť detailnejšia: výber kanálov a rolí zo zoznamov, uvítanie ako embed s farbou, DM a automatická rola, rozlúčka pri odchode, live embed s farbou, pätičkou a cooldownom, príkazy s cooldownom a povolenými kanálmi a moderácia Discordu.': 'More detailed Discord section: pick channels and roles from lists, welcome as a coloured embed, DM and automatic role, goodbye on leave, live embed with colour, footer and cooldown, commands with cooldown and allowed channels, and Discord moderation.',
    'Analytika prehľadnejšia: obdobia 7, 30 a 90 dní, porovnanie s predchádzajúcim obdobím, aktivita podľa hodiny a dňa v týždni, platformy a rebríčky.': 'Clearer Analytics: 7, 30 and 90 day periods, comparison with the previous period, activity by hour and weekday, platforms and rankings.',
    'Logy v jazyku nastavenom v appke, s vyhľadávaním, filtrom a kopírovaním.': 'Logs in the language set in the app, with search, filter and copy.',
    'Všetko v jednej inštalácii: Spotify widget je zabudovaný v appke a jeho nastavenie žije v priečinku bota, staré nastavenie sa prenesie samo.': 'Everything in one installation: the Spotify widget is built into the app and its setting lives in the bot folder, your old setting is carried over automatically.',
    'Poďakovanie pri followe už nedáva odkaz na kanál followera, len poďakuje.': 'The follow thank-you no longer links the follower channel, it only thanks them.',
    'Aktualizácia jedným kliknutím: appka sa už nevypne skôr, než pomocný skript naozaj beží, zvyškové procesy starej appky sa ukončia, exe sa vymení premenovaním a nová verzia sa sama znova zapne a overí.': 'One-click update: the app no longer shuts down before the helper script is really running, leftover processes of the old app are stopped, the exe is swapped by renaming, and the new version restarts and verifies itself.',
    'Prehľad je čistejší: hlavné čísla a jeden graf, detail je v Analytike a prázdne sekcie sa nezobrazujú.': 'Overview is cleaner: main numbers and one chart, detail is in Analytics and empty sections are hidden.',
    '💜 Ďakujeme za follow, @{user}! Vitaj v komunite 🎮': '💜 Thanks for the follow, @{user}! Welcome to the community 🎮',
    'Vyber kanál zo zoznamu': 'Pick a channel from the list',
    'Vyber rolu zo zoznamu': 'Pick a role from the list',
    'Žiadna automatická rola': 'No automatic role',
    'Nastavené, nezabudni Uložiť nastavenia.': 'Set, do not forget to Save settings.',
    'Najprv vyplň ID kanála.': 'Fill in the channel ID first.',
    'Posielam test… (použije uložené nastavenia)': 'Sending test… (uses saved settings)',
    'Logy skopírované.': 'Logs copied.',
    'Kopírovanie zlyhalo.': 'Copying failed.',
    'bez porovnania': 'no comparison',
    'oproti predchádzajúcemu obdobiu': 'vs previous period',
    'Najaktívnejší deň': 'Most active day',
    'správ': 'messages',
    'Aktivita podľa hodiny dňa': 'Activity by hour of day',
    'Aktivita podľa dňa v týždni': 'Activity by weekday',
    'Platformy': 'Platforms',
    'Zatiaľ žiadne dáta o platformách.': 'No platform data yet.',
    'Zatiaľ nikto nenapísal do chatu.': 'Nobody has written in chat yet.',
    'Zatiaľ žiadny príkaz.': 'No commands yet.',
    'Diváci (denné maximum)': 'Viewers (daily maximum)',
    'Priemer správ za deň': 'Average messages per day',
    'Priemerný počet divákov': 'Average viewers',
    'maximum': 'maximum',
    'Príkazy na 100 správ': 'Commands per 100 messages',
    'aktivita chatu': 'chat activity',
    'Unikátni ľudia v chate': 'Unique people in chat',
    'Detailné grafy, najaktívnejší ľudia a príkazy nájdeš v kategórii Analytika.': 'Detailed charts, most active people and commands are in the Analytics category.',
    'Zabudovaný v appke, priečinok: spotify-widget v priečinku bota.': 'Built into the app, folder: spotify-widget in the bot folder.',
    'Pondelok': 'Monday',
    'Utorok': 'Tuesday',
    'Streda': 'Wednesday',
    'Štvrtok': 'Thursday',
    'Piatok': 'Friday',
    'Sobota': 'Saturday',
    'Nedeľa': 'Sunday',
    '[discord] uvítaný nový člen {user}.': '[discord] welcomed new member {user}.',
    'Spotify widget: nastavenie prenesené do priečinka bota (spotify-widget), pripojenie ostáva funkčné.': 'Spotify widget: setting carried over to the bot folder (spotify-widget), the connection keeps working.',
    'Spotify widget beží (zabudovaný v appke) na {url}': 'Spotify widget is running (built into the app) at {url}',
    'Testovacie uvítanie odoslané.': 'Test welcome sent.',
    'Testovacie uvítanie sa nepodarilo odoslať.': 'Test welcome could not be sent.',
    'Testovacia správa odoslaná do kanála oznámení.': 'Test message sent to the announcement channel.',
    'Testovaciu správu sa nepodarilo odoslať.': 'Test message could not be sent.',
    '⏻ Ukončiť aplikáciu': '⏻ Quit the app',
    'Naozaj ukončiť N1GHT Bot? Bot prestane bežať.': 'Really quit N1GHT Bot? The bot will stop running.',
    'Aplikácia sa vypína…': 'The app is shutting down…',
    'Otvoriť N1GHT Bot': 'Open N1GHT Bot',
    'Tlačidlo Ukončiť aplikáciu v Nastaveniach, appku vieš vypnúť aj odtiaľ.': 'A Quit the app button in Settings, so you can shut the app down from there too.',
    'Tray ikona pri hodinách naozaj funguje: je viditeľná od štartu appky, klik ju otvorí a pravý klik má Otvoriť a Ukončiť. X okno schová do tray a bot beží na pozadí, už sa nestane, že appka ostane na lište a vypnúť ide len cez Správcu úloh.': 'The tray icon by the clock really works now: it is visible from app start, a click opens the app and right-click offers Open and Quit. X hides the window to the tray and the bot keeps running in the background, the app will no longer stay on the taskbar with no way to quit except Task Manager.',
    'Autostart po prihlásení do Windows: appka si pri štarte sama opraví cestu v registri, ak si exe presunul alebo aktualizoval, a po zapnutí PC sa ukáže ikona pri hodinách, z ktorej appku otvoríš aj ukončíš.': 'Autostart after signing in to Windows: the app fixes its registry path by itself at start if you moved or updated the exe, and after turning the PC on the icon by the clock shows up, from which you can open and quit the app.',
})

TRANSLATIONS.update({'Ikona aplikácie je čisto N1GHT logo bez pozadia: priehľadná v exe, tray pri hodinách, okne aj dashboarde.': 'The app icon is purely the N1GHT logo with no background: transparent in the exe, the tray by the clock, the window and the dashboard.'})

TRANSLATIONS.update({'Ikona na ploche, v Štarte a v pripnutom taskbare sa po aktualizácii obnoví sama na nové N1GHT logo bez pozadia, vrátane zástupcov zo starších verzií.': 'The desktop, Start menu and pinned taskbar icon now refreshes itself after an update to the new N1GHT logo with no background, including shortcuts from older versions.', 'Tray menu pri hodinách: pravý klik ukáže N1GHT Bot na otvorenie a pod tým Vypnúť.': 'Tray menu by the clock: right-click shows N1GHT Bot to open it, with Turn off below it.', 'Vypnúť': 'Turn off'})

TRANSLATIONS.update({'Tray menu pri hodinách: pravý klik naozaj ukáže N1GHT Bot na otvorenie a pod tým Vypnúť. Opravené Win32 handle na 64-bit Windowse, duplicitné tray ikony z druhého spustenia a chýbajúca ikona pri záložnom otvorení v prehliadači.': 'Tray menu by the clock: right-click really shows N1GHT Bot to open it, with Turn off below it. Fixed Win32 handles on 64-bit Windows, duplicate tray icons from a second launch, and the missing icon when the dashboard opens in the browser as a fallback.', 'Aktualizácia aplikácie už nerobí potichu nič: keď GitHub API zlyhá, stiahne najnovšiu verziu priamo, overí, že stiahnutý súbor je platná appka, a každú chybu ukáže priamo v banneri aktualizácie.': 'App updates no longer silently do nothing: if the GitHub API fails, the app downloads the latest version directly, verifies the downloaded file is a valid app, and shows every error right in the update banner.', 'Patch notes okno: najnovšie novinky sú dole pri tlačidle Rozumiem a okno sa otvorí odscrollované dole, netreba scrollovať hore.': 'Patch notes window: the newest changes are at the bottom by the Got it button and the window opens scrolled to the bottom, no need to scroll up.', 'Sťahujem aktualizáciu, chvíľu to potrvá…': 'Downloading the update, this will take a moment…'})

TRANSLATIONS.update({'O krok späť': 'One step back', 'O krok dopredu': 'One step forward', 'Domov na hlavnú obrazovku': 'Home to the main screen', 'Navigácia': 'Navigation', 'Navigačné šípky hore v aplikácii: o krok späť, o krok dopredu a domov na hlavnú obrazovku Prehľad. Fungujú aj po návrate z prihlasovania na Twitch a ostatné platformy.': 'Navigation arrows at the top of the app: one step back, one step forward and home to the main Overview screen. They also work after returning from signing in to Twitch and the other platforms.'})

TRANSLATIONS.update({'←': '←', '→': '→', '⌂': '⌂'})
TRANSLATIONS.update({'Aktualizácia: stiahnutá nová verzia sa pred výmenou overí smoke testom, či na tomto PC naozaj naštartuje, rozbaľuje sa mimo systémového Temp a keď štart novej verzie zlyhá (napríklad Failed to load Python DLL), pomocník skúsi čistý štart znova a nakoniec vráti a zapne predchádzajúcu verziu, aby si nezostal bez appky.': 'Update: the downloaded new version is verified with a smoke test before it replaces the old one, to check it really starts on this PC, it unpacks outside the system Temp folder, and if the new version fails to start (for example Failed to load Python DLL), the helper retries a clean start and finally restores and relaunches the previous version so you are not left without the app.'})
TRANSLATIONS.update({'Horná lišta je čistejšia: text o ovládaní pre Kick, Twitch a YouTube aj výber témy z nej zmizli (téma sa nastavuje v Nastaveniach) a jazyk s vlajkami je vpravo. Angličtina je prvý a predvolený jazyk čerstvo stiahnutej appky a pri inštalácii si jazyk vyberieš.': 'The top bar is cleaner: the text about controls for Kick, Twitch and YouTube and the theme picker are gone from it (the theme is set in Settings) and the language with flags sits on the right. English is the first and default language of a freshly downloaded app and you choose your language during installation.'})
TRANSLATIONS.update({'🇬🇧 English': '🇬🇧 English', '🇸🇰 Slovenčina': '🇸🇰 Slovenčina', '🇨🇿 Čeština': '🇨🇿 Čeština', '🇩🇪 Deutsch': '🇩🇪 Deutsch', '🇵🇱 Polski': '🇵🇱 Polski', '🇭🇺 Magyar': '🇭🇺 Magyar', '🇪🇸 Español': '🇪🇸 Español', '🇫🇷 Français': '🇫🇷 Français'})
