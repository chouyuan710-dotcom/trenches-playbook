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
smj = json.load(open(os.path.join(WORK, "sm.json"))) if os.path.exists(os.path.join(WORK, "sm.json")) else None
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


def short(n, k=16):
    n = n.removeprefix("SM ") or "SM"  # every wallet in the SM tables is SM, so the prefix is dropped there
    return n if len(n) <= k else n[:k - 1] + "…"


def pct(x):
    return "?" if x is None else f"{x*100:+.0f}%"


ok = lambda b: "✅" if b else "❌"
HRS = round((s["now"] - s["cutoff"]) / 3600)
L = [f"# Smart-money flow · {DATE}" + ("" if CHAIN == "sol" else f" · {CHAIN_NAME[CHAIN]}"), "",
     f"Window: Beijing {bj(s['cutoff'])} → {bj(s['now'])} ({HRS}h). "
     f"{s['wallets_scanned']}/{s['wallets_total']} followed {CHAIN_NAME[CHAIN]} wallets scanned, {s['wallets_active']} traded. "
     f"Memecoins bought {usd(s['total_buy_usd'])}, sold {usd(s['total_sell_usd'])} "
     f"(net {usd(s['total_buy_usd'] - s['total_sell_usd'])}).", ""]
if "sm_total" in s:
    L += [f"SM wallets ({s['sm_total']} on this chain): {s['sm_active']} traded, memecoins bought {usd(s['sm_buy_usd'])}, "
          f"sold {usd(s['sm_sell_usd'])} (net {usd(s['sm_buy_usd'] - s['sm_sell_usd'])}).", ""]
if s["wallets_capped"]:
    L += [f"Only the latest 1,200 trades were counted for: {', '.join(s['wallets_capped'])}.", ""]
if s["wallets_error"]:
    L += [f"{s['wallets_error']} wallets could not be read.", ""]
L += ["## Analyst notes", "", notes, ""]
if smj is not None:
    L += ["## SM positions, last 7 days", "",
          f"SM wallets hold for days, so one day of trades misses most of what they do. These are the coins that at least "
          f"2 SM wallets net bought over the last 7 days (or 1 put in $5k+), checked today for whether they still hold. "
          f"{smj['sm_active']} of {smj['sm_total']} SM wallets traded in the 7 days. "
          "\"Holding\" means the wallet still has at least 20% of what it net bought. "
          "\"vs SM entry\" compares today's market cap with the SM wallets' average buy price. "
          "SM flow ✅ means at least 2 SM wallets still hold and more hold than net sold.", "",
          "| Coin | MCap | SM entry MCap | vs SM entry | SM holding / bought | SM net sellers | SM net 7d | First SM buy | SM wallets | Chart | SM flow | Structure | CA |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for x in smj["positions"]:
        hold = [w["name"] for w in x["wallets"] if w["still_holding"]]
        L.append(f"| {x['symbol']} | {usd(x['mcap'])} | {usd(x['sm_avg_entry_mcap'])} | {pct(x['vs_sm_entry'])} | "
                 f"{x['sm_holding']}/{x['sm_buyers']} | {x['sm_sellers']} | {usd(x['sm_net_usd_7d'])} | "
                 f"{bj(x['sm_first_buy']) if x['sm_first_buy'] else '?'} | {'、'.join(short(n) for n in hold[:3]) or '—'} | "
                 f"{ok(x['gate_chart'])} | {ok(x['gate_flow_sm'])} | {ok(x['gate_structure'])} | `{x['address']}` |")
    if not smj["positions"]:
        L.append("| — | | | | | | | | | | | | |")
    L.append("")
if s.get("sm_buys") is not None:
    for key, title, sign in (("sm_buys", f"SM net buying, last {HRS}h", 1), ("sm_sells", f"SM net selling, last {HRS}h", -1)):
        L += [f"## {title}", "",
              "| # | Coin | SM net | SM buy/sell wallets | All wallets net | MCap | SM wallets | CA |",
              "|---|---|---|---|---|---|---|---|"]
        for i, t in enumerate(s[key][:15], 1):
            who = t["sm_net_buyer_names"] if sign > 0 else t["sm_net_seller_names"]
            L.append(f"| {i} | {t['symbol'][:14]} | {usd(t['sm_net_usd'])} | {t['sm_net_buyers']}/{t['sm_net_sellers']} | "
                     f"{usd(t['net_usd'])} | {usd(t['approx_mcap'])} | {'、'.join(short(n) for n in who[:3])} | `{t['address']}` |")
        if not s[key]:
            L.append("| — | | | | | | | |")
        L.append("")
L += ["## Sub-$500k screen", "",
      "Coins under $500k that followed wallets are net buying, checked live against the gates. "
      "Coins SM wallets net bought are checked first. "
      "Gate 1 (catalyst still ahead) needs a human read; see the analyst notes.", "",
      f"| Coin | MCap | ATH | Liq | Flow {HRS}h | Flow 6h | Net buy/sell wallets | SM buy/sell | Chart | Flow | Structure | CA |",
      "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for x in screen:
    L.append(f"| {x['symbol']} | {usd(x['mcap'])} | {usd(x['ath_mcap'])} | {usd(x['liquidity'])} | {usd(x['flow_net_usd'])} | "
             f"{usd(x['flow_6h_net_usd'])} | {x['net_buyers']}/{x['net_sellers']} | "
             f"{x.get('sm_net_buyers', 0)}/{x.get('sm_net_sellers', 0)} | {ok(x['gate_chart'])} | {ok(x['gate_flow'])} | "
             f"{ok(x['gate_structure'])} | `{x['address']}` |")
if not screen:
    L.append("| — | | | | | | | | | | | |")
L.append("")
for key, title in (("top_buy", "Top 50 bought"), ("top_sell", "Top 50 sold")):
    L += [f"## {title}", "",
          "| # | Coin | Bought | Sold | Net | Buy/sell wallets | SM net buy/sell | Main wallets | CA |",
          "|---|---|---|---|---|---|---|---|---|"]
    for i, t in enumerate(s[key], 1):
        sym = t["symbol"][:14] + (" ⚠️ not a meme" if t.get("non_meme") else "")
        L.append(f"| {i} | {sym} | {usd(t['buy_usd'])} | {usd(t['sell_usd'])} | {usd(t['net_usd'])} | "
                 f"{t['buy_wallets']}/{t['sell_wallets']} | {t.get('sm_net_buyers', 0)}/{t.get('sm_net_sellers', 0)} | "
                 f"{'、'.join(nm(w) for w in t['top_wallets'][:2])} | `{t['address']}` |")
    L.append("")
L += ["## Method", "",
      f"- Source: GMGN `portfolio activity` for every wallet in [`smart-money/{LIST}`](../../smart-money/{LIST}); amounts are GMGN's USD value per trade.",
      ("- Excluded: SOL and liquid-staked SOL, stablecoins, wrapped BTC/ETH, tokenized stocks, and tokens that were only a routing hop inside a swap." if CHAIN == "sol" else
       "- Excluded: BNB and WBNB, stablecoins (USDT, USDC, BUSD, FDUSD, USD1), BTCB, Binance-peg ETH, and tokens that were only a routing hop inside a swap."),
      "- \"Main wallets\" are the biggest buyers in the bought table and the biggest sellers in the sold table.",
      "- SM wallets are the group picked in [smart-money/README.md](../../smart-money/README.md#sm-super-smart-wallets): "
      "over $100K profit, fewer than 10 coins a day, average hold over 3 days. A wallet counts as a net buyer or seller "
      "of a coin when its net is more than $200 (24h tables) or $300 (7-day table).",
      "- Wallet names are my own labels, not verified facts about anyone. Nothing here is financial advice.", ""]
open(os.path.join(HERE, "reports", f"{DATE}{SUFFIX}.md"), "w", encoding="utf8").write("\n".join(L))

data = {k: v for k, v in s.items() if k != "pool"}
data["screen"] = screen
if smj is not None:
    data["sm_positions"] = smj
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
