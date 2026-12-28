#!/usr/bin/env python3
"""Look up when each coin of the report was created. A coin that still trades in its launch pool needs no question: that pool opened
with the coin, and prices.py knows the time. Every other pool can be much younger than its coin.

usage: created.py WORKDIR
Creation times never change, so they are kept in data/created.json ("chain:address" -> unix time) and only
coins not seen before are asked from GMGN (one `token info` call each). The few Solana coins whose day nobody knows are looked up on
the chain: the day of their first transaction. Run it only when no scan is running.
"""
import json, os, subprocess, sys, time
from common import HERE
import coins as short_list
import gates

WORK = sys.argv[1]
PATH = os.path.join(HERE, "data", "created.json")
LAUNCH = {"pumpfun", "flapsh", "fourmeme", "meteoradbc", "bags", "gmgn"}   # launch pools; "gmgn" already is GMGN's own creation time
cache = json.load(open(PATH)) if os.path.exists(PATH) else {}


def load(p, default):
    return json.load(open(p)) if os.path.exists(p) else default


def save():
    json.dump(cache, open(PATH, "w"), indent=0, sort_keys=True)


def remember(chain, addr, ts):
    if ts:
        cache[f"{chain}:{addr.lower() if addr.startswith('0x') else addr}"] = int(ts)


def first_seen(address):
    """Time of the first transaction of a Solana coin, from the public node (1,000 per call); a very busy young coin: its first hourly candle."""
    before, stop = None, time.time() + 45   # the public node slows down when it is asked a lot: then leave the coin for the next run
    for page in range(10):
        ask = {"jsonrpc": "2.0", "id": 1, "method": "getSignaturesForAddress", "params": [address, {"limit": 1000, **({"before": before} if before else {})}]}
        for wait in (2, 5, 0):
            if time.time() > stop:
                return None
            r = subprocess.run(["curl", "-s", "-m", "15", "-H", "Content-Type: application/json", "-d", json.dumps(ask), "https://api.mainnet-beta.solana.com"],
                               capture_output=True, text=True).stdout
            try:
                got = json.loads(r).get("result")
            except ValueError:
                got = None
            if got is not None:
                break
            time.sleep(wait)
        if not got:
            return None
        if len(got) < 1000:
            return got[-1].get("blockTime")
        before = got[-1]["signature"]
        time.sleep(0.5)
    now = int(time.time())
    r = gates.cli(["market", "kline", "--chain", "sol", "--address", address, "--resolution", "1h", "--from", str(now - 99 * 3600), "--to", str(now)], tries=2) or {}
    time.sleep(1.5)
    times = [int(x["time"]) // (1000 if int(x["time"]) > 1e12 else 1) for x in (r.get("list") if isinstance(r, dict) else r) or []]
    return min(times) if times and min(times) > now - 97 * 3600 else None


coins = []
for c in ("sol", "bsc"):
    for x in load(os.path.join(WORK, c, "screen.json"), []) + load(os.path.join(WORK, c, "sm.json"), {}).get("positions", []):
        remember(c, x["address"], x.get("created"))
F, quotes = short_list.flows(WORK), short_list.market(WORK)
for kk, x in short_list.dex(WORK).items():
    if kk != "at" and x.get("dex") == "gmgn":   # GMGN's creation time, asked by prices.py; a DexScreener pool can be younger than its coin
        remember(*kk.split(":", 1), x.get("opened"))
coins += [(k[0], F[k]["address"]) for k in short_list.full(WORK)]
coins += [(k[0], F[k]["address"]) for k in F if (short_list.dex(WORK).get("%s:%s" % k) or {}).get("dex", "gmgn") not in LAUNCH]
PASSED = [(k[0], o["address"]) for k, o in short_list.passed(WORK).items() if not o["what"]]
coins += PASSED
for x in load(os.path.join(WORK, "live.json"), {}).values():
    if isinstance(x, dict) and x.get("address"):
        c = x.get("chain") or ("bsc" if x["address"].startswith("0x") else "sol")
        remember(c, x["address"], x.get("created"))
        coins.append((c, x["address"]))

def below_floor(pair):
    return not short_list.eligible(quotes.get(pair), F.get(pair)) and not (
        pair in F and short_list.other_token(WORK, pair, F))


asked = 0
for c, a in dict.fromkeys(coins):
    k = f"{c}:{a.lower() if a.startswith('0x') else a}"
    pair = short_list.key(c, a)
    if k in cache or below_floor(pair):
        continue
    info = gates.cli(["token", "info", "--chain", c, "--address", a], tries=1 if (c, a) in PASSED else 3)
    asked += 1
    if info and info.get("creation_timestamp"):
        cache[k] = int(info["creation_timestamp"])
    if asked % 25 == 0:
        save()
    time.sleep(1.5)
for k, f in F.items():
    kk = "%s:%s" % k
    if k[0] == "sol" and kk not in cache and not below_floor(k) and not (short_list.dex(WORK).get(kk) or {}).get("opened"):
        remember("sol", f["address"], first_seen(f["address"]))
        save()
save()
print("created times:", len(cache), "known,", asked, "asked")
