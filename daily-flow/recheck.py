#!/usr/bin/env python3
"""Check coins live (market data, chart and structure gates) and save them to WORKDIR/live.json for the report.

usage: recheck.py WORKDIR [CHAIN:ADDRESS ...]     without coins: the wallet report's open picks and the 25 coins that matter most
A coin's chain can be left out: 0x addresses are BSC, the rest Solana. Run it only when no scan is running.
"""
import json, os, sys, time
from common import REPO
import coins as short_list
import gates

WORK = sys.argv[1]
coins = sys.argv[2:]
if not coins:
    d = short_list.load(os.path.join(REPO, "diary", "picks", "picks.json"), {"picks": []})
    F, quotes = short_list.flows(WORK), short_list.market(WORK)
    coins = [f"{p['chain']}:{p['address']}" for p in d["picks"] if p.get("by") == "wallet" and not p.get("closed") and short_list.eligible_pick(p, quotes, F)]
    coins += [f"{k[0]}:{F[k]['address']}" for k in short_list.full(WORK)[:short_list.CHECKED]]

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
