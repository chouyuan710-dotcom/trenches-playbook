#!/usr/bin/env bash
# Smart-money flow scan, both chains, one report. Runs every 12 hours. Usage:
#   ./run.sh            scan Solana and BSC since the last run ended (or the last HOURS=12 hours if there
#                       is no run in the last 36h), then the SM wallets' last 7 days; aggregate, screen,
#                       check SM positions, write reports/STAMP.md (STAMP = Beijing YYYY-MM-DD-HHMM)
#   ./run.sh report     re-render the latest run's report and its PDF (e.g. after writing work/STAMP/notes.md)
# A run takes about 2.5 hours on GMGN's free plan. If it is interrupted, run it again: it resumes.
set -euo pipefail
cd "$(dirname "$0")"
command -v gmgn-cli >/dev/null || npm install -g gmgn-cli@1.7.4 >/dev/null
# In cloud sessions the network proxy injects the real key; this placeholder is replaced on the wire.
export GMGN_API_KEY="${GMGN_API_KEY:-gmgn_placeholder_injected_by_proxy}"

latest() { ls -d work/20??-??-??-???? 2>/dev/null | sort | tail -1 || true; }
if [ "${1:-}" = "report" ]; then
  WORK=$(latest); python3 created.py "$WORK"; python3 report.py "$WORK" "$(basename "$WORK")"; python3 pdf.py "$(basename "$WORK")"; exit 0
fi

# resume an unfinished run (no report yet), else start a new one
WORK=$(latest)
if [ -n "$WORK" ] && [ ! -f "reports/$(basename "$WORK").md" ]; then
  read -r CUTOFF END < "$WORK/window"
else
  END=$(date +%s)
  PREV=$(python3 -c '
import glob, json
ends = [json.load(open(p)).get("now", 0) for p in glob.glob("data/20*.json")]
print(max(ends or [0]))')
  if [ $((END - PREV)) -le $((36 * 3600)) ]; then CUTOFF=$PREV; else CUTOFF=$((END - ${HOURS:-12} * 3600)); fi
  WORK="work/$(TZ=Asia/Shanghai date -d "@$END" +%F-%H%M)"
  mkdir -p "$WORK"; echo "$CUTOFF $END" > "$WORK/window"
fi
STAMP=$(basename "$WORK")
echo "run $STAMP: $(date -u -d "@$CUTOFF" +%FT%TZ) -> $(date -u -d "@$END" +%FT%TZ)"

# what the "in the trenches" guests traded and wrote (about 10 minutes); first, so it never meets the X diary; it cannot stop the run
python3 fomo.py "$WORK" || echo "fomo guests step failed; the report comes without that section"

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
python3 created.py "$WORK" > /dev/null   # creation time of every coin in the report (cached in data/created.json)
python3 report.py "$WORK" "$STAMP"
python3 pdf.py "$STAMP" > /dev/null   # phone-friendly copy: reports/pdf/STAMP.pdf
echo "FINISHED $STAMP"
