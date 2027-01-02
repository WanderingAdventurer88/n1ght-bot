"""English translations (part): server/API messages, login and OAuth
result pages, Setup field labels, platform/widget states, patch
notes and OBS widget (static/*.html) texts.

Key = Slovak source text or template with ``{placeholder}`` markers,
exactly as the server/widget produces it (see i18n.translate_message).
User data (names, prizes, paths, URLs) travels through placeholders
and is never translated itself.
"""

TRANSLATIONS: dict[str, str] = {
    # ------------------------------------------------------ patch notes
    "✨ Pridané": "✨ Added",
    "🛠️ Opravené": "🛠️ Fixed",
    "🔄 Zmenené": "🔄 Changed",
    "🗑️ Odstránené": "🗑️ Removed",
    # 1.2.0
    'Deutsch': 'Deutsch', 'Čeština': 'Čeština', '⚙️': '⚙️',
    'Nastavenia': 'Settings',
    'Pripojenie platforiem': 'Platform connections',
    '⚙️ Aplikácia a mobil': '⚙️ App and mobile',
    'Modrý oceán': 'Blue Ocean',
    'Hlboká modrá s tyrkysovým akcentom': 'Deep blue with a turquoise accent',
    'Lesná zelená': 'Forest Green',
    'Tmavozelený pokojný vzhľad': 'Calm dark-green look',
    'Západ slnka': 'Sunset',
    'Oranžovo-ružový gradient': 'Orange-pink gradient',
    'Retro béžová': 'Retro Beige',
    'Svetlý retro papierový štýl': 'Light retro paper style',
    'Nová kategória Nastavenia: jazyk, téma vzhľadu, nastavenia aplikácie, ovládanie z mobilu a heslo dashboardu sú teraz prehľadne na jednom mieste. V Pripojení platforiem ostalo len pripojenie Kicku, Twitchu, YouTube a tunela.': 'New Settings category: language, appearance theme, app settings, mobile control and the dashboard password are now clearly in one place. Platform connections now only holds connecting Kick, Twitch, YouTube and the tunnel.',
    'Dva nové jazyky: čeština a nemčina pre dashboard aj správy bota do chatu, popri slovenčine a angličtine.': "Two new languages: Czech and German for the dashboard and the bot's chat messages, alongside Slovak and English.",
    'Štyri nové témy vzhľadu: Modrý oceán, Lesná zelená, Západ slnka a Retro béžová.': 'Four new appearance themes: Blue Ocean, Forest Green, Sunset and Retro Beige.',
    # 1.1.4
    "Prepínanie jazyka: angličtina sa už naozaj prepne. Slovník prekladov chýbal v zabalenej appke, takže prepnutie do angličtiny nič nespravilo.":
        "Language switching: English now really switches. The translation dictionary was missing from the packaged app, so switching to English did nothing.",
    # 1.1.3
    "Aktualizácia appky: appka si už neponúka vlastnú verziu ako aktualizáciu donekonečna. Prechodové vydania 1.1.0 až 1.1.2 sa správne porovnávajú so sémantickými verziami a od tejto verzie idú aktualizácie normálne.":
        "App updates: the app no longer offers its own version as an update over and over. The transitional 1.1.0 to 1.1.2 releases now compare correctly with semantic versions and updates work normally from this version on.",
    # 1.1.2
    "Štart appky na Windowse: okno appky teraz beží oddelene od bota, takže ak sa okno nepodarí otvoriť, dashboard sa otvorí v prehliadači a bot zostáva bežať.":
        "App startup on Windows: the app window now runs separately from the bot, so if the window cannot open, the dashboard opens in the browser and the bot keeps running.",
    # 1.1.1
    "Štart appky na Windowse: ak sa natívne okno zavrie "
    "hneď po štarte, dashboard sa otvorí v prehliadači "
    "a bot zostáva bežať, namiesto tichého vypnutia. "
    "Chyby pri štarte sa zapisujú do logu.":
        "App startup on Windows: if the native window closes "
        "right after starting, the dashboard opens in the browser "
        "and the bot keeps running instead of silently quitting. "
        "Startup errors are written to the log.",
    # 1.1.0
    "Nastavenia aplikácie v Setupe: upozornenia na "
    "aktualizáciu zapnúť/vypnúť, pri zavretí okna (X) "
    "nechať appku bežať na pozadí v tray a autostart "
    "po prihlásení do Windows a tlačidlo Skontrolovať "
    "aktualizácie na manuálnu kontrolu.":
        "App settings in Setup: turn update notifications on/off, "
        "keep the app running in the tray when closing the window "
        "(X), autostart after signing in to Windows, and a Check "
        "for updates button for a manual check.",
    "Nové číslovanie verzií: táto verzia je 1.1.0, "
    "predchádzajúca vydaná appka je 1.0.0.":
        "New version numbering: this version is 1.1.0, "
        "the previous released app is 1.0.0.",
    "Ikona appky je naše N1GHT logo.":
        "The app icon is our N1GHT logo.",
    "Prepínanie jazyka slovenčina/angličtina: appka aj správy bota, "
    "prepínač v dashboarde a v Setupe.":
        "Language switching between Slovak and English: the app and "
        "bot messages, with a switch in the dashboard and in Setup.",
    "Discord modul: vlastný Discord bot v appke (uvítanie členov, "
    "live oznámenia, !ping a vlastné príkazy), sprievodca "
    "v kategórii Discord. Predvolene je vypnutý.":
        "Discord module: your own Discord bot in the app (member "
        "welcomes, live announcements, !ping and custom commands), "
        "with a guide in the Discord category. Off by default.",
    "Zvukové alerty za body: !zvuk <meno> a zoznam !zvuky, "
    "OBS widget /sound-alerts, vstavané aj vlastné zvuky "
    "z priečinka sounds.":
        "Sound alerts for points: !zvuk <name> and the !zvuky list, "
        "OBS widget /sound-alerts, built-in and custom sounds from "
        "the sounds folder.",
    "Príkaz !clip: na Twitchi vytvorí klip cez API a pošle odkaz "
    "do chatu (po aktualizácii treba v Setupe znova Pripojiť "
    "Twitch); na Kicku a YouTube bot zrozumiteľne povie, že clip "
    "API pre botov nemajú.":
        "!clip command: on Twitch it creates a clip via the API and "
        "posts the link in chat (after updating, click Connect "
        "Twitch in Setup again); on Kick and YouTube the bot "
        "clearly says they have no clip API for bots.",
    "Cieľ followerov: OBS widget /follower-goal s progresom, "
    "počet z API platformy alebo ručne z dashboardu.":
        "Follower goal: OBS widget /follower-goal with progress, "
        "count from the platform API or set manually in the "
        "dashboard.",
    "Automatický shoutout pri followe s odkazom na kanál "
    "a ochranou proti spamu.":
        "Automatic shoutout on follow with a channel link and spam "
        "protection.",
    "Loyalty úrovne: body za aktivitu v chate, príkaz !uroven "
    "a prehľad najvernejších divákov v dashboarde.":
        "Loyalty levels: points for chat activity, the !uroven "
        "command and a most-loyal-viewers overview in the dashboard.",
    "Okno „Čo je nové“ po aktualizácii: po prvom spustení novej "
    "verzie ukáže, čo bolo pridané, opravené, zmenené alebo "
    "odstránené. Neskôr ho otvoríš v Prehľade v karte Novinky.":
        "“What's new” window after an update: on the first launch "
        "of a new version it shows what was added, fixed, changed "
        "or removed. Later you can open it in Overview, in the "
        "News card.",
    "YouTube: nový člen a Super Chat sa ohlásia v chate.":
        "YouTube: new members and Super Chats are announced in chat.",
    "Moderovanie: timeout už posiela správne ID používateľa "
    "na všetkých platformách.":
        "Moderation: timeouts now send the correct user ID on all "
        "platforms.",
    "YouTube live chat: bot ignoruje vlastné správy a históriu "
    "chatu po pripojení, príkazy sa nevykonajú spätne.":
        "YouTube live chat: the bot ignores its own messages and "
        "chat history after connecting, commands are not executed "
        "retroactively.",
    "YouTube: podrobný Google Cloud sprievodca priamo v Setupe.":
        "YouTube: a detailed Google Cloud guide right in Setup.",
    "Moderovanie: v dashboarde sa dajú nastaviť povolené domény, "
    "CAPS a spam prahy, výnimka pre subov/členov a varovná správa.":
        "Moderation: allowed domains, CAPS and spam thresholds, a "
        "sub/member exemption and the warning message can be set "
        "in the dashboard.",
    # 1.0.0
    "Plnohodnotná Windows aplikácia N1GHT-Bot.exe s vlastným oknom.":
        "A full Windows app, N1GHT-Bot.exe, with its own window.",
    "Aktualizácie cez GitHub: banner „Dostupná aktualizácia“, "
    "stiahnutie, overenie checksumu a reštart appky.":
        "Updates via GitHub: an “Update available” banner, "
        "download, checksum verification and app restart.",
    "Import nastavení zo starého priečinka v Setupe.":
        "Import settings from the old folder in Setup.",
    "Sprievodca „Prvé spustenie“ a autostart po prihlásení "
    "do Windowsu.":
        "A “First launch” guide and autostart after signing in to "
        "Windows.",
    "Predvolené nastavenia sú neutrálne, appku môže používať "
    "každý streamer s vlastnými účtami.":
        "Default settings are neutral, any streamer can use the app "
        "with their own accounts.",
    # 0.9.0
    "Minihry o body: !duel, !kviz a !loteria.":
        "Minigames for points: !duel, !kviz and !loteria.",
    "Obchod za body: !obchod a !kupit, nákupy vidno v dashboarde.":
        "Points shop: !obchod and !kupit, purchases visible in the "
        "dashboard.",
    "Príkaz !help so zoznamom príkazov pre divákov.":
        "!help command with the command list for viewers.",

    # ------------------------------------------------- Setup field labels
    # (secrets_store.SETUP_FIELDS; labels already in English need none)
    "Verejná HTTPS URL pre webhooky (tunel)":
        "Public HTTPS URL for webhooks (tunnel)",
    "ngrok statická doména (napr. nieco.ngrok-free.app)":
        "ngrok static domain (e.g. something.ngrok-free.app)",
    "Twitch ID tvojho kanála (doplní sa samo)":
        "Twitch ID of your channel (filled in automatically)",
    "Discord webhook URL (clip/oznámenia)":
        "Discord webhook URL (clips/announcements)",
    "Discord Application ID (pre invite link)":
        "Discord Application ID (for the invite link)",
    "Discord bot token (modul, len lokálne)":
        "Discord bot token (module, local only)",

    # ------------------------------------------- login page (dashboard.py)
    "Najprv nastav heslo": "Set a password first",
    "Ovládanie z mobilu ešte nie je zapnuté. Na počítači "
    "otvor dashboard, v kategórii 🔌 Setup / Pripojenie "
    "nájdi 📱 Ovládanie z mobilu a nastav si heslo. "
    "Potom načítaj QR kód znova a prihlás sa.":
        "Mobile control is not enabled yet. On your computer, open "
        "the dashboard, find 📱 Mobile control in the "
        "🔌 Setup / Connection category and set a password. "
        "Then scan the QR code again and sign in.",
    "Rozumiem": "Got it",
    "Vytvor si heslo": "Create your password",
    "Dashboard beží nonstop a je dostupný cez internet, "
    "preto potrebuje heslo. Zadaj jednorazový setup kód, "
    "ktorý ti dal Jozif, a zvol si vlastné heslo.":
        "The dashboard runs nonstop and is reachable over the "
        "internet, so it needs a password. Enter the one-time "
        "setup code Jozif gave you and choose your own password.",
    "Setup kód": "Setup code",
    "Nové heslo (aspoň 8 znakov)": "New password (at least 8 characters)",
    "Heslo ešte raz": "Password again",
    "Nastaviť heslo a prihlásiť sa": "Set password and sign in",
    "Prihlásenie": "Sign in",
    "Zadaj heslo dashboardu N1GHT Bot.":
        "Enter the N1GHT Bot dashboard password.",
    "Heslo": "Password",
    "Prihlásiť sa": "Sign in",
    "Nepodarilo sa.": "That didn't work.",
    "Server neodpovedá, skús znova.":
        "The server is not responding, try again.",

    # ------------------------------------ OAuth result page (dashboard.py)
    "Pripojené ✅": "Connected ✅",
    "Nepodarilo sa ❌": "Failed ❌",
    "Späť do aplikácie N1GHT Bot": "Back to the N1GHT Bot app",
    "Platforma vrátila chybu: {error}":
        "The platform returned an error: {error}",
    "chýba autorizačný kód": "missing authorization code",
    "Platforma vrátila chybu: chýba autorizačný kód":
        "The platform returned an error: missing authorization code",

    # --------------------------------------------- dashboard API messages
    "Prihlás sa prosím.": "Please sign in.",
    "Outro widget funguje len lokálne na tomto počítači.":
        "The outro widget only works locally on this computer.",
    "Socials widget funguje len lokálne na tomto počítači.":
        "The socials widget only works locally on this computer.",
    "Battle widget funguje len lokálne na tomto počítači.":
        "The battle widget only works locally on this computer.",
    "Zvukové alerty fungujú len lokálne na tomto počítači.":
        "Sound alerts only work locally on this computer.",
    "Len lokálne.": "Local only.",
    "Zvuk sa nenašiel.": "Sound not found.",
    "Follower widget funguje len lokálne na tomto počítači.":
        "The follower widget only works locally on this computer.",
    "Tunelová adresa nie je nastavená.":
        "The tunnel address is not set.",
    "Chýba bezpečnostná hlavička.": "Missing security header.",
    "Toto sa dá nastaviť len lokálne na počítači.":
        "This can only be set locally on the computer.",
    "Najprv klikni Spustiť tunel – OAuth redirect ide "
    "cez verejnú tunelovú adresu a bez bežiaceho tunela "
    "by sa pripojenie nemalo kam vrátiť.":
        "Click Start tunnel first – the OAuth redirect goes through "
        "the public tunnel address and without a running tunnel "
        "the connection would have nowhere to return to.",
    " Platforma {platform} je zároveň zapnutá "
    "v kategórii 📊 Prehľad (sekcia Platformy).":
        " Platform {platform} is now also enabled in the "
        "📊 Overview category (Platforms section).",
    " Platforma kick je zároveň zapnutá v kategórii "
    "📊 Prehľad (bez toho bot príkazy ignoruje).":
        " Platform kick is now also enabled in the 📊 Overview "
        "category (without that, the bot ignores commands).",
    "Šance giveaway sa nepodarilo uložiť do configu: {error}":
        "Could not save the giveaway chances to the config: {error}",
    "Šance giveaway sa nepodarilo uložiť: {error}":
        "Could not save the giveaway chances: {error}",
    "Aréna battle animácie: 🏟️ Gladiátorská, zvuk zapnutý.":
        "Battle animation arena: 🏟️ Gladiator, sound on.",
    "Aréna battle animácie: 🏟️ Gladiátorská, zvuk vypnutý.":
        "Battle animation arena: 🏟️ Gladiator, sound off.",
    "Aréna battle animácie: 🌙 Nočná, zvuk zapnutý.":
        "Battle animation arena: 🌙 Night, sound on.",
    "Aréna battle animácie: 🌙 Nočná, zvuk vypnutý.":
        "Battle animation arena: 🌙 Night, sound off.",
    "Aréna battle animácie: ❄️ Zimná, zvuk zapnutý.":
        "Battle animation arena: ❄️ Winter, sound on.",
    "Aréna battle animácie: ❄️ Zimná, zvuk vypnutý.":
        "Battle animation arena: ❄️ Winter, sound off.",
    "Aréna battle animácie: 🌋 Lávová, zvuk zapnutý.":
        "Battle animation arena: 🌋 Lava, sound on.",
    "Aréna battle animácie: 🌋 Lávová, zvuk vypnutý.":
        "Battle animation arena: 🌋 Lava, sound off.",
    "🏟️ Gladiátorská": "🏟️ Gladiator",
    "🌙 Nočná": "🌙 Night",
    "❄️ Zimná": "❄️ Winter",
    "🌋 Lávová": "🌋 Lava",
    "Šance giveaway: rovnaká šanca pre všetkých.":
        "Giveaway chances: equal chance for everyone.",
    "Šance giveaway podľa tieru suba: "
    "Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×.":
        "Giveaway chances by sub tier: "
        "Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×.",
    "Tier musí byť 0–3 (0 = bez tieru).":
        "Tier must be 0–3 (0 = no tier).",
    " (Backend zatiaľ nepozná tiery, "
    "uložené len ako sub/nie sub.)":
        " (The backend does not know tiers yet, "
        "saved only as sub/not sub.)",
    "{message} (Backend zatiaľ nepozná tiery, "
    "uložené len ako sub/nie sub.)":
        "{message} (The backend does not know tiers yet, "
        "saved only as sub/not sub.)",
    "Nastavenie tieru nie je dostupné.":
        "Setting the tier is not available.",
    "Neznáma akcia.": "Unknown action.",
    " ⚠️ Pozor: žiadna platforma nie je zapnutá "
    "(kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu "
    "prihlásiť.":
        " ⚠️ Warning: no platform is enabled "
        "(📊 Overview category, Platforms section), viewers cannot "
        "enter yet.",
    "{message} ⚠️ Pozor: žiadna platforma nie je zapnutá "
    "(kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu "
    "prihlásiť.":
        "{message} ⚠️ Warning: no platform is enabled "
        "(📊 Overview category, Platforms section), viewers cannot "
        "enter yet.",
    "Battle animácia spustená ({seconds} s), výherca "
    "@{winner} sa oznámi po nej.":
        "Battle animation started ({seconds} s), winner "
        "@{winner} will be announced after it.",
    "Nákup označený ako vybavený.": "Purchase marked as handled.",
    "Nákup sa nenašiel.": "Purchase not found.",
    "🌙 Test z N1GHT Bot appky – Discord modul funguje!":
        "🌙 Test from the N1GHT Bot app – the Discord module works!",
    "Testovacia správa odoslaná na Discord.":
        "Test message sent to Discord.",
    "Test zlyhal – skontroluj token, ID kanála "
    "a oprávnenia bota (pozri Logy).":
        "The test failed – check the token, channel ID and bot "
        "permissions (see Logs).",
    "Zvuk {name} zaradený do widgetu.":
        "Sound {name} queued in the widget.",
    "Zvuk sa nepodarilo zaradiť: neznámy zvuk":
        "Could not queue the sound: unknown sound",
    "Zvuk sa nepodarilo zaradiť: zvuky majú cooldown, skús o {wait} s":
        "Could not queue the sound: sounds are on cooldown, "
        "try again in {wait} s",
    "Zvuk sa nepodarilo zaradiť: tvoj ďalší zvuk bude možný o {wait} s":
        "Could not queue the sound: your next sound will be "
        "possible in {wait} s",
    "Zvuk sa nepodarilo zaradiť: {reason}":
        "Could not queue the sound: {reason}",
    "Vypnutie je povolené len lokálne z tohto počítača.":
        "Shutdown is only allowed locally from this computer.",
    "Bot sa vypína.": "The bot is shutting down.",
    "Heslo ešte nie je nastavené.": "No password is set yet.",
    "Príliš veľa zlých pokusov. Skús znova o {seconds} s.":
        "Too many failed attempts. Try again in {seconds} s.",
    "Nesprávne heslo.": "Incorrect password.",
    "Heslo už je nastavené, prihlás sa.":
        "A password is already set, please sign in.",
    "Vytvorenie hesla je dostupné len v server režime.":
        "Creating a password is only available in server mode.",
    "Nesprávny setup kód.": "Incorrect setup code.",
    "Heslá sa nezhodujú.": "The passwords do not match.",
    "Súčasné heslo nesedí.": "The current password is incorrect.",
    "Nové heslá sa nezhodujú.": "The new passwords do not match.",
    # dashboard log lines shown in the Logs view
    "Setup uložený lokálne do .env.": "Setup saved locally to .env.",
    "Import nastavení zo starého priečinka: {files}":
        "Imported settings from the old folder: {files}",
    "Vypínam bota (stop-windows.bat).":
        "Shutting down the bot (stop-windows.bat).",
    "Prihlásenie do dashboardu.": "Dashboard sign-in.",
    "Neúspešný pokus o prihlásenie do dashboardu.":
        "Failed dashboard sign-in attempt.",
    "Heslo dashboardu vytvorené cez setup kód.":
        "Dashboard password created via the setup code.",
    "Heslo dashboardu zmenené.": "Dashboard password changed.",
    "[kick] webhook {event} odmietnutý: neplatný podpis.":
        "[kick] webhook {event} rejected: invalid signature.",
    "[kick] webhook prijatý: chat správa od @{user}: {content}":
        "[kick] webhook received: chat message from @{user}: {content}",
    "[kick] webhook prijatý: {event}":
        "[kick] webhook received: {event}",
    "[kick] spracovanie webhooku {event} zlyhalo: {error}":
        "[kick] processing webhook {event} failed: {error}",
    "N1GHT Bot aplikácia: http://{host}:{port}  (Ctrl+C = koniec)":
        "N1GHT Bot app: http://{host}:{port}  (Ctrl+C = quit)",

    # ------------------------------------------------- auth.py messages
    "Heslo musí mať aspoň {length} znakov.":
        "The password must be at least {length} characters.",
    "Heslo musí mať aspoň 8 znakov.":
        "The password must be at least 8 characters.",
    "Heslo dashboardu je nastavené.": "The dashboard password is set.",

    # ---------------------------------------------- desktop.py (autostart)
    "Autostart je dostupný len vo Windowse.":
        "Autostart is only available on Windows.",
    "Autostart sa nepodarilo nastaviť: {error}":
        "Could not set up autostart: {error}",
    "Appka sa spustí sama po prihlásení do Windows.":
        "The app will start by itself after signing in to Windows.",
    "Autostart po prihlásení je vypnutý.":
        "Autostart after sign-in is off.",

    # ----------------------------------------------------- oauth.py / tunnel
    "Neznáma platforma {platform}.": "Unknown platform {platform}.",
    "Najprv vyplň a ulož {platform} Client ID a Client Secret.":
        "First fill in and save the {platform} Client ID and "
        "Client Secret.",
    "Autorizácia vypršala alebo nesedí – skús Pripojiť znova.":
        "The authorization expired or does not match – try "
        "Connect again.",
    "Výmena kódu zlyhala (HTTP {status}). Skontroluj Client ID/Secret "
    "a redirect URI v nastaveniach aplikácie.":
        "Code exchange failed (HTTP {status}). Check the Client "
        "ID/Secret and redirect URI in the app settings.",
    "{platform} je pripojený. Tokeny sú uložené lokálne a budú sa "
    "samy obnovovať.":
        "{platform} is connected. Tokens are stored locally and "
        "will refresh themselves.",
    "{platform} je pripojený. Tokeny sú uložené lokálne a budú sa "
    "samy obnovovať. Platforma {platform2} je zároveň zapnutá "
    "v kategórii 📊 Prehľad (sekcia Platformy).":
        "{platform} is connected. Tokens are stored locally and "
        "will refresh themselves. Platform {platform2} is now also "
        "enabled in the 📊 Overview category (Platforms section).",
    "Najprv pripoj Kick (tlačidlo Pripojiť Kick).":
        "Connect Kick first (the Connect Kick button).",
    "Chýba verejná HTTPS URL. Spusti tunel nižšie alebo vlož "
    "vlastnú URL a ulož – bez nej Kick nevie, kam posielať správy.":
        "The public HTTPS URL is missing. Start the tunnel below or "
        "enter your own URL and save – without it Kick does not "
        "know where to send messages.",
    "Webhooky zaregistrované.": "Webhooks registered.",
    " Kick potvrdil odbery: {events}.":
        " Kick confirmed the subscriptions: {events}.",
    " Nezabudni v Kick Developer nastaveniach aplikácie zapnúť "
    "webhooky a nastaviť URL na {url}/webhook/kick":
        " Don't forget to enable webhooks in the Kick Developer app "
        "settings and set the URL to {url}/webhook/kick",
    "Webhooky zaregistrované. Nezabudni v Kick Developer "
    "nastaveniach aplikácie zapnúť webhooky a nastaviť URL na "
    "{url}/webhook/kick":
        "Webhooks registered. Don't forget to enable webhooks in "
        "the Kick Developer app settings and set the URL to "
        "{url}/webhook/kick",
    "Webhooky zaregistrované. Kick potvrdil odbery: {events}. "
    "Nezabudni v Kick Developer nastaveniach aplikácie zapnúť "
    "webhooky a nastaviť URL na {url}/webhook/kick":
        "Webhooks registered. Kick confirmed the subscriptions: "
        "{events}. Don't forget to enable webhooks in the Kick "
        "Developer app settings and set the URL to "
        "{url}/webhook/kick",
    "Webhooky zaregistrované. Nezabudni v Kick Developer "
    "nastaveniach aplikácie zapnúť webhooky a nastaviť URL na "
    "{url}/webhook/kick Platforma kick je zároveň zapnutá "
    "v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).":
        "Webhooks registered. Don't forget to enable webhooks in "
        "the Kick Developer app settings and set the URL to "
        "{url}/webhook/kick Platform kick is now also enabled in "
        "the 📊 Overview category (without that, the bot ignores "
        "commands).",
    "Webhooky zaregistrované. Kick potvrdil odbery: {events}. "
    "Nezabudni v Kick Developer nastaveniach aplikácie zapnúť "
    "webhooky a nastaviť URL na {url}/webhook/kick Platforma kick "
    "je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot "
    "príkazy ignoruje).":
        "Webhooks registered. Kick confirmed the subscriptions: "
        "{events}. Don't forget to enable webhooks in the Kick "
        "Developer app settings and set the URL to "
        "{url}/webhook/kick Platform kick is now also enabled in "
        "the 📊 Overview category (without that, the bot ignores "
        "commands).",
    "Registrácia webhookov zlyhala (HTTP {status}). Skontroluj, či "
    "má aplikácia zapnuté webhooky a scope events:subscribe.":
        "Webhook registration failed (HTTP {status}). Check that "
        "the app has webhooks enabled and the events:subscribe "
        "scope.",
    "ngrok statická doména nie je platná. Vlož len "
    "doménu z ngrok dashboardu, napr. "
    "nieco.ngrok-free.app (bez cesty /webhook/kick).":
        "The ngrok static domain is not valid. Enter only the "
        "domain from the ngrok dashboard, e.g. "
        "something.ngrok-free.app (without the /webhook/kick path).",
    "Tunel už beží na pevnej adrese {url}. "
    "Webhook URL sa po reštarte nemení.":
        "The tunnel is already running at the fixed address {url}. "
        "The webhook URL does not change after a restart.",
    "Tunel už beží: {url}": "The tunnel is already running: {url}",
    "ngrok nie je nainštalovaný alebo ho aplikácia "
    "nevie nájsť. Vo Windowse ho nainštaluj príkazom "
    "`winget install ngrok -s msstore` (alebo z "
    "ngrok.com/download/windows), reštartuj N1GHT Bot "
    "a skús znova. Ak chceš zatiaľ cloudflared, "
    "vymaž pole ngrok statická doména a ulož Setup.":
        "ngrok is not installed or the app cannot find it. On "
        "Windows install it with `winget install ngrok -s msstore` "
        "(or from ngrok.com/download/windows), restart N1GHT Bot "
        "and try again. If you want cloudflared for now, clear "
        "the ngrok static domain field and save Setup.",
    "cloudflared nie je nainštalovaný. Stiahni ho z "
    "developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads "
    "alebo vyplň ngrok statickú doménu a authtoken v Setupe.":
        "cloudflared is not installed. Download it from "
        "developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads "
        "or fill in the ngrok static domain and authtoken in Setup.",
    "Chýba ngrok authtoken. Skopíruj ho z "
    "dashboard.ngrok.com (Your Authtoken), vlož ho "
    "do Setupu a ulož. Nikdy ho neposielaj do chatu.":
        "The ngrok authtoken is missing. Copy it from "
        "dashboard.ngrok.com (Your Authtoken), paste it into "
        "Setup and save. Never send it to chat.",
    "Tunel ({provider}) sa nepodarilo spustiť: {error}":
        "Could not start the tunnel ({provider}): {error}",
    "Tunel beží na pevnej adrese {url} – "
    "webhook URL {url2}/webhook/kick nastav "
    "v Kick Developer aplikácii len raz a potom "
    "klikni Zaregistrovať webhooky. Po reštarte "
    "bota sa tunel spustí sám, URL sa nezmení.":
        "The tunnel is running at the fixed address {url} – set "
        "the webhook URL {url2}/webhook/kick in the Kick Developer "
        "app just once and then click Register webhooks. After a "
        "bot restart the tunnel starts by itself, the URL does "
        "not change.",
    "Tunel beží: {url} – túto URL nastav v Kick "
    "Developer aplikácii ako webhook URL + /webhook/kick "
    "a potom klikni Zaregistrovať webhooky.":
        "The tunnel is running: {url} – set this URL in the Kick "
        "Developer app as the webhook URL + /webhook/kick and then "
        "click Register webhooks.",
    "ngrok tunel sa nepodarilo spustiť. Skontroluj, či "
    "statická doména a authtoken patria k tomu istému "
    "ngrok účtu a či už doménu nepoužíva iný ngrok "
    "proces.":
        "Could not start the ngrok tunnel. Check that the static "
        "domain and authtoken belong to the same ngrok account "
        "and that no other ngrok process is using the domain.",
    " ngrok hlási: {detail}": " ngrok reports: {detail}",
    "ngrok tunel sa nepodarilo spustiť. Skontroluj, či "
    "statická doména a authtoken patria k tomu istému "
    "ngrok účtu a či už doménu nepoužíva iný ngrok "
    "proces. ngrok hlási: {detail}":
        "Could not start the ngrok tunnel. Check that the static "
        "domain and authtoken belong to the same ngrok account "
        "and that no other ngrok process is using the domain. "
        "ngrok reports: {detail}",
    "Tunel sa nepodarilo spustiť (URL neprišla). Skontroluj "
    "pripojenie a skús znova.":
        "Could not start the tunnel (no URL arrived). Check your "
        "connection and try again.",

    # ------------------------------------------------------- updater.py
    "Kontrola aktualizácií zlyhala: {error}":
        "Update check failed: {error}",
    "Dostupná aktualizácia {version} (aktuálna {current}).":
        "Update {version} available (current {current}).",
    "Aktualizácia jedným kliknutím funguje len "
    "v nainštalovanej appke (N1GHT-Bot.exe).":
        "One-click updating only works in the installed app "
        "(N1GHT-Bot.exe).",
    "Aktualizácia už prebieha.": "An update is already in progress.",
    "Žiadna novšia verzia nie je dostupná.":
        "No newer version is available.",
    "Sťahujem aktualizáciu {version}…": "Downloading update {version}…",
    "Stiahnutý súbor nesedí s checksumom, "
    "aktualizáciu som zrušil. Stará verzia "
    "beží ďalej.":
        "The downloaded file does not match the checksum, I "
        "cancelled the update. The old version keeps running.",
    'Aktualizácia zlyhala: pomocný skript nenabehol. Stará verzia beží ďalej.': 'Update failed: the helper script did not start. The old version keeps running.',
    "Aktualizácia {version} stiahnutá a overená, "
    "appka sa reštartuje.":
        "Update {version} downloaded and verified, the app will "
        "restart.",
    "Aktualizácia {version} je stiahnutá. Appka sa teraz reštartuje.":
        "Update {version} is downloaded. The app will now restart.",
    "Aktualizácia zlyhala": "Update failed",
    "Aktualizácia zlyhala: {error}. Stará verzia beží ďalej.":
        "Update failed: {error}. The old version keeps running.",

    # ------------------------------------------------------ importer.py
    "Zadaj cestu k starému priečinku bota.":
        "Enter the path to the old bot folder.",
    "Priečinok {path} neexistuje. Skontroluj cestu.":
        "Folder {path} does not exist. Check the path.",
    "To je priečinok tejto appky, nie starý "
    "priečinok. Vyber priečinok starého bota.":
        "That is this app's folder, not the old folder. Choose "
        "the old bot's folder.",
    "V tom priečinku som nenašiel žiadne nastavenia "
    "(.env, config.json, points.json). "
    "Vyber priečinok, kde bol starý bot.":
        "I found no settings in that folder "
        "(.env, config.json, points.json). "
        "Choose the folder where the old bot was.",
    "Importované: {files}. "
    "Teraz appku zavri a znova otvor, aby sa pripojenia načítali. "
    "Potom môžeš starý priečinok pokojne vymazať.":
        "Imported: {files}. "
        "Now close the app and open it again so the connections "
        "load. Then you can safely delete the old folder.",

    # ------------------------------------------- platform states (adapters)
    "nepripojený – vyplň Setup a klikni Pripojiť Kick":
        "not connected – fill in Setup and click Connect Kick",
    "pripojený, ale chýba verejná URL pre webhooky (Setup)":
        "connected, but the public URL for webhooks is missing "
        "(Setup)",
    "pripravený": "ready",
    "pripojený (EventSub, chat beží)":
        "connected (EventSub, chat running)",
    "pripojený (EventSub), ale odber chatu zlyhal – pozri Logy":
        "connected (EventSub), but the chat subscription failed – "
        "see Logs",
    "pripojený, dopĺňam ID kanála/bota – ak to trvá, pozri Logy":
        "connected, filling in the channel/bot ID – if it takes "
        "long, see Logs",
    "nepripojený – vyplň Setup a klikni Pripojiť Twitch":
        "not connected – fill in Setup and click Connect Twitch",
    "nepripojený – vyplň Setup a klikni Pripojiť YouTube":
        "not connected – fill in Setup and click Connect YouTube",
    "pripojený, čaká na livestream (liveChatId nájde sám)":
        "connected, waiting for a livestream (it finds the "
        "liveChatId itself)",
    "pripravený (live chat beží)": "ready (live chat running)",
    # adapter log lines shown in the Logs view
    "[kick] správa neodoslaná – chýba token (pripoj Kick v Setup).":
        "[kick] message not sent – token missing (connect Kick in "
        "Setup).",
    "[kick] správa neodoslaná – nepoznám ID kanála {channel} "
    "(broadcaster_user_id). Skontroluj názov kanála v kategórii "
    "📊 Prehľad (sekcia Platformy) a pripojenie Kicku.":
        "[kick] message not sent – I don't know the channel ID "
        "{channel} (broadcaster_user_id). Check the channel name "
        "in the 📊 Overview category (Platforms section) and the "
        "Kick connection.",
    "[kick] odoslanie správy ZLYHALO: HTTP {status}, "
    "is_sent={sent}, broadcaster_user_id={broadcaster}, "
    "odpoveď Kick API: {detail}":
        "[kick] sending the message FAILED: HTTP {status}, "
        "is_sent={sent}, broadcaster_user_id={broadcaster}, "
        "Kick API response: {detail}",
    "[kick] zmazanie správy zlyhalo: HTTP {status}, "
    "odpoveď Kick API: {detail}":
        "[kick] deleting the message failed: HTTP {status}, "
        "Kick API response: {detail}",
    "[kick] ID kanála {channel} sa nepodarilo overiť cez API "
    "(HTTP {status}: {detail}); použijem uložené ID {saved}.":
        "[kick] could not verify the channel ID {channel} via the "
        "API (HTTP {status}: {detail}); using the saved ID {saved}.",
    "[kick] ID kanála {channel} opravené na {resolved} (predtým "
    "uložené {saved} – to bolo pravdepodobne ID bot účtu, správy "
    "chodili do jeho chatu).":
        "[kick] channel ID {channel} corrected to {resolved} "
        "(previously saved {saved} – that was probably the bot "
        "account ID, messages went to its chat).",
    "[kick] ID kanála z webhooku: {webhook} (uložené bolo {saved}) "
    "– opravujem, odpovede pôjdu do tohto kanála.":
        "[kick] channel ID from the webhook: {webhook} (saved was "
        "{saved}) – fixing it, replies will go to this channel.",
    "nič": "nothing",
    "[twitch] správa neodoslaná – chýba token (pripoj Twitch "
    "v Setupe).":
        "[twitch] message not sent – token missing (connect "
        "Twitch in Setup).",
    "[twitch] správa neodoslaná – nepoznám ID kanála {channel} "
    "alebo ID bota. Pozri Logy vyššie.":
        "[twitch] message not sent – I don't know the channel ID "
        "{channel} or the bot ID. See the Logs above.",
    "[twitch] odoslanie správy ZLYHALO: HTTP {status}, "
    "is_sent={sent}, odpoveď Twitch API: {detail}":
        "[twitch] sending the message FAILED: HTTP {status}, "
        "is_sent={sent}, Twitch API response: {detail}",
    "[twitch] zmazanie správy zlyhalo: HTTP {status}, {detail}":
        "[twitch] deleting the message failed: HTTP {status}, "
        "{detail}",
    "[twitch] ID bot účtu sa nepodarilo zistiť (HTTP {status}: "
    "{detail}). Skús znova Pripojiť Twitch v Setupe.":
        "[twitch] could not find the bot account ID (HTTP "
        "{status}: {detail}). Try Connect Twitch in Setup again.",
    "[twitch] ID kanála {channel} sa nepodarilo zistiť (HTTP "
    "{status}: {detail}). Skontroluj názov Twitch kanála "
    "v kategórii 📊 Prehľad (sekcia Platformy).":
        "[twitch] could not find the channel ID {channel} (HTTP "
        "{status}: {detail}). Check the Twitch channel name in "
        "the 📊 Overview category (Platforms section).",
    "[twitch] ID bot účtu doplnené: {id} ({login}).":
        "[twitch] bot account ID filled in: {id} ({login}).",
    "[twitch] ID kanála {channel} doplnené: {id} (predtým uložené "
    "{saved}).":
        "[twitch] channel ID {channel} filled in: {id} (previously "
        "saved {saved}).",
    "[twitch] čakám na pripojenie v Setupe (chýba token/Client ID).":
        "[twitch] waiting for connection in Setup (token/Client "
        "ID missing).",
    "[twitch] čakám na ID kanála/bota – bez nich EventSub chat "
    "nebeží a príkazy nefungujú. Dôvod je v Logoch vyššie.":
        "[twitch] waiting for the channel/bot ID – without them "
        "the EventSub chat does not run and commands don't work. "
        "The reason is in the Logs above.",
    "[twitch] EventSub pripojený, chat kanála {channel} beží – "
    "príkazy ako !discord majú fungovať.":
        "[twitch] EventSub connected, chat of channel {channel} "
        "is running – commands like !discord should work.",
    "[twitch] EventSub žiada reconnect – prepájam sa.":
        "[twitch] EventSub asks for a reconnect – reconnecting.",
    "[twitch] EventSub odber {type} zaregistrovaný (HTTP {status}).":
        "[twitch] EventSub subscription {type} registered (HTTP "
        "{status}).",
    "[twitch] EventSub odber chatu ZLYHAL: HTTP {status}, odpoveď "
    "Twitch API: {detail}. Príkazy nebudú fungovať. Skontroluj: "
    "bot je moderátor kanála {channel} (alebo kanál autorizoval "
    "aplikáciu), pripojenie v Setupe je ako bot účet a má scope "
    "user:read:chat – pri pochybnostiach klikni znova Pripojiť "
    "Twitch.":
        "[twitch] EventSub chat subscription FAILED: HTTP "
        "{status}, Twitch API response: {detail}. Commands will "
        "not work. Check: the bot is a moderator of channel "
        "{channel} (or the channel authorized the app), the "
        "connection in Setup is as the bot account and has the "
        "user:read:chat scope – if in doubt, click Connect Twitch "
        "again.",
    "[twitch] voliteľný EventSub odber {type} neprešiel: HTTP "
    "{status}, {detail}. Chat a príkazy tým nie sú dotknuté.":
        "[twitch] optional EventSub subscription {type} did not "
        "go through: HTTP {status}, {detail}. Chat and commands "
        "are not affected.",
    "[twitch] odber {type} bol zrušený ({status}). Ak ide o chat, "
    "skús znova Pripojiť Twitch a skontroluj moderátora bota.":
        "[twitch] subscription {type} was revoked ({status}). If "
        "it is the chat one, try Connect Twitch again and check "
        "the bot's moderator status.",
    "[youtube] správa neodoslaná – chýba token alebo nebeží "
    "livestream.":
        "[youtube] message not sent – token missing or no "
        "livestream is running.",
    "[youtube] livestream nájdený, live chat beží – príkazy majú "
    "fungovať.":
        "[youtube] livestream found, live chat running – commands "
        "should work.",
    "[youtube] live chat nedostupný (HTTP {status}) – čakám na "
    "livestream. Ak stream beží, skontroluj pripojenie YouTube "
    "v Setupe a kvótu API.":
        "[youtube] live chat unavailable (HTTP {status}) – waiting "
        "for a livestream. If the stream is running, check the "
        "YouTube connection in Setup and the API quota.",

    # -------------------------------------- Discord module state and logs
    "nepripojený – vlož Discord bot token v Setupe":
        "not connected – enter the Discord bot token in Setup",
    "vypnutý (zapni ho v kategórii Discord)":
        "off (turn it on in the Discord category)",
    "pripojený ako {user}": "connected as {user}",
    "token Discord odmietol (HTTP {status})":
        "Discord rejected the token (HTTP {status})",
    "chyba: token Discord odmietol (HTTP {status})":
        "error: Discord rejected the token (HTTP {status})",
    "chyba: {error}": "error: {error}",
    "pripája sa…": "connecting…",
    "[discord] správa sa nepodarilo odoslať (HTTP {status}: "
    "{detail}). Skontroluj ID kanála a oprávnenia bota.":
        "[discord] could not send the message (HTTP {status}: "
        "{detail}). Check the channel ID and bot permissions.",
    "[discord] modul pripojený ako {user} ({count} serverov).":
        "[discord] module connected as {user} ({count} servers).",
    "[discord] uvítaný nový člen {user}.":
        "[discord] welcomed new member {user}.",
    "[discord] live oznámenie odoslané ({platform}: {channel}).":
        "[discord] live announcement sent ({platform}: {channel}).",
    "[discord] gateway chyba: {error} – reconnect o 15 s.":
        "[discord] gateway error: {error} – reconnect in 15 s.",
    "[discord] live kontrola zlyhala: {error}":
        "[discord] live check failed: {error}",
    # Discord module default chat texts
    "🔴 {channel} je práve live na {platform}!":
        "🔴 {channel} is live now on {platform}!",
    "🏓 Pong! N1GHT Bot beží.": "🏓 Pong! N1GHT Bot is running.",
    "🎮 Príkazy: {prefix}ping": "🎮 Commands: {prefix}ping",
    "Vitaj na serveri, {user}! 🌙": "Welcome to the server, {user}! 🌙",

    # ------------------------------------------------ widgets.py (Spotify)
    "Now playing pre OBS – Browser Source "
    "http://127.0.0.1:8888/ (520×140).":
        "Now playing for OBS – Browser Source "
        "http://127.0.0.1:8888/ (520×140).",
    "Widgety sú v server režime vypnuté – Spotify "
    "widget beží na tvojom PC pri OBS a spúšťa ho "
    "lokálna aplikácia bota.":
        "Widgets are disabled in server mode – the Spotify widget "
        "runs on your PC next to OBS and is started by the local "
        "bot app.",
    "beží (spustený botom) na {url}":
        "running (started by the bot) at {url}",
    "spúšťa sa…": "starting…",
    "beží na {url} (spustený mimo bota – "
    "bot druhú kópiu nespustí)":
        "running at {url} (started outside the bot – the bot will "
        "not start a second copy)",
    "nebeží": "not running",
    "{name}: nastavená cesta „{path}“ "
    "neobsahuje {script}. Oprav ju v dashboarde "
    "v kategórii 🧩 Widgety.":
        "{name}: the configured path “{path}” does not contain "
        "{script}. Fix it in the dashboard in the 🧩 Widgets "
        "category.",
    "{name} sa nenašiel – priečinok {names} má byť "
    "vedľa priečinka bota (alebo cestu nastav v dashboarde "
    "v kategórii 🧩 Widgety).":
        "{name} was not found – the {names} folder should be next "
        "to the bot folder (or set the path in the dashboard in "
        "the 🧩 Widgets category).",
    "{name} už beží (spustený botom).":
        "{name} is already running (started by the bot).",
    "{name}: nenašiel sa Python na spustenie "
    "widgetu. Nainštaluj Python 3 z python.org a zaškrtni "
    "„Add python.exe to PATH“.":
        "{name}: Python to run the widget was not found. Install "
        "Python 3 from python.org and tick "
        "“Add python.exe to PATH”.",
    "{name} sa nepodarilo spustiť: {error}":
        "Could not start {name}: {error}",
    "{name} zastavený.": "{name} stopped.",
    "{name} spustený z {path} – {url}":
        "{name} started from {path} – {url}",
    "Neznámy widget.": "Unknown widget.",
    "{name} už beží (spustený mimo bota), bot ho nechá tak a sleduje.":
        "{name} is already running (started outside the bot), the "
        "bot will leave it and watch it.",
    "{name} už beží (spustený mimo bota), bot druhú kópiu "
    "nespustí a len ho sleduje.":
        "{name} is already running (started outside the bot), the "
        "bot will not start a second copy and will only watch it.",
    "{name} beží mimo bota – bot ho už nebude sledovať ani "
    "reštartovať. Zastavíš ho zatvorením jeho okna.":
        "{name} is running outside the bot – the bot will no "
        "longer watch or restart it. Stop it by closing its "
        "window.",
    "{name} nebeží.": "{name} is not running.",
    "Autostart widgetu: {message}": "Widget autostart: {message}",
    "{name} prestal bežať, bot ho spúšťa znova.":
        "{name} stopped running, the bot is starting it again.",
    "{name} opakovane padá (kód {code}), "
    "bot ho už neskúša reštartovať. Pozri logy vyššie.":
        "{name} keeps crashing (code {code}), the bot will not "
        "try to restart it anymore. See the logs above.",
    "{name} skončil (kód {code})":
        "{name} exited (code {code})",
    "{name} skončil (kód {code}) – reštart {restarts}/{max} "
    "o {delay} s.":
        "{name} exited (code {code}) – restart {restarts}/{max} "
        "in {delay} s.",
    "{name} skončil (kód {code}): {tail} – reštart "
    "{restarts}/{max} o {delay} s.":
        "{name} exited (code {code}): {tail} – restart "
        "{restarts}/{max} in {delay} s.",
    " – reštart {restarts}/{max} o {delay} s.":
        " – restart {restarts}/{max} in {delay} s.",
    "{name} beží na {url}": "{name} is running at {url}",

    # ------------------------------------------------------------ bot.py
    "Konfigurácia načítaná znova z dashboardu.":
        "Configuration reloaded from the dashboard.",
    "Platforma {platform} zapnutá (kategória 📊 Prehľad, "
    "sekcia Platformy).":
        "Platform {platform} enabled (📊 Overview category, "
        "Platforms section).",
    "{name}: nastavenia uložené, widget beží.":
        "{name}: settings saved, the widget is running.",
    "{name}: autostart vypnutý. Bežiaci widget zostáva "
    "bežať, zastavíš ho tlačidlom Zastaviť.":
        "{name}: autostart off. The running widget keeps running, "
        "stop it with the Stop button.",
    "Tunel beží, po štarte bota sa spustí sám.":
        "The tunnel is running, after a bot restart it will start "
        "by itself.",
    "Automatické spúšťanie tunela zapnuté – tunel "
    "sa spúšťa (ak je v Setupe ngrok doména "
    "+ authtoken).":
        "Automatic tunnel start is on – the tunnel is starting "
        "(if the ngrok domain + authtoken are in Setup).",
    "Automatické spúšťanie tunela vypnuté. Bežiaci "
    "tunel zostáva bežať do vypnutia bota.":
        "Automatic tunnel start is off. The running tunnel keeps "
        "running until the bot shuts down.",
    "N1GHT Bot beží. Pripojenie platforiem: kategória 🔌 Setup "
    "v aplikácii.":
        "N1GHT Bot is running. Platform connections: the "
        "🔌 Setup category in the app.",
    "Tunel sa sám nespustí – v kategórii "
    "🔌 Setup chýba ngrok doména alebo "
    "authtoken. Po vyplnení sa spustí sám.":
        "The tunnel will not start by itself – the ngrok domain "
        "or authtoken is missing in the 🔌 Setup category. Once "
        "filled in, it will start by itself.",
    "[{platform}] časovaná správa odoslaná":
        "[{platform}] timed message sent",
    "Loyalty: body pripísané {count} aktívnym divákom.":
        "Loyalty: points credited to {count} active viewers.",
    "[{platform}] príkaz od @{user} ignorovaný – "
    "platforma {platform2} je vypnutá. Zapni ju v dashboarde "
    "v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť "
    "nastavenia.":
        "[{platform}] command from @{user} ignored – platform "
        "{platform2} is disabled. Enable it in the dashboard in "
        "the 📊 Overview category (Platforms section) and click "
        "Save settings.",
    "[{platform}] moderácia {action} @{user}: {reason}":
        "[{platform}] moderation {action} @{user}: {reason}",
    "[{platform}] zmazanie správy @{user} sa nepodarilo (bot musí "
    "byť moderátor; YouTube mazanie vyžaduje moderátora live "
    "chatu).":
        "[{platform}] deleting @{user}'s message failed (the bot "
        "must be a moderator; YouTube deletion requires a live "
        "chat moderator).",
    "[{platform}] timeout @{user} sa nepodarilo (chýba ID "
    "používateľa alebo oprávnenie moderátora).":
        "[{platform}] timeout of @{user} failed (user ID or "
        "moderator permission missing).",
    "[{platform}] uvítaný nový divák @{user}":
        "[{platform}] welcomed new viewer @{user}",
    "[{platform}] uvítanie @{user} sa nepodarilo odoslať (pozri "
    "Logy vyššie).":
        "[{platform}] could not send the welcome to @{user} (see "
        "the Logs above).",
    "[{platform}] príkaz od @{user} -> odpoveď odoslaná":
        "[{platform}] command from @{user} -> reply sent",
    "[{platform}] príkaz od @{user} prijatý, ale odoslanie "
    "odpovede zlyhalo (pozri Logy / HTTP chybu vyššie). Skontroluj "
    "pripojenie platformy v Setup.":
        "[{platform}] command from @{user} received, but sending "
        "the reply failed (see Logs / the HTTP error above). "
        "Check the platform connection in Setup.",
    "[{platform}] príkaz od @{user} prijatý, ale bez odpovede "
    "(neznámy príkaz, cooldown alebo vypnutý príkaz pre túto "
    "platformu).":
        "[{platform}] command from @{user} received, but no reply "
        "(unknown command, cooldown or the command is disabled "
        "for this platform).",
    "[{platform}] udalosť {event} ignorovaná – platforma "
    "je vypnutá (kategória 📊 Prehľad v dashboarde).":
        "[{platform}] event {event} ignored – the platform is "
        "disabled (📊 Overview category in the dashboard).",
    "Udalosť {event}: @{user}": "Event {event}: @{user}",
    "[{platform}] raid shoutout odoslaný":
        "[{platform}] raid shoutout sent",
    "[{platform}] raid shoutout sa nepodarilo odoslať (pozri Logy "
    "vyššie).":
        "[{platform}] could not send the raid shoutout (see the "
        "Logs above).",
    "[{platform}] follow shoutout odoslaný":
        "[{platform}] follow shoutout sent",
    "[{platform}] follow shoutout sa nepodarilo odoslať (pozri "
    "Logy vyššie).":
        "[{platform}] could not send the follow shoutout (see the "
        "Logs above).",
    "🎬 Nový klip od @{user}: {url}": "🎬 New clip from @{user}: {url}",

    # --------------------------------- follower goal / sound alert labels
    "Cieľ followerov": "Follower goal",
    "ručne": "manually",
    "🎺 Fanfára": "🎺 Fanfare",
    "🥁 Bubny (drumroll)": "🥁 Drums (drumroll)",
    "🔔 Zvonček": "🔔 Bell",
    "🪙 Minca (coin)": "🪙 Coin",
    "👏 Potlesk": "👏 Applause",
    "neznámy zvuk": "unknown sound",
    "zvuky majú cooldown, skús o {wait} s":
        "sounds are on cooldown, try again in {wait} s",
    "tvoj ďalší zvuk bude možný o {wait} s":
        "your next sound will be possible in {wait} s",

    # ---------------------------------------------------------- clips.py
    "klipy môžu vytvárať len moderátori":
        "only moderators can create clips",
    "klipy môžu vytvárať len subovia/členovia a moderátori":
        "only subs/members and moderators can create clips",
    "@{user}, ďalší klip bude možný o {left} s.":
        "@{user}, the next clip will be possible in {left} s.",
    "@{user}, Kick zatiaľ nemá oficiálne API na tvorbu klipov pre "
    "botov, klip sprav tlačidlom Clip priamo na stránke streamu. 🎬":
        "@{user}, Kick has no official clip API for bots yet, make "
        "the clip with the Clip button right on the stream page. 🎬",
    "@{user}, YouTube nemá API na tvorbu klipov pre botov, klip "
    "sprav tlačidlom ✂️ pod videom. 🎬":
        "@{user}, YouTube has no clip API for bots, make the clip "
        "with the ✂️ button under the video. 🎬",
    "@{user}, Twitch nie je pripojený, klip sa nedá vytvoriť.":
        "@{user}, Twitch is not connected, the clip cannot be "
        "created.",
    "🎬 Klip vytvorený, @{user}! {url} (chvíľu môže trvať, kým sa "
    "spracuje)":
        "🎬 Clip created, @{user}! {url} (it may take a while to "
        "process)",
    "@{user}, klip sa nepodarilo vytvoriť: botovmu Twitch tokenu "
    "chýba oprávnenie clips:edit. Streamer musí v Setupe znova "
    "kliknúť Pripojiť Twitch a povoliť ho.":
        "@{user}, could not create the clip: the bot's Twitch "
        "token lacks the clips:edit permission. The streamer must "
        "click Connect Twitch in Setup again and allow it.",
    "@{user}, klip sa nedá vytvoriť – kanál práve nie je live "
    "alebo nemá VOD.":
        "@{user}, the clip cannot be created – the channel is not "
        "live right now or has no VOD.",
    "@{user}, klip sa nepodarilo vytvoriť (Twitch HTTP "
    "{status}{detail}).":
        "@{user}, could not create the clip (Twitch HTTP "
        "{status}{detail}).",

    # ------------------------------------------------ OBS widget HTML texts
    # follower-goal.html
    "N1GHT Bot – cieľ followerov": "N1GHT Bot – follower goal",
    "Cieľ": "Follower",
    "followerov": "goal",
    # sound-alerts.html
    "N1GHT Bot – zvukové alerty": "N1GHT Bot – sound alerts",
    "🔊 fanfara": "🔊 fanfare",
    "🔊 bubon": "🔊 drums",
    "🔊 zvon": "🔊 bell",
    "🔊 minca": "🔊 coin",
    "🔊 laser": "🔊 laser",
    "🔊 potlesk": "🔊 applause",
    # socials.html
    "N1GHT Socials rotátor": "N1GHT Socials rotator",
    # outro.html
    "N1GHT Outro titulky": "N1GHT Outro credits",
    "ĎAKUJEM ZA DNEŠNÝ STREAM": "THANK YOU FOR TODAY'S STREAM",
    "Donaty": "Donations",
    "Darované suby": "Gifted subs",
    "KICKs a bits": "KICKs and bits",
    "Noví subovia": "New subs",
    "Obnovené suby": "Renewed subs",
    "Noví followeri": "New followers",
    "Špeciálne poďakovanie": "Special thanks",
    "Ďakujem každému, kto dnes pozeral, písal do chatu a bol tu "
    "so mnou. ❤️":
        "Thank you to everyone who watched today, wrote in chat "
        "and was here with me. ❤️",
    "Vidíme sa nabudúce!": "See you next time!",
    "@celá N1GHT komunita": "@the whole N1GHT community",
    # giveaway-battle.html (canvas HUD, commentary, floaters)
    "ÚSKOK!": "DODGE!",
    "BLOK!": "BLOCK!",
    "KOMBO ×{combo}!": "COMBO ×{combo}!",
    "⭐ Subovia: tier 1 {tier1}× · tier 2 {tier2}× · tier 3 "
    "{tier3}× (zlaté brnenie)":
        "⭐ Subs: tier 1 {tier1}× · tier 2 {tier2}× · tier 3 "
        "{tier3}× (golden armor)",
    "⭐ Subovia majú {weight}× väčšiu šancu (zlaté brnenie podľa "
    "tieru)":
        "⭐ Subs have a {weight}× higher chance (golden armor by "
        "tier)",
    "Prihlasovanie uzavreté – losujeme čoskoro! ⚔️":
        "Entries closed – drawing soon! ⚔️",
    "Prihlás sa napísaním {keyword} do chatu!":
        "Enter by typing {keyword} in chat!",
    "👥 Účastníkov: {count}": "👥 Entrants: {count}",
    "Aréna čaká na bojovníkov…": "The arena is waiting for fighters…",
    "+{count} ďalších bojovníkov čaká mimo záberu":
        "+{count} more fighters waiting off-screen",
    "+{count} ďalších bojovníkov padlo mimo záberu":
        "+{count} more fighters fell off-screen",
    "Finálový duel – vyhráva posledný zostávajúci!":
        "Final duel – the last one standing wins!",
    "{count} bojovníkov vstupuje do arény – vyhráva posledný "
    "zostávajúci!":
        "{count} fighters enter the arena – the last one standing "
        "wins!",
    "🏆 Výherca!": "🏆 Winner!",
    "⚔️ Zostáva: {count}": "⚔️ Remaining: {count}",
    "BOJUJTE!": "FIGHT!",
    "🏆 VÝHERCA 🏆": "🏆 WINNER 🏆",
    "vyhráva 🎁 {prize}": "wins 🎁 {prize}",
    "vyhráva 🎁 Steam kľúč (ukážka)": "wins 🎁 Steam key (demo)",
    "🏆 Finále! {attacker} vs {victim} – kto vyhrá?":
        "🏆 Final! {attacker} vs {victim} – who will win?",
    "⚔️ {attacker} ide po {victim}!":
        "⚔️ {attacker} is going after {victim}!",
    # kill commentary, one template per kill line so the verb
    # translates too and names stay untouched
    "💀 {attacker} vyradil {victim}! Zostáva {left} bojovníkov":
        "💀 {attacker} eliminated {victim}! {left} fighters remain",
    "💀 {attacker} poslal k zemi {victim}! Zostáva {left} bojovníkov":
        "💀 {attacker} knocked {victim} down! {left} fighters remain",
    "💀 {attacker} knokautoval {victim}! Zostáva {left} bojovníkov":
        "💀 {attacker} knocked out {victim}! {left} fighters remain",
    "💀 {attacker} vyhodil z arény {victim}! Zostáva {left} "
    "bojovníkov":
        "💀 {attacker} threw {victim} out of the arena! {left} "
        "fighters remain",
    "💀 {attacker} rozsekal {victim}! Zostáva {left} bojovníkov":
        "💀 {attacker} slashed {victim} apart! {left} fighters remain",
    "💀 {attacker} odpálil {victim}! Zostáva {left} bojovníkov":
        "💀 {attacker} blasted {victim} away! {left} fighters remain",
    "💀 {attacker} poslal spať {victim}! Zostáva {left} bojovníkov":
        "💀 {attacker} put {victim} to sleep! {left} fighters remain",
    "🏆 {attacker} vyradil {victim} a vyhráva!":
        "🏆 {attacker} eliminated {victim} and wins!",
    "🏆 {attacker} poslal k zemi {victim} a vyhráva!":
        "🏆 {attacker} knocked {victim} down and wins!",
    "🏆 {attacker} knokautoval {victim} a vyhráva!":
        "🏆 {attacker} knocked out {victim} and wins!",
    "🏆 {attacker} vyhodil z arény {victim} a vyhráva!":
        "🏆 {attacker} threw {victim} out of the arena and wins!",
    "🏆 {attacker} rozsekal {victim} a vyhráva!":
        "🏆 {attacker} slashed {victim} apart and wins!",
    "🏆 {attacker} odpálil {victim} a vyhráva!":
        "🏆 {attacker} blasted {victim} away and wins!",
    "🏆 {attacker} poslal spať {victim} a vyhráva!":
        "🏆 {attacker} put {victim} to sleep and wins!",

    # --------------------------------- remaining log lines (Logs view)
    "Token {platform} obnovený cez refresh token.":
        "Token {platform} refreshed via the refresh token.",
    "Obnovenie tokenu {platform} zlyhalo (HTTP {status}).":
        "Refreshing the {platform} token failed (HTTP {status}).",
    "Kontrola tokenu {platform} zlyhala: {error}":
        "Checking the {platform} token failed: {error}",
    "Doplnenie ID po pripojení {platform} zlyhalo: {error}":
        "Filling in the ID after connecting {platform} failed: "
        "{error}",
    "ID Kick kanála {channel} sa nepodarilo zistiť (HTTP {status}) "
    "– doplní sa z prvého webhooku.":
        "Could not find the Kick channel ID {channel} (HTTP "
        "{status}) – it will be filled in from the first webhook.",
    "ID Twitch kanála {channel} sa nepodarilo zistiť (HTTP "
    "{status}) – adaptér to skúsi znova pri štarte.":
        "Could not find the Twitch channel ID {channel} (HTTP "
        "{status}) – the adapter will try again at startup.",
    "Kick webhook: verejný kľúč nedostupný, udalosť odmietnutá.":
        "Kick webhook: public key unavailable, event rejected.",
    "Kick verejný kľúč sa nepodarilo spracovať: {error}":
        "Could not process the Kick public key: {error}",
    "pywebview chýba, dashboard otvorím v prehliadači.":
        "pywebview is missing, opening the dashboard in the "
        "browser.",
    "Natívne okno zlyhalo, skúsim prehliadač.":
        "The native window failed, trying the browser.",
    "WS handshake odmietnutý": "WS handshake rejected",
    "WS uzavreté": "WS closed",
    "[kick] odoslanie správy: HTTP {status}, is_sent={sent}, "
    "message_id={message}, type=user, "
    "broadcaster_user_id={broadcaster} (kanál {channel}).":
        "[kick] sending message: HTTP {status}, is_sent={sent}, "
        "message_id={message}, type=user, "
        "broadcaster_user_id={broadcaster} (channel {channel}).",
    "[twitch] odoslanie správy: HTTP {status}, is_sent={sent}, "
    "message_id={message} (kanál {channel}).":
        "[twitch] sending message: HTTP {status}, is_sent={sent}, "
        "message_id={message} (channel {channel}).",
    "# N1GHT Bot – lokálne tajomstvá. NIKDY nezdieľaj ani "
    "neposielaj do chatu!":
        "# N1GHT Bot – local secrets. NEVER share or send to chat!",
}
