"""N1GHT Bot – desktopová aplikácia aj nonstop server režim.

Desktop: N1GHT-Bot.exe je plnohodnotná Windows aplikácia – dashboard
sa otvorí v jej vlastnom okne (nie v prehliadači), v kategórii
🔌 Setup vyplníš ID a klikneš Pripojiť. Po štarte appka skontroluje
GitHub Releases a ak je novšia verzia, v okne vyskočí banner
„Dostupná aktualizácia“ s tlačidlom Aktualizovať. Autostart po
prihlásení do Windows sa zapína v Setupe (--no-browser = štart
bez okna, bot beží na pozadí). Zavretie okna appku vypne.
Dashboard beží aj na http://127.0.0.1:8765 pre OBS widgety a
mobilné ovládanie cez tunel. Logy idú do dashboardu (kategória
📋 Logy) aj do súboru logs/n1ght-bot.log.

Server režim (nonstop prevádzka na VM/VPS): python main.py --server
Dashboard vyžaduje heslo (prvé nastavenie cez jednorazový setup kód)
a widgety sa nespúšťajú. Tunel sa v oboch režimoch spúšťa sám, ak je
v Setupe ngrok doména + authtoken. Návod: NAVOD-SERVER.md.
"""
import logging
import os
import socket
import sys
import threading
import webbrowser
from logging.handlers import RotatingFileHandler


def _setup_logging() -> None:
    """Logy do súboru (logs/n1ght-bot.log) + konzola, ak existuje.

    Pri spustení cez pythonw / windowed .exe konzola nie je a
    sys.stdout/stderr môžu byť None – print() by vtedy padol, preto
    ich presmerujeme do prázdna a všetko dôležité ide cez logging
    do súboru a do dashboardu.
    """
    from n1ght_stream_bot.config import app_dir
    handlers: list[logging.Handler] = []
    try:
        log_dir = app_dir() / "logs"
        log_dir.mkdir(exist_ok=True)
        handlers.append(RotatingFileHandler(
            log_dir / "n1ght-bot.log", maxBytes=1_000_000, backupCount=3,
            encoding="utf-8"))
    except OSError:
        pass  # priečinok len na čítanie – logy zostanú v dashboarde
    if sys.stderr is not None:
        handlers.append(logging.StreamHandler())
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s",
                        handlers=handlers or [logging.NullHandler()])
    if sys.stdout is None:
        sys.stdout = open(os.devnull, "w", encoding="utf-8")
    if sys.stderr is None:
        sys.stderr = open(os.devnull, "w", encoding="utf-8")


def _already_running(port: int) -> bool:
    """True, ak na porte dashboardu už niečo počúva (bežiaci bot)."""
    with socket.socket() as sock:
        sock.settimeout(0.5)
        return sock.connect_ex(("127.0.0.1", port)) == 0


def main() -> None:
    if "--smoke-test" in sys.argv or "--version" in sys.argv:
        # Len overenie, ze exe nastartuje (PyInstaller bootloader
        # rozbali a nacita python DLL) - aktualizator takto testuje
        # stiahnutu novu verziu este pred vymenou starej. Ziadne
        # okno, server ani zapisy na disk.
        from n1ght_stream_bot import __version__
        print(f"N1GHT Bot {__version__} smoke OK")
        return
    if "--server" in sys.argv:
        os.environ["N1GHT_SERVER_MODE"] = "1"
    _setup_logging()
    log = logging.getLogger("n1ght-stream-bot")

    def _log_uncaught(exc_type, exc, tb):
        log.critical("Neošetrená chyba, appka končí.",
                     exc_info=(exc_type, exc, tb))
    sys.excepthook = _log_uncaught
    threading.excepthook = lambda args: log.critical(
        "Neošetrená chyba vo vlákne %s.",
        args.thread.name if args.thread else "?",
        exc_info=(args.exc_type, args.exc_value, args.exc_traceback))
    from n1ght_stream_bot import (__version__, auth, desktop,
                                  installer, secrets_store, updater)
    if installer.should_offer_install(sys.argv):
        if installer.ask_and_install(__version__):
            return
    from n1ght_stream_bot.config import (app_dir, ensure_app_folders,
                                         server_mode)
    ensure_app_folders()
    if "--window" in sys.argv:
        # Dcérsky proces len s oknom; server a bot bežia
        # v rodičovskom procese, pád okna ich nezabije.
        idx = sys.argv.index("--window")
        url = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else \
            "http://127.0.0.1:8765"
        ok, intentional = desktop.open_window_ex(
            url, minimize_to_tray="--no-tray" not in sys.argv)
        log.info("Proces okna končí (ok=%s, úmyselné=%s).",
                 ok, intentional)
        sys.exit(desktop.WINDOW_EXIT_QUIT if intentional
                 else desktop.WINDOW_EXIT_FAILED)
    if not server_mode():
        # Autostart po prihlásení: prepíš Run kľúč na aktuálnu
        # cestu exe, ak appku používateľ presunul/aktualizoval.
        desktop.heal_autostart()
        # Ikona na ploche, v Štarte a v pripnutom taskbare:
        # zástupcovia sú samostatné .lnk a po prepísaní exe
        # držia starú ikonu z Windows cache. Obnov ich na
        # verziovanú ICO vedľa exe (na pozadí, štart nečaká).
        threading.Thread(
            target=installer.refresh_shortcut_icons,
            args=(__version__,), name="n1ght-shortcut-icons",
            daemon=True).start()
    secrets_store.load_into_environ()
    from n1ght_stream_bot.bot import N1ghtStreamBot
    from n1ght_stream_bot.dashboard import serve, serve_in_thread

    port = int(os.environ.get("N1GHT_DASHBOARD_PORT", "8765"))
    if _already_running(port):
        # Druhé spustenie (napr. dvojklik počas autostartu) nesmie
        # vytvoriť druhého bota – len otvor dashboard bežiaceho.
        log.info("N1GHT Bot už beží na porte %s, druhú kópiu "
                 "nespúšťam.", port)
        if "--no-browser" not in sys.argv and not server_mode():
            if "--browser" in sys.argv or not desktop.open_window(
                    f"http://127.0.0.1:{port}",
                    minimize_to_tray=False,
                    start_tray_icon=False):
                webbrowser.open(f"http://127.0.0.1:{port}")
        return

    pid_path = app_dir() / "n1ght-bot.pid"
    try:
        pid_path.write_text(str(os.getpid()), encoding="utf-8")
    except OSError:
        pid_path = None  # stop-windows.bat si poradí aj cez API
    bot = N1ghtStreamBot()
    bot.log(f"N1GHT Bot verzia {__version__} štartuje.")
    bot.start()
    if not server_mode():
        updater.start_background_checks()
    if server_mode():
        code = auth.ensure_setup_code()
        if code:
            # Kód patrí len Ladislavovi (odovzdá ho Jozif), nie do logov
            # zdieľaných inde – tu je v konzole služby a v súbore vedľa .env.
            print(f"Dashboard ešte nemá heslo. Jednorazový setup kód: "
                  f"{code} (súbor dashboard-setup-code.txt vedľa .env)")
            bot.log("Dashboard čaká na vytvorenie hesla cez setup kód.")
    try:
        if server_mode():
            serve(bot, port=port)
        elif "--no-browser" in sys.argv or "--browser" in sys.argv:
            # Štart po prihlásení / v prehliadači: appka musí byť
            # viditeľná pri hodinách a ukončiteľná z tray, inak
            # vyzerá, že sa po zapnutí PC vôbec nespustila.
            server = serve_in_thread(bot, port=port)

            def _tray_open():
                webbrowser.open(f"http://127.0.0.1:{port}")

            def _tray_quit():
                log.info("Ukončenie z tray ikony.")
                desktop.stop_tray()
                threading.Thread(target=server.shutdown,
                                 daemon=True).start()

            if desktop.start_tray(_tray_open, _tray_quit):
                log.info("Appka beží na pozadí, ikona pri "
                         "hodinách (klik = dashboard, pravý "
                         "klik = Ukončiť).")
            if "--browser" in sys.argv:
                threading.Timer(1.0, _tray_open).start()
            try:
                # Čakaj, kým dashboard počúva; ukončenie z tray
                # aj tlačidlom v appke server vypne a proces
                # skončí sám (žiadny Správca úloh).
                for _ in range(50):
                    if _already_running(port):
                        break
                    threading.Event().wait(0.1)
                while _already_running(port):
                    threading.Event().wait(0.5)
            except KeyboardInterrupt:
                pass
            finally:
                desktop.stop_tray()
                try:
                    server.shutdown()
                except Exception:
                    pass
                server.server_close()
        else:
            # Plnohodnotná appka: dashboard vo vlákne, natívne okno
            # v hlavnom vlákne. X okno minimalizuje do tray (bot
            # beží na pozadí), ak je to zapnuté v nastaveniach.
            from n1ght_stream_bot.config import load_config
            app_cfg = load_config().get("app") or {}
            server = serve_in_thread(bot, port=port)
            # Počkaj, kým dashboard reálne počúva, nech okno
            # neotvára ešte nenabehnutý server.
            for _ in range(50):
                if _already_running(port):
                    break
                threading.Event().wait(0.1)
            else:
                log.error("Dashboard na porte %s nenabehol.", port)
            outcome = desktop.run_window_process(
                f"http://127.0.0.1:{port}",
                minimize_to_tray=app_cfg.get(
                    "minimize_to_tray", True) is not False)
            if outcome == "failed":
                log.info("Dashboard beží v prehliadači na "
                         "http://127.0.0.1:%s, bot zostáva bežať.",
                         port)
                # Aj bez natívneho okna musí byť ikona pri
                # hodinách s menu N1GHT Bot / Vypnúť.
                desktop.start_tray(
                    lambda: webbrowser.open(
                        f"http://127.0.0.1:{port}"),
                    lambda: threading.Thread(
                        target=server.shutdown,
                        daemon=True).start())
                webbrowser.open(f"http://127.0.0.1:{port}")
                try:
                    server.serve_forever()
                finally:
                    desktop.stop_tray()
            else:
                log.info("Okno appky zavreté, vypínam bota.")
                server.shutdown()
    finally:
        bot.shutdown()  # widgety (Spotify) a tunel skončia s botom
        if pid_path is not None:
            try:
                if pid_path.read_text(encoding="utf-8").strip() == \
                        str(os.getpid()):
                    pid_path.unlink(missing_ok=True)
            except OSError:
                pass


if __name__ == "__main__":
    main()
