#!/usr/bin/env python3
"""Look up when each coin in a run was created, so the report can say how old every coin is.

usage: created.py WORKDIR
Creation times never change, so they are kept in data/created.json ("chain:address" -> unix time) and only
coins not seen before are asked from GMGN (one `token info` call each). Run it only when no scan is running.
"""
import json, os, sys, time
from common import HERE
import gates

WORK = sys.argv[1]
PATH = os.path.join(HERE, "data", "created.json")
cache = json.load(open(PATH)) if os.path.exists(PATH) else {}


def load(p, default):
    return json.load(open(p)) if os.path.exists(p) else default


def remember(chain, addr, ts):
    if ts:
        cache[f"{chain}:{addr.lower() if addr.startswith('0x') else addr}"] = int(ts)


coins = []
for c in ("sol", "bsc"):
    s = load(os.path.join(WORK, c, "summary.json"), {})
    for x in load(os.path.join(WORK, c, "screen.json"), []) + load(os.path.join(WORK, c, "sm.json"), {}).get("positions", []):
        remember(c, x["address"], x.get("created"))
        coins.append((c, x["address"]))
    for lst, n in (("sm_buys", 30), ("sm_sells", 30), ("top_buy", 30), ("top_sell", 30)):
        coins += [(c, t["address"]) for t in s.get(lst, [])[:n] if not t.get("non_meme")]
for x in load(os.path.join(WORK, "live.json"), {}).values():
    if isinstance(x, dict) and x.get("address"):
        c = x.get("chain") or ("bsc" if x["address"].startswith("0x") else "sol")
        remember(c, x["address"], x.get("created"))
        coins.append((c, x["address"]))

asked = 0
for c, a in dict.fromkeys(coins):
    k = f"{c}:{a.lower() if a.startswith('0x') else a}"
    if k in cache:
        continue
    info = gates.cli(["token", "info", "--chain", c, "--address", a])
    asked += 1
    if info and info.get("creation_timestamp"):
        cache[k] = int(info["creation_timestamp"])
    time.sleep(1.5)
json.dump(cache, open(PATH, "w"), indent=0, sort_keys=True)
print("created times:", len(cache), "known,", asked, "asked")
