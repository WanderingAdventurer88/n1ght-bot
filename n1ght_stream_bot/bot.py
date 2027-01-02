"""N1GHT stream bot – spojenie jadra s adaptérmi."""
from __future__ import annotations

import logging
import re
import threading
import time
from collections import deque

from . import analytics, backup, scheduler
from .chat_feed import ChatFeed
from .desktop_notifications import DesktopNotifier
from .adapters import KickAdapter, TwitchAdapter, YouTubeAdapter
from .clips import ClipService
from .discord_module import DiscordModule
from .follower_goal import FollowerGoal
from .config import env, load_config, save_config, server_mode
from .engine import ChatMessage, CommandEngine, Moderator, TimerEngine
from .features import InteractiveEngine
from .greetings import CommunityGreeter
from .http_util import request_json
from .i18n import bot_language, t, translate_logs, translate_message, ui_language
from .oauth import TunnelManager, token_watcher
from .outro import OutroManager
from .widgets import WidgetManager
from .youtube_module import YouTubeModule

log = logging.getLogger("n1ght-stream-bot")

# Maximálna dĺžka jednej chat správy per platforma (vrátane @označenia).
CHAT_MESSAGE_LIMITS = {"kick": 500, "twitch": 500, "youtube": 200}


class N1ghtStreamBot:
    def __init__(self):
        self.config = load_config()
        self.logs: deque[str] = deque(maxlen=200)
        self.adapters = {
            "kick": KickAdapter(
                self.handle_message, self.handle_event, on_log=self.log,
                channel_slug=lambda: self.config["platforms"]
                .get("kick", {}).get("channel", "")),
            "twitch": TwitchAdapter(
                self.handle_message, self.handle_event, on_log=self.log,
                channel_slug=lambda: self.config["platforms"]
                .get("twitch", {}).get("channel", "")),
            "youtube": YouTubeAdapter(self.handle_message,
                                      self.handle_event,
                                      on_log=self.log),
        }
        self.interactive = InteractiveEngine(self.config)
        # Prehľad chatu Kick+Twitch (len čítanie) a Windows
        # notifikácie pri follow/sub/raide.
        self.chat_feed = ChatFeed()
        self.desktop_notifications = DesktopNotifier(on_log=self.log)
        self.outro = OutroManager()
        self.clips = ClipService(
            config_provider=lambda: self.config)
        # Discord modul pre verejných používateľov (vlastný token);
        # Ladislavov vlastný Discord bot beží inde, tohto sa netýka.
        self.discord = DiscordModule(lambda: self.config,
                                     on_log=self.log)
        # YouTube modul: komentáre/moderovanie/nové videá cez
        # Data API v3 (rovnaké Google pripojenie ako live chat).
        self.youtube_module = YouTubeModule(
            config_provider=lambda: self.config, on_log=self.log,
            notify=self._youtube_notify)
        self.follower_goal = FollowerGoal(lambda: self.config)
        self._rebuild_engines()
        self._threads: list[threading.Thread] = []
        self._analytics_ticks = 0
        self._backup_ticks = 0
        self._stop = threading.Event()
        self.tunnel = TunnelManager()
        # V server režime widgety nebežia (Spotify patrí na PC pri OBS).
        self.widgets = WidgetManager(
            on_log=self.log,
            settings_provider=lambda: self.config.get("widgets", {}),
            enabled=not server_mode())

    def _rebuild_engines(self) -> None:
        # Greeter (uvítania + raid shoutout) drží stav v súbore
        # a cooldowny v pamäti – pri reloadu configu ho nevytváraj
        # znova, inak by sa cooldowny resetli.
        if getattr(self, "greeter", None) is None:
            self.greeter = CommunityGreeter(
                config_provider=lambda: self.config)
        provider = lambda: self.config  # noqa: E731
        self.commands = CommandEngine(
            self.config.get("commands", []), config_provider=provider)
        self.moderator = Moderator(
            self.config.get("moderation", {}),
            config_provider=provider)
        self.timers = TimerEngine(
            self.config.get("timers", []), config_provider=provider)

    def reload_config(self) -> None:
        self.config = load_config()
        self.interactive.set_config(self.config)  # stav hier/fronty zostáva
        self._rebuild_engines()
        self.log("Konfigurácia načítaná znova z dashboardu.")

    def platform_enabled(self, platform: str) -> bool:
        return bool(self.config["platforms"].get(platform, {}).get("enabled"))

    def enable_platform(self, platform: str) -> bool:
        """Zapne platformu v configu (po úspešnom pripojení/registrácii).

        Bez tohto bot správy z pripojenej platformy ticho ignoroval, lebo
        predvolene sú platformy vypnuté a checkbox v kategórii 📊 Prehľad (sekcia Platformy)
        nikde v návode nebol. Vráti True, ak sa stav zmenil.
        """
        if platform not in self.config.get("platforms", {}):
            return False
        if self.platform_enabled(platform):
            return False
        self.config["platforms"][platform]["enabled"] = True
        save_config(self.config)
        self.interactive.set_config(self.config)
        self._rebuild_engines()
        self.log(f"Platforma {platform} zapnutá (kategória 📊 Prehľad, sekcia Platformy).")
        return True

    def log(self, text: str) -> None:
        line = f"{time.strftime('%H:%M:%S')} {text}"
        self.logs.append(line)
        log.info(text)

    # ------------------------------------------------------------ chat
    @staticmethod
    def _command_reply(msg: ChatMessage, reply: str) -> str:
        """Odpoveď na príkaz označí toho, kto príkaz napísal.

        Na začiatok pridá @meno (napr. „@Streamer Pridaj sa…“), aby
        bolo jasné, komu bot odpovedá. Ak odpoveď užívateľa už označuje
        (hry, giveaway…), druhé označenie nepridáva. Výsledok zároveň
        skráti na limit platformy, inak by API správu odmietlo.
        Časované správy a alerty sem nechodia, tie zostávajú bez označenia.
        """
        user = msg.user.strip().lstrip("@").strip()
        if user and user != "?":
            mention = f"@{user}"
            if not re.search(re.escape(mention) + r"(?![\w.-])",
                             reply, re.IGNORECASE):
                reply = f"{mention} {reply.lstrip()}"
        limit = CHAT_MESSAGE_LIMITS.get(msg.platform, 500)
        if len(reply) > limit:
            reply = reply[:limit - 1].rstrip() + "…"
        return reply

    def handle_message(self, msg: ChatMessage) -> None:
        # Prehľad chatu v dashboarde (Kick + Twitch, len čítanie).
        feed = getattr(self, "chat_feed", None)
        if feed is not None:
            feed.add(msg.platform, msg.user, msg.text)
        if not self.platform_enabled(msg.platform):
            # Nesmie to byť tiché: inak sa vypnutá platforma nedá odlíšiť
            # od toho, že webhook vôbec neprišiel. Loguj len príkazy,
            # aby aktívny chat nezaspamoval logy.
            if msg.text.strip().startswith("!"):
                self.log(f"[{msg.platform}] príkaz od @{msg.user} ignorovaný – "
                         f"platforma {msg.platform} je vypnutá. Zapni ju "
                         f"v dashboarde v kategórii 📊 Prehľad (sekcia Platformy) a klikni "
                         f"Uložiť nastavenia.")
            return
        self.timers.note_chat_line()
        if (self.config.get("analytics") or {}).get("enabled", True):
            try:
                analytics.record_chat_message(msg.platform, msg.user)
                text = msg.text.strip()
                if text.startswith("!"):
                    analytics.record_command(
                        msg.platform, msg.user,
                        text[1:].split()[0] if text[1:].split() else "")
            except Exception:
                pass  # analytika nesmie zhodiť chat
        result = self.moderator.check(msg)
        adapter = self.adapters[msg.platform]
        if result.action != "allow":
            self.log(f"[{msg.platform}] moderácia {result.action} @{msg.user}: {result.reason}")
            if result.action == "delete":
                if not adapter.delete_message(msg.message_id):
                    self.log(f"[{msg.platform}] zmazanie správy "
                             f"@{msg.user} sa nepodarilo (bot musí "
                             f"byť moderátor; YouTube mazanie vyžaduje "
                             f"moderátora live chatu).")
            elif result.action == "timeout":
                adapter.delete_message(msg.message_id)
                if not adapter.timeout(
                        msg.user_id,
                        int(self.config["moderation"].get(
                            "timeout_seconds", 60)), result.reason):
                    self.log(f"[{msg.platform}] timeout @{msg.user} "
                             f"sa nepodarilo (chýba ID používateľa "
                             f"alebo oprávnenie moderátora).")
            if result.warning:
                adapter.send(result.warning)
            return
        # Uvítanie nového diváka pri jeho prvej správe (raz, @menom).
        # Moderátori, majiteľ kanála a bot účet sa nevítajú.
        if getattr(self, "greeter", None) is None:
            self.greeter = CommunityGreeter(
                config_provider=lambda: self.config)
        channel = self.config["platforms"].get(
            msg.platform, {}).get("channel", "")
        welcome = self.greeter.welcome_for(
            msg, self.config.get("welcome", {}),
            exempt_users=[channel,
                          self.config.get("bot_name", "")])
        if welcome:
            if adapter.send(welcome):
                self.log(f"[{msg.platform}] uvítaný nový divák "
                         f"@{msg.user}")
            else:
                self.log(f"[{msg.platform}] uvítanie @{msg.user} sa "
                         f"nepodarilo odoslať (pozri Logy vyššie).")
        self.interactive.note_activity(msg)
        if msg.text.strip().lower().split()[:1] == ["!clip"]:
            self._handle_clip(msg)
            return
        reply = self.interactive.handle(msg) or self.commands.handle(msg)
        if reply:
            if adapter.send(self._command_reply(msg, reply)):
                self.log(f"[{msg.platform}] príkaz od @{msg.user} -> odpoveď odoslaná")
            else:
                self.log(f"[{msg.platform}] príkaz od @{msg.user} prijatý, ale "
                         f"odoslanie odpovede zlyhalo (pozri Logy / HTTP chybu "
                         f"vyššie). Skontroluj pripojenie platformy v Setup.")
        elif msg.text.strip().startswith("!"):
            self.log(f"[{msg.platform}] príkaz od @{msg.user} prijatý, ale bez "
                     f"odpovede (neznámy príkaz, cooldown alebo vypnutý príkaz "
                     f"pre túto platformu).")

    def _handle_clip(self, msg: ChatMessage) -> None:
        """!clip v samostatnom vlákne, aby API nezablokovalo chat."""
        settings = self.config.get("clips", {})

        def work():
            ok, text, url = self.clips.create(msg, settings)
            if text:
                self.adapters[msg.platform].send(
                    self._command_reply(msg, text))
                self.log(f"[{msg.platform}] !clip od @{msg.user}: "
                         f"{'ok ' + url if ok else text}")
            if ok and url and settings.get("discord_webhook") and \
                    self.config.get("notifications", {}).get(
                        "discord_webhook_enabled"):
                self._discord_notify(t(
                    "🎬 Nový klip od @{user}: {url}",
                    bot_language(self.config), user=msg.user, url=url))

        threading.Thread(target=work, name="clip", daemon=True).start()

    def _maybe_auto_clip(self, platform: str, payload: dict) -> None:
        """Automatický klip pri raide (len Twitch, predvolene vypnuté).

        Vyžaduje clips:edit a živý stream; bez nich klip nevznikne
        a dôvod sa zapíše do logu. Treba otestovať naživo.
        """
        settings = self.config.get("clips", {})
        if platform != "twitch" or not settings.get("auto_on_raid"):
            return
        viewers = 0
        for key in ("viewers", "viewer_count", "count"):
            try:
                viewers = int(payload.get(key) or 0)
            except (TypeError, ValueError):
                viewers = 0
            if viewers:
                break
        if viewers < int(settings.get("auto_min_viewers", 10) or 0):
            return
        raider = str((payload.get("from_broadcaster_user_name")
                      or payload.get("user")
                      or payload.get("username") or "raid"))
        msg = ChatMessage(platform="twitch", user=raider,
                          text="!clip", roles=["moderator"])

        def work():
            ok, text, url = self.clips.create(msg, settings)
            self.log(f"[twitch] automatický klip pri raide: "
                     f"{'ok ' + url if ok else text}")
            if ok and url:
                self.adapters["twitch"].send(text)

        threading.Thread(target=work, name="auto-clip",
                         daemon=True).start()

    # ------------------------------------------------------------ udalosti
    def handle_event(self, platform: str, event_type: str, payload: dict) -> None:
        if not self.platform_enabled(platform):
            self.log(f"[{platform}] udalosť {event_type} ignorovaná – platforma "
                     f"je vypnutá (kategória 📊 Prehľad v dashboarde).")
            return
        # Outro titulky: zaznamenaj follow/sub/gift pre záver streamu.
        outro = getattr(self, "outro", None)
        if outro is None:
            outro = self.outro = OutroManager()
        outro.record(platform, event_type, payload)
        # Windows notifikácia + analytika (follow/sub/raid).
        # Duplicitná udalosť sa nepočíta dvakrát.
        notifier = getattr(self, "desktop_notifications", None)
        if notifier is None:
            notifier = self.desktop_notifications = DesktopNotifier(
                on_log=self.log)
        try:
            event_info = notifier.handle_event(
                platform, event_type, payload, self.config)
        except Exception as exc:
            self.log(f"[notifikácia] spracovanie udalosti zlyhalo: {exc}")
            event_info = {"kind": None, "duplicate": False}
        if event_info.get("kind") and not event_info.get("duplicate") \
                and (self.config.get("analytics") or {}).get(
                    "enabled", True):
            try:
                analytics.record_event(
                    event_info["kind"], platform=platform,
                    user=event_info.get("user", ""))
            except Exception:
                pass  # analytika nesmie zhodiť udalosti
        notes = self.config.get("notifications", {})
        # Raid: poďakovanie + shoutout s odkazom na kanál raidera
        # priamo do chatu platformy, odkiaľ raid prišiel (Twitch
        # EventSub channel.raid; Kick raid webhook oficiálne nemá).
        if getattr(self, "greeter", None) is None:
            self.greeter = CommunityGreeter(
                config_provider=lambda: self.config)
        raid_text = self.greeter.raid_shoutout(
            platform, event_type, payload,
            self.config.get("raid_shoutout", {}))
        if raid_text:
            self.log(f"[{platform}] {raid_text}")
            if self.adapters[platform].send(raid_text):
                self.log(f"[{platform}] raid shoutout odoslaný")
            else:
                self.log(f"[{platform}] raid shoutout sa nepodarilo "
                         f"odoslať (pozri Logy vyššie).")
            if notes.get("discord_webhook_enabled"):
                self._discord_notify(f"🚨 **{platform}** – {raid_text}")
            self._maybe_auto_clip(platform, payload)
            return
        # Shoutout pri followe s odkazom (Twitch EventSub, Kick
        # webhook). Keď sa pošle, duplicitné poďakovanie nižšie
        # sa pre Kick preskočí.
        follow_text = self.greeter.follow_shoutout(
            platform, event_type, payload,
            self.config.get("shoutout", {}))
        if follow_text:
            self.log(f"[{platform}] {follow_text}")
            if self.adapters[platform].send(follow_text):
                self.log(f"[{platform}] follow shoutout odoslaný")
            else:
                self.log(f"[{platform}] follow shoutout sa "
                         f"nepodarilo odoslať (pozri Logy vyššie).")
            if notes.get("discord_webhook_enabled"):
                self._discord_notify(f"💜 **{platform}** – {follow_text}")
            return
        user = (payload.get("follower", {}) or payload.get("subscriber", {})
                or payload.get("gifter", {}) or {}).get("username", "?")
        template = ""
        target = ""
        if "follow" in event_type:
            template = notes.get("kick_follow", "")
        elif "gift" in event_type:
            template = notes.get("kick_gift", "")
            target = (payload.get("giftees") or [{}])[0].get("username", "?")
        elif "subscription" in event_type or "subscribe" in event_type:
            template = notes.get("kick_sub", "")
        # Preklad pred dosadením {user}/{target}: nezmenená
        # predvolená notifikácia sa preloží, vlastná ostane.
        lang = bot_language(self.config)
        if template:
            text = (translate_message(template, lang)
                    .replace("{target}", target)
                    .replace("{user}", user))
        else:
            text = t("Udalosť {event_type}: @{user}", lang,
                     event_type=event_type, user=user)
        self.log(f"[{platform}] {text}")
        if platform in ("kick", "youtube"):
            self.adapters[platform].send(text)
        if notes.get("discord_webhook_enabled"):
            self._discord_notify(f"🔴 **{platform}** – {text}")

    def _youtube_notify(self, title: str, body: str) -> None:
        """Windows notifikácia z YouTube modulu (ak sú zapnuté)."""
        self.log(f"[youtube-modul] {title}: {body}")
        settings = self.config.get("desktop_notifications") or {}
        if settings.get("enabled", True) is False:
            return
        notifier = getattr(self, "desktop_notifications", None)
        if notifier is not None:
            notifier.notify_async("youtube", title, body)

    def _discord_notify(self, text: str) -> None:
        url = env("DISCORD_WEBHOOK_URL")
        if url:
            request_json("POST", url, body={"content": text})

    def announce(self, text: str) -> None:
        """Oznámenie do chatu všetkých zapnutých platforiem."""
        for platform, adapter in self.adapters.items():
            if self.config["platforms"].get(platform, {}).get("enabled"):
                adapter.send(text)
        self.log(text)

    # ------------------------------------------------------------ widgety
    def set_widget_settings(self, widget_id: str, autostart: bool,
                            path: str) -> tuple[bool, str]:
        """Uloží nastavenia widgetu z dashboardu (kategória 🧩 Widgety).

        Zapnutie autostartu widget rovno spustí, aby nebolo treba
        reštartovať bota. Vypnutie bežiaci widget nezastaví – na to je
        tlačidlo Zastaviť.
        """
        if widget_id not in self.widgets.definitions:
            return False, "Neznámy widget."
        widgets = self.config.setdefault("widgets", {})
        previous = widgets.get(widget_id, {})
        widgets[widget_id] = {"autostart": bool(autostart),
                              "path": str(path or "").strip()}
        save_config(self.config)
        name = self.widgets.definitions[widget_id]["name"]
        if autostart and not previous.get("autostart"):
            return self.widgets.start(widget_id)
        if autostart:
            # Cesta sa mohla zmeniť – ak widget nebeží, skús ho spustiť.
            if self.widgets.status()[widget_id]["state"] in ("stopped",
                                                             "not_found"):
                return self.widgets.start(widget_id)
            return True, f"{name}: nastavenia uložené, widget beží."
        return True, (f"{name}: autostart vypnutý. Bežiaci widget zostáva "
                      f"bežať, zastavíš ho tlačidlom Zastaviť.")

    # ------------------------------------------------------------ tunel
    def tunnel_autostart(self) -> bool:
        return bool(self.config.get("tunnel", {}).get("autostart", True))

    def set_tunnel_settings(self, autostart: bool) -> tuple[bool, str]:
        """Uloží prepínač automatického tunela (kategória 🔌 Setup).

        Zapnutie tunel rovno spustí (na pozadí, štart ngroku chvíľu
        trvá). Vypnutie bežiaci tunel nezastaví – len sa po páde/
        reštarte bota už sám nespustí.
        """
        self.config.setdefault("tunnel", {})["autostart"] = bool(autostart)
        save_config(self.config)
        if autostart:
            if self.tunnel.status()["running"]:
                return True, "Tunel beží, po štarte bota sa spustí sám."
            threading.Thread(target=self._start_tunnel_now,
                             name="tunnel-autostart", daemon=True).start()
            return True, ("Automatické spúšťanie tunela zapnuté – tunel "
                          "sa spúšťa (ak je v Setupe ngrok doména "
                          "+ authtoken).")
        return True, ("Automatické spúšťanie tunela vypnuté. Bežiaci "
                      "tunel zostáva bežať do vypnutia bota.")

    def _start_tunnel_now(self) -> None:
        if env("NGROK_STATIC_DOMAIN") and env("NGROK_AUTHTOKEN"):
            ok, message = self.tunnel.start()
            self.log(message)

    # ------------------------------------------------------------ beh
    def start(self) -> None:
        # Adaptéry bežia vždy; bez tokenov čakajú na pripojenie v Setup
        # obrazovke a po vyplnení sa chytia samy, bez reštartu aplikácie.
        for name in ("twitch", "youtube"):
            thread = threading.Thread(target=self.adapters[name].run_forever,
                                      name=name, daemon=True)
            thread.start()
            self._threads.append(thread)
        threading.Thread(target=self._timer_loop, name="timers", daemon=True).start()
        # Discord modul: bez tokenu/zapnutia len čaká, nič neposiela.
        threading.Thread(target=self.discord.run_forever,
                         name="discord-module", daemon=True).start()
        # YouTube modul: bez zapnutia/tokenu len čaká, nič nevolá.
        threading.Thread(target=self.youtube_module.run_forever,
                         args=(self._stop,), name="youtube-module",
                         daemon=True).start()
        threading.Thread(target=token_watcher, args=(self._stop,),
                         name="token-refresh", daemon=True).start()
        # Widgety (Spotify) so zapnutým autostartom štartujú s botom
        # (v server režime je WidgetManager vypnutý, toto nič nespraví).
        threading.Thread(target=self.widgets.start_autostart,
                         name="widgets-autostart", daemon=True).start()
        # Tunel sa spustí sám a po páde znova, bez klikania
        # v dashboarde (desktop aj server režim; vypnúť sa dá
        # prepínačom v kategórii 🔌 Setup).
        threading.Thread(target=self._tunnel_supervisor,
                         name="tunnel-supervisor", daemon=True).start()
        self.log("N1GHT Bot beží. Pripojenie platforiem: kategória 🔌 Setup v aplikácii.")

    def _tunnel_supervisor(self) -> None:
        """Stráži tunel; bez nastavenia/autostartu len čaká.

        Tunel sa spustí, len čo je v Setupe vyplnená ngrok doména
        s authtokenom a prepínač automatického spúšťania je zapnutý.
        Po páde procesu ho skúsi znova s rastúcou pauzou. Ručne
        spustený tunel (tlačidlo v Setupe) necháva na pokoji.
        """
        delay = 5
        announced_waiting = False
        while not self._stop.is_set():
            status = self.tunnel.status()
            if status["running"]:
                delay = 5
                announced_waiting = False
                self._stop.wait(15)
                continue
            if not self.tunnel_autostart():
                announced_waiting = False
                self._stop.wait(5)
                continue
            # Automaticky len pevná ngrok adresa; cloudflared quick
            # tunnel má po reštarte inú URL, ten sa spúšťa ručne.
            configured = bool(env("NGROK_STATIC_DOMAIN")
                              and env("NGROK_AUTHTOKEN"))
            if not configured:
                if not announced_waiting:
                    self.log("Tunel sa sám nespustí – v kategórii "
                             "🔌 Setup chýba ngrok doména alebo "
                             "authtoken. Po vyplnení sa spustí sám.")
                    announced_waiting = True
                self._stop.wait(20)
                continue
            ok, message = self.tunnel.start()
            self.log(message)
            if ok:
                delay = 5
            else:
                self._stop.wait(delay)
                delay = min(delay * 2, 300)

    def shutdown(self) -> None:
        """Ukončenie bota – widgety a tunel skončia spolu s ním."""
        self._stop.set()
        self.discord.stop()
        self.widgets.stop_all()
        self.tunnel.stop()

    def _timer_loop(self) -> None:
        while not self._stop.is_set():
            for platform, adapter in self.adapters.items():
                if not self.config["platforms"].get(platform, {}).get("enabled"):
                    continue
                for message in self.timers.due(platform):
                    adapter.send(message)
                    self.log(f"[{platform}] časovaná správa odoslaná")
            awarded = self.interactive.poll_loyalty()
            if awarded:
                self.log(f"Loyalty: body pripísané {awarded} "
                         f"aktívnym divákom.")
            try:
                self.discord.check_live()
            except Exception as exc:  # live kontrola nesmie zhodiť slučku
                self.log(f"[discord] live kontrola zlyhala: {exc}")
            for message in self.interactive.giveaway.poll_announcements():
                self.announce(message)
            # Minihry: vypršané duely/kvízy a žrebovanie lotérie.
            for platform, message in \
                    self.interactive.poll_announcements():
                if self.config["platforms"].get(platform, {}).get("enabled"):
                    self.adapters[platform].send(message)
                    self.log(f"[{platform}] {message}")
            self._poll_scheduler()
            self._backup_ticks += 1
            if self._backup_ticks % 360 == 1:
                self._maybe_auto_backup()
            self._analytics_ticks += 1
            if self._analytics_ticks % 360 == 1:
                self._analytics_snapshot()
            self._stop.wait(10)

    def _maybe_auto_backup(self) -> None:
        """Týždenná automatická záloha do priečinka backups."""
        try:
            if not backup.auto_backup_due(self.config):
                return
            report = backup.run_auto_backup(config=self.config)
        except Exception as exc:
            self.log(f"Automatická záloha zlyhala: {exc}")
            return
        if report.get("created"):
            settings = self.config.setdefault("backup", {})
            if isinstance(settings, dict):
                settings["last_auto_backup"] = report["created_at"]
            try:
                save_config(self.config)
            except OSError:
                pass
            removed = report.get("removed") or []
            self.log(
                f"Automatická záloha uložená: backups/{report['file']}"
                + (f" (rotácia zmazala {len(removed)} starých)"
                   if removed else ""))

    def _analytics_snapshot(self) -> None:
        """Hodinový snapshot followerov pre analytiku (ak je známy)."""
        if not (self.config.get("analytics") or {}).get(
                "enabled", True):
            return
        try:
            state = self.follower_goal.state()
            current = state.get("current")
            platform = (self.config.get("follower_goal") or {}).get(
                "platform", "twitch")
            if isinstance(current, (int, float)) and current:
                analytics.record_followers(platform, int(current))
        except Exception:
            pass

    def _poll_scheduler(self) -> None:
        """Oznámenia plánovača streamov do chatu a Discord modulu."""
        settings = self.config.get("scheduler") or {}
        if not settings.get("enabled", True):
            return
        try:
            due = scheduler.due_announcements()
        except Exception as exc:
            self.log(f"[planovac] kontrola zlyhala: {exc}")
            return
        for item in due:
            message = item.get("message") or ""
            if settings.get("chat_enabled", True) and message:
                self.announce(message)
            if settings.get("discord_enabled", True) and message:
                try:
                    channel_id = (self.config.get("discord") or {}).get(
                        "live_channel_id", "")
                    if channel_id and (self.config.get("discord")
                                       or {}).get("enabled"):
                        self.discord.send_message(channel_id,
                                                  content=message)
                except Exception as exc:
                    self.log(f"[planovac] Discord oznámenie "
                             f"zlyhalo: {exc}")
            scheduler.mark_sent(item["stream_id"],
                                item["offset_minutes"])
            self.log(f"[planovac] oznámenie odoslané: {message}")

    def status(self) -> dict:
        return {
            "platforms": {
                name: {"enabled": bool(self.config["platforms"].get(name, {}).get("enabled")),
                       "channel": self.config["platforms"].get(name, {}).get("channel", ""),
                       "adapter": adapter.status}
                for name, adapter in self.adapters.items()
            },
            "interactive": self.interactive.status(),
            "discord": self.discord.status(),
            "youtube_module": self.youtube_module.status(),
            "follower_goal": self.follower_goal.state(),
            "outro": self.outro.status(),
            "widgets": self.widgets.status(),
            "tunnel_autostart": self.tunnel_autostart(),
            "logs": translate_logs(list(self.logs)[-50:],
                                   ui_language(self.config)),
        }
