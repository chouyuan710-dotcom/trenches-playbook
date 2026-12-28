#!/usr/bin/env python3
"""What the SM (super smart) wallets have been building over the last 7 days, and whether they still hold it.

usage: sm.py WORKDIR [CHAIN]     reads WORKDIR/activity-sm.jsonl (scan.py ... SM) and WORKDIR/window,
                                 writes WORKDIR/sm.json

SM wallets hold for days (that is one of the rules that made them SM), so one day of trades misses most of
what they are doing. For each coin we add up every SM wallet's buys and sells over 7 days, keep the coins
that at least 2 SM wallets net bought (or 1 wallet put in $5k+), then ask GMGN how much each of those
wallets still holds today. Gates 2 and 4 come from gates.py. The SM version of gate 3 (flow):
at least 2 SM wallets still hold, and more SM wallets hold than net sold over the 7 days.
"""
import collections, json, os, subprocess, sys, time
from common import sm_wallets, excluded, NONMEME_PREFIX
from gates import check
from coins import MIN_MCAP

WORK = sys.argv[1]
CHAIN = sys.argv[2] if len(sys.argv) > 2 else "sol"
DAYS, MIN_NET, BIG_NET, LIMIT = 7, 300, 5000, 20
names = sm_wallets(CHAIN)
_, END = map(int, open(os.path.join(WORK, "window")).read().split())
CUTOFF = END - DAYS * 86400


def balance(wallet, token):
    """Tokens the wallet holds now (human units), or None if GMGN would not say."""
    for attempt in range(5):
        p = subprocess.run(["gmgn-cli", "portfolio", "token-balance", "--chain", CHAIN, "--wallet", wallet,
                            "--token", token, "--raw"], capture_output=True, text=True, timeout=120)
        time.sleep(1.5)
        if p.returncode == 0:
            try:
                b = (json.loads(p.stdout).get("balances") or [{}])[0]
                raw = str(b.get("balance") or "0")  # GMGN gives whole-token units with decimal 0
                return float(raw) / (10 ** int(b.get("decimal") or 0) if "." not in raw else 1)
            except (json.JSONDecodeError, ValueError):
                pass
        time.sleep(8 * (attempt + 1))
    return None


rows, seen = [], set()
for l in open(os.path.join(WORK, "activity-sm.jsonl")):
    r = json.loads(l)
    if not (CUTOFF <= r["timestamp"] <= END) or r["wallet"] not in names:
        continue
    k = (r["tx_hash"], r["token"]["address"], r["event_type"], r["wallet"], r.get("token_amount"))
    if k not in seen:
        seen.add(k)
        rows.append(r)
hop = collections.defaultdict(set)
for r in rows:
    hop[r["tx_hash"]].add(r.get("quote_address") or "")

pos = collections.defaultdict(lambda: {"buy_usd": 0.0, "sell_usd": 0.0, "buy_amt": 0.0, "sell_amt": 0.0,
                                       "first_buy": None, "last_ts": 0})
meta = {}
for r in rows:
    t = r["token"]
    addr, sym = t["address"], t.get("symbol") or ""
    if excluded(addr, sym) or (addr in hop[r["tx_hash"]] and addr != r.get("quote_address")):
        continue
    meta.setdefault(addr, {"symbol": sym, "launchpad": r.get("launchpad_platform") or ""})
    p = pos[(r["wallet"], addr)]
    usd, amt = float(r.get("cost_usd") or 0), float(r.get("token_amount") or 0)
    if r["event_type"] == "buy":
        p["buy_usd"] += usd; p["buy_amt"] += amt
        p["first_buy"] = min(p["first_buy"] or r["timestamp"], r["timestamp"])
    elif r["event_type"] == "sell":
        p["sell_usd"] += usd; p["sell_amt"] += amt
    p["last_ts"] = max(p["last_ts"], r["timestamp"])

by_token = collections.defaultdict(lambda: {"buyers": [], "sellers": []})
for (w, a), p in pos.items():
    net = p["buy_usd"] - p["sell_usd"]
    if net >= MIN_NET:
        by_token[a]["buyers"].append(w)
    elif net <= -MIN_NET:
        by_token[a]["sellers"].append(w)

def sm_net(a):
    return sum(pos[(w, a)]["buy_usd"] - pos[(w, a)]["sell_usd"] for w in by_token[a]["buyers"])


cands, skipped = [], []
for a, g in by_token.items():
    if len(g["buyers"]) >= 2 or sm_net(a) >= BIG_NET:
        if NONMEME_PREFIX.get(a[:6]):
            skipped.append(f"{meta[a]['symbol']} ({NONMEME_PREFIX[a[:6]]})")
        else:
            cands.append((len(g["buyers"]) - len(g["sellers"]), sm_net(a), a))
cands.sort(reverse=True)

out, todo = [], [a for _, _, a in cands]
while todo and len(out) < LIMIT:
    a = todo.pop(0)
    g = by_token[a]
    x = check(CHAIN, a)
    if not x:  # GMGN did not answer: pause and try once more
        time.sleep(30)
        x = check(CHAIN, a)
    if not x:
        print("no GMGN data:", meta[a]["symbol"], a, flush=True)
        continue
    if x.get("not_meme"):
        skipped.append(f"{x['symbol']} ({x['name']})")
        continue
    if x["mcap"] < MIN_MCAP:
        continue
    wallets, holding = [], 0
    buy_usd = buy_amt = 0.0
    for w in g["buyers"]:
        p = pos[(w, a)]
        bought = p["buy_amt"] - p["sell_amt"]
        bal = balance(w, a)
        held = None if bal is None else (min(bal / bought, 1.0) if bought > 0 else 1.0 if bal > 0 else 0.0)
        still = held is not None and held >= 0.2
        holding += still
        buy_usd += p["buy_usd"]; buy_amt += p["buy_amt"]
        wallets.append({"wallet": w, "name": names.get(w, "") or w[:6], "net_usd": round(p["buy_usd"] - p["sell_usd"], 2),
                        "first_buy": p["first_buy"], "held_share": None if held is None else round(held, 2),
                        "still_holding": still})
    entry = buy_usd / buy_amt * x["supply"] if buy_amt else None
    first = min(w["first_buy"] for w in wallets if w["first_buy"]) if any(w["first_buy"] for w in wallets) else None
    g3 = holding >= 2 and holding > len(g["sellers"])
    x.update({
        "launchpad": meta[a]["launchpad"],
        "sm_buyers": len(g["buyers"]), "sm_holding": holding, "sm_sellers": len(g["sellers"]),
        "sm_net_usd_7d": round(sm_net(a), 2),
        "sm_seller_names": [names.get(w, "") or w[:6] for w in g["sellers"]],
        "sm_avg_entry_mcap": round(entry) if entry else None,
        "vs_sm_entry": round(x["mcap"] / entry - 1, 3) if entry else None,
        "sm_first_buy": first, "wallets": sorted(wallets, key=lambda w: -w["net_usd"]),
        "gate_flow_sm": g3, "gates_passed": int(x["gate_chart"]) + int(g3) + int(x["gate_structure"]),
    })
    out.append(x)
    print(x["symbol"], x["mcap"], f"SM {holding}/{len(g['buyers'])} holding, {len(g['sellers'])} sold",
          x["gate_chart"], g3, x["gate_structure"], flush=True)

out.sort(key=lambda x: (x["gates_passed"], x["sm_holding"], x["sm_net_usd_7d"]), reverse=True)
result = {"chain": CHAIN, "days": DAYS, "cutoff": CUTOFF, "now": END,
          "sm_total": len(names), "sm_scanned": len({json.loads(l)["wallet"] for l in open(os.path.join(WORK, "done-sm.jsonl"))}),
          "sm_active": len({r["wallet"] for r in rows}), "trade_rows": len(rows), "not_memes_skipped": skipped,
          "positions": out}
json.dump(result, open(os.path.join(WORK, "sm.json"), "w"), ensure_ascii=False, indent=1)
print("wrote sm.json", len(out))
