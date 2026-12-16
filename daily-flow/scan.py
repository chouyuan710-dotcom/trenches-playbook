#!/usr/bin/env python3
"""Pull every followed wallet's buys/sells since CUTOFF via gmgn-cli. Resumable.

usage: scan.py WORKDIR CUTOFF_UNIX [CHAIN] [GROUP]     CHAIN: sol (default) or bsc
writes WORKDIR/activity.jsonl (one trade row per line) and WORKDIR/done.jsonl (one line per wallet).
With GROUP (e.g. SM) only that group is scanned, into activity-sm.jsonl and done-sm.jsonl.
"""
import json, os, re, subprocess, sys, time
from common import load_wallets

WORK, CUTOFF = sys.argv[1], int(sys.argv[2])
CHAIN = sys.argv[3] if len(sys.argv) > 3 else "sol"
GROUP = sys.argv[4] if len(sys.argv) > 4 else None
TAG = "-" + GROUP.lower() if GROUP else ""
OUT, DONE = os.path.join(WORK, f"activity{TAG}.jsonl"), os.path.join(WORK, f"done{TAG}.jsonl")
MAX_PAGES = 60          # 60 pages x 20 rows; very active wallets get capped
MIN_INTERVAL = [1.3]    # seconds between calls; adapts to the free plan's rate limit
env = dict(os.environ, GMGN_RATE_LIMIT_AUTO_RETRY_MAX_WAIT_MS="90000")
last = [0.0]


def call(wallet, cursor):
    wait = MIN_INTERVAL[0] - (time.time() - last[0])
    if wait > 0:
        time.sleep(wait)
    cmd = ["gmgn-cli", "portfolio", "activity", "--chain", CHAIN, "--wallet", wallet,
           "--type", "buy", "sell", "--limit", "100", "--raw"]
    if cursor:
        cmd += ["--cursor", cursor]
    for attempt in range(8):
        last[0] = time.time()
        p = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=150)
        if p.returncode == 0:
            try:
                r = json.loads(p.stdout)
                MIN_INTERVAL[0] = max(1.3, MIN_INTERVAL[0] * 0.95)
                return r
            except json.JSONDecodeError:
                pass
        err = (p.stderr or "")[-400:]
        sys.stderr.write(f"[retry {attempt}] {wallet[:6]} {err.strip()}\n")
        if "Invalid --wallet" in err:
            return "invalid"
        if re.search(r"HTTP 40[13]", err) and "RATE_LIMIT" not in err:
            sys.stderr.write("AUTH_ERROR: GMGN rejected the API key\n")
            sys.exit(3)
        if "429" in err:
            MIN_INTERVAL[0] = min(MIN_INTERVAL[0] * 1.4, 5.0)
        m = re.search(r"~(\d+)s remaining", err)
        time.sleep((int(m.group(1)) + 3) if m else 10 * (attempt + 1))
    return None


done = set()
if os.path.exists(DONE):
    for l in open(DONE):
        d = json.loads(l)
        if d["status"] != "error":
            done.add(d["wallet"])

wallets = list(load_wallets(CHAIN, GROUP))
out, dlog, t0 = open(OUT, "a"), open(DONE, "a"), time.time()
for i, w in enumerate(wallets):
    if w in done:
        continue
    cursor, pages, kept, status = None, 0, 0, "ok"
    while True:
        d = call(w, cursor)
        pages += 1
        if d is None or d == "invalid":
            status = "error" if d is None else "invalid"
            break
        acts = d.get("activities") or []
        stop = False
        for a in acts:
            if a.get("timestamp", 0) >= CUTOFF:
                out.write(json.dumps(a, ensure_ascii=False) + "\n")
                kept += 1
            else:
                stop = True
        cursor = d.get("next")
        if stop or not acts or not cursor:
            break
        if pages >= MAX_PAGES:
            status = "capped"
            break
    out.flush()
    dlog.write(json.dumps({"wallet": w, "pages": pages, "kept": kept, "status": status}) + "\n")
    dlog.flush()
    if i % 50 == 0:
        print(f"{i+1}/{len(wallets)} elapsed {int(time.time()-t0)}s", flush=True)
print("FINISHED", flush=True)
