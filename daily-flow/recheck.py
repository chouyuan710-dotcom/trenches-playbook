#!/usr/bin/env python3
"""Check coins live (market data, chart and structure gates) and save them to WORKDIR/live.json for the report.

usage: recheck.py WORKDIR [--prev] [CHAIN:ADDRESS ...]
  --prev   also re-check every coin the previous report gave a call ("My read") for
A coin's chain can be left out: 0x addresses are BSC, the rest Solana. Run it only when no scan is running.
"""
import glob, json, os, re, sys, time
from common import HERE
import gates

WORK = sys.argv[1]
args = sys.argv[2:]
coins = []
if "--prev" in args:
    args.remove("--prev")
    stamp = os.path.basename(os.path.normpath(WORK))
    prev = sorted(p for p in glob.glob(os.path.join(HERE, "reports", "20??-??-??-????.md"))
                  if os.path.basename(p)[:-3] < stamp)
    if prev:
        text = open(prev[-1], encoding="utf8").read()
        for block in re.split(r'<a id="coin-\d+"></a>', text)[1:]:
            ca = re.search(r"\*\*CA\*\* `([^`]+)`", block)
            if ca and "**My read.**" in block:
                coins.append(ca.group(1))
coins += args

path = os.path.join(WORK, "live.json")
live = json.load(open(path)) if os.path.exists(path) else {}
for item in dict.fromkeys(coins):
    chain, _, addr = item.rpartition(":")
    chain = chain or ("bsc" if addr.startswith("0x") else "sol")
    r = gates.check(chain, addr)
    if not r:
        time.sleep(30)
        r = gates.check(chain, addr)
    if r:
        r["chain"], r["checked_at"] = chain, int(time.time())
        live[addr] = r
        print(chain, r.get("symbol"), r.get("mcap"), "chart", r.get("gate_chart"), "structure", r.get("gate_structure"), flush=True)
    else:
        print(chain, addr, "no data", flush=True)
json.dump(live, open(path, "w"), ensure_ascii=False)
