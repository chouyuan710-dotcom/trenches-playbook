#!/usr/bin/env python3
"""Fresh price, market cap, name and age of every coin the wallets traded, for the full coin list of the report.

usage: prices.py WORKDIR [--quick]     writes WORKDIR/dex.json, {"chain:address": {...}, "at": unix time}
First DexScreener, 25 coins per call: a thousand coins take about a minute and no GMGN quota. The biggest pool of a coin wins, and
"opened" is the day its first pool opened, which can be later than the coin's creation: created.py asks for the real day. Then GMGN, one call each, for the coins
DexScreener does not know, has no price for or knows only from a closed launch pool (about one in ten, mostly from small launchpads); run
again within two hours, it asks only for new ones.
Run it only when no scan is running. With --quick it stops after DexScreener, asks GMGN nothing and may run during a scan.
"""
import json, os, subprocess, sys, time
import coins, gates

WORK = sys.argv[1]
PATH = os.path.join(WORK, "dex.json")
CLOSED = 5000   # dollars: a launch pool without a liquidity figure and above this market cap may be a closed one
NET = {"sol": "solana", "bsc": "bsc"}
F, out, born, quiet, closed = coins.flows(WORK), {}, {}, set(), {}
ALL = {**coins.passed(WORK), **F}   # DexScreener is asked for the coins that swaps only went through as well
old = coins.load(PATH, {})


def ask(path):
    """the pools DexScreener returns for one address path"""
    for attempt in range(4):
        r = subprocess.run(["curl", "-s", "-m", "25", "https://api.dexscreener.com/" + path], capture_output=True, text=True)
        time.sleep(1.1)
        try:
            pools = json.loads(r.stdout)
            return pools if isinstance(pools, list) else []
        except ValueError:
            time.sleep(5 * (attempt + 1))
    return []


def take(chain, pools):
    """keep the biggest pool of each coin"""
    for p in pools:
        b, info = p.get("baseToken") or {}, p.get("info") or {}
        k, liq = "%s:%s" % coins.key(chain, b.get("address") or ""), (p.get("liquidity") or {}).get("usd") or 0
        opened = (p.get("pairCreatedAt") or 0) // 1000
        if opened:
            born[k] = min(born.get(k, opened), opened)   # the first pool is the closest to the day the coin was made
        if tuple(k.split(":", 1)) not in ALL or not float(p.get("priceUsd") or 0) or k in out and liq <= out[k]["liquidity"]:
            continue   # a pool without a price tells nothing: GMGN is asked for that coin below
        out[k] = {"symbol": b.get("symbol"), "name": b.get("name"), "price": float(p.get("priceUsd") or 0), "mcap": p.get("marketCap") or p.get("fdv") or 0,
                  "liquidity": liq, "opened": opened or None, "dex": p.get("dexId"),
                  "h24": (p.get("priceChange") or {}).get("h24"), "vol24": (p.get("volume") or {}).get("h24"),
                  "x": [s["url"] for s in info.get("socials") or [] if s.get("type") == "twitter"][:1],
                  "web": [w["url"] for w in info.get("websites") or []][:1]}
        (quiet.discard if sum(((p.get("txns") or {}).get("h1") or {}).values()) else quiet.add)(k)   # did anybody trade in this pool in the last hour?


for chain, net in NET.items():
    todo = [f["address"] for k, f in ALL.items() if k[0] == chain]
    for i in range(0, len(todo), 25):
        take(chain, ask(f"tokens/v1/{net}/" + ",".join(todo[i:i + 25])))
# The call above returns one pool per coin. For a coin that has left its launch pool this can be the closed launch pool, with the last
# price from there (often $24k on Pump.fun, $34k on Flap) and no liquidity: ask for all pools of such a coin.
for k in [k for k, d in out.items() if not d["liquidity"] and d["mcap"] >= CLOSED]:
    chain, address = k.split(":", 1)
    take(chain, ask(f"token-pairs/v1/{NET[chain]}/{ALL[(chain, address)]['address']}"))
# Still no liquidity and no trade for an hour: DexScreener does not know the coin's new pool (as with BNB Chain's CAS20 coins in December
# 2026), and its price is the old one from the closed launch pool. A coin worth $243k showed $33k, dead ones showed $33k as well: GMGN is asked.
for k in [k for k, d in out.items() if not d["liquidity"] and d["mcap"] >= CLOSED and k in quiet and tuple(k.split(":", 1)) in F]:
    out[k]["opened"] = born.get(k) or out[k]["opened"]
    closed[k] = out.pop(k)
for k in out:
    out[k]["opened"] = born.get(k) or out[k]["opened"]
found = sum(1 for k in out if tuple(k.split(":", 1)) in F)
out["at"] = int(time.time())


def save():
    json.dump(out, open(PATH, "w"), ensure_ascii=False, indent=0)


save()
for k, f in F.items():
    kk = "%s:%s" % k
    if kk in out:
        continue
    if (old.get(kk) or {}).get("dex") == "gmgn" and ("--quick" in sys.argv or time.time() - (old[kk].get("at") or 0) < 7200):
        out[kk] = old[kk]   # --quick keeps what GMGN said last time
        continue
    if "--quick" in sys.argv:
        out.update({kk: closed[kk]} if kk in closed else {})
        continue
    i = gates.cli(["token", "info", "--chain", k[0], "--address", f["address"]]) or {}
    time.sleep(1.4)
    if kk in closed and not i.get("symbol"):
        out[kk] = closed[kk]   # GMGN has no answer: better the old price than none
    if i.get("symbol") or i.get("creation_timestamp"):
        p, link = i.get("price") or {}, i.get("link") or {}
        px, was = float(p.get("price") or 0), float(p.get("price_24h") or 0)
        out[kk] = {"symbol": i.get("symbol"), "name": i.get("name"), "price": px, "mcap": px * float(i.get("circulating_supply") or i.get("total_supply") or 0),
                   "liquidity": float(i.get("liquidity") or 0), "opened": i.get("creation_timestamp"), "dex": "gmgn", "h24": (px / was - 1) * 100 if was else None,
                   "vol24": float(p.get("volume_24h") or 0), "x": [link["twitter_username"]] if link.get("twitter_username") else [],
                   "web": [link["website"]] if link.get("website") else [], "at": int(time.time())}
        save()
save()
known = sum(1 for k in F if "%s:%s" % k in out)
print(f"{len(F)} coins: {found} with a pool on DexScreener, {known - found} from GMGN, {len(F) - known} unknown to both")
