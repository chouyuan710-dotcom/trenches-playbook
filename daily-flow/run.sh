#!/usr/bin/env bash
# Smart-money flow scan, both chains, one report. Runs every 12 hours and always covers the last 24 hours.
# The report has 100 coins at most, picked by the owner's rules in coins.choose(); all others stand on a second page. Usage:
#   ./run.sh            scan Solana and BSC for the last 24 hours, then the SM wallets' last 7 days; aggregate, screen, check
#                       SM positions, price every coin, write reports/STAMP.md and STAMP-all.md (STAMP = Beijing YYYY-MM-DD-HHMM)
#   ./run.sh report     re-render the latest run's report (e.g. after writing work/STAMP/notes.md or data/about.json)
# A run takes about 90 minutes on GMGN's free plan. If it is interrupted, run it again: it resumes.
# Right before the report is written, both forms look whether money has left Adam Back's Bitcoin address (../diary/adam_fees.py, no GMGN call).
set -euo pipefail
cd "$(dirname "$0")"
command -v gmgn-cli >/dev/null || npm install -g gmgn-cli@1.7.4 >/dev/null
python3 -c "import PIL" 2>/dev/null || python3 -m pip install -q pillow   # for pics.py
# In cloud sessions the network proxy injects the real key; this placeholder is replaced on the wire.
export GMGN_API_KEY="${GMGN_API_KEY:-gmgn_placeholder_injected_by_proxy}"

address() { timeout 300 python3 ../diary/adam_fees.py || echo "ADAM BACK'S ADDRESS NOT CHECKED, the report shows the time of the last check"; }
latest() { ls -d work/20??-??-??-???? 2>/dev/null | sort | tail -1 || true; }
if [ "${1:-}" = "report" ]; then
  WORK=$(latest); address; python3 created.py "$WORK"; python3 report.py "$WORK" "$(basename "$WORK")"; exit 0
fi

# resume an unfinished run (no report yet), else start a new one
WORK=$(latest)
if [ -n "$WORK" ] && [ ! -f "reports/$(basename "$WORK").md" ]; then
  read -r CUTOFF END < "$WORK/window"
else
  END=$(date +%s)
  CUTOFF=$((END - 24 * 3600))
  WORK="work/$(TZ=Asia/Shanghai date -d "@$END" +%F-%H%M)"
  mkdir -p "$WORK"; echo "$CUTOFF $END" > "$WORK/window"
fi
STAMP=$(basename "$WORK")
echo "run $STAMP: $(date -u -d "@$CUTOFF" +%FT%TZ) -> $(date -u -d "@$END" +%FT%TZ)"

# one scan at a time: running two at once gets the API key rate-limit banned
for CHAIN in sol bsc; do
  mkdir -p "$WORK/$CHAIN"; cp "$WORK/window" "$WORK/$CHAIN/window"
  python3 scan.py "$WORK/$CHAIN" "$CUTOFF" "$CHAIN" >> "$WORK/$CHAIN/scan.log" 2>> "$WORK/$CHAIN/scan.err"
  echo "scanned $CHAIN"
done
for CHAIN in sol bsc; do
  python3 scan.py "$WORK/$CHAIN" "$((END - 7 * 86400))" "$CHAIN" SM >> "$WORK/$CHAIN/scan-sm.log" 2>> "$WORK/$CHAIN/scan-sm.err"
  echo "scanned SM $CHAIN"
done
for CHAIN in sol bsc; do
  python3 aggregate.py "$WORK/$CHAIN" "$CUTOFF" "$END" "$CHAIN" > /dev/null
  python3 screen.py "$WORK/$CHAIN" "$CHAIN" > "$WORK/$CHAIN/screen.log"
  python3 sm.py "$WORK/$CHAIN" "$CHAIN" > "$WORK/$CHAIN/sm.log"
  echo "checked $CHAIN"
done
python3 prices.py "$WORK" > "$WORK/prices.log"   # market cap, age and links of every coin (DexScreener, then GMGN)
python3 created.py "$WORK" > /dev/null           # creation time of every coin whose pool may be younger (cached in data/created.json)
address
python3 report.py "$WORK" "$STAMP"
echo "FINISHED $STAMP"
