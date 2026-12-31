# N1GHT stream bot nonstop (server režim) – návod

Bot môže bežať nonstop na serveri (Jozifov počítač / VM, prípadne VPS)
a dashboard ovládaš ty cez web, chránený tvojím heslom. Spotify widget
zostáva na tvojom PC pri OBS – na serveri sa nespúšťa, sekcia
🧩 Widgety to v dashboarde aj napíše.

## Dôležité zistenie o tuneli (overené 28. 12. 2026)

Jozifov počítač nemá priamy prístup na internet, len cez HTTP proxy.
Preto z neho **zadarmo tunel von nefunguje**:

- **ngrok free**: agent cez HTTP proxy je platená funkcia
  (ERR_NGROK_9009, plán Pay-as-you-go od 20 USD/mesiac). Bez proxy sa
  agent z VM na ngrok cloud nedostane.
- **cloudflared**: cez HTTP proxy nevie, potrebuje priame spojenie
  na Cloudflare (port 7844), to je z VM blokované. Quick tunnel
  z VM otestovaný – neprešiel.
- **Tailscale Funnel**: Muse Tailscale klient je len klient, Funnel
  nepodporuje.
- **SSH tunely** (serveo a pod.) cez proxy tiež neprešli.

Čo z toho plynie – možnosti, ako mať bota nonstop aj s Kick webhookmi
a web dashboardom:

1. **VPS za cca 5 €/mesiac** (odporúčané): bot + dashboard + ngrok
   tunel s tvojou súčasnou pevnou doménou
   `tvoja-domena.ngrok-free.dev` bežia na VPS. Webhook URL
   v Kicku ani Redirect URI v Twitchi sa nemenia. Na VPS netreba
   proxy, ngrok free tam funguje normálne.
2. **ngrok Pay-as-you-go (20 USD/mesiac)**: tunel z Jozifovho počítača
   cez proxy, rovnaká doména. Drahšie než VPS, nedáva zmysel.
3. **Zostať na tvojom PC** ako doteraz: bot beží, len keď máš zapnutý
   PC a aplikáciu. Mimo streamu chat aj tak nikto nepíše.

Príprava v kóde je hotová pre všetky varianty – heslo, server režim,
watchdog aj PWA fungujú rovnako na VM aj na VPS.

## Ako bude dashboard fungovať

- Otvoríš si adresu dashboardu v prehliadači (PC aj mobil), prihlásiš
  sa heslom, ktoré si zvolíš ty. Prihlásenie platí 30 dní.
- **Stiahnuteľná verzia**: dashboard vieš pridať na plochu ako
  aplikáciu (PWA) – v Chrome menu ⋮ → „Pridať na plochu“ /
  „Inštalovať aplikáciu“, na iPhone Zdieľať → „Pridať na plochu“.
  Ikona N1GHT, otvára sa ako samostatná appka. Desktopová aplikácia
  na tvojom PC funguje naďalej ako doteraz (bez hesla, lokálne).
- Kick webhook `/webhook/kick` heslo nepotrebuje (overuje sa
  podpisom), rovnako OAuth callbacky.

## Postup presunu (keď sa rozhodneš pre VPS alebo iný server)

1. Jozif spustí bota v server režime (`run-server.sh`) a watchdog,
   ktorý ho po páde/reštarte sám znova spustí.
2. Dashboard ti ukáže vytvorenie hesla. Jozif ti dá **jednorazový
   setup kód**, ty si zvolíš vlastné heslo (aspoň 8 znakov).
   Heslo nikam neposielaš, ukladá sa len jeho hash.
3. V kategórii 🔌 Setup znova vyplníš Kick a Twitch Client ID +
   Client Secret (z developer konzol, ako minule) a ngrok doménu
   `tvoja-domena.ngrok-free.dev` + ngrok authtoken.
   Tunel sa v server režime spustí a stráži sám.
4. **Zastav tunel a bota na svojom PC** – rovnaká ngrok doména nesmie
   bežať z dvoch miest naraz, správy by chodili raz sem, raz tam.
5. Klikneš **Pripojiť Kick** a **Pripojiť Twitch** (prihlásený ako
   bot účet Bot), **Zaregistrovať webhooky** a otestuješ
   `!discord` v oboch chatoch. Webhook URL v Kick Developer aplikácii
   ani Redirect URI v Twitch konzole meniť netreba.
6. Spotify widget na PC spúšťaš ako doteraz (lokálna aplikácia bota
   alebo jeho start-windows.bat) – OBS ho potrebuje lokálne.

## Limity ngrok free, na ktoré pozor

- 1 statická doména, max 3 súbežné agenti/endpointy, **20 000 HTTP
  požiadaviek a 1 GB mesačne**. Do limitu sa počíta každá Kick chat
  správa (webhook) aj každé otvorenie/obnovenie dashboardu.
  Dashboard preto obnovuje stav len každých 15 sekúnd a len keď je
  karta viditeľná – nenechávaj ho otvorený celý deň.
- Pri veľmi rušnom chate môže mesačný limit dôjsť; vtedy pomôže
  platený ngrok alebo vlastná doména s Cloudflare tunelom na VPS.

## Prevádzka (pre Jozifa)

- Štart: `./run-server.sh` (server režim, logy `logs/stream-bot.log`).
- Watchdog: `./watchdog.sh` každých 15 minút cez Muse cron ako pri
  Discord bote; bežiaci bot = ticho, spadnutý = reštart s aktuálnou
  HTTPS_PROXY z prostredia.
- Na VPS alternatívne `systemd/n1ght-stream-bot.service`.
- Binárky tunelov môžu byť v `bin/` vedľa aplikácie (ngrok,
  cloudflared) – aplikácia ich tam nájde aj bez inštalácie.
- Twitch EventSub websocket ide cez HTTP CONNECT proxy z prostredia,
  ak je nastavená (VM), inak priamo (PC/VPS).
