#!/usr/bin/env python3
"""Write reports/DATE.md and data/DATE.json from WORKDIR, and refresh reports/README.md.

usage: report.py WORKDIR DATE [CHAIN]   (DATE = YYYY-MM-DD, Beijing date of the window end; CHAIN sol or bsc)
Optional WORKDIR/notes.md is inserted as the day's analyst notes.
"""
import glob, json, os, sys, time
from common import HERE, CHAIN_NAME

WORK, DATE = sys.argv[1], sys.argv[2]
CHAIN = sys.argv[3] if len(sys.argv) > 3 else "sol"
SUFFIX = "" if CHAIN == "sol" else "-" + CHAIN          # Solana keeps the original file names
LIST = {"sol": "solana.csv", "bsc": "evm.csv"}[CHAIN]
s = json.load(open(os.path.join(WORK, "summary.json")))
screen = json.load(open(os.path.join(WORK, "screen.json"))) if os.path.exists(os.path.join(WORK, "screen.json")) else []
notes_path = os.path.join(WORK, "notes.md")
notes = open(notes_path, encoding="utf8").read().strip() if os.path.exists(notes_path) else "_No analyst notes for this day._"


def usd(x):
    if x is None:
        return "?"
    a = abs(x)
    v = f"{a/1e6:.2f}M" if a >= 1e6 else f"{a/1000:.1f}k" if a >= 1000 else f"{a:.0f}"
    return ("-" if x < 0 else "") + "$" + v


def bj(ts):
    return time.strftime("%m-%d %H:%M", time.gmtime(ts + 8 * 3600))


def nm(w):
    n = w["name"] or w["wallet"][:6]
    return n if len(n) <= 14 else n[:13] + "…"


ok = lambda b: "✅" if b else "❌"
HRS = round((s["now"] - s["cutoff"]) / 3600)
L = [f"# Smart-money flow · {DATE}" + ("" if CHAIN == "sol" else f" · {CHAIN_NAME[CHAIN]}"), "",
     f"Window: Beijing {bj(s['cutoff'])} → {bj(s['now'])} ({HRS}h). "
     f"{s['wallets_scanned']}/{s['wallets_total']} followed {CHAIN_NAME[CHAIN]} wallets scanned, {s['wallets_active']} traded. "
     f"Memecoins bought {usd(s['total_buy_usd'])}, sold {usd(s['total_sell_usd'])} "
     f"(net {usd(s['total_buy_usd'] - s['total_sell_usd'])}).", ""]
if s["wallets_capped"]:
    L += [f"Only the latest 1,200 trades were counted for: {', '.join(s['wallets_capped'])}.", ""]
if s["wallets_error"]:
    L += [f"{s['wallets_error']} wallets could not be read.", ""]
L += ["## Analyst notes", "", notes, ""]
L += ["## Sub-$500k screen", "",
      "Coins under $500k that followed wallets are net buying, checked live against the gates. "
      "Gate 1 (catalyst still ahead) needs a human read; see the analyst notes.", "",
      f"| Coin | MCap | ATH | Liq | Flow {HRS}h | Flow 6h | Net buy/sell wallets | Chart | Flow | Structure | CA |",
      "|---|---|---|---|---|---|---|---|---|---|---|"]
for x in screen:
    L.append(f"| {x['symbol']} | {usd(x['mcap'])} | {usd(x['ath_mcap'])} | {usd(x['liquidity'])} | {usd(x['flow_net_usd'])} | "
             f"{usd(x['flow_6h_net_usd'])} | {x['net_buyers']}/{x['net_sellers']} | {ok(x['gate_chart'])} | {ok(x['gate_flow'])} | "
             f"{ok(x['gate_structure'])} | `{x['address']}` |")
if not screen:
    L.append("| — | | | | | | | | | | |")
L.append("")
for key, title in (("top_buy", "Top 50 bought"), ("top_sell", "Top 50 sold")):
    L += [f"## {title}", "",
          "| # | Coin | Bought | Sold | Net | Buy/sell wallets | Main wallets | CA |",
          "|---|---|---|---|---|---|---|---|"]
    for i, t in enumerate(s[key], 1):
        sym = t["symbol"][:14] + (" ⚠️ not a meme" if t.get("non_meme") else "")
        L.append(f"| {i} | {sym} | {usd(t['buy_usd'])} | {usd(t['sell_usd'])} | {usd(t['net_usd'])} | "
                 f"{t['buy_wallets']}/{t['sell_wallets']} | {'、'.join(nm(w) for w in t['top_wallets'][:2])} | `{t['address']}` |")
    L.append("")
L += ["## Method", "",
      f"- Source: GMGN `portfolio activity` for every wallet in [`smart-money/{LIST}`](../../smart-money/{LIST}); amounts are GMGN's USD value per trade.",
      ("- Excluded: SOL and liquid-staked SOL, stablecoins, wrapped BTC/ETH, tokenized stocks, and tokens that were only a routing hop inside a swap." if CHAIN == "sol" else
       "- Excluded: BNB and WBNB, stablecoins (USDT, USDC, BUSD, FDUSD, USD1), BTCB, Binance-peg ETH, and tokens that were only a routing hop inside a swap."),
      "- \"Main wallets\" are the biggest buyers in the bought table and the biggest sellers in the sold table.",
      "- Wallet names are my own labels, not verified facts about anyone. Nothing here is financial advice.", ""]
open(os.path.join(HERE, "reports", f"{DATE}{SUFFIX}.md"), "w", encoding="utf8").write("\n".join(L))

data = {k: v for k, v in s.items() if k != "pool"}
data["screen"] = screen
json.dump(data, open(os.path.join(HERE, "data", f"{DATE}{SUFFIX}.json"), "w"), ensure_ascii=False, indent=1)

names = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, "reports", "20*.md"))}
days = sorted({n[:10] for n in names}, reverse=True)
idx = ["# Daily reports", "", "Newest first.", "", "| Date | Solana | BSC |", "|---|---|---|"]
for d in days:
    idx.append(f"| {d} | " + (f"[Solana]({d}.md)" if d in names else "—") + " | "
               + (f"[BSC]({d}-bsc.md)" if f"{d}-bsc" in names else "—") + " |")
idx.append("")
open(os.path.join(HERE, "reports", "README.md"), "w", encoding="utf8").write("\n".join(idx))
print("wrote", DATE)
