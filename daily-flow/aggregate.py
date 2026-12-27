#!/usr/bin/env python3
"""Turn WORKDIR/activity.jsonl into top-50 bought / sold memecoins (WORKDIR/summary.json).

usage: aggregate.py WORKDIR CUTOFF_UNIX END_UNIX [CHAIN]
"""
import collections, json, os, sys
from common import load_wallets, sm_wallets, excluded, non_meme, NONMEME_PREFIX, quote_class

WORK, CUTOFF, END = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
CHAIN = sys.argv[4] if len(sys.argv) > 4 else "sol"
names = load_wallets(CHAIN)
sm = sm_wallets(CHAIN)  # SM wallets get their own columns and tables

RECENT = 6 * 3600

rows, seen = [], set()
for l in open(os.path.join(WORK, "activity.jsonl")):
    r = json.loads(l)
    if not (CUTOFF <= r["timestamp"] <= END):
        continue
    k = (r["tx_hash"], r["token"]["address"], r["event_type"], r["wallet"], r.get("token_amount"))
    if k not in seen:
        seen.add(k)
        rows.append(r)

hop = collections.defaultdict(set)  # quote legs inside a multi-hop tx are routing, not trades
for r in rows:
    hop[r["tx_hash"]].add(r.get("quote_address") or "")

agg, excluded_usd = {}, 0.0
left_out = {}   # money, and coins a trade only passed through: not counted, but the report names them, so that nothing is missing


def leave_out(r, addr, sym, usd, money):
    o = left_out.setdefault(addr, {"sym": sym, "money": money, "usd": 0.0, "w": {}})
    o["usd"] += usd
    o["w"][names.get(r["wallet"], "") or r["wallet"][:6]] = r["wallet"] in sm


quote_sym = collections.Counter()   # meme volume by the quote token it traded against: (symbol, class) -> usd
for r in rows:
    t = r["token"]
    addr, sym = t["address"], (t.get("symbol") or "")
    usd = float(r.get("cost_usd") or 0)
    is_hop = addr in hop[r["tx_hash"]] and addr != r.get("quote_address")
    if excluded(addr, sym) or is_hop:
        excluded_usd += usd
        leave_out(r, addr, sym, usd, excluded(addr, sym))
        continue
    a = agg.setdefault(addr, {"address": addr, "symbol": sym, "launchpad": r.get("launchpad_platform") or "",
                              "buy_usd": 0.0, "sell_usd": 0.0, "buys": 0, "sells": 0, "recent_net": 0.0,
                              "buy_wallets": collections.Counter(), "sell_wallets": collections.Counter(),
                              "net_by_wallet": collections.Counter(), "last_ts": 0, "last_price": 0.0,
                              "total_supply": t.get("total_supply"), "quote": collections.Counter(), "w": {}})
    qt = r.get("quote_token") or {}
    qcls = quote_class(qt.get("symbol"), qt.get("name"))
    a["quote"][qcls] += usd
    quote_sym[(qt.get("symbol") or "?", qcls)] += usd
    sign = 1 if r["event_type"] == "buy" else -1 if r["event_type"] == "sell" else 0
    if sign > 0:
        a["buy_usd"] += usd; a["buys"] += 1; a["buy_wallets"][r["wallet"]] += usd
    elif sign < 0:
        a["sell_usd"] += usd; a["sells"] += 1; a["sell_wallets"][r["wallet"]] += usd
    a["net_by_wallet"][r["wallet"]] += sign * usd
    # one wallet on one coin: dollars and tokens in and out, and what the sold tokens had cost (GMGN's average, also for older buys)
    w, tok = a["w"].setdefault(r["wallet"], {"b": 0.0, "s": 0.0, "tb": 0.0, "ts": 0.0, "sk": 0.0, "ck": 0.0}), float(r.get("token_amount") or 0)
    if sign > 0:
        w["b"] += usd; w["tb"] += tok
    elif sign < 0:
        w["s"] += usd; w["ts"] += tok
        if r.get("buy_cost_usd") not in (None, ""):
            w["sk"] += usd; w["ck"] += float(r["buy_cost_usd"])
    if r["timestamp"] >= END - RECENT:
        a["recent_net"] += sign * usd
    if r["timestamp"] >= a["last_ts"]:
        a["last_ts"] = r["timestamp"]
        try:
            a["last_price"] = float(r.get("price_usd") or 0)
        except ValueError:
            pass

# a coin that was the other side of a swap, while GMGN shows no trade of its own for it
own, long_name = {(r["tx_hash"], r["token"]["address"]) for r in rows}, {}
for r in rows:
    q, t = r.get("quote_address") or "", r.get("quote_token") or {}
    long_name[q] = t.get("name") or ""
    if q and (r["tx_hash"], q) not in own and not excluded(q, t.get("symbol")) and quote_class(t.get("symbol"), t.get("name")) == "meme":
        leave_out(r, q, t.get("symbol") or "", float(r.get("cost_usd") or 0), False)


def fmt(a, side):
    top = [{"wallet": w, "name": names.get(w, ""), "usd": round(u, 2)} for w, u in a[f"{side}_wallets"].most_common(5)]
    try:
        mc = round(a["last_price"] * float(a["total_supply"])) if a["total_supply"] else None
    except (TypeError, ValueError):
        mc = None
    nb = [w for w, v in a["net_by_wallet"].items() if v > 200]
    ns = [w for w, v in a["net_by_wallet"].items() if v < -200]
    smb, sms = [w for w in nb if w in sm], [w for w in ns if w in sm]
    sm_buy = sum(u for w, u in a["buy_wallets"].items() if w in sm)
    sm_sell = sum(u for w, u in a["sell_wallets"].items() if w in sm)
    return {"address": a["address"], "symbol": a["symbol"], "launchpad": a["launchpad"],
            "non_meme": NONMEME_PREFIX.get(a["address"][:6]),
            "buy_usd": round(a["buy_usd"], 2), "sell_usd": round(a["sell_usd"], 2),
            "net_usd": round(a["buy_usd"] - a["sell_usd"], 2), "recent6h_net_usd": round(a["recent_net"], 2),
            "buy_wallets": len(a["buy_wallets"]), "sell_wallets": len(a["sell_wallets"]),
            "net_buyers": len(nb), "net_sellers": len(ns),
            "net_buyer_names": [names.get(w, "") or w[:6] for w in sorted(nb, key=lambda w: -a["net_by_wallet"][w])][:5],
            "buys": a["buys"], "sells": a["sells"], "last_ts": a["last_ts"], "approx_mcap": mc,
            "top_wallets": top,
            "sm_buy_usd": round(sm_buy, 2), "sm_sell_usd": round(sm_sell, 2), "sm_net_usd": round(sm_buy - sm_sell, 2),
            "sm_net_buyers": len(smb), "sm_net_sellers": len(sms),
            "sm_net_buyer_names": [names.get(w, "") or w[:6] for w in sorted(smb, key=lambda w: -a["net_by_wallet"][w])],
            "sm_net_seller_names": [names.get(w, "") or w[:6] for w in sorted(sms, key=lambda w: a["net_by_wallet"][w])],
            # every wallet's net on this coin (biggest first), for the coin-by-coin report
            "wallets": [{"name": names.get(w, "") or w[:6], "net": round(v, 2), "sm": w in sm}
                        for w, v in sorted(a["net_by_wallet"].items(), key=lambda x: -abs(x[1])) if abs(v) >= 50][:16]}


def results(a):
    """Every wallet on one coin: name, SM, bought, sold, cost of what was sold (None if unknown), tokens left from the window and their cost."""
    out = []
    for w, x in sorted(a["w"].items(), key=lambda kv: -(kv[1]["b"] + kv[1]["s"])):
        cost = x["ck"] * x["s"] / x["sk"] if x["sk"] >= 0.8 * x["s"] > 0 else None   # at least 80% of the sales have a known cost
        if cost is None and x["s"] and x["ts"] <= x["tb"] * 1.001:
            cost = x["b"] * x["ts"] / x["tb"]                                       # everything sold was bought in this window
        left = max(0.0, x["tb"] - x["ts"])
        out.append({"n": names.get(w, "") or w[:6], "sm": w in sm, "b": round(x["b"], 2), "s": round(x["s"], 2),
                    "cost": None if cost is None else round(cost, 2), "left": left, "lc": round(x["b"] * left / x["tb"], 2) if x["tb"] else 0})
    return out


vals = list(agg.values())
done = {}
for l in open(os.path.join(WORK, "done.jsonl")):
    x = json.loads(l)
    done[x["wallet"]] = x
summary = {
    "chain": CHAIN,
    "cutoff": CUTOFF, "now": END,
    "wallets_total": len(names), "wallets_scanned": len(done),
    "wallets_error": sum(1 for d in done.values() if d["status"] == "error"),
    "wallets_capped": [names.get(w, "") or w for w, d in done.items() if d["status"] == "capped"],
    "wallets_active": len({r["wallet"] for r in rows}), "trade_rows": len(rows), "tokens": len(vals),
    "total_buy_usd": round(sum(a["buy_usd"] for a in vals), 2),
    "total_sell_usd": round(sum(a["sell_usd"] for a in vals), 2),
    "excluded_usd": round(excluded_usd, 2),
    "left_out": {a: dict(o, usd=round(o["usd"], 2), name=long_name.get(a, ""), what=non_meme(a, o["sym"], long_name.get(a, "")))
                 for a, o in left_out.items() if a not in agg},
    "sm_total": len(sm), "sm_active": len({r["wallet"] for r in rows} & set(sm)),
    "sm_buy_usd": round(sum(u for a in vals for w, u in a["buy_wallets"].items() if w in sm), 2),
    "sm_sell_usd": round(sum(u for a in vals for w, u in a["sell_wallets"].items() if w in sm), 2),
    "top_buy": [fmt(a, "buy") for a in sorted(vals, key=lambda a: -a["buy_usd"]) if a["buy_usd"] > 0][:50],
    "top_sell": [fmt(a, "sell") for a in sorted(vals, key=lambda a: -a["sell_usd"]) if a["sell_usd"] > 0][:50],
    # coins SM wallets net bought / net sold, most SM wallets first
    "sm_buys": sorted([t for t in (fmt(a, "buy") for a in vals) if t["sm_net_buyers"] > 0],
                      key=lambda t: (t["sm_net_buyers"] - t["sm_net_sellers"], t["sm_net_usd"]), reverse=True)[:30],
    "sm_sells": sorted([t for t in (fmt(a, "sell") for a in vals) if t["sm_net_sellers"] > 0],
                       key=lambda t: (t["sm_net_sellers"] - t["sm_net_buyers"], -t["sm_net_usd"]), reverse=True)[:30],
    # compact flow for every coin traded, so the report can say exactly what the wallets did on any coin
    "all_flows": {a["address"]: {"b": round(a["buy_usd"], 2), "s": round(a["sell_usd"], 2), "r6": round(a["recent_net"], 2),
                                 "nb": sum(1 for v in a["net_by_wallet"].values() if v > 200),
                                 "ns": sum(1 for v in a["net_by_wallet"].values() if v < -200),
                                 "smb": round(sum(u for w, u in a["buy_wallets"].items() if w in sm), 2),
                                 "sms": round(sum(u for w, u in a["sell_wallets"].items() if w in sm), 2),
                                 "sym": a["symbol"], "bw": len(a["buy_wallets"]), "sw": len(a["sell_wallets"]),
                                 "px": a["last_price"], "supply": a["total_supply"],
                                 "w": results(a),
                                 "q": {k: round(v, 2) for k, v in a["quote"].items() if v >= 1}} for a in vals},
    # meme volume (bought + sold) by what it was paired against
    "quote_mix": {k: round(sum(v for (_, c), v in quote_sym.items() if c == k), 2) for k in {c for _, c in quote_sym}},
    "quote_top": [[s_, c, round(v, 2)] for (s_, c), v in quote_sym.most_common() if c != "native"][:20],
    # wider pool for the sub-$500k screen; any coin an SM wallet net bought is in it
    "pool": [fmt(a, "buy") for a in vals if a["buy_usd"] >= 1500 or any(
        w in sm and v > 200 for w, v in a["net_by_wallet"].items())],
}
json.dump(summary, open(os.path.join(WORK, "summary.json"), "w"), ensure_ascii=False, indent=1)
print({k: v for k, v in summary.items() if k not in ("top_buy", "top_sell", "pool", "sm_buys", "sm_sells", "all_flows", "quote_top", "left_out")})
