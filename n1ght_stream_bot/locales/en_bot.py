"""English translations of bot chat/Discord messages.

Key = Slovak source text/template with {placeholders} (as used by
``i18n.t()`` in features/giveaway/greetings/bot/discord_module/
clips/sound_alerts/engine), plus the unchanged default texts from
``config.DEFAULT_CONFIG`` so ``translate_message()`` can translate
them while leaving the user's own custom texts untouched.

Order matters for ``translate_message()`` pattern matching: specific
combined templates come first, the generic ``@{user}, {reason}.``
template last.
"""

TRANSLATIONS: dict[str, str] = {
    # --- combined variants (for translate_message on finished text) ---
    "🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. "
    "Výhra +{bet} bodov! Zostatok: {balance}.":
        "🎲 @{user} rolled {a}+{b}={total}, N1GHT Bot "
        "{c}+{d}={bot_total}. You win +{bet} points! "
        "Balance: {balance}.",
    "🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. "
    "Prehra -{bet} bodov. Zostatok: {balance}.":
        "🎲 @{user} rolled {a}+{b}={total}, N1GHT Bot "
        "{c}+{d}={bot_total}. You lose -{bet} points. "
        "Balance: {balance}.",
    "🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}. "
    "Remíza, stávka sa vracia. Zostatok: {balance}.":
        "🎲 @{user} rolled {a}+{b}={total}, N1GHT Bot "
        "{c}+{d}={bot_total}. It's a draw, your bet is returned. "
        "Balance: {balance}.",
    "⚔️ Losovanie giveaway o {prize} ako BATTLE ROYALE! {count} "
    "bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆":
        "⚔️ Giveaway draw for {prize} as a BATTLE ROYALE! {count} "
        "fighters enter the arena, the last one standing wins! 🏆",
    "⚔️ Prelosovanie giveaway o {prize} ako BATTLE ROYALE! {count} "
    "bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆":
        "⚔️ Giveaway redraw for {prize} as a BATTLE ROYALE! {count} "
        "fighters enter the arena, the last one standing wins! 🏆",
    "🏆 @{user} vyhráva giveaway o {prize}! Gratulujeme, ozvi sa do "
    "2 minút, inak losujeme znova.":
        "🏆 @{user} wins the giveaway for {prize}! Congratulations, "
        "speak up within 2 minutes or we draw again.",
    "🏆 Prelosované! @{user} vyhráva giveaway o {prize}! "
    "Gratulujeme, ozvi sa do 2 minút, inak losujeme znova.":
        "🏆 Redrawn! @{user} wins the giveaway for {prize}! "
        "Congratulations, speak up within 2 minutes or we draw again.",
    "⏭️ Preskočené: {title}. Ďalšia: {next_title} (@{next_user}).":
        "⏭️ Skipped: {title}. Next up: {next_title} (@{next_user}).",
    "⏭️ Preskočené: {title}. Fronta je prázdna.":
        "⏭️ Skipped: {title}. The queue is empty.",
    "🎵 Fronta: {listing} (+{count} ďalších)":
        "🎵 Queue: {listing} (+{count} more)",

    # --- games: bets, dice, coinflip, points ---
    "@{user}, zadaj stávku v bodoch, napr. !kocky 50":
        "@{user}, enter a bet in points, e.g. !kocky 50",
    "@{user}, stávka musí byť {low}–{high} bodov.":
        "@{user}, your bet must be {low}–{high} points.",
    "@{user}, máš len {balance} bodov, toľko staviť nemôžeš.":
        "@{user}, you only have {balance} points, you can't bet "
        "that much.",
    "@{user}, máš len {balance} bodov.":
        "@{user}, you only have {balance} points.",
    "🎲 @{user} hodil {a}+{b}={total}, N1GHT Bot {c}+{d}={bot_total}.":
        "🎲 @{user} rolled {a}+{b}={total}, N1GHT Bot "
        "{c}+{d}={bot_total}.",
    "{head} Výhra +{bet} bodov! Zostatok: {balance}.":
        "{head} You win +{bet} points! Balance: {balance}.",
    "{head} Prehra -{bet} bodov. Zostatok: {balance}.":
        "{head} You lose -{bet} points. Balance: {balance}.",
    "{head} Remíza, stávka sa vracia. Zostatok: {balance}.":
        "{head} It's a draw, your bet is returned. "
        "Balance: {balance}.",
    "@{user}, použi !coinflip hlava 50 alebo !coinflip znak 50":
        "@{user}, use !coinflip hlava 50 (heads) or "
        "!coinflip znak 50 (tails)",
    "hlava": "heads",
    "znak": "tails",
    "🪙 Padla {landed}! @{user} vyhráva +{bet} bodov. "
    "Zostatok: {balance}.":
        "🪙 It landed on {landed}! @{user} wins +{bet} points. "
        "Balance: {balance}.",
    "🪙 Padla {landed}. @{user} prehráva -{bet} bodov. "
    "Zostatok: {balance}.":
        "🪙 It landed on {landed}. @{user} loses -{bet} points. "
        "Balance: {balance}.",
    "@{user}, máš {balance} bodov (úroveň: {level}).":
        "@{user}, you have {balance} points (level: {level}).",
    "Zatiaľ nikto nemá body. Skús !kocky 50 🎲":
        "Nobody has any points yet. Try !kocky 50 🎲",
    "🏆 Top body: {listing}": "🏆 Top points: {listing}",

    # --- duel ---
    "@{user}, použi !duel @meno <stavka>, napr. !duel @kamos 100":
        "@{user}, use !duel @name <bet>, e.g. !duel @friend 100",
    "@{user}, sám so sebou duelovať nemôžeš. 😄":
        "@{user}, you can't duel yourself. 😄",
    "@{user}, už máš čakajúcu výzvu, počkaj na odpoveď.":
        "@{user}, you already have a pending challenge, wait for "
        "the answer.",
    "@{user}, @{target} už má čakajúcu výzvu.":
        "@{user}, @{target} already has a pending challenge.",
    "⚔️ @{user} vyzýva @{target} na duel o {bet} bodov! @{target}, "
    "prijmi cez !prijat alebo odmietni cez !odmietnut "
    "(máš {timeout} s).":
        "⚔️ @{user} challenges @{target} to a duel for {bet} points! "
        "@{target}, accept with !prijat or decline with !odmietnut "
        "(you have {timeout} s).",
    "@{user}, nikto ťa práve nevyzýva na duel.":
        "@{user}, nobody is challenging you to a duel right now.",
    "@{user}, výzva už vypršala, @{challenger} dostal stávku späť.":
        "@{user}, the challenge has already expired, @{challenger} "
        "got their bet back.",
    "@{user}, na duel potrebuješ {bet} bodov, máš len {balance}.":
        "@{user}, you need {bet} points for the duel, you only "
        "have {balance}.",
    "⚔️ Duel @{challenger} vs @{user} o {bet} bodov vyhráva "
    "@{winner} a berie bank {bank} bodov! Zostatok víťaza: "
    "{balance}.":
        "⚔️ The duel @{challenger} vs @{user} for {bet} points is "
        "won by @{winner}, who takes the {bank} point pot! "
        "Winner's balance: {balance}.",
    "⚔️ @{user} odmietol duel, @{challenger} dostáva {bet} bodov "
    "späť.":
        "⚔️ @{user} declined the duel, @{challenger} gets {bet} "
        "points back.",
    "⚔️ Duelová výzva pre @{target} vypršala, @{challenger} dostáva "
    "{bet} bodov späť.":
        "⚔️ The duel challenge for @{target} expired, "
        "@{challenger} gets {bet} points back.",

    # --- quiz ---
    "@{user}, kvíz už beží, odpovedaj v chate!":
        "@{user}, a quiz is already running, answer in chat!",
    "@{user}, ďalší kvíz bude možný o {wait} s (moderátor ho môže "
    "spustiť hneď).":
        "@{user}, the next quiz will be possible in {wait} s "
        "(a moderator can start it right away).",
    "🧠 KVÍZ o {reward} bodov: {question} Odpovedaj v chate, máš "
    "{seconds} s. Prvý správny vyhráva!":
        "🧠 QUIZ for {reward} points: {question} Answer in chat, "
        "you have {seconds} s. First correct answer wins!",
    "🧠 Správne, @{user}! Vyhrávaš {reward} bodov. "
    "Zostatok: {balance}.":
        "🧠 Correct, @{user}! You win {reward} points. "
        "Balance: {balance}.",
    "🧠 Kvíz skončil bez víťaza. Správna odpoveď: {answer}.":
        "🧠 The quiz ended with no winner. Correct answer: {answer}.",

    # --- lottery ---
    "@{user}, lotéria bola pred chvíľou, skús o minútu.":
        "@{user}, there was a lottery just now, try again in "
        "a minute.",
    "🎟️ LOTÉRIA o bank! @{user} zakladá lotériu so stávkou {bet} "
    "bodov. Prihlás sa cez !loteria (rovnaká stávka), žrebuje sa "
    "o {seconds} s. Jeden vstup na meno.":
        "🎟️ LOTTERY for the pot! @{user} started a lottery with "
        "a {bet} point bet. Join with !loteria (same bet), the draw "
        "is in {seconds} s. One entry per name.",
    "@{user}, lotéria sa práve žrebuje, počkaj na výsledok.":
        "@{user}, the lottery is being drawn right now, wait for "
        "the result.",
    "@{user}, v lotérii už si, jeden vstup na meno.":
        "@{user}, you're already in the lottery, one entry per name.",
    "@{user}, vstup do lotérie stojí {bet} bodov, máš len {balance}.":
        "@{user}, entering the lottery costs {bet} points, you "
        "only have {balance}.",
    "🎟️ @{user} je v lotérii! Bank: {bank} bodov ({count} hráčov).":
        "🎟️ @{user} is in the lottery! Pot: {bank} points "
        "({count} players).",
    "🎟️ Lotéria skončila bez žrebovania (len jeden hráč), @{user} "
    "dostáva {bet} bodov späť.":
        "🎟️ The lottery ended without a draw (only one player), "
        "@{user} gets {bet} points back.",
    "🎟️ LOTÉRIU vyhráva @{user} a berie bank {bank} bodov! "
    "Zostatok: {balance}. Gratulujeme!":
        "🎟️ @{user} WINS THE LOTTERY and takes the {bank} point "
        "pot! Balance: {balance}. Congratulations!",

    # --- shop / help ---
    "!kupit {key} – {price} b.": "!kupit {key} – {price} pts.",
    "🛒 Obchod za body (máš {balance}): {listing}":
        "🛒 Points shop (you have {balance}): {listing}",
    "@{user}, použi !kupit shoutout / vyber-hry / vlastny-prikaz. "
    "Ceny ukáže !obchod.":
        "@{user}, use !kupit shoutout / vyber-hry / vlastny-prikaz. "
        "!obchod shows the prices.",
    "@{user}, napíš aj čo má príkaz robiť, napr. !kupit "
    "vlastny-prikaz !ahoj = pozdrav pre mňa":
        "@{user}, also write what the command should do, e.g. "
        "!kupit vlastny-prikaz !hello = a greeting for me",
    "@{user}, napíš aj akú hru chceš, napr. !kupit vyber-hry "
    "Minecraft":
        "@{user}, also write which game you want, e.g. "
        "!kupit vyber-hry Minecraft",
    "@{user}, {item} stojí {price} bodov, máš len {balance}. "
    "Nič sa ti nestrhlo.":
        "@{user}, {item} costs {price} points, you only have "
        "{balance}. Nothing was deducted.",
    "📣 SHOUTOUT pre @{user}! Ďakujeme, že si tu s nami v N1GHT "
    "komunite, choďte ho podporiť! 🔥 (Zostatok: {balance} bodov.)":
        "📣 SHOUTOUT for @{user}! Thanks for being here with us in "
        "the N1GHT community, go support them! 🔥 (Balance: "
        "{balance} points.)",
    "🛒 @{user}, kúpené: {item} za {price} bodov. Jay to uvidí "
    "v dashboarde a vybaví. Zostatok: {balance} bodov.":
        "🛒 @{user}, purchased: {item} for {price} points. Jay "
        "will see it in the dashboard and sort it out. Balance: "
        "{balance} points.",
    "🎮 Príkazy: !kocky <stavka> · !coinflip hlava|znak <stavka> · "
    "!duel @meno <stavka> (!prijat/!odmietnut) · !kviz · "
    "!loteria <stavka> · !body · !topbody · !obchod · "
    "!kupit <polozka> · !zvuk <meno> (!zvuky) · !uroven · !clip · "
    "!sr <pieseň> · !discord · !socials":
        "🎮 Commands: !kocky <bet> · !coinflip hlava|znak <bet> · "
        "!duel @name <bet> (!prijat/!odmietnut) · !kviz · "
        "!loteria <bet> · !body · !topbody · !obchod · "
        "!kupit <item> · !zvuk <name> (!zvuky) · !uroven · !clip · "
        "!sr <song> · !discord · !socials",
    # Shop item descriptions (features.SHOP_ITEMS).
    "📣 Shoutout v chate (bot ťa hneď pochváli pred všetkými)":
        "📣 Chat shoutout (the bot praises you in front of everyone "
        "right away)",
    "🎮 Výber hry (Jay si žiadosť pozrie v dashboarde)":
        "🎮 Game choice (Jay will look at the request in the "
        "dashboard)",
    "✏️ Vlastný príkaz (napíš za položku, čo má robiť)":
        "✏️ Custom command (write what it should do after the item)",

    # --- predictions ---
    "@{user}, predpoveď môže spustiť len moderátor.":
        "@{user}, only a moderator can start a prediction.",
    "Už beží predpoveď, najprv ju ukonči cez !predpoved-koniec "
    "<číslo>.":
        "A prediction is already running, end it first with "
        "!predpoved-koniec <number>.",
    "Použi: !predpoved Otázka? | možnosť 1 | možnosť 2 "
    "(2–5 možností)":
        "Use: !predpoved Question? | option 1 | option 2 "
        "(2–5 options)",
    "🎯 Predpoveď: {question} Možnosti: {listing}. Tipuj cez "
    "!tip <číslo> <body>.":
        "🎯 Prediction: {question} Options: {listing}. Bet with "
        "!tip <number> <points>.",
    "@{user}, práve nebeží žiadna predpoveď.":
        "@{user}, no prediction is running right now.",
    "@{user}, použi !tip <číslo možnosti> <body>, napr. !tip 1 100":
        "@{user}, use !tip <option number> <points>, e.g. !tip 1 100",
    "@{user}, možnosť musí byť 1–{count}.":
        "@{user}, the option must be 1–{count}.",
    "@{user}, už si tipoval, tip sa nedá meniť.":
        "@{user}, you already placed a bet, it can't be changed.",
    "🎯 @{user} tipuje {bet} bodov na „{option}“.":
        "🎯 @{user} bets {bet} points on “{option}”.",
    "Práve nebeží žiadna predpoveď.":
        "No prediction is running right now.",
    "{i}. {option}: {total} b.": "{i}. {option}: {total} pts.",
    "🎯 {question} Bank: {pool} bodov ({count} tipov). {listing}":
        "🎯 {question} Pot: {pool} points ({count} bets). {listing}",
    "@{user}, predpoveď môže ukončiť len moderátor.":
        "@{user}, only a moderator can end the prediction.",
    "Zadaj číslo víťaznej možnosti 1–{count}.":
        "Enter the winning option number 1–{count}.",
    "🎯 Správna možnosť: „{option}“. Nikto netipoval správne, "
    "stávky sa vracajú.":
        "🎯 Correct option: “{option}”. Nobody bet correctly, "
        "bets are returned.",
    "🎯 Správna možnosť: „{option}“. Bank {pool} bodov si delia: "
    "{payouts}":
        "🎯 Correct option: “{option}”. The {pool} point pot is "
        "shared by: {payouts}",

    # --- polls ---
    "@{user}, anketu môže spustiť len moderátor.":
        "@{user}, only a moderator can start a poll.",
    "Už beží anketa, najprv ju ukonči cez !anketa-koniec.":
        "A poll is already running, end it first with "
        "!anketa-koniec.",
    "Použi: !anketa Otázka? | možnosť 1 | možnosť 2 (2–5 možností)":
        "Use: !anketa Question? | option 1 | option 2 (2–5 options)",
    "📊 Anketa: {question} Možnosti: {listing}. Hlasuj cez "
    "!hlas <číslo>.":
        "📊 Poll: {question} Options: {listing}. Vote with "
        "!hlas <number>.",
    "@{user}, práve nebeží žiadna anketa.":
        "@{user}, no poll is running right now.",
    "@{user}, hlasuj číslom 1–{count}, napr. !hlas 1":
        "@{user}, vote with a number 1–{count}, e.g. !hlas 1",
    "Práve nebeží žiadna anketa.": "No poll is running right now.",
    "📊 {question} Hlasov: {count}. {listing}":
        "📊 {question} Votes: {count}. {listing}",
    "@{user}, anketu môže ukončiť len moderátor.":
        "@{user}, only a moderator can end the poll.",
    "📊 Anketa skončila: {question} Vyhráva „{winners}“ "
    "({best} hlasov). {listing}":
        "📊 The poll has ended: {question} “{winners}” wins "
        "({best} votes). {listing}",

    # --- song requests ---
    "@{user}, použi !sr <YouTube link alebo názov piesne>":
        "@{user}, use !sr <YouTube link or song name>",
    "@{user}, fronta je plná ({max} piesní).":
        "@{user}, the queue is full ({max} songs).",
    "@{user}, vo fronte už máš {mine} piesní (max {max}).":
        "@{user}, you already have {mine} songs in the queue "
        "(max {max}).",
    "@{user}, beriem len YouTube linky alebo názov piesne.":
        "@{user}, I only accept YouTube links or a song name.",
    "@{user}, táto pieseň už vo fronte je.":
        "@{user}, this song is already in the queue.",
    "🎵 @{user}, pridané do fronty na pozíciu {position}: {title}":
        "🎵 @{user}, added to the queue at position {position}: "
        "{title}",
    "🎵 Fronta je prázdna. Pridaj pieseň cez !sr <link alebo názov>.":
        "🎵 The queue is empty. Add a song with !sr <link or name>.",
    " (+{count} ďalších)": " (+{count} more)",
    "🎵 Fronta: {listing}{more}": "🎵 Queue: {listing}{more}",
    "@{user}, preskočiť pieseň môže len moderátor.":
        "@{user}, only a moderator can skip a song.",
    "🎵 Fronta je prázdna, nie je čo preskočiť.":
        "🎵 The queue is empty, there is nothing to skip.",
    " Ďalšia: {title} (@{user}).": " Next up: {title} (@{user}).",
    " Fronta je prázdna.": " The queue is empty.",
    "⏭️ Preskočené: {title}.{next}": "⏭️ Skipped: {title}.{next}",

    # --- sound alerts ---
    "{name} ({price} b.)": "{name} ({price} pts.)",
    "🔊 Zvuky za body (!zvuk <meno>): {listing}":
        "🔊 Sounds for points (!zvuk <name>): {listing}",
    "@{user}, zvuk „{name}“ nepoznám. Zoznam ukáže !zvuky.":
        "@{user}, I don't know the sound “{name}”. !zvuky shows "
        "the list.",
    "@{user}, zvuk {name} stojí {price} bodov, máš len {balance}. "
    "Nič sa ti nestrhlo.":
        "@{user}, the {name} sound costs {price} points, you only "
        "have {balance}. Nothing was deducted.",
    "@{user}, {reason}. Body sa ti nestrhli.":
        "@{user}, {reason}. No points were deducted.",
    "@{user}, na zvuk {name} ti chýbajú body.":
        "@{user}, you don't have enough points for the {name} sound.",
    "🔊 @{user} púšťa zvuk {name} za {price} bodov! "
    "Zostatok: {balance}.":
        "🔊 @{user} plays the {name} sound for {price} points! "
        "Balance: {balance}.",
    "neznámy zvuk": "unknown sound",
    "zvuky majú cooldown, skús o {wait} s":
        "sounds are on cooldown, try again in {wait} s",
    "tvoj ďalší zvuk bude možný o {wait} s":
        "your next sound will be possible in {wait} s",
    # Built-in sound labels (sound_alerts.BUILTIN_SOUNDS).
    "🎺 Fanfára": "🎺 Fanfare",
    "🥁 Bubny (drumroll)": "🥁 Drums (drumroll)",
    "🔔 Zvonček": "🔔 Bell",
    "🪙 Minca (coin)": "🪙 Coin",
    "🔫 Laser": "🔫 Laser",
    "👏 Potlesk": "👏 Applause",

    # --- loyalty levels ---
    "⭐ @{user}, úroveň {level} ({balance} bodov). Do úrovne "
    "{next_level} ti chýba {missing} bodov.":
        "⭐ @{user}, level {level} ({balance} points). You need "
        "{missing} more points to reach level {next_level}.",
    "⭐ @{user}, úroveň {level} ({balance} bodov) – najvyššia "
    "úroveň! 🏆":
        "⭐ @{user}, level {level} ({balance} points) – the "
        "highest level! 🏆",
    "Nový divák": "New viewer",
    "Pravidelný divák": "Regular viewer",
    "Verný fanúšik": "Loyal fan",
    "Legenda N1GHT": "N1GHT Legend",
    "Divák": "Viewer",

    # --- giveaway ---
    "Zadaj cenu giveaway.": "Enter the giveaway prize.",
    "Kľúčové slovo musí byť jedno slovo, napr. !giveaway.":
        "The keyword must be a single word, e.g. !giveaway.",
    "len pre subov/členov": "subs/members only",
    "všetci majú rovnakú šancu": "everyone has an equal chance",
    "subovia majú {weight}× väčšiu šancu":
        "subs have a {weight}× higher chance",
    "subovia majú väčšiu šancu: Tier 1 {tier1}×, Tier 2 {tier2}×, "
    "Tier 3 {tier3}×":
        "subs have a higher chance: Tier 1 {tier1}×, "
        "Tier 2 {tier2}×, Tier 3 {tier3}×",
    "minimálne {points} bodov": "at least {points} points",
    " Prihlasovanie beží {minutes} minút.":
        " Entries are open for {minutes} minutes.",
    "🎁 GIVEAWAY o {prize}!{suffix} Prihlás sa napísaním {keyword} "
    "do chatu.{duration} Veľa šťastia! 🍀":
        "🎁 GIVEAWAY for {prize}!{suffix} Enter by typing {keyword} "
        "in chat.{duration} Good luck! 🍀",
    "Žiadna giveaway práve nebeží.":
        "No giveaway is running right now.",
    "🎁 Giveaway o {prize} ukončená. Účastníkov: {count}.":
        "🎁 The giveaway for {prize} has ended. Entrants: {count}.",
    "🎁 Prihlasovanie do giveaway o {prize} je uzavreté. "
    "Účastníkov: {count}. Losujeme čoskoro! 🍀":
        "🎁 Entries for the {prize} giveaway are closed. "
        "Entrants: {count}. Drawing soon! 🍀",
    "@{user}, prihlasovanie do giveaway je už uzavreté.":
        "@{user}, entries for the giveaway are already closed.",
    "@{user}, táto giveaway je len pre subov/členov. "
    "Ďakujeme za podporu! 💜":
        "@{user}, this giveaway is for subs/members only. "
        "Thanks for your support! 💜",
    "@{user}, na giveaway treba aspoň {points} bodov, máš {balance}.":
        "@{user}, you need at least {points} points for the "
        "giveaway, you have {balance}.",
    "@{user}, meno {user} už je v giveaway prihlásené (z platformy "
    "{platform}), jedno meno = jedno prihlásenie.":
        "@{user}, the name {user} is already entered in the "
        "giveaway (from {platform}), one name = one entry.",
    "🎁 @{user} je v hre o {prize}! (účastníkov: {count})":
        "🎁 @{user} is in the draw for {prize}! (entrants: {count})",
    "Tier musí byť číslo 0–3.": "Tier must be a number 0–3.",
    "Taký účastník v giveaway nie je.":
        "There is no such entrant in the giveaway.",
    "Tier {tier} ⭐": "Tier {tier} ⭐",
    "sub ⭐": "sub ⭐",
    "nie sub": "not a sub",
    "@{user} označený ako {label}.": "@{user} marked as {label}.",
    "Zatiaľ sa nikto neprihlásil, nie je koho losovať.":
        "Nobody has entered yet, there is no one to draw.",
    "Všetci účastníci už boli vylosovaní. Spusti novú giveaway, "
    "ak chceš losovať znova.":
        "All entrants have already been drawn. Start a new "
        "giveaway if you want to draw again.",
    "🏆 Prelosované! ": "🏆 Redrawn! ",
    "{prefix}@{user} vyhráva giveaway o {prize}! Gratulujeme, "
    "ozvi sa do 2 minút, inak losujeme znova.":
        "{prefix}@{user} wins the giveaway for {prize}! "
        "Congratulations, speak up within 2 minutes or we draw "
        "again.",
    "Na battle animáciu treba aspoň 2 účastníkov. S jedným použi "
    "klasické losovanie.":
        "The battle animation needs at least 2 entrants. With one, "
        "use the classic draw.",
    "Losovanie": "Draw",
    "Prelosovanie": "Redraw",
    "⚔️ {verb} giveaway o {prize} ako BATTLE ROYALE! {count} "
    "bojovníkov vstupuje do arény, posledný zostávajúci vyhráva! 🏆":
        "⚔️ {verb} of the giveaway for {prize} as a BATTLE ROYALE! "
        "{count} fighters enter the arena, the last one standing "
        "wins! 🏆",

    # --- clips ---
    "klipy môžu vytvárať len moderátori":
        "only moderators can create clips",
    "klipy môžu vytvárať len subovia/členovia a moderátori":
        "only subs/members and moderators can create clips",
    "@{user}, ďalší klip bude možný o {left} s.":
        "@{user}, the next clip will be possible in {left} s.",
    "@{user}, Kick zatiaľ nemá oficiálne API na tvorbu klipov pre "
    "botov, klip sprav tlačidlom Clip priamo na stránke streamu. 🎬":
        "@{user}, Kick doesn't have an official clip API for bots "
        "yet, make the clip with the Clip button right on the "
        "stream page. 🎬",
    "@{user}, YouTube nemá API na tvorbu klipov pre botov, klip "
    "sprav tlačidlom ✂️ pod videom. 🎬":
        "@{user}, YouTube has no clip API for bots, make the clip "
        "with the ✂️ button under the video. 🎬",
    "@{user}, Twitch nie je pripojený, klip sa nedá vytvoriť.":
        "@{user}, Twitch is not connected, the clip can't be created.",
    "🎬 Klip vytvorený, @{user}! {url} (chvíľu môže trvať, kým sa "
    "spracuje)":
        "🎬 Clip created, @{user}! {url} (it may take a moment to "
        "process)",
    "@{user}, klip sa nepodarilo vytvoriť: botovmu Twitch tokenu "
    "chýba oprávnenie clips:edit. Streamer musí v Setupe znova "
    "kliknúť Pripojiť Twitch a povoliť ho.":
        "@{user}, the clip could not be created: the bot's Twitch "
        "token is missing the clips:edit permission. The streamer "
        "needs to click Connect Twitch in Setup again and allow it.",
    "@{user}, klip sa nedá vytvoriť – kanál práve nie je live "
    "alebo nemá VOD.":
        "@{user}, the clip can't be created – the channel is not "
        "live right now or has no VOD.",
    "@{user}, klip sa nepodarilo vytvoriť (Twitch HTTP "
    "{status}{detail}).":
        "@{user}, the clip could not be created (Twitch HTTP "
        "{status}{detail}).",
    "🎬 Nový klip od @{user}: {url}": "🎬 New clip from @{user}: {url}",

    # --- moderation reasons ---
    "zakázané slovo: {word}": "banned word: {word}",
    "nepovolený link": "link not allowed",
    "priveľa veľkých písmen": "too many capital letters",
    "spam (opakované správy)": "spam (repeated messages)",

    # --- Discord module ---
    "🏓 Pong! N1GHT Bot beží.": "🏓 Pong! N1GHT Bot is running.",
    "🎮 Príkazy: {prefix}ping": "🎮 Commands: {prefix}ping",
    "🔴 {channel} je práve live na {platform}!":
        "🔴 {channel} is live now on {platform}!",
    "Vitaj na serveri, {user}! 🌙": "Welcome to the server, {user}! 🌙",
    "🌙 Test z N1GHT Bot appky – Discord modul funguje!":
        "🌙 Test from the N1GHT Bot app – the Discord module works!",

    # --- default config texts (config.DEFAULT_CONFIG) ---
    "Pridaj sa na náš Discord! Odkaz nájdeš v popise streamu.":
        "Join our Discord! You'll find the link in the stream "
        "description.",
    "Moje sociálne siete nájdeš v popise streamu.":
        "You'll find my socials in the stream description.",
    "Setup nájdeš v popise streamu a na Discorde v kanáli odkazy.":
        "You'll find the setup in the stream description and on "
        "Discord in the links channel.",
    "🔴 Pridaj sa do našej komunity na Discorde! Odkaz je v popise "
    "streamu.":
        "🔴 Join our community on Discord! The link is in the "
        "stream description.",
    "@{user}, prosím dodržiavaj pravidlá chatu.":
        "@{user}, please follow the chat rules.",
    "Ďakujeme za follow, @{user}! Vitaj v N1GHT 🎮":
        "Thanks for the follow, @{user}! Welcome to N1GHT 🎮",
    "Ďakujeme za sub, @{user}! 🔥": "Thanks for the sub, @{user}! 🔥",
    "@{user} daroval sub pre @{target}! Ďakujeme! 🎁":
        "@{user} gifted a sub to @{target}! Thank you! 🎁",
    "Vitaj v N1GHT komunite, @{user}! 🌙":
        "Welcome to the N1GHT community, @{user}! 🌙",
    "🚨 RAID! Ďakujeme @{user} za raid s {viewers} divákmi! "
    "Choďte ho podporiť: {url} 🔥":
        "🚨 RAID! Thanks @{user} for the raid with {viewers} "
        "viewers! Go support them: {url} 🔥",
    "💜 Ďakujeme za follow, @{user}! Choďte ho podporiť: {url}":
        "💜 Thanks for the follow, @{user}! Go support them: {url}",
    "Cieľ followerov": "Follower goal",
    "Udalosť {event_type}: @{user}": "Event {event_type}: @{user}",

    # Generic template last (pattern-matching safety).
    "@{user}, {reason}.": "@{user}, {reason}.",
}
