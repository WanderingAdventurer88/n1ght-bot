"""Deutsche Übersetzungen. Schlüssel = slowakischer Ausgangstext."""

TRANSLATIONS: dict[str, str] = {
    '!body': '!body',
    '!clip': '!clip',
    '!clip zapnutý': '!clip aktiviert',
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
    "${escHtml(h.time)} · ${escHtml(h.prize)} · 🏆 @${escHtml(h.winner)} (${escHtml(h.platform)})${h.redraw?' · prelosované':''}": "${escHtml(h.time)} · ${escHtml(h.prize)} · 🏆 @${escHtml(h.winner)} (${escHtml(h.platform)})${h.redraw?' · neu ausgelost':''}",
    '&arena=night|winter|lava': '&arena=night|winter|lava',
    '&sound=1': '&sound=1',
    '(520×140).': '(520×140).',
    '(General Information) a': '(General Information) und',
    '(Setup sa uloží sám), v Kick Developer aplikácii zapni webhooky a nastav webhook URL na': '(Setup speichert sich selbst), aktiviere in deiner Kick Developer App Webhooks und setze die Webhook-URL auf',
    '(arénu ukážky vieš prepnúť aj parametrom': '(die Arena der Vorschau kannst du auch mit dem Parameter wechseln',
    '(bez nich nefunguje uvítanie a príkazy).': '(ohne sie funktionieren Begrüßung und Befehle nicht).',
    '(cez ngrok doménu, ak ju máš vyplnenú vyššie – adresa sa tu sama prepíše). 6. Client ID a Client Secret vlož do polí vyššie, ulož a klikni Pripojiť YouTube. Bot potom sám nájde live chat tvojho vysielania; príkazy fungujú, keď stream beží. Poznámka: YouTube API má dennú kvótu, pri veľmi dlhých streamoch môže chat ku koncu dňa prestať odpovedať – v Logoch to uvidíš.': '(über deine ngrok-Domain, falls du sie oben eingetragen hast – die Adresse hier aktualisiert sich von selbst). 6. Trage Client ID und Client Secret in die Felder oben ein, speichere und klicke auf YouTube verbinden. Der Bot findet dann von selbst den Live-Chat deiner Übertragung; Befehle funktionieren, während der Stream läuft. Hinweis: Die YouTube API hat ein Tageskontingent, bei sehr langen Streams kann der Chat gegen Ende des Tages aufhören zu antworten – in den Logs siehst du es.',
    '(follower sa z chatu overiť nedá, platformy to neposielajú)': '(Follower lassen sich aus dem Chat nicht prüfen, die Plattformen senden das nicht)',
    '(nové oprávnenie clips:edit) a kanál musí byť live.': '(neue Berechtigung clips:edit) und der Kanal muss live sein.',
    '(otázka o body, prvý správny v chate vyhráva, cooldown 5 minút, moderátor hneď),': '(eine Frage um Punkte, die erste richtige Antwort im Chat gewinnt, 5 Minuten Cooldown, Moderatoren können sofort starten),',
    '(pozadie je priehľadné). Zmeny sa vo widgete prejavia samy do pár sekúnd.': '(transparenter Hintergrund). Änderungen zeigen sich im Widget von selbst innerhalb weniger Sekunden.',
    '(pozadie je priehľadné, mimo bitky je widget neviditeľný). Ukážka bez giveaway:': '(transparenter Hintergrund, außerhalb des Kampfes ist das Widget unsichtbar). Vorschau ohne Giveaway:',
    '(pozadie priehľadné). Počet sa berie z API platformy, kde to ide (Twitch/Kick/YouTube), inak z ručného počtu nižšie.': '(transparenter Hintergrund). Die Zahl kommt, wo es geht, aus der API der Plattform (Twitch/Kick/YouTube), sonst aus der manuellen Zahl unten.',
    '(pozadie priehľadné). Vstavané zvuky: fanfara, bubon, zvon, minca, laser, potlesk. Vlastné zvuky: vlož .mp3/.wav/.ogg do priečinka': '(transparenter Hintergrund). Eingebaute Sounds: fanfara, bubon, zvon, minca, laser, potlesk. Eigene Sounds: lege .mp3/.wav/.ogg in den Ordner',
    '(prepínač nižšie) a URL sa nezmení – klikať už netreba. Ak ngrok polia necháš prázdne, použije sa cloudflared quick tunnel, ale jeho URL sa po každom spustení mení a v Kicku ju treba aktualizovať. Nakoniec skontroluj, že v kategórii': '(Schalter unten) und die URL ändert sich nicht – klicken ist nicht mehr nötig. Lässt du die ngrok-Felder leer, wird ein cloudflared Quick Tunnel verwendet, aber seine URL ändert sich bei jedem Start und muss in Kick aktualisiert werden. Prüfe zuletzt, dass in der Kategorie',
    '(prihlasovanie minútu, jeden vstup na meno, víťaz berie bank). Zoznam príkazov pre divákov:': '(Anmeldung eine Minute, ein Eintrag pro Name, der Gewinner nimmt den Pot). Befehlsliste für Zuschauer:',
    '(prijatie !prijat, odmietnutie !odmietnut, výzva vyprší po minúte a stávka sa vráti),': '(Annahme !prijat, Ablehnung !odmietnut, die Herausforderung läuft nach einer Minute ab und der Einsatz wird zurückgegeben),',
    '(sekcia Platformy) je': '(Bereich Plattformen) ist',
    '), klikni Importovať, appku zavri a znova otvor. Potom môžeš starý priečinok vymazať.': '), klicke auf Importieren, schließe die App und öffne sie erneut. Danach kannst du den alten Ordner löschen.',
    '). Výherca sa losuje vopred podľa šancí, animácia je len vizualizácia – posledný zostávajúci bojovník je vylosovaný výherca a do chatu sa oznámi až po skončení animácie.': '). Der Gewinner wird im Voraus nach den Chancen ausgelost, die Animation ist nur eine Visualisierung – der letzte stehende Kämpfer ist der ausgeloste Gewinner und wird im Chat erst nach Ende der Animation bekannt gegeben.',
    '+ Pridať príkaz': '+ Befehl hinzufügen',
    '+ Pridať časovač': '+ Timer hinzufügen',
    '+ tvoje vlastné príkazy zo stream bota).': '+ deine eigenen Befehle aus dem Stream-Bot).',
    ', ceny ukáže': ', Preise zeigt',
    ', inak bot jej príkazy a udalosti ignoruje (aj keď je pripojená v kategórii 🔌 Setup). Po zmene klikni': ', sonst ignoriert der Bot ihre Befehle und Ereignisse (auch wenn sie in der Kategorie 🔌 Setup verbunden ist). Nach der Änderung klicke auf',
    ', klikni': ', klicke',
    ', nad ending scénu (pozadie je priehľadné, mimo prehrávania je widget neviditeľný). Ukážka:': ', über deine Ending-Szene (transparenter Hintergrund, außerhalb der Wiedergabe ist das Widget unsichtbar). Vorschau:',
    ', pomenuj ju napr. N1GHT Bot.': ', nenne sie z. B. N1GHT Bot.',
    ', strhnú sa mu body a zvuk zaznie v OBS widgete. Pridaj Browser Source': ', Punkte werden abgezogen und der Sound ertönt im OBS-Widget. Füge eine Browser Source hinzu',
    ', ulož.': ', speichere.',
    ', veľkosť': ', Größe',
    ', vyber kanály a klikni': ', wähle die Kanäle und klicke auf',
    ', vyber svoj server a potvrď oprávnenia.': ', wähle deinen Server und bestätige die Berechtigungen.',
    ', zostatok a úroveň ukáže aj': ', Guthaben und Level zeigt auch',
    ', zvuk parametrom': ', Sound mit dem Parameter',
    '.': '.',
    '. 3.': '. 3.',
    '. 4.': '. 4.',
    '. 5. Do': '. 5. In',
    '. Botovi daj v kanáli moderátora.': '. Gib dem Bot in deinem Kanal Moderator.',
    '. Potom sa tunel po každom štarte bota spustí': '. Danach startet der Tunnel bei jedem Bot-Start',
    '. Pridaj Browser Source': '. Füge eine Browser Source hinzu',
    '. Pripojenie platformy v kategórii 🔌 Setup ju zapne automaticky.': '. Das Verbinden einer Plattform in der Kategorie 🔌 Setup aktiviert sie automatisch.',
    '. Shoutout bot pošle hneď sám, výber hry a vlastný príkaz sa zaznamenajú nižšie, aby si ich vybavil.': '. Den Shoutout sendet der Bot sofort selbst, Spielauswahl und eigener Befehl werden unten aufgezeichnet, damit du sie erledigst.',
    '.env': '.env',
    '.panel{display:grid}aside .tab{display:none}': '.panel{display:grid}aside .tab{display:none}',
    '0 mien': '0 Namen',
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
    'Akcia': 'Aktion',
    'Ako to funguje na platformách:': 'Wie es auf den Plattformen funktioniert:',
    'Aktivita sa počíta za posledných (minút)': 'Aktivität zählt für die letzten (Minuten)',
    'Aktualizovať': 'Aktualisieren',
    'Aktualizácia zlyhala, stará verzia beží ďalej.': 'Aktualisierung fehlgeschlagen, die alte Version läuft weiter.',
    'Aktualizácie: appka po štarte sama skontroluje GitHub a ak je novšia verzia, hore vyskočí banner s tlačidlom Aktualizovať. Nastavenia a body ostanú zachované. Keď appka beží v tray, otvoríš ju kliknutím na ikonu N1GHT pri hodinách, tam ju vieš aj ukončiť.': 'Updates: Die App prüft nach dem Start selbst GitHub, und wenn es eine neuere Version gibt, erscheint oben ein Banner mit der Schaltfläche Aktualisieren. Einstellungen und Punkte bleiben erhalten. Wenn die App im Tray läuft, öffnest du sie durch Klicken auf das N1GHT-Symbol bei der Uhr, dort kannst du sie auch beenden.',
    'Aktívni diváci v chate dostávajú pravidelne body navyše (platformy zoznam divákov botovi nedávajú, preto sa počíta aktivita v chate). Úroveň si divák pozrie cez': 'Aktive Zuschauer im Chat erhalten regelmäßig zusätzliche Punkte (Plattformen geben dem Bot keine Zuschauerliste, deshalb zählt die Chat-Aktivität). Ihr Level sehen Zuschauer über',
    'Aplikácia: dev.twitch.tv/console (bot účet). Twitch vyžaduje HTTPS, preto Redirect URI nastav presne na': 'App: dev.twitch.tv/console (Bot-Konto). Twitch verlangt HTTPS, setze die Redirect URI daher genau auf',
    'Aplikácia: kick.com → Settings → Developer. Redirect URI nastav presne na': 'App: kick.com → Settings → Developer. Setze die Redirect URI genau auf',
    'Appka má všetky funkcie, staré aj nové. Tvoje osobné pripojenia (Kick/Twitch, heslo, ngrok doména) a body sú ale len v starom priečinku bota. Sem vlož cestu k starému priečinku (napr.': 'Die App hat alle Funktionen, alte wie neue. Deine persönlichen Verbindungen (Kick/Twitch, Passwort, ngrok-Domain) und Punkte sind aber nur im alten Bot-Ordner. Trage hier den Pfad zum alten Ordner ein (z. B.',
    'Authorized redirect URIs': 'Authorized redirect URIs',
    'BOT': 'BOT',
    'Battle animácia pre OBS:': 'Battle-Animation für OBS:',
    'Beží len keď beží táto appka na PC': 'Läuft nur, wenn diese App auf dem PC läuft',
    'Blokovať CAPS': 'CAPS blockieren',
    'Blokovať cudzie linky': 'Fremde Links blockieren',
    'Blokovať spam (opakované správy)': 'Spam blockieren (wiederholte Nachrichten)',
    'Body za interval': 'Punkte pro Intervall',
    'Bot': 'Bot',
    'Brať počet z API platformy (keď sa dá)': 'Zahl aus der API der Plattform nehmen (wenn möglich)',
    'C:\\Users\\tvoje-meno\\Desktop\\N1GHT Bot\\n1ght-stream-bot': 'C:\\Users\\dein-name\\Desktop\\N1GHT Bot\\n1ght-stream-bot',
    'CAPS: min. dĺžka správy': 'CAPS: mind. Nachrichtenlänge',
    'CAPS: podiel veľkých písmen (0–1)': 'CAPS: Anteil der Großbuchstaben (0–1)',
    'Cena': 'Preis',
    'Cena zvuku (body)': 'Preis des Sounds (Punkte)',
    'Cena: shoutout': 'Preis: shoutout',
    'Cena: vlastny-prikaz': 'Preis: vlastny-prikaz',
    'Cena: vyber-hry': 'Preis: vyber-hry',
    'Cesta k priečinku widgetu (prázdne = nájsť automaticky vedľa priečinka bota)': 'Pfad zum Widget-Ordner (leer = automatisch neben dem Bot-Ordner finden)',
    'Cesta k starému priečinku bota': 'Pfad zum alten Bot-Ordner',
    'Choď na': 'Geh zu',
    'Cieľ': 'Ziel',
    'Cieľ followerov': 'Follower-Ziel',
    'Cooldown (s)': 'Cooldown (s)',
    'Cooldown medzi shoutoutmi (s)': 'Cooldown zwischen Shoutouts (s)',
    'Cooldown medzi uvítaniami (sekundy)': 'Cooldown zwischen Begrüßungen (Sekunden)',
    'Cooldown medzi zvukmi (s)': 'Cooldown zwischen Sounds (s)',
    'Cooldown na diváka (s)': 'Cooldown pro Zuschauer (s)',
    'Cooldown na toho istého človeka (s)': 'Cooldown für dieselbe Person (s)',
    'Credentials → Create credentials → OAuth client ID': 'Credentials → Create credentials → OAuth client ID',
    'Dashboard vieš ovládať aj z telefónu cez tunelovú adresu. Na počítači heslo netreba,': 'Das Dashboard kannst du auch vom Handy über die Tunnel-Adresse steuern. Auf diesem Computer ist kein Passwort nötig,',
    'Detail (voliteľné)': 'Detail (optional)',
    'Discord': 'Discord',
    'Discord Application ID': 'Discord Application ID',
    'Discord bot token': 'Discord Bot Token',
    'Discord modul zapnutý': 'Discord-Modul aktiviert',
    'Diváci kupujú cez': 'Zuschauer kaufen über',
    'Divák napíše': 'Ein Zuschauer schreibt',
    'Dostupné zvuky:': 'Verfügbare Sounds:',
    'Filmové titulky na záver streamu – bot si počas streamu zaznamenáva follow/sub/gift z Kicku a Twitchu a na konci ich prehrá v OBS. Pridaj Browser Source': 'Film-Credits am Ende des Streams – der Bot zeichnet während des Streams Follow/Sub/Gift von Kick und Twitch auf und spielt sie am Ende in OBS ab. Füge eine Browser Source hinzu',
    'Follow': 'Follow',
    'Follow shoutout zapnutý': 'Follow-Shoutout aktiviert',
    'Fronta je prázdna.': 'Die Warteschlange ist leer.',
    'Gift sub': 'Gift Sub',
    'Giveaway': 'Giveaway',
    'Heslo chráni prístup cez tunel (mobil). Na tomto počítači ho zadávať netreba a súčasné heslo tu pri zmene nevyplňuj – stačí nové. Zmena hesla odhlási všetky prihlásené mobily.': 'Das Passwort schützt den Zugang über den Tunnel (Handy). Auf diesem Computer musst du es nicht eingeben und das aktuelle Passwort hier bei einer Änderung nicht ausfüllen – das neue genügt. Eine Passwortänderung meldet alle angemeldeten Handys ab.',
    'Hlasitosť (0–1)': 'Lautstärke (0–1)',
    'Hry a body': 'Spiele und Punkte',
    'Hry zapnuté (!kocky, !coinflip, !duel, !kviz, !loteria, !body, !topbody, !obchod)': 'Spiele aktiviert (!kocky, !coinflip, !duel, !kviz, !loteria, !body, !topbody, !obchod)',
    'ID kanála z výpisu vyššie': 'Kanal-ID aus der Liste oben',
    'ID roly': 'Rollen-ID',
    'ID roly (Discord: Nastavenia servera → Roly → pravý klik → Kopírovať ID, treba Developer Mode)': 'Rollen-ID (Discord: Servereinstellungen → Rollen → Rechtsklick → ID kopieren, Developer Mode nötig)',
    'Importovať nastavenia': 'Einstellungen importieren',
    'Interval (minúty)': 'Intervall (Minuten)',
    'Interval prepínania (sekundy)': 'Umschaltintervall (Sekunden)',
    'KICKs': 'KICKs',
    'Kanál oznámení (ID)': 'Ankündigungskanal (ID)',
    'Kanál oznámení nastavený, nezabudni Uložiť nastavenia.': 'Ankündigungskanal gesetzt, vergiss nicht, die Einstellungen zu speichern.',
    'Kanál uvítania (ID)': 'Begrüßungskanal (ID)',
    'Kanál uvítania nastavený, nezabudni Uložiť nastavenia.': 'Begrüßungskanal gesetzt, vergiss nicht, die Einstellungen zu speichern.',
    'Každý': 'Alle',
    'Keď divák prvýkrát napíše do chatu (Kick, Twitch aj YouTube), bot ho raz privíta @menom. Uvítaní si pamätá aj po reštarte, moderátori a ty sa nevítajú. Cooldown chráni chat pred spamom, keď raid prinesie veľa nových ľudí naraz.': 'Wenn ein Zuschauer zum ersten Mal im Chat schreibt (Kick, Twitch und YouTube), begrüßt ihn der Bot einmal mit @Name. Er merkt sich Begrüßte auch nach einem Neustart, Moderatoren und du werden nicht begrüßt. Der Cooldown schützt den Chat vor Spam, wenn ein Raid viele neue Leute auf einmal bringt.',
    'Keď niekto dá follow (Twitch EventSub, Kick webhook), bot poďakuje v chate a dá odkaz na jeho kanál. Cooldowny chránia chat pred spamom pri follow botting vlne aj opakovanom follow/unfollow.': 'Wenn jemand folgt (Twitch EventSub, Kick Webhook), dankt der Bot im Chat und gibt einen Link zu seinem Kanal. Cooldowns schützen den Chat vor Spam bei einer Follow-Botting-Welle und wiederholtem Follow/Unfollow.',
    'Keď príde raid, bot poďakuje v chate a dá odkaz na kanál raidera. Funguje na Twitchi (EventSub); Kick oficiálny raid webhook neposiela, tam sa raid automaticky zistiť nedá.': 'Wenn ein Raid kommt, dankt der Bot im Chat und gibt einen Link zum Kanal des Raiders. Funktioniert auf Twitch (EventSub); Kick sendet keinen offiziellen Raid-Webhook, dort lässt sich ein Raid nicht automatisch erkennen.',
    'Kick': 'Kick',
    'Kick / Twitch / YouTube kanálov a zapni platformy, ktoré používaš.': 'Kick / Twitch / YouTube Kanäle und aktiviere die Plattformen, die du nutzt.',
    'Kick a YouTube': 'Kick und YouTube',
    'Kick posiela chat a udalosti na verejnú HTTPS adresu, tvoj PC ju sám nemá – preto treba tunel.': 'Kick sendet Chat und Ereignisse an eine öffentliche HTTPS-Adresse, dein PC hat sie selbst nicht – deshalb braucht es einen Tunnel.',
    'Kick webhooky (príjem správ z Kicku)': 'Kick Webhooks (Empfang von Nachrichten von Kick)',
    'Kontrola aktualizácií zlyhala.': 'Update-Prüfung fehlgeschlagen.',
    'Kto môže použiť': 'Wer darf es nutzen',
    'Kľúčové slovo': 'Schlüsselwort',
    'Len moderátori': 'Nur Moderatoren',
    'Len pre subov/členov': 'Nur für Subs/Mitglieder',
    'Live oznámenia zapnuté': 'Live-Ankündigungen aktiviert',
    'Logy': 'Logs',
    'Loyalty zapnuté': 'Loyalty aktiviert',
    'Max. piesní na používateľa': 'Max. Songs pro Nutzer',
    'Max. piesní vo fronte': 'Max. Songs in der Warteschlange',
    'Max. stávka': 'Max. Einsatz',
    'Max. stávka (body)': 'Max. Einsatz (Punkte)',
    'Meno / handle': 'Name / Handle',
    'Message Content Intent': 'Message Content Intent',
    'Min. stávka': 'Min. Einsatz',
    'Min. stávka (body)': 'Min. Einsatz (Punkte)',
    'Minihry:': 'Minispiele:',
    'Minimálne body (0 = bez podmienky)': 'Mindestpunkte (0 = keine Bedingung)',
    'Moderovanie': 'Moderation',
    'Moderácia zapnutá': 'Moderation aktiviert',
    'Máš najnovšiu verziu': 'Du hast die neueste Version',
    'N1GHT': 'N1GHT',
    'N1GHT Bot je zadarmo pre každého streamera. Tokeny a heslá ostávajú len na tvojom PC v súbore': 'N1GHT Bot ist kostenlos für jeden Streamer. Tokens und Passwörter bleiben nur auf deinem PC in der Datei',
    'Na tej istej stránke zapni': 'Auf derselben Seite aktiviere',
    'Najprv v Setupe vyplň Discord Application ID a ulož.': 'Fülle zuerst im Setup die Discord Application ID aus und speichere.',
    'Najprv vlož cestu k starému priečinku.': 'Trage zuerst den Pfad zum alten Ordner ein.',
    'Najprv vyplň ID kanála oznámení.': 'Fülle zuerst die ID des Ankündigungskanals aus.',
    'Najvernejší diváci': 'Treuste Zuschauer',
    'Nastavenie Spotify': 'Spotify-Einstellungen',
    'Nastaviť / zmeniť heslo': 'Passwort setzen / ändern',
    'Načítavam adresu tunela…': 'Tunnel-Adresse wird geladen…',
    'Načítavam servery…': 'Server werden geladen…',
    'Načítavam…': 'Wird geladen…',
    'Načítať servery a kanály': 'Server und Kanäle laden',
    'Nepodarilo sa uložiť': 'Speichern fehlgeschlagen',
    'Nepodarilo sa začať pripojenie.': 'Verbindung konnte nicht gestartet werden.',
    'Neskôr': 'Später',
    'New Application': 'New Application',
    'Nižšie klikni': 'Unten klicke auf',
    'Nižšie v Setupe vyplň ID zo svojich developer aplikácií a pripoj vlastné účty. Odporúčame samostatný bot účet a dať mu v kanáli moderátora.': 'Fülle unten im Setup die IDs aus deinen Developer Apps aus und verbinde deine eigenen Konten. Wir empfehlen ein separates Bot-Konto und ihm im Kanal Moderator zu geben.',
    'Notifikácie': 'Benachrichtigungen',
    'Nové heslo (aspoň 8 znakov)': 'Neues Passwort (mindestens 8 Zeichen)',
    'Nové heslo ešte raz': 'Neues Passwort noch einmal',
    'Now playing pre OBS – Browser Source': 'Now Playing für OBS – Browser Source',
    'Nákupy': 'Käufe',
    'Návod krok za krokom:': 'Anleitung Schritt für Schritt:',
    'OAuth consent screen': 'OAuth consent screen',
    'Odhlásiť sa': 'Abmelden',
    'Odporúčaný ngrok (pevná adresa):': 'Empfohlenes ngrok (feste Adresse):',
    'Otvoriť widget': 'Widget öffnen',
    'Pingnúť rolu pri live': 'Rolle bei Live pingen',
    'Platforma': 'Plattform',
    'Platforma musí byť': 'Die Plattform muss sein',
    'Popisok': 'Beschriftung',
    'Posielať aj na Discord (webhook z env)': 'Auch an Discord senden (Webhook aus env)',
    'Posielať odkaz na klip aj na Discord webhook (treba zapnúť aj v Notifikáciách)': 'Link zum Clip auch an den Discord Webhook senden (muss auch in den Benachrichtigungen aktiviert sein)',
    'Posielať varovnú správu do chatu': 'Warnnachricht in den Chat senden',
    'Poslať testovaciu správu do kanála oznámení': 'Testnachricht in den Ankündigungskanal senden',
    'Posledné:': 'Zuletzt:',
    'Potvrdzovať prihlásenie v chate': 'Anmeldung im Chat bestätigen',
    'Povolené domény (oddeľ čiarkou)': 'Erlaubte Domains (durch Komma trennen)',
    'Pozvať bota na server': 'Bot auf den Server einladen',
    'Pre Twitch webhooky a mobilné ovládanie si vytvor vlastnú ngrok statickú doménu a vyplň ju v Setupe.': 'Für Twitch Webhooks und mobile Steuerung erstelle deine eigene ngrok statische Domain und trage sie im Setup ein.',
    'Prefix príkazov': 'Befehlspräfix',
    'Prehľad': 'Übersicht',
    'Prelosovať': 'Neu auslosen',
    'Pridať do titulkov': 'Zu den Credits hinzufügen',
    'Pridať ručne (donate a pod.) – meno': 'Manuell hinzufügen (Donate u. Ä.) – Name',
    'Priečinok:': 'Ordner:',
    'Pripojiť Kick': 'Kick verbinden',
    'Pripojiť Twitch': 'Twitch verbinden',
    'Pripojiť YouTube': 'YouTube verbinden',
    'Progres bar do OBS. Pridaj Browser Source': 'Fortschrittsbalken für OBS. Füge eine Browser Source hinzu',
    'Príkazy': 'Befehle',
    'Príkazy zapnuté (!ping, !help + vlastné príkazy)': 'Befehle aktiviert (!ping, !help + eigene Befehle)',
    'Príkazy, časované správy a texty si uprav v dashboarde podľa seba. Ak prechádzaš zo starého priečinka bota, použi import nastavení nižšie.': 'Passe Befehle, zeitgesteuerte Nachrichten und Texte im Dashboard nach deinen Wünschen an. Wenn du vom alten Bot-Ordner wechselst, nutze den Einstellungsimport unten.',
    'Raid shoutout zapnutý': 'Raid-Shoutout aktiviert',
    'Reset Token': 'Reset Token',
    'Reset zoznamu': 'Liste zurücksetzen',
    'Reštartujem appku…': 'App wird neu gestartet…',
    'Rovnaká šanca pre všetkých': 'Gleiche Chance für alle',
    'Rozumiem': 'Verstanden',
    'Ručný aktuálny počet (záloha)': 'Manuelle aktuelle Zahl (Reserve)',
    'Server Members Intent': 'Server Members Intent',
    'Servery načítané, vyber kanály tlačidlami.': 'Server geladen, wähle die Kanäle mit den Schaltflächen.',
    'Setup': 'Setup',
    'Setup / Pripojenie': 'Setup / Verbindung',
    'Skontrolovať aktualizácie': 'Nach Updates suchen',
    'Song request': 'Song Request',
    'Spam: max. opakovaní': 'Spam: max. Wiederholungen',
    'Spam: okno (sekundy)': 'Spam: Fenster (Sekunden)',
    'Spustiť': 'Starten',
    'Spustiť N1GHT Bot automaticky po prihlásení do Windows': 'N1GHT Bot automatisch nach der Anmeldung bei Windows starten',
    '⚙️ Nastavenia aplikácie': '⚙️ App-Einstellungen',
    'Upozornenia na aktualizáciu (banner, keď je novšia verzia)': 'Update-Benachrichtigungen (Banner, wenn es eine neuere Version gibt)',
    'Pri zavretí okna (X) nechať appku bežať na pozadí v tray': 'Beim Schließen des Fensters (X) die App im Hintergrund im Tray laufen lassen',
    'Nastavenia aplikácie uložené.': 'App-Einstellungen gespeichert.',
    'Spustiť giveaway': 'Giveaway starten',
    'Spustiť tunel': 'Tunnel starten',
    'Spustiť tunel automaticky po štarte bota': 'Tunnel automatisch nach dem Bot-Start starten',
    'Spúšťať Spotify widget spolu s botom': 'Spotify-Widget zusammen mit dem Bot starten',
    'Stav platforiem': 'Status der Plattformen',
    'Stav tunela:': 'Status des Tunnels:',
    'Stav:': 'Status:',
    'Sub': 'Sub',
    'Sub a jeho tier sa pozná z odznaku v chate; pri účastníkovi nižšie vieš tier nastaviť aj ručne (—/T1/T2/T3) a suba prepnúť ⭐. Pri šanciach podľa tieru majú subovia v battle animácii zlaté brnenie a viac životov podľa váhy tieru, pri rovnakej šanci vyzerajú všetci rovnako. Nastavenie šancí sa ukladá a pri ďalšom otvorení dashboardu sa obnoví.': 'Ein Sub und sein Tier werden am Abzeichen im Chat erkannt; beim Teilnehmer unten kannst du das Tier auch manuell einstellen (—/T1/T2/T3) und den Sub mit ⭐ umschalten. Bei Chancen nach Tier haben Subs in der Battle-Animation goldene Rüstung und mehr Leben nach dem Gewicht des Tiers, bei gleicher Chance sehen alle gleich aus. Die Einstellung der Chancen wird gespeichert und beim nächsten Öffnen des Dashboards wiederhergestellt.',
    'Subovia/členovia + moderátori': 'Subs/Mitglieder + Moderatoren',
    'Súčasné heslo (len pri zmene z mobilu)': 'Aktuelles Passwort (nur bei Änderung vom Handy)',
    'Sťahujem aktualizáciu…': 'Update wird heruntergeladen…',
    'Test user': 'Test user',
    'Text ({channel}, {platform}, {url}, {title})': 'Text ({channel}, {platform}, {url}, {title})',
    'Text ({user} = follower, {url} = odkaz na jeho kanál)': 'Text ({user} = Follower, {url} = Link zu seinem Kanal)',
    'Text ({user} = označenie člena)': 'Text ({user} = Erwähnung des Mitglieds)',
    'Text shoutoutu ({user} = raider, {viewers} = počet divákov, {url} = odkaz na jeho kanál)': 'Text des Shoutouts ({user} = Raider, {viewers} = Zuschauerzahl, {url} = Link zu seinem Kanal)',
    'Text správy': 'Nachrichtentext',
    'Text uvítania ({user} = meno diváka)': 'Begrüßungstext ({user} = Zuschauername)',
    'Tier 1': 'Tier 1',
    'Tier 2': 'Tier 2',
    'Tier 3': 'Tier 3',
    'Timeout (sekundy)': 'Timeout (Sekunden)',
    'Trvanie prihlasovania (minúty, 0 = bez limitu)': 'Dauer der Anmeldung (Minuten, 0 = ohne Limit)',
    'Tu zapni modul, klikni': 'Hier aktiviere das Modul, klicke auf',
    'Twitch': 'Twitch',
    'Twitch:': 'Twitch:',
    'Ukladám Setup a spúšťam tunel…': 'Setup wird gespeichert und Tunnel gestartet…',
    'Ukončiť': 'Beenden',
    'Uložené': 'Gespeichert',
    'Uložené lokálne ✅': 'Lokal gespeichert ✅',
    'Uložené ✅': 'Gespeichert ✅',
    'Uložiť Setup': 'Setup speichern',
    'Uložiť nastavenia': 'Einstellungen speichern',
    'Uvítanie zapnuté': 'Begrüßung aktiviert',
    'V kategórii': 'In der Kategorie',
    'Varovná správa ({user} = meno)': 'Warnnachricht ({user} = Name)',
    'Vlastný Discord bot pre tvoj server: uvítanie nových členov, live oznámenia pre tvoje Kick/Twitch/YouTube kanály a príkazy (': 'Eigener Discord Bot für deinen Server: Begrüßung neuer Mitglieder, Live-Ankündigungen für deine Kick/Twitch/YouTube Kanäle und Befehle (',
    'Vymazať zoznam outro titulkov?': 'Liste der Outro-Credits löschen?',
    'Vyplň ID zo svojich developer aplikácií, ulož a klikni Pripojiť. Tokeny sa uložia len do súboru': 'Fülle die IDs aus deinen Developer Apps aus, speichere und klicke auf Verbinden. Tokens werden nur in der Datei gespeichert',
    'Váhy tierov suba (× šanca oproti ostatným)': 'Gewichte der Sub-Tiers (× Chance gegenüber den anderen)',
    'Výnimka pre subov/členov': 'Ausnahme für Subs/Mitglieder',
    'Vľavo': 'Links',
    'Web application': 'Web application',
    'Widget do OBS, ktorý strieda tvoje siete s ikonami a': 'Widget für OBS, das deine Socials mit Icons wechselt und',
    'Widget zapnutý': 'Widget aktiviert',
    'Widgety': 'Widgets',
    'Widgety sa vedia spúšťať': 'Widgets können starten',
    'YouTube': 'YouTube',
    'YouTube (odberatelia)': 'YouTube (Abonnenten)',
    'YouTube Data API v3': 'YouTube Data API v3',
    'Zakázané slová (oddeľ čiarkou)': 'Verbotene Wörter (durch Komma trennen)',
    'Zapnuté (!predpoved, !tip, !anketa, !hlas – spúšťa moderátor)': 'Aktiviert (!predpoved, !tip, !anketa, !hlas – startet ein Moderator)',
    'Zapnuté (!sr, !fronta, !skip pre moderátorov)': 'Aktiviert (!sr, !fronta, !skip für Moderatoren)',
    'Zapnúť zvuky (meče, dav, fanfáry)': 'Sounds aktivieren (Schwerter, Menge, Fanfaren)',
    'Zaregistrovať webhooky': 'Webhooks registrieren',
    'Zastaviť': 'Stoppen',
    'Zatiaľ nikto.': 'Noch niemand.',
    'Zatiaľ žiadne novinky.': 'Noch keine Neuigkeiten.',
    'Zatiaľ žiadne nákupy.': 'Noch keine Käufe.',
    'Zatiaľ žiadne zaznamenané udalosti.': 'Noch keine aufgezeichneten Ereignisse.',
    'Zatiaľ žiadny víťaz – čaká sa na losovanie.': 'Noch kein Gewinner – es wird auf die Auslosung gewartet.',
    'Zavrieť': 'Schließen',
    'Zvuk battle animácie': 'Sound der Battle-Animation',
    'Zvukové alerty zapnuté': 'Sound-Alerts aktiviert',
    'a': 'und',
    'a klikni': 'und klicke auf',
    'a nič netreba znova nastavovať. Ak widget už beží, bot druhú kópiu nespustí.': 'und nichts muss erneut eingestellt werden. Wenn das Widget schon läuft, startet der Bot keine zweite Kopie.',
    'a pri jeho vypnutí sa ukončia spolu s ním. Každý widget zostáva samostatný vo vlastnom priečinku – funguje aj bez bota cez jeho': 'und bei seinem Beenden werden sie zusammen mit ihm beendet. Jedes Widget bleibt eigenständig in seinem eigenen Ordner – es funktioniert auch ohne Bot über seine',
    'a token skopíruj.': 'und kopiere den Token.',
    'beží': 'läuft',
    'beží (mimo bota)': 'läuft (außerhalb des Bots)',
    'cez oficiálne API, po aktualizácii treba v Setupe znova kliknúť': 'über die offizielle API, nach dem Update musst du im Setup erneut klicken auf',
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
    'https://tvoja-domena/oauth/twitch': 'https://deine-domain/oauth/twitch',
    'https://tvoja-domena/webhook/kick': 'https://deine-domain/webhook/kick',
    'kick zaškrtnutý': 'kick angehakt',
    'kick: zapnutý · pripravený': 'kick: aktiviert · bereit',
    'len raz. Potom klikni': 'nur einmal. Danach klicke auf',
    'mazanie a dočasný ban v live chate dovoľuje len moderátorovi chatu – ak bot moderátor nie je, správa ostane a v Logoch uvidíš, že zmazanie zlyhalo. Moderátori a majiteľ kanála majú výnimku vždy.': 'Löschen und vorübergehendes Bannen im Live-Chat erlaubt es nur dem Chat-Moderator – wenn der Bot kein Moderator ist, bleibt die Nachricht und in den Logs siehst du, dass das Löschen fehlgeschlagen ist. Moderatoren und der Kanalbesitzer haben immer eine Ausnahme.',
    'mobilom načítaj QR kód,': 'scanne mit dem Handy den QR-Code,',
    'napr. 10 €': 'z. B. 10 €',
    'napr. AnonymnyHrdina': 'z. B. AnonymerHeld',
    'napr. C:\\Users\\...\\spotify-widget': 'z. B. C:\\Users\\...\\spotify-widget',
    'napr. Steam kľúč / 10 €': 'z. B. Steam Key / 10 €',
    'nastav si heslo (karta 🔐 pod týmto),': 'stelle dir ein Passwort ein (Karte 🔐 darunter),',
    'nebeží': 'läuft nicht',
    'nenájdený': 'nicht gefunden',
    'nepripojený': 'nicht verbunden',
    'ngrok authtoken': 'ngrok authtoken',
    'ngrok statickú doménu': 'ngrok statische Domain',
    'nižšie. Postup:': 'unten. Vorgehen:',
    'oficiálne clip API pre botov nemajú – bot to v chate zrozumiteľne povie a klip sa robí tlačidlom na stránke.': 'haben keine offizielle Clip API für Bots – der Bot sagt es im Chat verständlich und der Clip wird mit der Schaltfläche auf der Seite erstellt.',
    'ovládanie pre Kick · Twitch · YouTube': 'Steuerung für Kick · Twitch · YouTube',
    'poďakovanie': 'Danksagung',
    'pridaj Browser Source': 'füge eine Browser Source hinzu',
    'prihlasovanie ešte ${Math.ceil(a.seconds_left/60)} min': 'Anmeldung noch ${Math.ceil(a.seconds_left/60)} Min',
    'prihlasovanie otvorené': 'Anmeldung geöffnet',
    'prihlasovanie uzavreté': 'Anmeldung geschlossen',
    'prihlás sa a pridaj si stránku na plochu ako appku (Android Chrome: menu ⋮ → Pridať na plochu; iPhone Safari: Zdieľať → Pridať na plochu). Bot aj tunel musia na PC bežať.': 'melde dich an und füge die Seite als App zum Startbildschirm hinzu (Android Chrome: Menü ⋮ → Zum Startbildschirm hinzufügen; iPhone Safari: Teilen → Zum Home-Bildschirm). Bot und Tunnel müssen auf dem PC laufen.',
    'pripojený': 'verbunden',
    'rovnaká šanca pre všetkých': 'gleiche Chance für alle',
    'si nastav vlastný socials handle a v Setupe heslo dashboardu pre mobil.': 'stelle dir deinen eigenen Socials-Handle ein und im Setup das Dashboard-Passwort fürs Handy.',
    'sounds': 'sounds',
    'start-windows.bat': 'start-windows.bat',
    'sub': 'sub',
    'subovia majú ${fmtWeight(a.sub_weight)}× väčšiu šancu': 'Subs haben eine ${fmtWeight(a.sub_weight)}× größere Chance',
    'svojich': 'deiner',
    'sám': 'von selbst',
    'v mobile sa prihlásiš heslom': 'am Handy meldest du dich mit dem Passwort an',
    'vedia správu zmazať aj dať timeout, bot musí byť moderátor kanála.': 'können eine Nachricht löschen und auch einen Timeout geben, der Bot muss Kanalmoderator sein.',
    'vedľa aplikácie a samy sa obnovujú. Nikdy ich neposielaj do chatu.': 'neben der Anwendung und erneuern sich selbst. Sende sie nie in den Chat.',
    'vedľa aplikácie, nikam sa neposielajú.': 'neben der Anwendung, sie werden nirgends gesendet.',
    'vedľa appky, názov súboru bez prípony je názov zvuku. Zoznam pre divákov:': 'Ordner neben der App, der Dateiname ohne Erweiterung ist der Soundname. Liste für Zuschauer:',
    'vedľa appky.': 'neben der App.',
    'vlož': 'trage ein',
    'vlož presne': 'trage genau ein',
    'vyplň názvy': 'fülle die Namen aus',
    'vytvorí klip a pošle odkaz do chatu.': 'erstellt einen Clip und sendet den Link in den Chat.',
    'vyššie vyplň': 'oben fülle aus',
    'zatiaľ nikto': 'noch niemand',
    'zaškrtnutá': 'angehakt',
    'zároveň s botom': 'zusammen mit dem Bot',
    'Úrovne (jeden riadok: Názov = body)': 'Level (eine Zeile: Name = Punkte)',
    'Účastníci (${entrants.length}) – ⭐ prepne suba,': 'Teilnehmer (${entrants.length}) – ⭐ schaltet den Sub um,',
    'Časované správy': 'Zeitgesteuerte Nachrichten',
    'Šance podľa tieru suba': 'Chancen nach Sub-Tier',
    'Šance pri losovaní': 'Chancen bei der Auslosung',
    'Štartovné body': 'Startpunkte',
    'šance podľa tieru suba (T1': 'Chancen nach Sub-Tier (T1',
    'Žiadna giveaway nebeží.': 'Kein Giveaway läuft.',
    'Žiadny server – skontroluj token a či je bot pozvaný na server.': 'Kein Server – prüfe den Token und ob der Bot auf den Server eingeladen ist.',
    '– bez toho bot príkazy ignoruje (registrácia webhookov ho zapne automaticky). V kategórii 📊 Prehľad (Stav platforiem) musí svietiť': '– ohne das ignoriert der Bot Befehle (die Registrierung der Webhooks aktiviert es automatisch). In der Kategorie 📊 Übersicht (Status der Plattformen) muss leuchten',
    '– keď appku zavrieš, Discord bot bude offline. Token ostáva len lokálne v': '– wenn du die App schließt, wird der Discord Bot offline sein. Der Token bleibt nur lokal in',
    '•••••• (prázdne = ponechať)': '•••••• (leer = beibehalten)',
    '…': '…',
    '→': '→',
    '→ External, vyplň názov a svoj e-mail, seba pridaj ako': '→ External, fülle Name und deine E-Mail aus, füge dich selbst hinzu als',
    '→ typ': '→ Typ',
    '→ vytvor projekt. 2.': '→ erstelle ein Projekt. 2.',
    '→ zapni': '→ aktiviere',
    '⏰': '⏰',
    '⏰ Časované správy': '⏰ Zeitgesteuerte Nachrichten',
    '▶️ Otestovať zvuk fanfara': '▶️ Sound fanfara testen',
    '⚔️': '⚔️',
    '⚔️ Aréna battle animácie': '⚔️ Arena der Battle-Animation',
    '⚔️ Battle prelosovať': '⚔️ Battle neu auslosen',
    '⚔️ Spustiť battle animáciu': '⚔️ Battle-Animation starten',
    '⚠️ Heslo ešte nie je nastavené – najprv si ho nastav v karte 🔐 nižšie, inak sa z mobilu neprihlásiš.': '⚠️ Das Passwort ist noch nicht eingestellt – stelle es dir zuerst in der Karte 🔐 unten ein, sonst meldest du dich vom Handy nicht an.',
    '⚡ Rýchle akcie': '⚡ Schnellaktionen',
    '✅ Heslo je nastavené – mobilom načítaj QR kód a prihlás sa.': '✅ Das Passwort ist eingestellt – scanne mit dem Handy den QR-Code und melde dich an.',
    '✕': '✕',
    '❄️ Zimná (sneh)': '❄️ Winter (Schnee)',
    '⭐ Loyalty úrovne': '⭐ Loyalty-Level',
    '🆕 Novinky': '🆕 Neuigkeiten',
    '🌋 Lávová (žeravé pukliny)': '🌋 Lava (glühende Risse)',
    '🌐 Platformy': '🌐 Plattformen',
    '🌙 Nočná (mesiac, fakle)': '🌙 Nacht (Mond, Fackeln)',
    '🎁': '🎁',
    '🎁 Giveaway': '🎁 Giveaway',
    '🎉 Čo je nové': '🎉 Was ist neu',
    '🎉 Čo je nové vo verzii': '🎉 Was ist neu in Version',
    '🎬 Clip príkaz': '🎬 Clip-Befehl',
    '🎬 Outro titulky': '🎬 Outro-Credits',
    '🎬 Prehrať outro': '🎬 Outro abspielen',
    '🎮': '🎮',
    '🎮 Hry o body': '🎮 Spiele um Punkte',
    '🎮 Príkazy': '🎮 Befehle',
    '🎯 Cieľ followerov': '🎯 Follower-Ziel',
    '🎵': '🎵',
    '🎵 Song request': '🎵 Song Request',
    '🎵 Spotify widget': '🎵 Spotify-Widget',
    '🏆 Losovať výhercu': '🏆 Gewinner auslosen',
    '🏆 Panel víťaza': '🏆 Gewinner-Panel',
    '🏆 Víťaz giveaway': '🏆 Giveaway-Gewinner',
    '🏟️ Gladiátorská (piesok, západ slnka)': '🏟️ Gladiator (Sand, Sonnenuntergang)',
    '👋 Prvé spustenie – nastavenie krok za krokom': '👋 Erster Start – Einrichtung Schritt für Schritt',
    '👋 Uvítanie nových divákov': '👋 Begrüßung neuer Zuschauer',
    '👋 Uvítanie nových členov': '👋 Begrüßung neuer Mitglieder',
    '💜 Shoutout pri followe': '💜 Shoutout bei Follow',
    '💬': '💬',
    '💬 Discord modul': '💬 Discord-Modul',
    '💬 Príkazy': '💬 Befehle',
    '📊': '📊',
    '📊 Prehľad': '📊 Übersicht',
    '📊 Stav platforiem': '📊 Status der Plattformen',
    '📋': '📋',
    '📋 Logy': '📋 Logs',
    '📜 Zobraziť patch notes': '📜 Patch Notes anzeigen',
    '📥 Import nastavení zo starého priečinka': '📥 Einstellungen aus dem alten Ordner importieren',
    '📱 Mobil / Setup': '📱 Handy / Setup',
    '📱 Ovládanie z mobilu': '📱 Steuerung vom Handy',
    '📲 Pridať na plochu ako appku': '📲 Zum Startbildschirm als App hinzufügen',
    '🔄 Dostupná aktualizácia': '🔄 Update verfügbar',
    '🔊 Zvukové alerty za body': '🔊 Sound-Alerts für Punkte',
    '🔌': '🔌',
    '🔌 Setup – pripojenie platforiem': '🔌 Setup – Plattformen verbinden',
    '🔐 Heslo dashboardu (pre mobil)': '🔐 Dashboard-Passwort (fürs Handy)',
    '🔔': '🔔',
    '🔔 Kick notifikácie': '🔔 Kick-Benachrichtigungen',
    '🔗 Socials rotátor': '🔗 Socials-Rotator',
    '🔮 Predpovede a ankety': '🔮 Vorhersagen und Umfragen',
    '🔴 Live oznámenia': '🔴 Live-Ankündigungen',
    '🖥️ Aplikácia': '🖥️ Anwendung',
    '🚨 Shoutout pri raide': '🚨 Shoutout bei Raid',
    '🛒 Obchod za body': '🛒 Shop für Punkte',
    '🛡️': '🛡️',
    '🛡️ Moderácia': '🛡️ Moderation',
    '🧩': '🧩',
    '🧩 Widgety': '🧩 Widgets',
    'N1GHT Bot – ovládanie': 'N1GHT Bot – Steuerung',
    'ovládanie': 'Steuerung',
    'Kanál': 'Kanal',
    'Príkaz (bez !)': 'Befehl (ohne !)',
    'Odpoveď': 'Antwort',
    'Zapnutý': 'Aktiviert',
    'Zmazať': 'Löschen',
    'Názov': 'Name',
    'Správa': 'Nachricht',
    'Text odpovede': 'Antworttext',
    'novy': 'novy',
    'novy-casovac': 'novy-casovac',
    'Vitaj v N1GHT komunite, @{user}! 🌙': 'Willkommen in der N1GHT Community, @{user}! 🌙',
    'Vitaj na serveri, {user}! 🌙': 'Willkommen auf dem Server, {user}! 🌙',
    'Uložené {time}': 'Gespeichert {time}',
    'zapnutý': 'aktiviert',
    'vypnutý': 'deaktiviert',
    'pripravený': 'bereit',
    'online': 'online',
    'offline': 'offline',
    '⚠️ {platform} je pripojený, ale': '⚠️ {platform} ist verbunden, aber',
    '– bot jeho príkazy ignoruje. Zaškrtni ho v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '– der Bot ignoriert ihre Befehle. Hake sie in der Kategorie 📊 Übersicht (Bereich Plattformen) an und klicke auf Einstellungen speichern.',
    '⚠️ {platform} je pripojený, ale vypnutý – bot jeho príkazy ignoruje. Zaškrtni ho v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '⚠️ {platform} ist verbunden, aber deaktiviert – der Bot ignoriert ihre Befehle. Hake sie in der Kategorie 📊 Übersicht (Bereich Plattformen) an und klicke auf Einstellungen speichern.',
    'Verzia bota:': 'Bot-Version:',
    'Verzia bota: {version}': 'Bot-Version: {version}',
    'beží na {url}': 'läuft auf {url}',
    'nebeží – {error}': 'läuft nicht – {error}',
    'Fronta: {queue}': 'Warteschlange: {queue}',
    'Zatiaľ žiadne logy.': 'Noch keine Logs.',
    '{price} bodov': '{price} Punkte',
    'bodov': 'Punkte',
    'vybavené': 'erledigt',
    'Označiť ako vybavené': 'Als erledigt markieren',
    'Importujem…': 'Importiere…',
    'Import zlyhal.': 'Import fehlgeschlagen.',
    'Máš najnovšiu verziu {version}.': 'Du hast die neueste Version {version}.',
    'Je dostupná nová verzia': 'Eine neue Version ist verfügbar',
    'vyplnené': 'ausgefüllt',
    'Kick Client ID': 'Kick Client ID',
    'Kick Client Secret': 'Kick Client Secret',
    'Verejná HTTPS URL pre webhooky (tunel)': 'Öffentliche HTTPS-URL für Webhooks (Tunnel)',
    'ngrok statická doména (napr. nieco.ngrok-free.app)': 'ngrok statische Domain (z. B. etwas.ngrok-free.app)',
    'Twitch Client ID': 'Twitch Client ID',
    'Twitch Client Secret': 'Twitch Client Secret',
    'Twitch ID tvojho kanála (doplní sa samo)': 'Twitch ID deines Kanals (füllt sich selbst aus)',
    'YouTube (Google) Client ID': 'YouTube (Google) Client ID',
    'YouTube (Google) Client Secret': 'YouTube (Google) Client Secret',
    'Discord webhook URL (clip/oznámenia)': 'Discord Webhook URL (Clip/Ankündigungen)',
    'Discord Application ID (pre invite link)': 'Discord Application ID (für den Invite-Link)',
    'Discord bot token (modul, len lokálne)': 'Discord Bot Token (Modul, nur lokal)',
    'Redirect URI nižšie idú cez pevnú verejnú (ngrok) adresu. Pred kliknutím na Pripojiť musí bežať tunel (Spustiť tunel nižšie).': 'Die Redirect URIs unten gehen über die feste öffentliche (ngrok) Adresse. Vor dem Klicken auf Verbinden muss der Tunnel laufen (Tunnel starten unten).',
    'Redirect URI nižšie sú lokálne. Pre Twitch (vyžaduje HTTPS) najprv vyššie vyplň ngrok statickú doménu a authtoken, ulož Setup a spusti tunel – adresa sa potom zmení na verejnú.': 'Die Redirect URIs unten sind lokal. Für Twitch (verlangt HTTPS) fülle zuerst oben die ngrok statische Domain und den authtoken aus, speichere das Setup und starte den Tunnel – die Adresse ändert sich dann auf die öffentliche.',
    'Priečinok: {path}': 'Ordner: {path}',
    '{count} meno': '{count} Name',
    '{count} mien': '{count} Namen',
    'meno': 'Name',
    'mien': 'Namen',
    'Posledné: {items}': 'Zuletzt: {items}',
    'resub': 'resub',
    'kľúčové slovo': 'Schlüsselwort',
    '· kľúčové slovo': '· Schlüsselwort',
    'prihlasovanie ešte {minutes} min': 'Anmeldung noch {minutes} Min',
    'subovia majú {weight}× väčšiu šancu': 'Subs haben eine {weight}× größere Chance',
    'šance podľa tieru suba (T1 {tier1}× · T2 {tier2}× · T3 {tier3}×)': 'Chancen nach Sub-Tier (T1 {tier1}× · T2 {tier2}× · T3 {tier3}×)',
    'Účastníci ({count}) – ⭐ prepne suba, tier nastavíš výberom —/T1/T2/T3:': 'Teilnehmer ({count}) – ⭐ schaltet den Sub um, das Tier stellst du mit der Auswahl —/T1/T2/T3 ein:',
    'tier nastavíš výberom —/T1/T2/T3:': 'das Tier stellst du mit der Auswahl —/T1/T2/T3 ein:',
    'Prepnúť suba': 'Sub umschalten',
    'Nastaviť tier účastníka': 'Tier des Teilnehmers einstellen',
    '— bez tieru': '— ohne Tier',
    'váha': 'Gewicht',
    '· váha': '· Gewicht',
    'cena:': 'Preis:',
    '· cena:': '· Preis:',
    'Správy víťaza z chatu (najnovšie dole):': 'Nachrichten des Gewinners aus dem Chat (neueste unten):',
    'Víťaz zatiaľ do chatu nič nenapísal.': 'Der Gewinner hat noch nichts in den Chat geschrieben.',
    'História výhercov:': 'Historie der Gewinner:',
    'prelosované': 'neu ausgelost',
    '· prelosované': '· neu ausgelost',
    'QR kód na otvorenie dashboardu v mobile': 'QR-Code zum Öffnen des Dashboards am Handy',
    'Adresa pre mobil:': 'Adresse fürs Handy:',
    'Adresa pre mobil: {url}': 'Adresse fürs Handy: {url}',
    '⚠️ Tunelová adresa zatiaľ nie je nastavená – vyššie vyplň ngrok statickú doménu a authtoken, ulož Setup a klikni Spustiť tunel.': '⚠️ Die Tunnel-Adresse ist noch nicht eingestellt – fülle oben die ngrok statische Domain und den authtoken aus, speichere das Setup und klicke auf Tunnel starten.',
    'Dostupné zvuky: {sounds}': 'Verfügbare Sounds: {sounds}',
    'vlastný súbor': 'eigene Datei',
    ', vlastný súbor': ', eigene Datei',
    '({price} b.)': '({price} P.)',
    '({price} b., vlastný súbor)': '({price} P., eigene Datei)',
    'použiť pre oznámenia': 'für Ankündigungen verwenden',
    'použiť pre uvítanie': 'für Begrüßung verwenden',
    'Verzia {version}': 'Version {version}',
    '📜 Patch notes': '📜 Patch notes',
    '🎉 Čo je nové vo verzii {version}': '🎉 Was ist neu in Version {version}',
    'Jazyk': 'Sprache',
    'Jazyk aplikácie': 'Sprache der Anwendung',
    'Jazyk dashboardu': 'Sprache des Dashboards',
    'Jazyk bota': 'Sprache des Bots',
    'Jazyk správ bota': 'Sprache der Bot-Nachrichten',
    'Rovnaký ako jazyk appky': 'Gleich wie die Sprache der App',
    'Slovenčina': 'Slovenčina',
    'English': 'English',
    '🌐 Jazyk': '🌐 Sprache',
    'Jazyk aplikácie prepne celý dashboard. Jazyk správ bota určuje, v akom jazyku bot odpovedá v chate; tvoje vlastné texty sa nemenia.': 'Die Sprache der Anwendung schaltet das ganze Dashboard um. Die Sprache der Bot-Nachrichten bestimmt, in welcher Sprache der Bot im Chat antwortet; deine eigenen Texte ändern sich nicht.',
    'Jazyk správ bota do chatu': 'Sprache der Bot-Nachrichten in den Chat',
    'Rovnaký ako jazyk aplikácie': 'Gleich wie die Sprache der Anwendung',
    'Jazyk / Language': 'Jazyk / Language',
    '🎨 Téma vzhľadu': '🎨 Design-Thema',
    'Téma vzhľadu': 'Design-Thema',
    'Vyber si vzhľad celého dashboardu. Voľba sa uloží a ostane aj po reštarte či aktualizácii.': 'Wähle das Aussehen des ganzen Dashboards. Die Wahl wird gespeichert und bleibt auch nach Neustart oder Update.',
    'Moderný tmavý': 'Modern dunkel',
    'Gaming neón': 'Gaming Neon',
    'Čistý minimalistický': 'Sauber minimalistisch',
    'Stream kokpit': 'Stream-Cockpit',
    'Tmavý dashboard v N1GHT farbách': 'Dunkles Dashboard in N1GHT Farben',
    'Tmavomodrý neónový gaming štýl': 'Dunkelblauer Neon-Gaming-Stil',
    'Svetlý a vzdušný dizajn': 'Helles und luftiges Design',
    'Gradient sidebar a veľké karty': 'Gradient-Sidebar und große Karten',
    'Aktualizácia appky: pomocný skript teraz počká, kým sa stará appka úplne vypne, až potom nahradí súbor a novú verziu sám znova spustí.': 'App-Update: Das Hilfsskript wartet jetzt, bis sich die alte App vollständig beendet hat, erst dann ersetzt es die Datei und startet die neue Version selbst erneut.',
    'Témy vzhľadu dashboardu: Moderný tmavý, Gaming neón, Čistý minimalistický a Stream kokpit. Prepneš ich v hlavičke alebo v Setupe a voľba sa pamätá aj po aktualizácii.': 'Design-Themen des Dashboards: Modern dunkel, Gaming Neon, Sauber minimalistisch und Stream-Cockpit. Du schaltest sie in der Kopfzeile oder im Setup um und die Wahl wird auch nach einem Update gemerkt.',
    '🌐': '🌐',
    '🎨': '🎨',
    '✨ Pridané': '✨ Hinzugefügt',
    '🛠️ Opravené': '🛠️ Behoben',
    '🔄 Zmenené': '🔄 Geändert',
    '🗑️ Odstránené': '🗑️ Entfernt',
    'Prepínanie jazyka: angličtina sa už naozaj prepne. Slovník prekladov chýbal v zabalenej appke, takže prepnutie do angličtiny nič nespravilo.': 'Sprachumschaltung: Englisch schaltet jetzt wirklich um. Das Übersetzungswörterbuch fehlte in der verpackten App, sodass das Umschalten auf Englisch nichts tat.',
    'Aktualizácia appky: appka si už neponúka vlastnú verziu ako aktualizáciu donekonečna. Prechodové vydania 1.1.0 až 1.1.2 sa správne porovnávajú so sémantickými verziami a od tejto verzie idú aktualizácie normálne.': 'App-Update: Die App bietet sich ihre eigene Version nicht mehr endlos als Update an. Die Übergangsversionen 1.1.0 bis 1.1.2 werden korrekt mit semantischen Versionen verglichen und ab dieser Version laufen Updates normal.',
    'Štart appky na Windowse: okno appky teraz beží oddelene od bota, takže ak sa okno nepodarí otvoriť, dashboard sa otvorí v prehliadači a bot zostáva bežať.': 'App-Start auf Windows: Das App-Fenster läuft jetzt getrennt vom Bot, sodass sich, wenn sich das Fenster nicht öffnen lässt, das Dashboard im Browser öffnet und der Bot weiterläuft.',
    'Štart appky na Windowse: ak sa natívne okno zavrie hneď po štarte, dashboard sa otvorí v prehliadači a bot zostáva bežať, namiesto tichého vypnutia. Chyby pri štarte sa zapisujú do logu.': 'App-Start auf Windows: Wenn sich das native Fenster gleich nach dem Start schließt, öffnet sich das Dashboard im Browser und der Bot läuft weiter, statt sich still zu beenden. Fehler beim Start werden ins Log geschrieben.',
    'Nastavenia aplikácie v Setupe: upozornenia na aktualizáciu zapnúť/vypnúť, pri zavretí okna (X) nechať appku bežať na pozadí v tray a autostart po prihlásení do Windows a tlačidlo Skontrolovať aktualizácie na manuálnu kontrolu.': 'App-Einstellungen im Setup: Update-Benachrichtigungen ein-/ausschalten, beim Schließen des Fensters (X) die App im Hintergrund im Tray laufen lassen und Autostart nach der Anmeldung bei Windows sowie die Schaltfläche Nach Updates suchen zur manuellen Prüfung.',
    'Nové číslovanie verzií: táto verzia je 1.1.0, predchádzajúca vydaná appka je 1.0.0.': 'Neue Versionsnummerierung: Diese Version ist 1.1.0, die vorherige veröffentlichte App ist 1.0.0.',
    'Ikona appky je naše N1GHT logo.': 'Das App-Symbol ist unser N1GHT Logo.',
    'Prepínanie jazyka slovenčina/angličtina: appka aj správy bota, prepínač v dashboarde a v Setupe.': 'Sprachumschaltung Slowakisch/Englisch: App und Bot-Nachrichten, Umschalter im Dashboard und im Setup.',
    'Discord modul: vlastný Discord bot v appke (uvítanie členov, live oznámenia, !ping a vlastné príkazy), sprievodca v kategórii Discord. Predvolene je vypnutý.': 'Discord-Modul: eigener Discord Bot in der App (Begrüßung von Mitgliedern, Live-Ankündigungen, !ping und eigene Befehle), Anleitung in der Kategorie Discord. Standardmäßig ist es aus.',
    'Zvukové alerty za body: !zvuk <meno> a zoznam !zvuky, OBS widget /sound-alerts, vstavané aj vlastné zvuky z priečinka sounds.': 'Sound-Alerts für Punkte: !zvuk <meno> und Liste !zvuky, OBS-Widget /sound-alerts, eingebaute und eigene Sounds aus dem Ordner sounds.',
    'Príkaz !clip: na Twitchi vytvorí klip cez API a pošle odkaz do chatu (po aktualizácii treba v Setupe znova Pripojiť Twitch); na Kicku a YouTube bot zrozumiteľne povie, že clip API pre botov nemajú.': 'Befehl !clip: erstellt auf Twitch über die API einen Clip und sendet den Link in den Chat (nach dem Update musst du im Setup erneut Twitch verbinden); auf Kick und YouTube sagt der Bot verständlich, dass sie keine Clip API für Bots haben.',
    'Cieľ followerov: OBS widget /follower-goal s progresom, počet z API platformy alebo ručne z dashboardu.': 'Follower-Ziel: OBS-Widget /follower-goal mit Fortschritt, Zahl aus der API der Plattform oder manuell aus dem Dashboard.',
    'Automatický shoutout pri followe s odkazom na kanál a ochranou proti spamu.': 'Automatischer Shoutout bei Follow mit Link zum Kanal und Schutz vor Spam.',
    'Loyalty úrovne: body za aktivitu v chate, príkaz !uroven a prehľad najvernejších divákov v dashboarde.': 'Loyalty-Level: Punkte für Aktivität im Chat, Befehl !uroven und Übersicht der treuesten Zuschauer im Dashboard.',
    'Okno „Čo je nové“ po aktualizácii: po prvom spustení novej verzie ukáže, čo bolo pridané, opravené, zmenené alebo odstránené. Neskôr ho otvoríš v Prehľade v karte Novinky.': 'Fenster „Was ist neu“ nach einem Update: zeigt beim ersten Start der neuen Version, was hinzugefügt, behoben, geändert oder entfernt wurde. Später öffnest du es in der Übersicht in der Karte Neuigkeiten.',
    'YouTube: nový člen a Super Chat sa ohlásia v chate.': 'YouTube: neues Mitglied und Super Chat werden im Chat angekündigt.',
    'Moderovanie: timeout už posiela správne ID používateľa na všetkých platformách.': 'Moderation: Timeout sendet jetzt auf allen Plattformen die richtige Nutzer-ID.',
    'YouTube live chat: bot ignoruje vlastné správy a históriu chatu po pripojení, príkazy sa nevykonajú spätne.': 'YouTube Live-Chat: Der Bot ignoriert eigene Nachrichten und die Chat-Historie nach dem Verbinden, Befehle werden nicht rückwirkend ausgeführt.',
    'YouTube: podrobný Google Cloud sprievodca priamo v Setupe.': 'YouTube: ausführliche Google Cloud Anleitung direkt im Setup.',
    'Moderovanie: v dashboarde sa dajú nastaviť povolené domény, CAPS a spam prahy, výnimka pre subov/členov a varovná správa.': 'Moderation: Im Dashboard lassen sich erlaubte Domains, CAPS- und Spam-Schwellen, Ausnahme für Subs/Mitglieder und Warnnachricht einstellen.',
    'Plnohodnotná Windows aplikácia N1GHT-Bot.exe s vlastným oknom.': 'Vollwertige Windows-Anwendung N1GHT-Bot.exe mit eigenem Fenster.',
    'Aktualizácie cez GitHub: banner „Dostupná aktualizácia“, stiahnutie, overenie checksumu a reštart appky.': 'Updates über GitHub: Banner „Update verfügbar“, Download, Prüfung der Prüfsumme und Neustart der App.',
    'Import nastavení zo starého priečinka v Setupe.': 'Import der Einstellungen aus dem alten Ordner im Setup.',
    'Sprievodca „Prvé spustenie“ a autostart po prihlásení do Windowsu.': 'Anleitung „Erster Start“ und Autostart nach der Anmeldung bei Windows.',
    'Predvolené nastavenia sú neutrálne, appku môže používať každý streamer s vlastnými účtami.': 'Die Standardeinstellungen sind neutral, die App kann jeder Streamer mit eigenen Konten nutzen.',
    'Minihry o body: !duel, !kviz a !loteria.': 'Minispiele um Punkte: !duel, !kviz und !loteria.',
    'Obchod za body: !obchod a !kupit, nákupy vidno v dashboarde.': 'Shop für Punkte: !obchod und !kupit, Käufe sind im Dashboard sichtbar.',
    'Príkaz !help so zoznamom príkazov pre divákov.': 'Befehl !help mit der Befehlsliste für Zuschauer.',
    'Najprv nastav heslo': 'Stelle zuerst ein Passwort ein',
    'Ovládanie z mobilu ešte nie je zapnuté. Na počítači otvor dashboard, v kategórii 🔌 Setup / Pripojenie nájdi 📱 Ovládanie z mobilu a nastav si heslo. Potom načítaj QR kód znova a prihlás sa.': 'Die Steuerung vom Handy ist noch nicht aktiviert. Öffne auf dem Computer das Dashboard, finde in der Kategorie 🔌 Setup / Verbindung 📱 Steuerung vom Handy und stelle dir ein Passwort ein. Scanne danach den QR-Code erneut und melde dich an.',
    'Vytvor si heslo': 'Erstelle dir ein Passwort',
    'Dashboard beží nonstop a je dostupný cez internet, preto potrebuje heslo. Zadaj jednorazový setup kód, ktorý ti dal Jozif, a zvol si vlastné heslo.': 'Das Dashboard läuft nonstop und ist über das Internet erreichbar, deshalb braucht es ein Passwort. Gib den einmaligen Setup-Code ein, den dir Jozif gegeben hat, und wähle dir ein eigenes Passwort.',
    'Setup kód': 'Setup-Code',
    'Heslo ešte raz': 'Passwort noch einmal',
    'Nastaviť heslo a prihlásiť sa': 'Passwort einstellen und anmelden',
    'Prihlásenie': 'Anmeldung',
    'Zadaj heslo dashboardu N1GHT Bot.': 'Gib das Passwort des N1GHT Bot Dashboards ein.',
    'Heslo': 'Passwort',
    'Prihlásiť sa': 'Anmelden',
    'Nepodarilo sa.': 'Es ist fehlgeschlagen.',
    'Server neodpovedá, skús znova.': 'Der Server antwortet nicht, versuch es erneut.',
    'Pripojené ✅': 'Verbunden ✅',
    'Nepodarilo sa ❌': 'Fehlgeschlagen ❌',
    'Späť do aplikácie N1GHT Bot': 'Zurück zur Anwendung N1GHT Bot',
    'Platforma vrátila chybu: {error}': 'Die Plattform hat einen Fehler zurückgegeben: {error}',
    'chýba autorizačný kód': 'fehlender Autorisierungscode',
    'Platforma vrátila chybu: chýba autorizačný kód': 'Die Plattform hat einen Fehler zurückgegeben: fehlender Autorisierungscode',
    'Prihlás sa prosím.': 'Melde dich bitte an.',
    'Outro widget funguje len lokálne na tomto počítači.': 'Das Outro-Widget funktioniert nur lokal auf diesem Computer.',
    'Socials widget funguje len lokálne na tomto počítači.': 'Das Socials-Widget funktioniert nur lokal auf diesem Computer.',
    'Battle widget funguje len lokálne na tomto počítači.': 'Das Battle-Widget funktioniert nur lokal auf diesem Computer.',
    'Zvukové alerty fungujú len lokálne na tomto počítači.': 'Sound-Alerts funktionieren nur lokal auf diesem Computer.',
    'Len lokálne.': 'Nur lokal.',
    'Zvuk sa nenašiel.': 'Sound nicht gefunden.',
    'Follower widget funguje len lokálne na tomto počítači.': 'Das Follower-Widget funktioniert nur lokal auf diesem Computer.',
    'Tunelová adresa nie je nastavená.': 'Die Tunnel-Adresse ist nicht eingestellt.',
    'Chýba bezpečnostná hlavička.': 'Fehlender Sicherheits-Header.',
    'Toto sa dá nastaviť len lokálne na počítači.': 'Das lässt sich nur lokal auf dem Computer einstellen.',
    'Najprv klikni Spustiť tunel – OAuth redirect ide cez verejnú tunelovú adresu a bez bežiaceho tunela by sa pripojenie nemalo kam vrátiť.': 'Klicke zuerst auf Tunnel starten – die OAuth-Weiterleitung geht über die öffentliche Tunnel-Adresse und ohne laufenden Tunnel hätte die Verbindung nirgends zurückzukehren.',
    ' Platforma {platform} je zároveň zapnutá v kategórii 📊 Prehľad (sekcia Platformy).': ' Die Plattform {platform} ist zugleich in der Kategorie 📊 Übersicht (Bereich Plattformen) aktiviert.',
    ' Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': ' Die Plattform kick ist zugleich in der Kategorie 📊 Übersicht aktiviert (ohne das ignoriert der Bot Befehle).',
    'Šance giveaway sa nepodarilo uložiť do configu: {error}': 'Die Giveaway-Chancen konnten nicht in die Config gespeichert werden: {error}',
    'Šance giveaway sa nepodarilo uložiť: {error}': 'Die Giveaway-Chancen konnten nicht gespeichert werden: {error}',
    'Aréna battle animácie: 🏟️ Gladiátorská, zvuk zapnutý.': 'Arena der Battle-Animation: 🏟️ Gladiator, Sound an.',
    'Aréna battle animácie: 🏟️ Gladiátorská, zvuk vypnutý.': 'Arena der Battle-Animation: 🏟️ Gladiator, Sound aus.',
    'Aréna battle animácie: 🌙 Nočná, zvuk zapnutý.': 'Arena der Battle-Animation: 🌙 Nacht, Sound an.',
    'Aréna battle animácie: 🌙 Nočná, zvuk vypnutý.': 'Arena der Battle-Animation: 🌙 Nacht, Sound aus.',
    'Aréna battle animácie: ❄️ Zimná, zvuk zapnutý.': 'Arena der Battle-Animation: ❄️ Winter, Sound an.',
    'Aréna battle animácie: ❄️ Zimná, zvuk vypnutý.': 'Arena der Battle-Animation: ❄️ Winter, Sound aus.',
    'Aréna battle animácie: 🌋 Lávová, zvuk zapnutý.': 'Arena der Battle-Animation: 🌋 Lava, Sound an.',
    'Aréna battle animácie: 🌋 Lávová, zvuk vypnutý.': 'Arena der Battle-Animation: 🌋 Lava, Sound aus.',
    '🏟️ Gladiátorská': '🏟️ Gladiator',
    '🌙 Nočná': '🌙 Nacht',
    '❄️ Zimná': '❄️ Winter',
    '🌋 Lávová': '🌋 Lava',
    'Šance giveaway: rovnaká šanca pre všetkých.': 'Giveaway-Chancen: gleiche Chance für alle.',
    'Šance giveaway podľa tieru suba: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×.': 'Giveaway-Chancen nach Sub-Tier: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×.',
    'Tier musí byť 0–3 (0 = bez tieru).': 'Tier muss 0–3 sein (0 = ohne Tier).',
    ' (Backend zatiaľ nepozná tiery, uložené len ako sub/nie sub.)': ' (Das Backend kennt Tiers noch nicht, nur als Sub/nicht Sub gespeichert.)',
    '{message} (Backend zatiaľ nepozná tiery, uložené len ako sub/nie sub.)': '{message} (Das Backend kennt Tiers noch nicht, nur als Sub/nicht Sub gespeichert.)',
    'Nastavenie tieru nie je dostupné.': 'Einstellen des Tiers ist nicht verfügbar.',
    'Neznáma akcia.': 'Unbekannte Aktion.',
    ' ⚠️ Pozor: žiadna platforma nie je zapnutá (kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu prihlásiť.': ' ⚠️ Achtung: Keine Plattform ist aktiviert (Kategorie 📊 Übersicht, Bereich Plattformen), Zuschauer können sich noch nicht anmelden.',
    '{message} ⚠️ Pozor: žiadna platforma nie je zapnutá (kategória 📊 Prehľad, sekcia Platformy), diváci sa zatiaľ nemôžu prihlásiť.': '{message} ⚠️ Achtung: Keine Plattform ist aktiviert (Kategorie 📊 Übersicht, Bereich Plattformen), Zuschauer können sich noch nicht anmelden.',
    'Battle animácia spustená ({seconds} s), výherca @{winner} sa oznámi po nej.': 'Battle-Animation gestartet ({seconds} s), Gewinner @{winner} wird nach ihr bekannt gegeben.',
    'Nákup označený ako vybavený.': 'Kauf als erledigt markiert.',
    'Nákup sa nenašiel.': 'Kauf nicht gefunden.',
    '🌙 Test z N1GHT Bot appky – Discord modul funguje!': '🌙 Test aus der N1GHT Bot App – das Discord-Modul funktioniert!',
    'Testovacia správa odoslaná na Discord.': 'Testnachricht an Discord gesendet.',
    'Test zlyhal – skontroluj token, ID kanála a oprávnenia bota (pozri Logy).': 'Der Test ist fehlgeschlagen – prüfe Token, Kanal-ID und Berechtigungen des Bots (siehe Logs).',
    'Zvuk {name} zaradený do widgetu.': 'Sound {name} in das Widget eingereiht.',
    'Zvuk sa nepodarilo zaradiť: neznámy zvuk': 'Sound konnte nicht eingereiht werden: unbekannter Sound',
    'Zvuk sa nepodarilo zaradiť: zvuky majú cooldown, skús o {wait} s': 'Sound konnte nicht eingereiht werden: Sounds haben Cooldown, versuch es in {wait} s',
    'Zvuk sa nepodarilo zaradiť: tvoj ďalší zvuk bude možný o {wait} s': 'Sound konnte nicht eingereiht werden: dein nächster Sound wird in {wait} s möglich sein',
    'Zvuk sa nepodarilo zaradiť: {reason}': 'Sound konnte nicht eingereiht werden: {reason}',
    'Vypnutie je povolené len lokálne z tohto počítača.': 'Beenden ist nur lokal von diesem Computer erlaubt.',
    'Bot sa vypína.': 'Der Bot wird beendet.',
    'Heslo ešte nie je nastavené.': 'Das Passwort ist noch nicht eingestellt.',
    'Príliš veľa zlých pokusov. Skús znova o {seconds} s.': 'Zu viele falsche Versuche. Versuch es erneut in {seconds} s.',
    'Nesprávne heslo.': 'Falsches Passwort.',
    'Heslo už je nastavené, prihlás sa.': 'Das Passwort ist schon eingestellt, melde dich an.',
    'Vytvorenie hesla je dostupné len v server režime.': 'Erstellen eines Passworts ist nur im Server-Modus verfügbar.',
    'Nesprávny setup kód.': 'Falscher Setup-Code.',
    'Heslá sa nezhodujú.': 'Die Passwörter stimmen nicht überein.',
    'Súčasné heslo nesedí.': 'Das aktuelle Passwort stimmt nicht.',
    'Nové heslá sa nezhodujú.': 'Die neuen Passwörter stimmen nicht überein.',
    'Setup uložený lokálne do .env.': 'Setup lokal in .env gespeichert.',
    'Import nastavení zo starého priečinka: {files}': 'Einstellungen aus dem alten Ordner importiert: {files}',
    'Vypínam bota (stop-windows.bat).': 'Ich beende den Bot (stop-windows.bat).',
    'Prihlásenie do dashboardu.': 'Anmeldung ins Dashboard.',
    'Neúspešný pokus o prihlásenie do dashboardu.': 'Fehlgeschlagener Versuch, sich ins Dashboard anzumelden.',
    'Heslo dashboardu vytvorené cez setup kód.': 'Dashboard-Passwort über den Setup-Code erstellt.',
    'Heslo dashboardu zmenené.': 'Dashboard-Passwort geändert.',
    '[kick] webhook {event} odmietnutý: neplatný podpis.': '[kick] Webhook {event} abgelehnt: ungültige Signatur.',
    '[kick] webhook prijatý: chat správa od @{user}: {content}': '[kick] Webhook empfangen: Chat-Nachricht von @{user}: {content}',
    '[kick] webhook prijatý: {event}': '[kick] Webhook empfangen: {event}',
    '[kick] spracovanie webhooku {event} zlyhalo: {error}': '[kick] Verarbeitung des Webhooks {event} fehlgeschlagen: {error}',
    'N1GHT Bot aplikácia: http://{host}:{port}  (Ctrl+C = koniec)': 'N1GHT Bot Anwendung: http://{host}:{port}  (Ctrl+C = Ende)',
    'Heslo musí mať aspoň {length} znakov.': 'Das Passwort muss mindestens {length} Zeichen haben.',
    'Heslo musí mať aspoň 8 znakov.': 'Das Passwort muss mindestens 8 Zeichen haben.',
    'Heslo dashboardu je nastavené.': 'Das Dashboard-Passwort ist eingestellt.',
    'Autostart je dostupný len vo Windowse.': 'Autostart ist nur auf Windows verfügbar.',
    'Autostart sa nepodarilo nastaviť: {error}': 'Autostart konnte nicht eingestellt werden: {error}',
    'Appka sa spustí sama po prihlásení do Windows.': 'Die App startet von selbst nach der Anmeldung bei Windows.',
    'Autostart po prihlásení je vypnutý.': 'Autostart nach der Anmeldung ist aus.',
    'Neznáma platforma {platform}.': 'Unbekannte Plattform {platform}.',
    'Najprv vyplň a ulož {platform} Client ID a Client Secret.': 'Fülle zuerst {platform} Client ID und Client Secret aus und speichere.',
    'Autorizácia vypršala alebo nesedí – skús Pripojiť znova.': 'Die Autorisierung ist abgelaufen oder stimmt nicht – versuch Verbinden erneut.',
    'Výmena kódu zlyhala (HTTP {status}). Skontroluj Client ID/Secret a redirect URI v nastaveniach aplikácie.': 'Der Austausch des Codes ist fehlgeschlagen (HTTP {status}). Prüfe Client ID/Secret und Redirect URI in den App-Einstellungen.',
    '{platform} je pripojený. Tokeny sú uložené lokálne a budú sa samy obnovovať.': '{platform} ist verbunden. Tokens sind lokal gespeichert und erneuern sich selbst.',
    '{platform} je pripojený. Tokeny sú uložené lokálne a budú sa samy obnovovať. Platforma {platform2} je zároveň zapnutá v kategórii 📊 Prehľad (sekcia Platformy).': '{platform} ist verbunden. Tokens sind lokal gespeichert und erneuern sich selbst. Die Plattform {platform2} ist zugleich in der Kategorie 📊 Übersicht (Bereich Plattformen) aktiviert.',
    'Najprv pripoj Kick (tlačidlo Pripojiť Kick).': 'Verbinde zuerst Kick (Schaltfläche Kick verbinden).',
    'Chýba verejná HTTPS URL. Spusti tunel nižšie alebo vlož vlastnú URL a ulož – bez nej Kick nevie, kam posielať správy.': 'Die öffentliche HTTPS-URL fehlt. Starte den Tunnel unten oder trage eine eigene URL ein und speichere – ohne sie weiß Kick nicht, wohin Nachrichten zu senden sind.',
    'Webhooky zaregistrované.': 'Webhooks registriert.',
    ' Kick potvrdil odbery: {events}.': ' Kick hat die Abos bestätigt: {events}.',
    ' Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': ' Vergiss nicht, in den Kick Developer App-Einstellungen Webhooks zu aktivieren und die URL auf {url}/webhook/kick einzustellen',
    'Webhooky zaregistrované. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': 'Webhooks registriert. Vergiss nicht, in den Kick Developer App-Einstellungen Webhooks zu aktivieren und die URL auf {url}/webhook/kick einzustellen',
    'Webhooky zaregistrované. Kick potvrdil odbery: {events}. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick': 'Webhooks registriert. Kick hat die Abos bestätigt: {events}. Vergiss nicht, in den Kick Developer App-Einstellungen Webhooks zu aktivieren und die URL auf {url}/webhook/kick einzustellen',
    'Webhooky zaregistrované. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': 'Webhooks registriert. Vergiss nicht, in den Kick Developer App-Einstellungen Webhooks zu aktivieren und die URL auf {url}/webhook/kick einzustellen Die Plattform kick ist zugleich in der Kategorie 📊 Übersicht aktiviert (ohne das ignoriert der Bot Befehle).',
    'Webhooky zaregistrované. Kick potvrdil odbery: {events}. Nezabudni v Kick Developer nastaveniach aplikácie zapnúť webhooky a nastaviť URL na {url}/webhook/kick Platforma kick je zároveň zapnutá v kategórii 📊 Prehľad (bez toho bot príkazy ignoruje).': 'Webhooks registriert. Kick hat die Abos bestätigt: {events}. Vergiss nicht, in den Kick Developer App-Einstellungen Webhooks zu aktivieren und die URL auf {url}/webhook/kick einzustellen Die Plattform kick ist zugleich in der Kategorie 📊 Übersicht aktiviert (ohne das ignoriert der Bot Befehle).',
    'Registrácia webhookov zlyhala (HTTP {status}). Skontroluj, či má aplikácia zapnuté webhooky a scope events:subscribe.': 'Registrierung der Webhooks fehlgeschlagen (HTTP {status}). Prüfe, ob die Anwendung Webhooks und den Scope events:subscribe aktiviert hat.',
    'ngrok statická doména nie je platná. Vlož len doménu z ngrok dashboardu, napr. nieco.ngrok-free.app (bez cesty /webhook/kick).': 'Die ngrok statische Domain ist nicht gültig. Trage nur die Domain aus dem ngrok Dashboard ein, z. B. etwas.ngrok-free.app (ohne den Pfad /webhook/kick).',
    'Tunel už beží na pevnej adrese {url}. Webhook URL sa po reštarte nemení.': 'Der Tunnel läuft schon auf der festen Adresse {url}. Die Webhook-URL ändert sich nach einem Neustart nicht.',
    'Tunel už beží: {url}': 'Der Tunnel läuft schon: {url}',
    'ngrok nie je nainštalovaný alebo ho aplikácia nevie nájsť. Vo Windowse ho nainštaluj príkazom `winget install ngrok -s msstore` (alebo z ngrok.com/download/windows), reštartuj N1GHT Bot a skús znova. Ak chceš zatiaľ cloudflared, vymaž pole ngrok statická doména a ulož Setup.': 'ngrok ist nicht installiert oder die Anwendung kann es nicht finden. Installiere es auf Windows mit dem Befehl `winget install ngrok -s msstore` (oder von ngrok.com/download/windows), starte N1GHT Bot neu und versuch es erneut. Wenn du vorerst cloudflared willst, lösche das Feld ngrok statische Domain und speichere das Setup.',
    'cloudflared nie je nainštalovaný. Stiahni ho z developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads alebo vyplň ngrok statickú doménu a authtoken v Setupe.': 'cloudflared ist nicht installiert. Lade es von developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads herunter oder fülle die ngrok statische Domain und den authtoken im Setup aus.',
    'Chýba ngrok authtoken. Skopíruj ho z dashboard.ngrok.com (Your Authtoken), vlož ho do Setupu a ulož. Nikdy ho neposielaj do chatu.': 'Der ngrok authtoken fehlt. Kopiere ihn von dashboard.ngrok.com (Your Authtoken), trage ihn ins Setup ein und speichere. Sende ihn nie in den Chat.',
    'Tunel ({provider}) sa nepodarilo spustiť: {error}': 'Tunnel ({provider}) konnte nicht gestartet werden: {error}',
    'Tunel beží na pevnej adrese {url} – webhook URL {url2}/webhook/kick nastav v Kick Developer aplikácii len raz a potom klikni Zaregistrovať webhooky. Po reštarte bota sa tunel spustí sám, URL sa nezmení.': 'Der Tunnel läuft auf der festen Adresse {url} – stelle die Webhook-URL {url2}/webhook/kick in der Kick Developer App nur einmal ein und klicke danach auf Webhooks registrieren. Nach einem Neustart des Bots startet der Tunnel von selbst, die URL ändert sich nicht.',
    'Tunel beží: {url} – túto URL nastav v Kick Developer aplikácii ako webhook URL + /webhook/kick a potom klikni Zaregistrovať webhooky.': 'Der Tunnel läuft: {url} – stelle diese URL in der Kick Developer App als Webhook-URL + /webhook/kick ein und klicke danach auf Webhooks registrieren.',
    'ngrok tunel sa nepodarilo spustiť. Skontroluj, či statická doména a authtoken patria k tomu istému ngrok účtu a či už doménu nepoužíva iný ngrok proces.': 'Der ngrok Tunnel konnte nicht gestartet werden. Prüfe, ob statische Domain und authtoken zum selben ngrok Konto gehören und ob die Domain nicht schon ein anderer ngrok Prozess nutzt.',
    ' ngrok hlási: {detail}': ' ngrok meldet: {detail}',
    'ngrok tunel sa nepodarilo spustiť. Skontroluj, či statická doména a authtoken patria k tomu istému ngrok účtu a či už doménu nepoužíva iný ngrok proces. ngrok hlási: {detail}': 'Der ngrok Tunnel konnte nicht gestartet werden. Prüfe, ob statische Domain und authtoken zum selben ngrok Konto gehören und ob die Domain nicht schon ein anderer ngrok Prozess nutzt. ngrok meldet: {detail}',
    'Tunel sa nepodarilo spustiť (URL neprišla). Skontroluj pripojenie a skús znova.': 'Der Tunnel konnte nicht gestartet werden (URL kam nicht). Prüfe die Verbindung und versuch es erneut.',
    'Kontrola aktualizácií zlyhala: {error}': 'Update-Prüfung fehlgeschlagen: {error}',
    'Dostupná aktualizácia {version} (aktuálna {current}).': 'Verfügbares Update {version} (aktuelle {current}).',
    'Aktualizácia jedným kliknutím funguje len v nainštalovanej appke (N1GHT-Bot.exe).': 'Update mit einem Klick funktioniert nur in der installierten App (N1GHT-Bot.exe).',
    'Aktualizácia už prebieha.': 'Ein Update läuft schon.',
    'Žiadna novšia verzia nie je dostupná.': 'Keine neuere Version ist verfügbar.',
    'Sťahujem aktualizáciu {version}…': 'Ich lade das Update {version} herunter…',
    'Stiahnutý súbor nesedí s checksumom, aktualizáciu som zrušil. Stará verzia beží ďalej.': 'Die heruntergeladene Datei stimmt nicht mit der Prüfsumme überein, ich habe das Update abgebrochen. Die alte Version läuft weiter.',
    'Aktualizácia {version} stiahnutá a overená, appka sa reštartuje.': 'Update {version} heruntergeladen und geprüft, die App startet neu.',
    'Aktualizácia {version} je stiahnutá. Appka sa teraz reštartuje.': 'Update {version} ist heruntergeladen. Die App startet jetzt neu.',
    'Aktualizácia zlyhala': 'Update fehlgeschlagen',
    'Aktualizácia zlyhala: {error}. Stará verzia beží ďalej.': 'Update fehlgeschlagen: {error}. Die alte Version läuft weiter.',
    'Zadaj cestu k starému priečinku bota.': 'Gib den Pfad zum alten Bot-Ordner ein.',
    'Priečinok {path} neexistuje. Skontroluj cestu.': 'Der Ordner {path} existiert nicht. Prüfe den Pfad.',
    'To je priečinok tejto appky, nie starý priečinok. Vyber priečinok starého bota.': 'Das ist der Ordner dieser App, nicht der alte Ordner. Wähle den Ordner des alten Bots.',
    'V tom priečinku som nenašiel žiadne nastavenia (.env, config.json, points.json). Vyber priečinok, kde bol starý bot.': 'In diesem Ordner habe ich keine Einstellungen gefunden (.env, config.json, points.json). Wähle den Ordner, wo der alte Bot war.',
    'Importované: {files}. Teraz appku zavri a znova otvor, aby sa pripojenia načítali. Potom môžeš starý priečinok pokojne vymazať.': 'Importiert: {files}. Schließe jetzt die App und öffne sie erneut, damit die Verbindungen geladen werden. Danach kannst du den alten Ordner ruhig löschen.',
    'nepripojený – vyplň Setup a klikni Pripojiť Kick': 'nicht verbunden – fülle das Setup aus und klicke auf Kick verbinden',
    'pripojený, ale chýba verejná URL pre webhooky (Setup)': 'verbunden, aber die öffentliche URL für Webhooks fehlt (Setup)',
    'pripojený (EventSub, chat beží)': 'verbunden (EventSub, Chat läuft)',
    'pripojený (EventSub), ale odber chatu zlyhal – pozri Logy': 'verbunden (EventSub), aber das Chat-Abo ist fehlgeschlagen – siehe Logs',
    'pripojený, dopĺňam ID kanála/bota – ak to trvá, pozri Logy': 'verbunden, ich ergänze die Kanal-/Bot-ID – wenn es dauert, siehe Logs',
    'nepripojený – vyplň Setup a klikni Pripojiť Twitch': 'nicht verbunden – fülle das Setup aus und klicke auf Twitch verbinden',
    'nepripojený – vyplň Setup a klikni Pripojiť YouTube': 'nicht verbunden – fülle das Setup aus und klicke auf YouTube verbinden',
    'pripojený, čaká na livestream (liveChatId nájde sám)': 'verbunden, wartet auf Livestream (liveChatId findet es selbst)',
    'pripravený (live chat beží)': 'bereit (Live-Chat läuft)',
    '[kick] správa neodoslaná – chýba token (pripoj Kick v Setup).': '[kick] Nachricht nicht gesendet – Token fehlt (verbinde Kick im Setup).',
    '[kick] správa neodoslaná – nepoznám ID kanála {channel} (broadcaster_user_id). Skontroluj názov kanála v kategórii 📊 Prehľad (sekcia Platformy) a pripojenie Kicku.': '[kick] Nachricht nicht gesendet – ich kenne die Kanal-ID {channel} nicht (broadcaster_user_id). Prüfe den Kanalnamen in der Kategorie 📊 Übersicht (Bereich Plattformen) und die Kick-Verbindung.',
    '[kick] odoslanie správy ZLYHALO: HTTP {status}, is_sent={sent}, broadcaster_user_id={broadcaster}, odpoveď Kick API: {detail}': '[kick] Senden der Nachricht FEHLGESCHLAGEN: HTTP {status}, is_sent={sent}, broadcaster_user_id={broadcaster}, Antwort der Kick API: {detail}',
    '[kick] zmazanie správy zlyhalo: HTTP {status}, odpoveď Kick API: {detail}': '[kick] Löschen der Nachricht fehlgeschlagen: HTTP {status}, Antwort der Kick API: {detail}',
    '[kick] ID kanála {channel} sa nepodarilo overiť cez API (HTTP {status}: {detail}); použijem uložené ID {saved}.': '[kick] Kanal-ID {channel} konnte über die API nicht geprüft werden (HTTP {status}: {detail}); ich nutze die gespeicherte ID {saved}.',
    '[kick] ID kanála {channel} opravené na {resolved} (predtým uložené {saved} – to bolo pravdepodobne ID bot účtu, správy chodili do jeho chatu).': '[kick] Kanal-ID {channel} auf {resolved} korrigiert (vorher gespeichert {saved} – das war wahrscheinlich die ID des Bot-Kontos, Nachrichten gingen in seinen Chat).',
    '[kick] ID kanála z webhooku: {webhook} (uložené bolo {saved}) – opravujem, odpovede pôjdu do tohto kanála.': '[kick] Kanal-ID aus dem Webhook: {webhook} (gespeichert war {saved}) – ich korrigiere sie, Antworten gehen in diesen Kanal.',
    'nič': 'nichts',
    '[twitch] správa neodoslaná – chýba token (pripoj Twitch v Setupe).': '[twitch] Nachricht nicht gesendet – Token fehlt (verbinde Twitch im Setup).',
    '[twitch] správa neodoslaná – nepoznám ID kanála {channel} alebo ID bota. Pozri Logy vyššie.': '[twitch] Nachricht nicht gesendet – ich kenne die Kanal-ID {channel} oder die Bot-ID nicht. Siehe Logs oben.',
    '[twitch] odoslanie správy ZLYHALO: HTTP {status}, is_sent={sent}, odpoveď Twitch API: {detail}': '[twitch] Senden der Nachricht FEHLGESCHLAGEN: HTTP {status}, is_sent={sent}, Antwort der Twitch API: {detail}',
    '[twitch] zmazanie správy zlyhalo: HTTP {status}, {detail}': '[twitch] Löschen der Nachricht fehlgeschlagen: HTTP {status}, {detail}',
    '[twitch] ID bot účtu sa nepodarilo zistiť (HTTP {status}: {detail}). Skús znova Pripojiť Twitch v Setupe.': '[twitch] ID des Bot-Kontos konnte nicht ermittelt werden (HTTP {status}: {detail}). Versuch erneut Twitch verbinden im Setup.',
    '[twitch] ID kanála {channel} sa nepodarilo zistiť (HTTP {status}: {detail}). Skontroluj názov Twitch kanála v kategórii 📊 Prehľad (sekcia Platformy).': '[twitch] Kanal-ID {channel} konnte nicht ermittelt werden (HTTP {status}: {detail}). Prüfe den Namen des Twitch Kanals in der Kategorie 📊 Übersicht (Bereich Plattformen).',
    '[twitch] ID bot účtu doplnené: {id} ({login}).': '[twitch] ID des Bot-Kontos ergänzt: {id} ({login}).',
    '[twitch] ID kanála {channel} doplnené: {id} (predtým uložené {saved}).': '[twitch] Kanal-ID {channel} ergänzt: {id} (vorher gespeichert {saved}).',
    '[twitch] čakám na pripojenie v Setupe (chýba token/Client ID).': '[twitch] ich warte auf die Verbindung im Setup (Token/Client ID fehlt).',
    '[twitch] čakám na ID kanála/bota – bez nich EventSub chat nebeží a príkazy nefungujú. Dôvod je v Logoch vyššie.': '[twitch] ich warte auf die Kanal-/Bot-ID – ohne sie läuft der EventSub Chat nicht und Befehle funktionieren nicht. Der Grund steht in den Logs oben.',
    '[twitch] EventSub pripojený, chat kanála {channel} beží – príkazy ako !discord majú fungovať.': '[twitch] EventSub verbunden, Chat des Kanals {channel} läuft – Befehle wie !discord sollten funktionieren.',
    '[twitch] EventSub žiada reconnect – prepájam sa.': '[twitch] EventSub verlangt Reconnect – ich verbinde neu.',
    '[twitch] EventSub odber {type} zaregistrovaný (HTTP {status}).': '[twitch] EventSub Abo {type} registriert (HTTP {status}).',
    '[twitch] EventSub odber chatu ZLYHAL: HTTP {status}, odpoveď Twitch API: {detail}. Príkazy nebudú fungovať. Skontroluj: bot je moderátor kanála {channel} (alebo kanál autorizoval aplikáciu), pripojenie v Setupe je ako bot účet a má scope user:read:chat – pri pochybnostiach klikni znova Pripojiť Twitch.': '[twitch] EventSub Chat-Abo FEHLGESCHLAGEN: HTTP {status}, Antwort der Twitch API: {detail}. Befehle werden nicht funktionieren. Prüfe: Der Bot ist Moderator des Kanals {channel} (oder der Kanal hat die Anwendung autorisiert), die Verbindung im Setup ist als Bot-Konto und hat den Scope user:read:chat – bei Zweifeln klicke erneut auf Twitch verbinden.',
    '[twitch] voliteľný EventSub odber {type} neprešiel: HTTP {status}, {detail}. Chat a príkazy tým nie sú dotknuté.': '[twitch] optionales EventSub Abo {type} ging nicht durch: HTTP {status}, {detail}. Chat und Befehle sind davon nicht betroffen.',
    '[twitch] odber {type} bol zrušený ({status}). Ak ide o chat, skús znova Pripojiť Twitch a skontroluj moderátora bota.': '[twitch] Abo {type} wurde aufgehoben ({status}). Wenn es um den Chat geht, versuch erneut Twitch verbinden und prüfe den Moderator des Bots.',
    '[youtube] správa neodoslaná – chýba token alebo nebeží livestream.': '[youtube] Nachricht nicht gesendet – Token fehlt oder kein Livestream läuft.',
    '[youtube] livestream nájdený, live chat beží – príkazy majú fungovať.': '[youtube] Livestream gefunden, Live-Chat läuft – Befehle sollten funktionieren.',
    '[youtube] live chat nedostupný (HTTP {status}) – čakám na livestream. Ak stream beží, skontroluj pripojenie YouTube v Setupe a kvótu API.': '[youtube] Live-Chat nicht verfügbar (HTTP {status}) – ich warte auf einen Livestream. Wenn der Stream läuft, prüfe die YouTube-Verbindung im Setup und das API-Kontingent.',
    'nepripojený – vlož Discord bot token v Setupe': 'nicht verbunden – trage den Discord Bot Token im Setup ein',
    'vypnutý (zapni ho v kategórii Discord)': 'aus (schalte es in der Kategorie Discord ein)',
    'pripojený ako {user}': 'verbunden als {user}',
    'token Discord odmietol (HTTP {status})': 'Discord hat den Token abgelehnt (HTTP {status})',
    'chyba: token Discord odmietol (HTTP {status})': 'Fehler: Discord hat den Token abgelehnt (HTTP {status})',
    'chyba: {error}': 'Fehler: {error}',
    'pripája sa…': 'verbindet sich…',
    '[discord] správa sa nepodarilo odoslať (HTTP {status}: {detail}). Skontroluj ID kanála a oprávnenia bota.': '[discord] Nachricht konnte nicht gesendet werden (HTTP {status}: {detail}). Prüfe die Kanal-ID und die Berechtigungen des Bots.',
    '[discord] modul pripojený ako {user} ({count} serverov).': '[discord] Modul verbunden als {user} ({count} Server).',
    '[discord] uvítaný nový člen {user}.': '[discord] neues Mitglied {user} begrüßt.',
    '[discord] live oznámenie odoslané ({platform}: {channel}).': '[discord] Live-Ankündigung gesendet ({platform}: {channel}).',
    '[discord] gateway chyba: {error} – reconnect o 15 s.': '[discord] Gateway-Fehler: {error} – Reconnect in 15 s.',
    '[discord] live kontrola zlyhala: {error}': '[discord] Live-Prüfung fehlgeschlagen: {error}',
    '🔴 {channel} je práve live na {platform}!': '🔴 {channel} ist gerade live auf {platform}!',
    '🏓 Pong! N1GHT Bot beží.': '🏓 Pong! N1GHT Bot läuft.',
    '🎮 Príkazy: {prefix}ping': '🎮 Befehle: {prefix}ping',
    'Now playing pre OBS – Browser Source http://127.0.0.1:8888/ (520×140).': 'Now Playing für OBS – Browser Source http://127.0.0.1:8888/ (520×140).',
    'Widgety sú v server režime vypnuté – Spotify widget beží na tvojom PC pri OBS a spúšťa ho lokálna aplikácia bota.': 'Widgets sind im Server-Modus aus – das Spotify-Widget läuft auf deinem PC bei OBS und startet es die lokale Anwendung des Bots.',
    'beží (spustený botom) na {url}': 'läuft (vom Bot gestartet) auf {url}',
    'spúšťa sa…': 'startet…',
    'beží na {url} (spustený mimo bota – bot druhú kópiu nespustí)': 'läuft auf {url} (außerhalb des Bots gestartet – der Bot startet keine zweite Kopie)',
    '{name}: nastavená cesta „{path}“ neobsahuje {script}. Oprav ju v dashboarde v kategórii 🧩 Widgety.': '{name}: der eingestellte Pfad „{path}“ enthält {script} nicht. Korrigiere ihn im Dashboard in der Kategorie 🧩 Widgets.',
    '{name} sa nenašiel – priečinok {names} má byť vedľa priečinka bota (alebo cestu nastav v dashboarde v kategórii 🧩 Widgety).': '{name} wurde nicht gefunden – der Ordner {names} soll neben dem Bot-Ordner sein (oder stelle den Pfad im Dashboard in der Kategorie 🧩 Widgets ein).',
    '{name} už beží (spustený botom).': '{name} läuft schon (vom Bot gestartet).',
    '{name}: nenašiel sa Python na spustenie widgetu. Nainštaluj Python 3 z python.org a zaškrtni „Add python.exe to PATH“.': '{name}: Python zum Starten des Widgets wurde nicht gefunden. Installiere Python 3 von python.org und hake „Add python.exe to PATH“ an.',
    '{name} sa nepodarilo spustiť: {error}': '{name} konnte nicht gestartet werden: {error}',
    '{name} zastavený.': '{name} gestoppt.',
    '{name} spustený z {path} – {url}': '{name} gestartet aus {path} – {url}',
    'Neznámy widget.': 'Unbekanntes Widget.',
    '{name} už beží (spustený mimo bota), bot ho nechá tak a sleduje.': '{name} läuft schon (außerhalb des Bots gestartet), der Bot lässt es so und beobachtet es.',
    '{name} už beží (spustený mimo bota), bot druhú kópiu nespustí a len ho sleduje.': '{name} läuft schon (außerhalb des Bots gestartet), der Bot startet keine zweite Kopie und beobachtet es nur.',
    '{name} beží mimo bota – bot ho už nebude sledovať ani reštartovať. Zastavíš ho zatvorením jeho okna.': '{name} läuft außerhalb des Bots – der Bot wird es nicht mehr beobachten oder neu starten. Du stoppst es durch Schließen seines Fensters.',
    '{name} nebeží.': '{name} läuft nicht.',
    'Autostart widgetu: {message}': 'Autostart des Widgets: {message}',
    '{name} prestal bežať, bot ho spúšťa znova.': '{name} hat aufgehört zu laufen, der Bot startet es erneut.',
    '{name} opakovane padá (kód {code}), bot ho už neskúša reštartovať. Pozri logy vyššie.': '{name} stürzt wiederholt ab (Code {code}), der Bot versucht nicht mehr, es neu zu starten. Siehe Logs oben.',
    '{name} skončil (kód {code})': '{name} beendet (Code {code})',
    '{name} skončil (kód {code}) – reštart {restarts}/{max} o {delay} s.': '{name} beendet (Code {code}) – Neustart {restarts}/{max} in {delay} s.',
    '{name} skončil (kód {code}): {tail} – reštart {restarts}/{max} o {delay} s.': '{name} beendet (Code {code}): {tail} – Neustart {restarts}/{max} in {delay} s.',
    ' – reštart {restarts}/{max} o {delay} s.': ' – Neustart {restarts}/{max} in {delay} s.',
    '{name} beží na {url}': '{name} läuft auf {url}',
    'Konfigurácia načítaná znova z dashboardu.': 'Konfiguration erneut aus dem Dashboard geladen.',
    'Platforma {platform} zapnutá (kategória 📊 Prehľad, sekcia Platformy).': 'Plattform {platform} aktiviert (Kategorie 📊 Übersicht, Bereich Plattformen).',
    '{name}: nastavenia uložené, widget beží.': '{name}: Einstellungen gespeichert, das Widget läuft.',
    '{name}: autostart vypnutý. Bežiaci widget zostáva bežať, zastavíš ho tlačidlom Zastaviť.': '{name}: Autostart aus. Das laufende Widget bleibt laufen, du stoppst es mit der Schaltfläche Stoppen.',
    'Tunel beží, po štarte bota sa spustí sám.': 'Der Tunnel läuft, nach dem Start des Bots startet er von selbst.',
    'Automatické spúšťanie tunela zapnuté – tunel sa spúšťa (ak je v Setupe ngrok doména + authtoken).': 'Automatisches Starten des Tunnels aktiviert – der Tunnel startet (wenn im Setup ngrok Domain + authtoken sind).',
    'Automatické spúšťanie tunela vypnuté. Bežiaci tunel zostáva bežať do vypnutia bota.': 'Automatisches Starten des Tunnels deaktiviert. Der laufende Tunnel bleibt bis zum Beenden des Bots laufen.',
    'N1GHT Bot beží. Pripojenie platforiem: kategória 🔌 Setup v aplikácii.': 'N1GHT Bot läuft. Verbindung der Plattformen: Kategorie 🔌 Setup in der Anwendung.',
    'Tunel sa sám nespustí – v kategórii 🔌 Setup chýba ngrok doména alebo authtoken. Po vyplnení sa spustí sám.': 'Der Tunnel startet nicht von selbst – in der Kategorie 🔌 Setup fehlt die ngrok Domain oder der authtoken. Nach dem Ausfüllen startet er von selbst.',
    '[{platform}] časovaná správa odoslaná': '[{platform}] zeitgesteuerte Nachricht gesendet',
    'Loyalty: body pripísané {count} aktívnym divákom.': 'Loyalty: Punkte {count} aktiven Zuschauern gutgeschrieben.',
    '[{platform}] príkaz od @{user} ignorovaný – platforma {platform2} je vypnutá. Zapni ju v dashboarde v kategórii 📊 Prehľad (sekcia Platformy) a klikni Uložiť nastavenia.': '[{platform}] Befehl von @{user} ignoriert – die Plattform {platform2} ist aus. Schalte sie im Dashboard in der Kategorie 📊 Übersicht (Bereich Plattformen) ein und klicke auf Einstellungen speichern.',
    '[{platform}] moderácia {action} @{user}: {reason}': '[{platform}] Moderation {action} @{user}: {reason}',
    '[{platform}] zmazanie správy @{user} sa nepodarilo (bot musí byť moderátor; YouTube mazanie vyžaduje moderátora live chatu).': '[{platform}] Löschen der Nachricht von @{user} ist fehlgeschlagen (der Bot muss Moderator sein; YouTube Löschen verlangt einen Moderator des Live-Chats).',
    '[{platform}] timeout @{user} sa nepodarilo (chýba ID používateľa alebo oprávnenie moderátora).': '[{platform}] Timeout von @{user} ist fehlgeschlagen (Nutzer-ID oder Moderator-Berechtigung fehlt).',
    '[{platform}] uvítaný nový divák @{user}': '[{platform}] neuer Zuschauer @{user} begrüßt',
    '[{platform}] uvítanie @{user} sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] Begrüßung von @{user} konnte nicht gesendet werden (siehe Logs oben).',
    '[{platform}] príkaz od @{user} -> odpoveď odoslaná': '[{platform}] Befehl von @{user} -> Antwort gesendet',
    '[{platform}] príkaz od @{user} prijatý, ale odoslanie odpovede zlyhalo (pozri Logy / HTTP chybu vyššie). Skontroluj pripojenie platformy v Setup.': '[{platform}] Befehl von @{user} empfangen, aber das Senden der Antwort ist fehlgeschlagen (siehe Logs / HTTP-Fehler oben). Prüfe die Verbindung der Plattform im Setup.',
    '[{platform}] príkaz od @{user} prijatý, ale bez odpovede (neznámy príkaz, cooldown alebo vypnutý príkaz pre túto platformu).': '[{platform}] Befehl von @{user} empfangen, aber ohne Antwort (unbekannter Befehl, Cooldown oder deaktivierter Befehl für diese Plattform).',
    '[{platform}] udalosť {event} ignorovaná – platforma je vypnutá (kategória 📊 Prehľad v dashboarde).': '[{platform}] Ereignis {event} ignoriert – die Plattform ist aus (Kategorie 📊 Übersicht im Dashboard).',
    'Udalosť {event}: @{user}': 'Ereignis {event}: @{user}',
    '[{platform}] raid shoutout odoslaný': '[{platform}] Raid-Shoutout gesendet',
    '[{platform}] raid shoutout sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] Raid-Shoutout konnte nicht gesendet werden (siehe Logs oben).',
    '[{platform}] follow shoutout odoslaný': '[{platform}] Follow-Shoutout gesendet',
    '[{platform}] follow shoutout sa nepodarilo odoslať (pozri Logy vyššie).': '[{platform}] Follow-Shoutout konnte nicht gesendet werden (siehe Logs oben).',
    '🎬 Nový klip od @{user}: {url}': '🎬 Neuer Clip von @{user}: {url}',
    'ručne': 'manuell',
    '🎺 Fanfára': '🎺 Fanfare',
    '🥁 Bubny (drumroll)': '🥁 Trommeln (drumroll)',
    '🔔 Zvonček': '🔔 Glocke',
    '🪙 Minca (coin)': '🪙 Münze (coin)',
    '👏 Potlesk': '👏 Applaus',
    'neznámy zvuk': 'unbekannter Sound',
    'zvuky majú cooldown, skús o {wait} s': 'Sounds haben Cooldown, versuch es in {wait} s',
    'tvoj ďalší zvuk bude možný o {wait} s': 'dein nächster Sound wird in {wait} s möglich sein',
    'klipy môžu vytvárať len moderátori': 'Clips können nur Moderatoren erstellen',
    'klipy môžu vytvárať len subovia/členovia a moderátori': 'Clips können nur Subs/Mitglieder und Moderatoren erstellen',
    '@{user}, ďalší klip bude možný o {left} s.': '@{user}, der nächste Clip wird in {left} s möglich sein.',
    '@{user}, Kick zatiaľ nemá oficiálne API na tvorbu klipov pre botov, klip sprav tlačidlom Clip priamo na stránke streamu. 🎬': '@{user}, Kick hat noch keine offizielle API zur Erstellung von Clips für Bots, erstelle den Clip mit der Schaltfläche Clip direkt auf der Stream-Seite. 🎬',
    '@{user}, YouTube nemá API na tvorbu klipov pre botov, klip sprav tlačidlom ✂️ pod videom. 🎬': '@{user}, YouTube hat keine API zur Erstellung von Clips für Bots, erstelle den Clip mit der Schaltfläche ✂️ unter dem Video. 🎬',
    '@{user}, Twitch nie je pripojený, klip sa nedá vytvoriť.': '@{user}, Twitch ist nicht verbunden, der Clip lässt sich nicht erstellen.',
    '🎬 Klip vytvorený, @{user}! {url} (chvíľu môže trvať, kým sa spracuje)': '🎬 Clip erstellt, @{user}! {url} (es kann eine Weile dauern, bis er verarbeitet ist)',
    '@{user}, klip sa nepodarilo vytvoriť: botovmu Twitch tokenu chýba oprávnenie clips:edit. Streamer musí v Setupe znova kliknúť Pripojiť Twitch a povoliť ho.': '@{user}, der Clip konnte nicht erstellt werden: Dem Twitch Token des Bots fehlt die Berechtigung clips:edit. Der Streamer muss im Setup erneut auf Twitch verbinden klicken und sie erlauben.',
    '@{user}, klip sa nedá vytvoriť – kanál práve nie je live alebo nemá VOD.': '@{user}, der Clip lässt sich nicht erstellen – der Kanal ist gerade nicht live oder hat kein VOD.',
    '@{user}, klip sa nepodarilo vytvoriť (Twitch HTTP {status}{detail}).': '@{user}, der Clip konnte nicht erstellt werden (Twitch HTTP {status}{detail}).',
    'N1GHT Bot – cieľ followerov': 'N1GHT Bot – Follower-Ziel',
    'followerov': 'Follower',
    'N1GHT Bot – zvukové alerty': 'N1GHT Bot – Sound-Alerts',
    '🔊 fanfara': '🔊 Fanfare',
    '🔊 bubon': '🔊 Trommel',
    '🔊 zvon': '🔊 Glocke',
    '🔊 minca': '🔊 Münze',
    '🔊 laser': '🔊 Laser',
    '🔊 potlesk': '🔊 Applaus',
    'N1GHT Socials rotátor': 'N1GHT Socials-Rotator',
    'N1GHT Outro titulky': 'N1GHT Outro-Credits',
    'ĎAKUJEM ZA DNEŠNÝ STREAM': 'DANKE FÜR DEN HEUTIGEN STREAM',
    'Donaty': 'Donations',
    'Darované suby': 'Verschenkte Subs',
    'KICKs a bits': 'KICKs und Bits',
    'Noví subovia': 'Neue Subs',
    'Obnovené suby': 'Erneuerte Subs',
    'Noví followeri': 'Neue Follower',
    'Špeciálne poďakovanie': 'Besonderer Dank',
    'Ďakujem každému, kto dnes pozeral, písal do chatu a bol tu so mnou. ❤️': 'Danke jedem, der heute geschaut, in den Chat geschrieben und hier mit mir war. ❤️',
    'Vidíme sa nabudúce!': 'Wir sehen uns nächstes Mal!',
    '@celá N1GHT komunita': '@die ganze N1GHT Community',
    'ÚSKOK!': 'AUSGEWICHEN!',
    'BLOK!': 'GEBLOCKT!',
    'KOMBO ×{combo}!': 'KOMBO ×{combo}!',
    '⭐ Subovia: tier 1 {tier1}× · tier 2 {tier2}× · tier 3 {tier3}× (zlaté brnenie)': '⭐ Subs: Tier 1 {tier1}× · Tier 2 {tier2}× · Tier 3 {tier3}× (goldene Rüstung)',
    '⭐ Subovia majú {weight}× väčšiu šancu (zlaté brnenie podľa tieru)': '⭐ Subs haben eine {weight}× größere Chance (goldene Rüstung nach Tier)',
    'Prihlasovanie uzavreté – losujeme čoskoro! ⚔️': 'Anmeldung geschlossen – wir losen bald aus! ⚔️',
    'Prihlás sa napísaním {keyword} do chatu!': 'Melde dich durch Schreiben von {keyword} in den Chat an!',
    '👥 Účastníkov: {count}': '👥 Teilnehmer: {count}',
    'Aréna čaká na bojovníkov…': 'Die Arena wartet auf Kämpfer…',
    '+{count} ďalších bojovníkov čaká mimo záberu': '+{count} weitere Kämpfer warten außerhalb des Bildes',
    '+{count} ďalších bojovníkov padlo mimo záberu': '+{count} weitere Kämpfer sind außerhalb des Bildes gefallen',
    'Finálový duel – vyhráva posledný zostávajúci!': 'Finales Duell – der letzte Stehende gewinnt!',
    '{count} bojovníkov vstupuje do arény – vyhráva posledný zostávajúci!': '{count} Kämpfer betreten die Arena – der letzte Stehende gewinnt!',
    '🏆 Výherca!': '🏆 Gewinner!',
    '⚔️ Zostáva: {count}': '⚔️ Übrig: {count}',
    'BOJUJTE!': 'KÄMPFT!',
    '🏆 VÝHERCA 🏆': '🏆 GEWINNER 🏆',
    'vyhráva 🎁 {prize}': 'gewinnt 🎁 {prize}',
    'vyhráva 🎁 Steam kľúč (ukážka)': 'gewinnt 🎁 Steam Key (Vorschau)',
    '🏆 Finále! {attacker} vs {victim} – kto vyhrá?': '🏆 Finale! {attacker} vs {victim} – wer gewinnt?',
    '⚔️ {attacker} ide po {victim}!': '⚔️ {attacker} geht auf {victim} los!',
    '💀 {attacker} vyradil {victim}! Zostáva {left} bojovníkov': '💀 {attacker} hat {victim} ausgeschaltet! Es bleiben {left} Kämpfer',
    '💀 {attacker} poslal k zemi {victim}! Zostáva {left} bojovníkov': '💀 {attacker} hat {victim} zu Boden geschickt! Es bleiben {left} Kämpfer',
    '💀 {attacker} knokautoval {victim}! Zostáva {left} bojovníkov': '💀 {attacker} hat {victim} k. o. geschlagen! Es bleiben {left} Kämpfer',
    '💀 {attacker} vyhodil z arény {victim}! Zostáva {left} bojovníkov': '💀 {attacker} hat {victim} aus der Arena geworfen! Es bleiben {left} Kämpfer',
    '💀 {attacker} rozsekal {victim}! Zostáva {left} bojovníkov': '💀 {attacker} hat {victim} zerschnitten! Es bleiben {left} Kämpfer',
    '💀 {attacker} odpálil {victim}! Zostáva {left} bojovníkov': '💀 {attacker} hat {victim} weggesprengt! Es bleiben {left} Kämpfer',
    '💀 {attacker} poslal spať {victim}! Zostáva {left} bojovníkov': '💀 {attacker} hat {victim} schlafen geschickt! Es bleiben {left} Kämpfer',
    '🏆 {attacker} vyradil {victim} a vyhráva!': '🏆 {attacker} hat {victim} ausgeschaltet und gewinnt!',
    '🏆 {attacker} poslal k zemi {victim} a vyhráva!': '🏆 {attacker} hat {victim} zu Boden geschickt und gewinnt!',
    '🏆 {attacker} knokautoval {victim} a vyhráva!': '🏆 {attacker} hat {victim} k. o. geschlagen und gewinnt!',
    '🏆 {attacker} vyhodil z arény {victim} a vyhráva!': '🏆 {attacker} hat {victim} aus der Arena geworfen und gewinnt!',
    '🏆 {attacker} rozsekal {victim} a vyhráva!': '🏆 {attacker} hat {victim} zerschnitten und gewinnt!',
    '🏆 {attacker} odpálil {victim} a vyhráva!': '🏆 {attacker} hat {victim} weggesprengt und gewinnt!',
    '🏆 {attacker} poslal spať {victim} a vyhráva!': '🏆 {attacker} hat {victim} schlafen geschickt und gewinnt!',
    'Token {platform} obnovený cez refresh token.': 'Token {platform} über den Refresh Token erneuert.',
    'Obnovenie tokenu {platform} zlyhalo (HTTP {status}).': 'Erneuerung des Tokens {platform} fehlgeschlagen (HTTP {status}).',
    'Kontrola tokenu {platform} zlyhala: {error}': 'Prüfung des Tokens {platform} fehlgeschlagen: {error}',
    'Doplnenie ID po pripojení {platform} zlyhalo: {error}': 'Ergänzung der ID nach dem Verbinden von {platform} fehlgeschlagen: {error}',
    'ID Kick kanála {channel} sa nepodarilo zistiť (HTTP {status}) – doplní sa z prvého webhooku.': 'ID des Kick Kanals {channel} konnte nicht ermittelt werden (HTTP {status}) – sie wird aus dem ersten Webhook ergänzt.',
    'ID Twitch kanála {channel} sa nepodarilo zistiť (HTTP {status}) – adaptér to skúsi znova pri štarte.': 'ID des Twitch Kanals {channel} konnte nicht ermittelt werden (HTTP {status}) – der Adapter versucht es beim Start erneut.',
    'Kick webhook: verejný kľúč nedostupný, udalosť odmietnutá.': 'Kick Webhook: öffentlicher Schlüssel nicht verfügbar, Ereignis abgelehnt.',
    'Kick verejný kľúč sa nepodarilo spracovať: {error}': 'Öffentlicher Kick Schlüssel konnte nicht verarbeitet werden: {error}',
    'pywebview chýba, dashboard otvorím v prehliadači.': 'pywebview fehlt, ich öffne das Dashboard im Browser.',
    'Natívne okno zlyhalo, skúsim prehliadač.': 'Das native Fenster ist fehlgeschlagen, ich versuche den Browser.',
    'WS handshake odmietnutý': 'WS Handshake abgelehnt',
    'WS uzavreté': 'WS geschlossen',
    '[kick] odoslanie správy: HTTP {status}, is_sent={sent}, message_id={message}, type=user, broadcaster_user_id={broadcaster} (kanál {channel}).': '[kick] Senden der Nachricht: HTTP {status}, is_sent={sent}, message_id={message}, type=user, broadcaster_user_id={broadcaster} (Kanal {channel}).',
    '[twitch] odoslanie správy: HTTP {status}, is_sent={sent}, message_id={message} (kanál {channel}).': '[twitch] Senden der Nachricht: HTTP {status}, is_sent={sent}, message_id={message} (Kanal {channel}).',
    '# N1GHT Bot – lokálne tajomstvá. NIKDY nezdieľaj ani neposielaj do chatu!': '# N1GHT Bot – lokale Geheimnisse. NIEMALS teilen oder in den Chat senden!',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Výhra +{bet} bodov! Zostatok: {balance}.': '🎲 @{user} hat {a}+{b}={total} gewürfelt, N1GHT Bot {c}+{d}={bot_total}. Gewinn +{bet} Punkte! Guthaben: {balance}.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Prehra -{bet} bodov. Zostatok: {balance}.': '🎲 @{user} hat {a}+{b}={total} gewürfelt, N1GHT Bot {c}+{d}={bot_total}. Verlust -{bet} Punkte. Guthaben: {balance}.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. Remíza, stávka sa vracia. Zostatok: {balance}.': '🎲 @{user} hat {a}+{b}={total} gewürfelt, N1GHT Bot {c}+{d}={bot_total}. Unentschieden, der Einsatz kommt zurück. Guthaben: {balance}.',
    '⚔️ Losovanie giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ Auslosung des Giveaways um {prize} als BATTLE ROYALE! {count} Kämpfer betreten die Arena, der letzte Stehende gewinnt! 🏆',
    '⚔️ Prelosovanie giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ Neu-Auslosung des Giveaways um {prize} als BATTLE ROYALE! {count} Kämpfer betreten die Arena, der letzte Stehende gewinnt! 🏆',
    '🏆 @{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '🏆 @{user} gewinnt das Giveaway um {prize}! Glückwunsch, melde dich innerhalb von 2 Minuten, sonst losen wir erneut aus.',
    '🏆 Prelosované! @{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '🏆 Neu ausgelost! @{user} gewinnt das Giveaway um {prize}! Glückwunsch, melde dich innerhalb von 2 Minuten, sonst losen wir erneut aus.',
    '⏭️ Preskočené: {title}. Ďalšia: {next_title} (@{next_user}).': '⏭️ Übersprungen: {title}. Nächster: {next_title} (@{next_user}).',
    '⏭️ Preskočené: {title}. Fronta je prázdna.': '⏭️ Übersprungen: {title}. Die Warteschlange ist leer.',
    '🎵 Fronta: {listing} (+{count} ďalších)': '🎵 Warteschlange: {listing} (+{count} weitere)',
    '@{user}, zadaj stávku v bodoch, napr. !kocky 50': '@{user}, gib einen Einsatz in Punkten ein, z. B. !kocky 50',
    '@{user}, stávka musí byť {low}–{high} bodov.': '@{user}, der Einsatz muss {low}–{high} Punkte sein.',
    '@{user}, máš len {balance} bodov, toľko staviť nemôžeš.': '@{user}, du hast nur {balance} Punkte, so viel kannst du nicht setzen.',
    '@{user}, máš len {balance} bodov.': '@{user}, du hast nur {balance} Punkte.',
    '🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}.': '🎲 @{user} hat {a}+{b}={total} gewürfelt, N1GHT Bot {c}+{d}={bot_total}.',
    '{head} Výhra +{bet} bodov! Zostatok: {balance}.': '{head} Gewinn +{bet} Punkte! Guthaben: {balance}.',
    '{head} Prehra -{bet} bodov. Zostatok: {balance}.': '{head} Verlust -{bet} Punkte. Guthaben: {balance}.',
    '{head} Remíza, stávka sa vracia. Zostatok: {balance}.': '{head} Unentschieden, der Einsatz kommt zurück. Guthaben: {balance}.',
    '@{user}, použi !coinflip hlava 50 alebo !coinflip znak 50': '@{user}, nutze !coinflip hlava 50 oder !coinflip znak 50',
    'hlava': 'Kopf',
    'znak': 'Zahl',
    '🪙 Padla {landed}! @{user} vyhráva +{bet} bodov. Zostatok: {balance}.': '🪙 Es fiel {landed}! @{user} gewinnt +{bet} Punkte. Guthaben: {balance}.',
    '🪙 Padla {landed}. @{user} prehráva -{bet} bodov. Zostatok: {balance}.': '🪙 Es fiel {landed}. @{user} verliert -{bet} Punkte. Guthaben: {balance}.',
    '@{user}, máš {balance} bodov (úroveň: {level}).': '@{user}, du hast {balance} Punkte (Level: {level}).',
    'Zatiaľ nikto nemá body. Skús !kocky 50 🎲': 'Noch hat niemand Punkte. Versuch !kocky 50 🎲',
    '🏆 Top body: {listing}': '🏆 Top Punkte: {listing}',
    '@{user}, použi !duel @meno <stavka>, napr. !duel @kamos 100': '@{user}, nutze !duel @meno <stavka>, z. B. !duel @kamos 100',
    '@{user}, sám so sebou duelovať nemôžeš. 😄': '@{user}, mit dir selbst kannst du dich nicht duellieren. 😄',
    '@{user}, už máš čakajúcu výzvu, počkaj na odpoveď.': '@{user}, du hast schon eine wartende Herausforderung, warte auf die Antwort.',
    '@{user}, @{target} už má čakajúcu výzvu.': '@{user}, @{target} hat schon eine wartende Herausforderung.',
    '⚔️ @{user} vyzýva @{target} na duel o {bet} bodov! @{target}, prijmi cez !prijat alebo odmietni cez !odmietnut (máš {timeout} s).': '⚔️ @{user} fordert @{target} zum Duell um {bet} Punkte heraus! @{target}, nimm mit !prijat an oder lehne mit !odmietnut ab (du hast {timeout} s).',
    '@{user}, nikto ťa práve nevyzýva na duel.': '@{user}, niemand fordert dich gerade zum Duell heraus.',
    '@{user}, výzva už vypršala, @{challenger} dostal stávku späť.': '@{user}, die Herausforderung ist schon abgelaufen, @{challenger} hat den Einsatz zurückbekommen.',
    '@{user}, na duel potrebuješ {bet} bodov, máš len {balance}.': '@{user}, für das Duell brauchst du {bet} Punkte, du hast nur {balance}.',
    '⚔️ Duel @{challenger} vs @{user} o {bet} bodov vyhráva @{winner} a berie bank {bank} bodov! Zostatok víťaza: {balance}.': '⚔️ Das Duell @{challenger} vs @{user} um {bet} Punkte gewinnt @{winner} und nimmt den Pot {bank} Punkte! Guthaben des Gewinners: {balance}.',
    '⚔️ @{user} odmietol duel, @{challenger} dostáva {bet} bodov späť.': '⚔️ @{user} hat das Duell abgelehnt, @{challenger} bekommt {bet} Punkte zurück.',
    '⚔️ Duelová výzva pre @{target} vypršala, @{challenger} dostáva {bet} bodov späť.': '⚔️ Die Duell-Herausforderung für @{target} ist abgelaufen, @{challenger} bekommt {bet} Punkte zurück.',
    '@{user}, kvíz už beží, odpovedaj v chate!': '@{user}, ein Quiz läuft schon, antworte im Chat!',
    '@{user}, ďalší kvíz bude možný o {wait} s (moderátor ho môže spustiť hneď).': '@{user}, das nächste Quiz wird in {wait} s möglich sein (ein Moderator kann es sofort starten).',
    '🧠 KVÍZ o {reward} bodov: {question} Odpovedaj v chate, máš {seconds} s. Prvý správny vyhráva!': '🧠 QUIZ um {reward} Punkte: {question} Antworte im Chat, du hast {seconds} s. Der erste Richtige gewinnt!',
    '🧠 Správne, @{user}! Vyhrávaš {reward} bodov. Zostatok: {balance}.': '🧠 Richtig, @{user}! Du gewinnst {reward} Punkte. Guthaben: {balance}.',
    '🧠 Kvíz skončil bez víťaza. Správna odpoveď: {answer}.': '🧠 Das Quiz endete ohne Gewinner. Richtige Antwort: {answer}.',
    '@{user}, lotéria bola pred chvíľou, skús o minútu.': '@{user}, eine Lotterie war gerade eben, versuch es in einer Minute.',
    '🎟️ LOTÉRIA o bank! @{user} zakladá lotériu so stávkou {bet} bodov. Prihlás sa cez !loteria (rovnaká stávka), žrebuje sa o {seconds} s. Jeden vstup na meno.': '🎟️ LOTTERIE um den Pot! @{user} gründet eine Lotterie mit einem Einsatz von {bet} Punkten. Melde dich über !loteria an (gleicher Einsatz), gezogen wird in {seconds} s. Ein Eintrag pro Name.',
    '@{user}, lotéria sa práve žrebuje, počkaj na výsledok.': '@{user}, die Lotterie wird gerade gezogen, warte auf das Ergebnis.',
    '@{user}, v lotérii už si, jeden vstup na meno.': '@{user}, in der Lotterie bist du schon, ein Eintrag pro Name.',
    '@{user}, vstup do lotérie stojí {bet} bodov, máš len {balance}.': '@{user}, der Eintritt in die Lotterie kostet {bet} Punkte, du hast nur {balance}.',
    '🎟️ @{user} je v lotérii! Bank: {bank} bodov ({count} hráčov).': '🎟️ @{user} ist in der Lotterie! Pot: {bank} Punkte ({count} Spieler).',
    '🎟️ Lotéria skončila bez žrebovania (len jeden hráč), @{user} dostáva {bet} bodov späť.': '🎟️ Die Lotterie endete ohne Ziehung (nur ein Spieler), @{user} bekommt {bet} Punkte zurück.',
    '🎟️ LOTÉRIU vyhráva @{user} a berie bank {bank} bodov! Zostatok: {balance}. Gratulujeme!': '🎟️ DIE LOTTERIE gewinnt @{user} und nimmt den Pot {bank} Punkte! Guthaben: {balance}. Glückwunsch!',
    '!kupit {key} – {price} b.': '!kupit {key} – {price} P.',
    '🛒 Obchod za body (máš {balance}): {listing}': '🛒 Shop für Punkte (du hast {balance}): {listing}',
    '@{user}, použi !kupit shoutout / vyber-hry / vlastny-prikaz. Ceny ukáže !obchod.': '@{user}, nutze !kupit shoutout / vyber-hry / vlastny-prikaz. Die Preise zeigt !obchod.',
    '@{user}, napíš aj čo má príkaz robiť, napr. !kupit vlastny-prikaz !ahoj = pozdrav pre mňa': '@{user}, schreib auch, was der Befehl tun soll, z. B. !kupit vlastny-prikaz !hallo = Gruß für mich',
    '@{user}, napíš aj akú hru chceš, napr. !kupit vyber-hry Minecraft': '@{user}, schreib auch, welches Spiel du willst, z. B. !kupit vyber-hry Minecraft',
    '@{user}, {item} stojí {price} bodov, máš len {balance}. Nič sa ti nestrhlo.': '@{user}, {item} kostet {price} Punkte, du hast nur {balance}. Dir wurde nichts abgezogen.',
    '📣 SHOUTOUT pre @{user}! Ďakujeme, že si tu s nami v N1GHT komunite, choďte ho podporiť! 🔥 (Zostatok: {balance} bodov.)': '📣 SHOUTOUT für @{user}! Danke, dass du hier mit uns in der N1GHT Community bist, geht ihn unterstützen! 🔥 (Guthaben: {balance} Punkte.)',
    '🛒 @{user}, kúpené: {item} za {price} bodov. Jay to uvidí v dashboarde a vybaví. Zostatok: {balance} bodov.': '🛒 @{user}, gekauft: {item} für {price} Punkte. Jay sieht es im Dashboard und erledigt es. Guthaben: {balance} Punkte.',
    '🎮 Príkazy: !kocky <stavka> · !coinflip hlava|znak <stavka> · !duel @meno <stavka> (!prijat/!odmietnut) · !kviz · !loteria <stavka> · !body · !topbody · !obchod · !kupit <polozka> · !zvuk <meno> (!zvuky) · !uroven · !clip · !sr <pieseň> · !discord · !socials': '🎮 Befehle: !kocky <stavka> · !coinflip hlava|znak <stavka> · !duel @meno <stavka> (!prijat/!odmietnut) · !kviz · !loteria <stavka> · !body · !topbody · !obchod · !kupit <polozka> · !zvuk <meno> (!zvuky) · !uroven · !clip · !sr <piesen> · !discord · !socials',
    '📣 Shoutout v chate (bot ťa hneď pochváli pred všetkými)': '📣 Shoutout im Chat (der Bot lobt dich sofort vor allen)',
    '🎮 Výber hry (Jay si žiadosť pozrie v dashboarde)': '🎮 Auswahl des Spiels (Jay schaut sich die Anfrage im Dashboard an)',
    '✏️ Vlastný príkaz (napíš za položku, čo má robiť)': '✏️ Eigener Befehl (schreib hinter den Artikel, was er tun soll)',
    '@{user}, predpoveď môže spustiť len moderátor.': '@{user}, eine Vorhersage kann nur ein Moderator starten.',
    'Už beží predpoveď, najprv ju ukonči cez !predpoved-koniec <číslo>.': 'Es läuft schon eine Vorhersage, beende sie zuerst über !predpoved-koniec <cislo>.',
    'Použi: !predpoved Otázka? | možnosť 1 | možnosť 2 (2–5 možností)': 'Nutze: !predpoved Frage? | Option 1 | Option 2 (2–5 Optionen)',
    '🎯 Predpoveď: {question} Možnosti: {listing}. Tipuj cez !tip <číslo> <body>.': '🎯 Vorhersage: {question} Optionen: {listing}. Tippe über !tip <cislo> <body>.',
    '@{user}, práve nebeží žiadna predpoveď.': '@{user}, gerade läuft keine Vorhersage.',
    '@{user}, použi !tip <číslo možnosti> <body>, napr. !tip 1 100': '@{user}, nutze !tip <cislo moznosti> <body>, z. B. !tip 1 100',
    '@{user}, možnosť musí byť 1–{count}.': '@{user}, die Option muss 1–{count} sein.',
    '@{user}, už si tipoval, tip sa nedá meniť.': '@{user}, du hast schon getippt, der Tipp lässt sich nicht ändern.',
    '🎯 @{user} tipuje {bet} bodov na „{option}“.': '🎯 @{user} tippt {bet} Punkte auf „{option}“.',
    'Práve nebeží žiadna predpoveď.': 'Gerade läuft keine Vorhersage.',
    '{i}. {option}: {total} b.': '{i}. {option}: {total} P.',
    '🎯 {question} Bank: {pool} bodov ({count} tipov). {listing}': '🎯 {question} Pot: {pool} Punkte ({count} Tipps). {listing}',
    '@{user}, predpoveď môže ukončiť len moderátor.': '@{user}, eine Vorhersage kann nur ein Moderator beenden.',
    'Zadaj číslo víťaznej možnosti 1–{count}.': 'Gib die Nummer der Gewinnoption 1–{count} ein.',
    '🎯 Správna možnosť: „{option}“. Nikto netipoval správne, stávky sa vracajú.': '🎯 Richtige Option: „{option}“. Niemand hat richtig getippt, die Einsätze kommen zurück.',
    '🎯 Správna možnosť: „{option}“. Bank {pool} bodov si delia: {payouts}': '🎯 Richtige Option: „{option}“. Den Pot {pool} Punkte teilen sich: {payouts}',
    '@{user}, anketu môže spustiť len moderátor.': '@{user}, eine Umfrage kann nur ein Moderator starten.',
    'Už beží anketa, najprv ju ukonči cez !anketa-koniec.': 'Es läuft schon eine Umfrage, beende sie zuerst über !anketa-koniec.',
    'Použi: !anketa Otázka? | možnosť 1 | možnosť 2 (2–5 možností)': 'Nutze: !anketa Frage? | Option 1 | Option 2 (2–5 Optionen)',
    '📊 Anketa: {question} Možnosti: {listing}. Hlasuj cez !hlas <číslo>.': '📊 Umfrage: {question} Optionen: {listing}. Stimme über !hlas <cislo> ab.',
    '@{user}, práve nebeží žiadna anketa.': '@{user}, gerade läuft keine Umfrage.',
    '@{user}, hlasuj číslom 1–{count}, napr. !hlas 1': '@{user}, stimme mit einer Zahl 1–{count} ab, z. B. !hlas 1',
    'Práve nebeží žiadna anketa.': 'Gerade läuft keine Umfrage.',
    '📊 {question} Hlasov: {count}. {listing}': '📊 {question} Stimmen: {count}. {listing}',
    '@{user}, anketu môže ukončiť len moderátor.': '@{user}, eine Umfrage kann nur ein Moderator beenden.',
    '📊 Anketa skončila: {question} Vyhráva „{winners}“ ({best} hlasov). {listing}': '📊 Die Umfrage ist beendet: {question} Es gewinnt „{winners}“ ({best} Stimmen). {listing}',
    '@{user}, použi !sr <YouTube link alebo názov piesne>': '@{user}, nutze !sr <YouTube Link oder Name des Songs>',
    '@{user}, fronta je plná ({max} piesní).': '@{user}, die Warteschlange ist voll ({max} Songs).',
    '@{user}, vo fronte už máš {mine} piesní (max {max}).': '@{user}, in der Warteschlange hast du schon {mine} Songs (max {max}).',
    '@{user}, beriem len YouTube linky alebo názov piesne.': '@{user}, ich nehme nur YouTube Links oder den Namen eines Songs.',
    '@{user}, táto pieseň už vo fronte je.': '@{user}, dieser Song ist schon in der Warteschlange.',
    '🎵 @{user}, pridané do fronty na pozíciu {position}: {title}': '🎵 @{user}, zur Warteschlange auf Position {position} hinzugefügt: {title}',
    '🎵 Fronta je prázdna. Pridaj pieseň cez !sr <link alebo názov>.': '🎵 Die Warteschlange ist leer. Füge einen Song über !sr <Link oder Name> hinzu.',
    ' (+{count} ďalších)': ' (+{count} weitere)',
    '🎵 Fronta: {listing}{more}': '🎵 Warteschlange: {listing}{more}',
    '@{user}, preskočiť pieseň môže len moderátor.': '@{user}, einen Song überspringen kann nur ein Moderator.',
    '🎵 Fronta je prázdna, nie je čo preskočiť.': '🎵 Die Warteschlange ist leer, es gibt nichts zu überspringen.',
    ' Ďalšia: {title} (@{user}).': ' Nächster: {title} (@{user}).',
    ' Fronta je prázdna.': ' Die Warteschlange ist leer.',
    '⏭️ Preskočené: {title}.{next}': '⏭️ Übersprungen: {title}.{next}',
    '{name} ({price} b.)': '{name} ({price} P.)',
    '🔊 Zvuky za body (!zvuk <meno>): {listing}': '🔊 Sounds für Punkte (!zvuk <meno>): {listing}',
    '@{user}, zvuk „{name}“ nepoznám. Zoznam ukáže !zvuky.': '@{user}, den Sound „{name}“ kenne ich nicht. Die Liste zeigt !zvuky.',
    '@{user}, zvuk {name} stojí {price} bodov, máš len {balance}. Nič sa ti nestrhlo.': '@{user}, der Sound {name} kostet {price} Punkte, du hast nur {balance}. Dir wurde nichts abgezogen.',
    '@{user}, {reason}. Body sa ti nestrhli.': '@{user}, {reason}. Punkte wurden dir nicht abgezogen.',
    '@{user}, na zvuk {name} ti chýbajú body.': '@{user}, für den Sound {name} fehlen dir Punkte.',
    '🔊 @{user} púšťa zvuk {name} za {price} bodov! Zostatok: {balance}.': '🔊 @{user} spielt den Sound {name} für {price} Punkte! Guthaben: {balance}.',
    '🔫 Laser': '🔫 Laser',
    '⭐ @{user}, úroveň {level} ({balance} bodov). Do úrovne {next_level} ti chýba {missing} bodov.': '⭐ @{user}, Level {level} ({balance} Punkte). Bis zum Level {next_level} fehlen dir {missing} Punkte.',
    '⭐ @{user}, úroveň {level} ({balance} bodov) – najvyššia úroveň! 🏆': '⭐ @{user}, Level {level} ({balance} Punkte) – das höchste Level! 🏆',
    'Nový divák': 'Neuer Zuschauer',
    'Pravidelný divák': 'Regelmäßiger Zuschauer',
    'Verný fanúšik': 'Treuer Fan',
    'Legenda N1GHT': 'Legende N1GHT',
    'Divák': 'Zuschauer',
    'Zadaj cenu giveaway.': 'Gib den Preis des Giveaways ein.',
    'Kľúčové slovo musí byť jedno slovo, napr. !giveaway.': 'Das Schlüsselwort muss ein Wort sein, z. B. !giveaway.',
    'len pre subov/členov': 'nur für Subs/Mitglieder',
    'všetci majú rovnakú šancu': 'alle haben die gleiche Chance',
    'subovia majú väčšiu šancu: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×': 'Subs haben eine größere Chance: Tier 1 {tier1}×, Tier 2 {tier2}×, Tier 3 {tier3}×',
    'minimálne {points} bodov': 'mindestens {points} Punkte',
    ' Prihlasovanie beží {minutes} minút.': ' Die Anmeldung läuft {minutes} Minuten.',
    '🎁 GIVEAWAY o {prize}!{suffix} Prihlás sa napísaním {keyword} do chatu.{duration} Veľa šťastia! 🍀': '🎁 GIVEAWAY um {prize}!{suffix} Melde dich durch Schreiben von {keyword} in den Chat an.{duration} Viel Glück! 🍀',
    'Žiadna giveaway práve nebeží.': 'Kein Giveaway läuft gerade.',
    '🎁 Giveaway o {prize} ukončená. Účastníkov: {count}.': '🎁 Giveaway um {prize} beendet. Teilnehmer: {count}.',
    '🎁 Prihlasovanie do giveaway o {prize} je uzavreté. Účastníkov: {count}. Losujeme čoskoro! 🍀': '🎁 Die Anmeldung zum Giveaway um {prize} ist geschlossen. Teilnehmer: {count}. Wir losen bald aus! 🍀',
    '@{user}, prihlasovanie do giveaway je už uzavreté.': '@{user}, die Anmeldung zum Giveaway ist schon geschlossen.',
    '@{user}, táto giveaway je len pre subov/členov. Ďakujeme za podporu! 💜': '@{user}, dieses Giveaway ist nur für Subs/Mitglieder. Danke für die Unterstützung! 💜',
    '@{user}, na giveaway treba aspoň {points} bodov, máš {balance}.': '@{user}, für das Giveaway braucht es mindestens {points} Punkte, du hast {balance}.',
    '@{user}, meno {user} už je v giveaway prihlásené (z platformy {platform}), jedno meno = jedno prihlásenie.': '@{user}, der Name {user} ist schon im Giveaway angemeldet (von der Plattform {platform}), ein Name = eine Anmeldung.',
    '🎁 @{user} je v hre o {prize}! (účastníkov: {count})': '🎁 @{user} ist im Spiel um {prize}! (Teilnehmer: {count})',
    'Tier musí byť číslo 0–3.': 'Tier muss eine Zahl 0–3 sein.',
    'Taký účastník v giveaway nie je.': 'Einen solchen Teilnehmer gibt es im Giveaway nicht.',
    'Tier {tier} ⭐': 'Tier {tier} ⭐',
    'sub ⭐': 'Sub ⭐',
    'nie sub': 'kein Sub',
    '@{user} označený ako {label}.': '@{user} als {label} markiert.',
    'Zatiaľ sa nikto neprihlásil, nie je koho losovať.': 'Noch hat sich niemand angemeldet, es gibt niemanden auszulosen.',
    'Všetci účastníci už boli vylosovaní. Spusti novú giveaway, ak chceš losovať znova.': 'Alle Teilnehmer wurden schon ausgelost. Starte ein neues Giveaway, wenn du erneut auslosen willst.',
    '🏆 Prelosované! ': '🏆 Neu ausgelost! ',
    '{prefix}@{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.': '{prefix}@{user} gewinnt das Giveaway um {prize}! Glückwunsch, melde dich innerhalb von 2 Minuten, sonst losen wir erneut aus.',
    'Na battle animáciu treba aspoň 2 účastníkov. S jedným použi klasické losovanie.': 'Für die Battle-Animation braucht es mindestens 2 Teilnehmer. Mit einem nutze die klassische Auslosung.',
    'Losovanie': 'Auslosung',
    'Prelosovanie': 'Neu-Auslosung',
    '⚔️ {verb} giveaway o {prize} ako BATTLE ROYALE! {count} bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆': '⚔️ {verb} des Giveaways um {prize} als BATTLE ROYALE! {count} Kämpfer betreten die Arena, der letzte Stehende gewinnt! 🏆',
    'zakázané slovo: {word}': 'verbotenes Wort: {word}',
    'nepovolený link': 'nicht erlaubter Link',
    'priveľa veľkých písmen': 'zu viele Großbuchstaben',
    'spam (opakované správy)': 'Spam (wiederholte Nachrichten)',
    'Pridaj sa na náš Discord! Odkaz nájdeš v popise streamu.': 'Tritt unserem Discord bei! Den Link findest du in der Beschreibung des Streams.',
    'Moje sociálne siete nájdeš v popise streamu.': 'Meine sozialen Netzwerke findest du in der Beschreibung des Streams.',
    'Setup nájdeš v popise streamu a na Discorde v kanáli odkazy.': 'Das Setup findest du in der Beschreibung des Streams und auf Discord im Kanal Links.',
    '🔴 Pridaj sa do našej komunity na Discorde! Odkaz je v popise streamu.': '🔴 Tritt unserer Community auf Discord bei! Der Link ist in der Beschreibung des Streams.',
    '@{user}, prosím dodržiavaj pravidlá chatu.': '@{user}, bitte halte die Regeln des Chats ein.',
    'Ďakujeme za follow, @{user}! Vitaj v N1GHT 🎮': 'Danke für den Follow, @{user}! Willkommen in N1GHT 🎮',
    'Ďakujeme za sub, @{user}! 🔥': 'Danke für den Sub, @{user}! 🔥',
    '@{user} daroval sub pre @{target}! Ďakujeme! 🎁': '@{user} hat einen Sub für @{target} verschenkt! Danke! 🎁',
    '🚨 RAID! Ďakujeme @{user} za raid s {viewers} divákmi! Choďte ho podporiť: {url} 🔥': '🚨 RAID! Danke @{user} für den Raid mit {viewers} Zuschauern! Geht ihn unterstützen: {url} 🔥',
    '💜 Ďakujeme za follow, @{user}! Choďte ho podporiť: {url}': '💜 Danke für den Follow, @{user}! Geht ihn unterstützen: {url}',
    'Udalosť {event_type}: @{user}': 'Ereignis {event_type}: @{user}',
    '@{user}, {reason}.': '@{user}, {reason}.',
}

# 1.2.0: Nastavenia, nove temy, patch notes
TRANSLATIONS.update({
    'Nastavenia': 'Einstellungen',
    'Pripojenie platforiem': 'Plattform-Verbindungen',
    '⚙️ Aplikácia a mobil': '⚙️ App und Handy',
    'Modrý oceán': 'Blauer Ozean',
    'Hlboká modrá s tyrkysovým akcentom': 'Tiefblau mit türkisfarbenem Akzent',
    'Lesná zelená': 'Waldgrün',
    'Tmavozelený pokojný vzhľad': 'Ruhiger dunkelgrüner Look',
    'Západ slnka': 'Sonnenuntergang',
    'Oranžovo-ružový gradient': 'Orange-pinker Farbverlauf',
    'Retro béžová': 'Retro Beige',
    'Svetlý retro papierový štýl': 'Heller Retro-Papierstil',
    'Nová kategória Nastavenia: jazyk, téma vzhľadu, nastavenia aplikácie, ovládanie z mobilu a heslo dashboardu sú teraz prehľadne na jednom mieste. V Pripojení platforiem ostalo len pripojenie Kicku, Twitchu, YouTube a tunela.': 'Neue Kategorie Einstellungen: Sprache, Erscheinungsbild, App-Einstellungen, Handy-Steuerung und Dashboard-Passwort sind jetzt übersichtlich an einem Ort. Unter Plattform-Verbindungen bleibt nur das Verbinden von Kick, Twitch, YouTube und dem Tunnel.',
    'Dva nové jazyky: čeština a nemčina pre dashboard aj správy bota do chatu, popri slovenčine a angličtine.': 'Zwei neue Sprachen: Tschechisch und Deutsch für das Dashboard und die Chat-Nachrichten des Bots, neben Slowakisch und Englisch.',
    'Štyri nové témy vzhľadu: Modrý oceán, Lesná zelená, Západ slnka a Retro béžová.': 'Vier neue Erscheinungsbilder: Blauer Ozean, Waldgrün, Sonnenuntergang und Retro Beige.',
})
TRANSLATIONS.update({'Deutsch': 'Deutsch', 'Čeština': 'Čeština', '⚙️': '⚙️'})

# 1.3.0: analytika, planovac, zaloha, diagnostika, demo
TRANSLATIONS.update({'Analytika': 'Analytik',
 'Cooldown na toho istého raidera (s)': 'Cooldown für denselben Raider (s)',
 'Diváci, followeri, najaktívnejší ľudia v chate a najpoužívanejšie príkazy. Dáta sa ukladajú len lokálne na tvojom PC.': 'Zuschauer, '
                                                                                                                          'Follower, '
                                                                                                                          'die '
                                                                                                                          'aktivsten '
                                                                                                                          'Leute '
                                                                                                                          'im '
                                                                                                                          'Chat '
                                                                                                                          'und '
                                                                                                                          'die '
                                                                                                                          'meistgenutzten '
                                                                                                                          'Befehle. '
                                                                                                                          'Daten '
                                                                                                                          'werden '
                                                                                                                          'nur '
                                                                                                                          'lokal '
                                                                                                                          'auf '
                                                                                                                          'deinem '
                                                                                                                          'PC '
                                                                                                                          'gespeichert.',
 'Dátum a čas': 'Datum und Uhrzeit',
 'Jedným kliknutím si stiahneš zálohu nastavení, bodov a príkazov do jedného súboru. Tokeny a heslá v zálohe nie sú, tie ostávajú len na tvojom PC.': 'Mit '
                                                                                                                                                      'einem '
                                                                                                                                                      'Klick '
                                                                                                                                                      'lädst '
                                                                                                                                                      'du '
                                                                                                                                                      'eine '
                                                                                                                                                      'Sicherung '
                                                                                                                                                      'von '
                                                                                                                                                      'Einstellungen, '
                                                                                                                                                      'Punkten '
                                                                                                                                                      'und '
                                                                                                                                                      'Befehlen '
                                                                                                                                                      'in '
                                                                                                                                                      'eine '
                                                                                                                                                      'Datei '
                                                                                                                                                      'herunter. '
                                                                                                                                                      'Tokens '
                                                                                                                                                      'und '
                                                                                                                                                      'Passwörter '
                                                                                                                                                      'sind '
                                                                                                                                                      'nicht '
                                                                                                                                                      'in '
                                                                                                                                                      'der '
                                                                                                                                                      'Sicherung; '
                                                                                                                                                      'sie '
                                                                                                                                                      'bleiben '
                                                                                                                                                      'nur '
                                                                                                                                                      'auf '
                                                                                                                                                      'deinem '
                                                                                                                                                      'PC.',
 'Magyar': 'Magyar',
 'Min. počet divákov raidu': 'Min. Zuschauer beim Raid',
 'Naplánuj stream a bot pred ním pošle oznámenie do chatu a do Discord modulu (60 a 15 minút pred začiatkom).': 'Plane '
                                                                                                                'einen '
                                                                                                                'Stream '
                                                                                                                'und '
                                                                                                                'der '
                                                                                                                'Bot '
                                                                                                                'kündigt '
                                                                                                                'ihn '
                                                                                                                'im '
                                                                                                                'Chat '
                                                                                                                'und '
                                                                                                                'im '
                                                                                                                'Discord-Modul '
                                                                                                                'an '
                                                                                                                '(60 '
                                                                                                                'und '
                                                                                                                '15 '
                                                                                                                'Minuten '
                                                                                                                'vor '
                                                                                                                'Beginn).',
 'Názov streamu': 'Stream-Titel',
 'Obdobie (dni)': 'Zeitraum (Tage)',
 'Obnoviť': 'Aktualisieren',
 'Obnoviť zo zálohy (súbor)': 'Aus Sicherung wiederherstellen (Datei)',
 'Plánovač': 'Planer',
 'Polski': 'Polski',
 'Skontroluje Twitch token a povolenie na klipy, ngrok tunel, Spotify widget a Discord modul. Tokeny sa nikdy nezobrazujú.': 'Prüft '
                                                                                                                             'das '
                                                                                                                             'Twitch-Token '
                                                                                                                             'und '
                                                                                                                             'die '
                                                                                                                             'Clip-Berechtigung, '
                                                                                                                             'den '
                                                                                                                             'ngrok-Tunnel, '
                                                                                                                             'das '
                                                                                                                             'Spotify-Widget '
                                                                                                                             'und '
                                                                                                                             'das '
                                                                                                                             'Discord-Modul. '
                                                                                                                             'Tokens '
                                                                                                                             'werden '
                                                                                                                             'nie '
                                                                                                                             'angezeigt.',
 'Stíšiť uvítania po raide (sekundy, 0 = vypnuté)': 'Begrüßungen nach einem Raid stumm schalten '
                                                    '(Sekunden, 0 = aus)',
 'Veľké tlačidlá počas streamu: giveaway, anketa a zvuky. PC aj tunel musia bežať.': 'Große '
                                                                                     'Buttons '
                                                                                     'während des '
                                                                                     'Streams: '
                                                                                     'Giveaway, '
                                                                                     'Umfrage und '
                                                                                     'Sounds. PC '
                                                                                     'und Tunnel '
                                                                                     'müssen '
                                                                                     'laufen.',
 'Vlastná farba akcentu (podľa tvojho kanála)': 'Eigene Akzentfarbe (passend zu deinem Kanal)',
 'Vyskúšaj zvukové alerty, follower goal, follow shoutout a loyalty úrovne bez živého streamu. Demo nič neposiela do chatu divákom.': 'Teste '
                                                                                                                                      'Sound-Alerts, '
                                                                                                                                      'Follower-Ziel, '
                                                                                                                                      'Follow-Shoutout '
                                                                                                                                      'und '
                                                                                                                                      'Loyalty-Level '
                                                                                                                                      'ohne '
                                                                                                                                      'Live-Stream. '
                                                                                                                                      'Die '
                                                                                                                                      'Demo '
                                                                                                                                      'sendet '
                                                                                                                                      'nichts '
                                                                                                                                      'an '
                                                                                                                                      'die '
                                                                                                                                      'Zuschauer '
                                                                                                                                      'im '
                                                                                                                                      'Chat.',
 'Zrušiť vlastnú farbu': 'Eigene Farbe entfernen',
 'napr. GTA RP večer': 'z. B. GTA RP Abend',
 '⏹️ Stop giveaway': '⏹️ Giveaway stoppen',
 '➕ Pridať stream': '➕ Stream hinzufügen',
 '⬆️ Obnoviť zálohu': '⬆️ Sicherung wiederherstellen',
 '⬇️ Stiahnuť zálohu': '⬇️ Sicherung herunterladen',
 '⭐ Test loyalty úrovne': '⭐ Loyalty-Level testen',
 '🎁 Štart giveaway': '🎁 Giveaway starten',
 '🎯 Test follower goal': '🎯 Follower-Ziel testen',
 '🏆 Losovať': '🏆 Gewinner ziehen',
 '💜 Test follow shoutoutu': '💜 Follow-Shoutout testen',
 '💬 Test Discord modulu': '💬 Discord-Modul testen',
 '💾 Záloha a obnova nastavení': '💾 Einstellungen sichern und wiederherstellen',
 '📈': '📈',
 '📈 Analytika streamu': '📈 Stream-Analytik',
 '📊 Nová anketa': '📊 Neue Umfrage',
 '📊 Ukončiť anketu': '📊 Umfrage beenden',
 '📱 Rýchle akcie z mobilu': '📱 Schnellaktionen vom Handy',
 '🔊 Fanfára': '🔊 Fanfare',
 '🔊 Test zvuku': '🔊 Sound testen',
 '🗓️': '🗓️',
 '🗓️ Plánovač streamov': '🗓️ Stream-Planer',
 '🧪 Testovací režim bez streamu': '🧪 Testmodus ohne Stream',
 '🩺 Diagnostika pripojenia': '🩺 Verbindungsdiagnose',
 '🩺 Skontrolovať pripojenie': '🩺 Verbindung prüfen',
 'Diagnostika pripojenia v Pripojení platforiem: kontrola Twitch tokenu a povolenia na klipy, ngrok tunela, Spotify widgetu a Discord modulu s presným postupom opravy.': 'Verbindungsdiagnose '
                                                                                                                                                                          'unter '
                                                                                                                                                                          'Plattform-Verbindungen: '
                                                                                                                                                                          'prüft '
                                                                                                                                                                          'Twitch-Token '
                                                                                                                                                                          'und '
                                                                                                                                                                          'Clip-Berechtigung, '
                                                                                                                                                                          'ngrok-Tunnel, '
                                                                                                                                                                          'Spotify-Widget '
                                                                                                                                                                          'und '
                                                                                                                                                                          'Discord-Modul, '
                                                                                                                                                                          'mit '
                                                                                                                                                                          'genauer '
                                                                                                                                                                          'Anleitung '
                                                                                                                                                                          'zur '
                                                                                                                                                                          'Behebung.',
 'Testovací režim bez streamu: zvukové alerty, follower goal, follow shoutout, loyalty úrovne a Discord modul sa dajú vyskúšať z dashboardu.': 'Testmodus '
                                                                                                                                               'ohne '
                                                                                                                                               'Stream: '
                                                                                                                                               'Sound-Alerts, '
                                                                                                                                               'Follower-Ziel, '
                                                                                                                                               'Follow-Shoutout, '
                                                                                                                                               'Loyalty-Level '
                                                                                                                                               'und '
                                                                                                                                               'das '
                                                                                                                                               'Discord-Modul '
                                                                                                                                               'lassen '
                                                                                                                                               'sich '
                                                                                                                                               'aus '
                                                                                                                                               'dem '
                                                                                                                                               'Dashboard '
                                                                                                                                               'testen.',
 'Záloha a obnova nastavení jedným kliknutím v Nastaveniach (bez tokenov a hesiel).': 'Einstellungen '
                                                                                      'mit einem '
                                                                                      'Klick in '
                                                                                      'den '
                                                                                      'Einstellungen '
                                                                                      'sichern und '
                                                                                      'wiederherstellen '
                                                                                      '(ohne '
                                                                                      'Tokens und '
                                                                                      'Passwörter).',
 'Nová kategória Analytika: diváci, followeri, najaktívnejší v chate a najpoužívanejšie príkazy.': 'Neue '
                                                                                                   'Kategorie '
                                                                                                   'Analytik: '
                                                                                                   'Zuschauer, '
                                                                                                   'Follower, '
                                                                                                   'die '
                                                                                                   'Aktivsten '
                                                                                                   'im '
                                                                                                   'Chat '
                                                                                                   'und '
                                                                                                   'die '
                                                                                                   'meistgenutzten '
                                                                                                   'Befehle.',
 'Dva nové jazyky: poľština a maďarčina pre dashboard aj správy bota do chatu.': 'Zwei neue '
                                                                                 'Sprachen: '
                                                                                 'Polnisch und '
                                                                                 'Ungarisch für '
                                                                                 'das Dashboard '
                                                                                 'und die '
                                                                                 'Chat-Nachrichten '
                                                                                 'des Bots.',
 'Vlastná farba akcentu podľa tvojho kanála v Nastaveniach, popri ôsmich témach vzhľadu.': 'Eigene '
                                                                                           'Akzentfarbe '
                                                                                           'passend '
                                                                                           'zu '
                                                                                           'deinem '
                                                                                           'Kanal '
                                                                                           'in den '
                                                                                           'Einstellungen, '
                                                                                           'neben '
                                                                                           'den '
                                                                                           'acht '
                                                                                           'Erscheinungsbildern.',
 'Mobilné rýchle akcie v Prehľade: giveaway, anketa a zvuky veľkými tlačidlami.': 'Mobile '
                                                                                  'Schnellaktionen '
                                                                                  'in der '
                                                                                  'Übersicht: '
                                                                                  'Giveaway, '
                                                                                  'Umfrage und '
                                                                                  'Sounds mit '
                                                                                  'großen Buttons.',
 'Plánovač streamov: oznámenia pred streamom do chatu a Discord modulu.': 'Stream-Planer: '
                                                                          'Ankündigungen vor dem '
                                                                          'Stream im Chat und im '
                                                                          'Discord-Modul.',
 'Automatické obnovenie Twitch a Kick tokenov s jasným upozornením v dashboarde, keď obnova zlyhá a treba sa pripojiť znova.': 'Automatische '
                                                                                                                               'Erneuerung '
                                                                                                                               'der '
                                                                                                                               'Twitch- '
                                                                                                                               'und '
                                                                                                                               'Kick-Tokens '
                                                                                                                               'mit '
                                                                                                                               'deutlicher '
                                                                                                                               'Warnung '
                                                                                                                               'im '
                                                                                                                               'Dashboard, '
                                                                                                                               'wenn '
                                                                                                                               'die '
                                                                                                                               'Erneuerung '
                                                                                                                               'fehlschlägt '
                                                                                                                               'und '
                                                                                                                               'du '
                                                                                                                               'dich '
                                                                                                                               'neu '
                                                                                                                               'verbinden '
                                                                                                                               'musst.',
 'Spotify widget sa nájde aj vo vnorenom priečinku, server.py už nemusí byť priamo v nastavenej ceste.': 'Das '
                                                                                                         'Spotify-Widget '
                                                                                                         'wird '
                                                                                                         'jetzt '
                                                                                                         'auch '
                                                                                                         'in '
                                                                                                         'einem '
                                                                                                         'verschachtelten '
                                                                                                         'Ordner '
                                                                                                         'gefunden; '
                                                                                                         'server.py '
                                                                                                         'muss '
                                                                                                         'nicht '
                                                                                                         'mehr '
                                                                                                         'direkt '
                                                                                                         'im '
                                                                                                         'eingestellten '
                                                                                                         'Pfad '
                                                                                                         'liegen.',
 'Shoutouty a uvítania: minimálny počet divákov raidu, cooldown na raidera a stíšenie individuálnych uvítaní po raide.': 'Shoutouts '
                                                                                                                         'und '
                                                                                                                         'Begrüßungen: '
                                                                                                                         'Mindest-Zuschauerzahl '
                                                                                                                         'beim '
                                                                                                                         'Raid, '
                                                                                                                         'Raider-Cooldown '
                                                                                                                         'und '
                                                                                                                         'Stummschalten '
                                                                                                                         'einzelner '
                                                                                                                         'Begrüßungen '
                                                                                                                         'nach '
                                                                                                                         'einem '
                                                                                                                         'Raid.'})

# 1.3.0 rozlozenie
TRANSLATIONS.update({'🧭 Rozloženie aplikácie': '🧭 App-Layout',
 'Vyber si vzhľad a rozloženie dashboardu. Téma a farby sa nastavujú nezávisle nižšie, takže každé rozloženie funguje s každou témou vrátane svetlých.': 'Wähle '
                                                                                                                                                         'Aussehen '
                                                                                                                                                         'und '
                                                                                                                                                         'Layout '
                                                                                                                                                         'des '
                                                                                                                                                         'Dashboards. '
                                                                                                                                                         'Thema '
                                                                                                                                                         'und '
                                                                                                                                                         'Farben '
                                                                                                                                                         'stellst '
                                                                                                                                                         'du '
                                                                                                                                                         'unten '
                                                                                                                                                         'unabhängig '
                                                                                                                                                         'ein, '
                                                                                                                                                         'so '
                                                                                                                                                         'funktioniert '
                                                                                                                                                         'jedes '
                                                                                                                                                         'Layout '
                                                                                                                                                         'mit '
                                                                                                                                                         'jedem '
                                                                                                                                                         'Thema, '
                                                                                                                                                         'auch '
                                                                                                                                                         'hellen.',
 'Moderný sidebar': 'Moderne Sidebar',
 'Bočné menu a karty ako v návrhu 1': 'Seitenmenü und Karten wie in Entwurf 1',
 'Stream kokpit': 'Stream-Cockpit',
 'Horné menu a veľké tlačidlá ako v návrhu 2': 'Oberes Menü und große Buttons wie in Entwurf 2',
 'Minimalistický': 'Minimalistisch',
 'Čisté horné menu a vzdušné karty ako v návrhu 3': 'Klares oberes Menü und luftige Karten wie in '
                                                    'Entwurf 3',
 'Gaming widgety': 'Gaming-Widgets',
 'Úzky ikonový pás a widget karty ako v návrhu 4': 'Schmale Icon-Leiste und Widget-Karten wie in '
                                                   'Entwurf 4',
 'Štyri rozloženia aplikácie v Nastaveniach: Moderný sidebar, Stream kokpit, Minimalistický a Gaming widgety. Rozloženie sa kombinuje s každou témou a farbami vrátane svetlých.': 'Vier '
                                                                                                                                                                                   'App-Layouts '
                                                                                                                                                                                   'in '
                                                                                                                                                                                   'den '
                                                                                                                                                                                   'Einstellungen: '
                                                                                                                                                                                   'Moderne '
                                                                                                                                                                                   'Sidebar, '
                                                                                                                                                                                   'Stream-Cockpit, '
                                                                                                                                                                                   'Minimalistisch '
                                                                                                                                                                                   'und '
                                                                                                                                                                                   'Gaming-Widgets. '
                                                                                                                                                                                   'Das '
                                                                                                                                                                                   'Layout '
                                                                                                                                                                                   'lässt '
                                                                                                                                                                                   'sich '
                                                                                                                                                                                   'mit '
                                                                                                                                                                                   'jedem '
                                                                                                                                                                                   'Thema '
                                                                                                                                                                                   'und '
                                                                                                                                                                                   'Farben '
                                                                                                                                                                                   'kombinieren, '
                                                                                                                                                                                   'auch '
                                                                                                                                                                                   'hellen.'})
TRANSLATIONS.update({'Naše N1GHT logo v hlavičke, bočnom paneli, prihlasovacej stránke a ikonách aplikácie vo všetkých rozloženiach a témach.': 'Unser '
                                                                                                                            'N1GHT-Logo '
                                                                                                                            'in '
                                                                                                                            'Kopfzeile, '
                                                                                                                            'Seitenleiste, '
                                                                                                                            'Anmeldeseite '
                                                                                                                            'und '
                                                                                                                            'App-Icons '
                                                                                                                            'in '
                                                                                                                            'jedem '
                                                                                                                            'Layout '
                                                                                                                            'und '
                                                                                                                            'Thema.'})
TRANSLATIONS.update({'N1GHT Bot': 'N1GHT Bot', 'N1GHT logo': 'N1GHT logo'})
