#!/usr/bin/env bash
# Watchdog pre N1GHT stream bota v server režime – vzor Discord bot:
# Muse cron ho volá každých 15 minút; ak bot beží, nerobí nič a nič
# nehlási, ak nebeží, spustí ho s aktuálnou egress proxy z prostredia.
set -uo pipefail
cd "$(dirname "$0")"
PORT="${N1GHT_DASHBOARD_PORT:-8765}"

if pgrep -f "main.py --server" >/dev/null 2>&1; then
    # Proces žije; over ešte, či dashboard odpovedá.
    if python3 - "$PORT" <<'EOF'
import sys, urllib.request
try:
    urllib.request.urlopen(f"http://127.0.0.1:{sys.argv[1]}/login",
                           timeout=5)
except Exception:
    sys.exit(1)
EOF
    then
        exit 0
    fi
    echo "N1GHT stream bot proces beží, ale dashboard neodpovedá – reštartujem."
    pkill -f "main.py --server" || true
    sleep 3
fi

echo "N1GHT stream bot nebeží – spúšťam (server režim, port $PORT)."
nohup ./run-server.sh >/dev/null 2>&1 &
sleep 5
if pgrep -f "main.py --server" >/dev/null 2>&1; then
    echo "N1GHT stream bot spustený."
else
    echo "N1GHT stream bot sa nepodarilo spustiť – pozri logs/stream-bot.log."
    exit 1
fi
