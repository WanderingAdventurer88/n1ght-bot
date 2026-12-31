#!/usr/bin/env bash
# N1GHT stream bot – nonstop server režim (VM/VPS).
# Dashboard vyžaduje heslo, widgety sa nespúšťajú, tunel sa stráži sám.
# Proxy pre egress (HTTPS_PROXY) berie z prostredia volajúceho procesu –
# na Muse VM ju dodáva watchdog cron, rovnako ako pri Discord bote.
set -euo pipefail
cd "$(dirname "$0")"
export N1GHT_SERVER_MODE=1
mkdir -p logs
exec python3 main.py --server >> logs/stream-bot.log 2>&1
