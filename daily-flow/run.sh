#!/usr/bin/env bash
# Daily smart-money flow scan. Usage:
#   ./run.sh            scan the last 20h (HOURS=24 ./run.sh for 24h), then the SM wallets' last 7 days,
#                       aggregate, screen, check SM positions, write reports/DATE.md
#   ./run.sh report     re-render today's report (e.g. after adding work/DATE/notes.md)
#   CHAIN=bsc ./run.sh  the same for the BSC wallets in smart-money/evm.csv (reports/DATE-bsc.md)
set -euo pipefail
cd "$(dirname "$0")"
command -v gmgn-cli >/dev/null || npm install -g gmgn-cli@1.7.4 >/dev/null
# In cloud sessions the network proxy injects the real key; this placeholder is replaced on the wire.
export GMGN_API_KEY="${GMGN_API_KEY:-gmgn_placeholder_injected_by_proxy}"

CHAIN="${CHAIN:-sol}"; SFX=""; [ "$CHAIN" = sol ] || SFX="-$CHAIN"
if [ "${1:-}" = "report" ]; then
  WORK=$(ls -d work/20*-??$SFX | grep -E "/[0-9-]{10}$SFX\$" | sort | tail -1); DATE=$(basename "$WORK" | cut -c1-10)
  python3 report.py "$WORK" "$DATE" "$CHAIN"; exit 0
fi

END=$(date +%s); CUTOFF=$((END - ${HOURS:-20} * 3600))
DATE=$(TZ=Asia/Shanghai date -d "@$END" +%F)
WORK="work/$DATE$SFX"
if [ -f "$WORK/window" ]; then read -r CUTOFF END < "$WORK/window"; else mkdir -p "$WORK"; echo "$CUTOFF $END" > "$WORK/window"; fi

python3 scan.py "$WORK" "$CUTOFF" "$CHAIN" >> "$WORK/scan.log" 2>> "$WORK/scan.err"
# one scan at a time: running two at once gets the API key rate-limit banned
python3 scan.py "$WORK" "$((END - 7 * 86400))" "$CHAIN" SM >> "$WORK/scan-sm.log" 2>> "$WORK/scan-sm.err"
python3 aggregate.py "$WORK" "$CUTOFF" "$END" "$CHAIN"
python3 screen.py "$WORK" "$CHAIN"
python3 sm.py "$WORK" "$CHAIN"
python3 report.py "$WORK" "$DATE" "$CHAIN"
