#!/usr/bin/env python3
"""Write one report for both chains: reports/STAMP.md and data/STAMP.json, and refresh reports/README.md.

usage: report.py WORKDIR STAMP     STAMP = YYYY-MM-DD-HHMM, Beijing time the window ends
WORKDIR holds one folder per chain (sol/, bsc/) with summary.json, screen.json and sm.json,
and an optional notes.md that is inserted as the analyst notes.
"""
import glob, json, os, re, sys, time
from common import HERE, CHAIN_NAME

WORK, STAMP = sys.argv[1], sys.argv[2]
CHAINS = [c for c in ("sol", "bsc") if os.path.exists(os.path.join(WORK, c, "summary.json"))]
LIST = {"sol": "solana.csv", "bsc": "evm.csv"}


def load(c, name, default=None):
    p = os.path.join(WORK, c, name)
    return json.load(open(p)) if os.path.exists(p) else default


S = {c: load(c, "summary.json") for c in CHAINS}
SCREEN = {c: load(c, "screen.json", []) for c in CHAINS}
SMJ = {c: load(c, "sm.json") for c in CHAINS}
notes_path = os.path.join(WORK, "notes.md")
notes = open(notes_path, encoding="utf8").read().strip() if os.path.exists(notes_path) else "_No analyst notes for this run._"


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
CN = {c: CHAIN_NAME[c] for c in CHAINS}
first = S[CHAINS[0]]
HRS = round((first["now"] - first["cutoff"]) / 3600)
L = [f"# Smart-money flow · {STAMP[:10]} {STAMP[11:13]}:{STAMP[13:15]} Beijing", "",
     f"Window: Beijing {bj(first['cutoff'])} → {bj(first['now'])} ({HRS}h), both chains.", "",
     "| | " + " | ".join(CN[c] for c in CHAINS) + " |", "|---|" + "---|" * len(CHAINS),
     "| Followed wallets scanned / traded | " + " | ".join(f"{S[c]['wallets_scanned']:,} / {S[c]['wallets_active']}" for c in CHAINS) + " |",
     "| Memecoins bought / sold | " + " | ".join(f"{usd(S[c]['total_buy_usd'])} / {usd(S[c]['total_sell_usd'])}" for c in CHAINS) + " |",
     "| **Net** | " + " | ".join(f"**{usd(S[c]['total_buy_usd'] - S[c]['total_sell_usd'])}**" for c in CHAINS) + " |",
     "| SM wallets traded | " + " | ".join(f"{S[c]['sm_active']} of {S[c]['sm_total']}" for c in CHAINS) + " |",
     "| SM bought / sold | " + " | ".join(f"{usd(S[c]['sm_buy_usd'])} / {usd(S[c]['sm_sell_usd'])}" for c in CHAINS) + " |",
     "| **SM net** | " + " | ".join(f"**{usd(S[c]['sm_buy_usd'] - S[c]['sm_sell_usd'])}**" for c in CHAINS) + " |", ""]
for c in CHAINS:
    if S[c]["wallets_capped"]:
        L += [f"{CN[c]}: only the latest 6,000 trades were counted for {', '.join(S[c]['wallets_capped'])}.", ""]
    if S[c]["wallets_error"]:
        L += [f"{CN[c]}: {S[c]['wallets_error']} wallets could not be read.", ""]
L += ["## Analyst notes", "", notes, ""]

# SM positions over 7 days, both chains in one table
days = next((SMJ[c]["days"] for c in CHAINS if SMJ[c]), 7)
L += [f"## SM positions, last {days} days", "",
      "SM wallets hold for days, so one window of trades misses most of what they do. These are the coins that at least "
      f"2 SM wallets net bought over the last {days} days (or 1 put in $5k+), checked live for whether they still hold. "
      + " ".join(f"{CN[c]}: {SMJ[c]['sm_active']} of {SMJ[c]['sm_total']} SM wallets traded in the {days} days." for c in CHAINS if SMJ[c])
      + " \"Holding\" means the wallet still has at least 20% of what it net bought. "
      "\"vs SM entry\" compares today's market cap with the SM wallets' average buy price. "
      "SM flow ✅ means at least 2 SM wallets still hold and more hold than net sold.", "",
      "| Chain | Coin | MCap | SM entry MCap | vs SM entry | SM holding / bought | SM net sellers | SM net | First SM buy | SM wallets holding | Chart | SM flow | Structure | CA |",
      "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
n = 0
for c in CHAINS:
    for x in (SMJ[c] or {}).get("positions", []):
        hold = [w["name"] for w in x["wallets"] if w["still_holding"]]
        L.append(f"| {CN[c]} | {x['symbol']} | {usd(x['mcap'])} | {usd(x['sm_avg_entry_mcap'])} | {pct(x['vs_sm_entry'])} | "
                 f"{x['sm_holding']}/{x['sm_buyers']} | {x['sm_sellers']} | {usd(x['sm_net_usd_7d'])} | "
                 f"{bj(x['sm_first_buy']) if x['sm_first_buy'] else '?'} | {'、'.join(short(n_) for n_ in hold[:3]) or '—'} | "
                 f"{ok(x['gate_chart'])} | {ok(x['gate_flow_sm'])} | {ok(x['gate_structure'])} | `{x['address']}` |")
        n += 1
if not n:
    L.append("| — | | | | | | | | | | | | | |")
L.append("")

# SM net buying / selling in the window, both chains
for key, title, sign in (("sm_buys", f"SM net buying, last {HRS}h", 1), ("sm_sells", f"SM net selling, last {HRS}h", -1)):
    rows = [(c, t) for c in CHAINS for t in S[c].get(key, [])]
    rows.sort(key=lambda r: ((r[1]["sm_net_buyers"] - r[1]["sm_net_sellers"]) * sign, r[1]["sm_net_usd"] * sign), reverse=True)
    L += [f"## {title}", "",
          "| # | Chain | Coin | SM net | SM buy/sell wallets | All wallets net | MCap | SM wallets | CA |",
          "|---|---|---|---|---|---|---|---|---|"]
    for i, (c, t) in enumerate(rows[:20], 1):
        who = t["sm_net_buyer_names"] if sign > 0 else t["sm_net_seller_names"]
        L.append(f"| {i} | {CN[c]} | {t['symbol'][:14]} | {usd(t['sm_net_usd'])} | {t['sm_net_buyers']}/{t['sm_net_sellers']} | "
                 f"{usd(t['net_usd'])} | {usd(t['approx_mcap'])} | {'、'.join(short(n_) for n_ in who[:3])} | `{t['address']}` |")
    if not rows:
        L.append("| — | | | | | | | | |")
    L.append("")

L += ["## Sub-$500k screen", "",
      "Coins under $500k that followed wallets are net buying, checked live against the gates. "
      "Coins SM wallets net bought are checked first. "
      "Gate 1 (catalyst still ahead) needs a human read; see the analyst notes.", "",
      f"| Chain | Coin | MCap | ATH | Liq | Flow {HRS}h | Flow 6h | Net buy/sell wallets | SM buy/sell | Chart | Flow | Structure | CA |",
      "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
n = 0
for c in CHAINS:
    for x in SCREEN[c]:
        L.append(f"| {CN[c]} | {x['symbol']} | {usd(x['mcap'])} | {usd(x['ath_mcap'])} | {usd(x['liquidity'])} | {usd(x['flow_net_usd'])} | "
                 f"{usd(x['flow_6h_net_usd'])} | {x['net_buyers']}/{x['net_sellers']} | "
                 f"{x.get('sm_net_buyers', 0)}/{x.get('sm_net_sellers', 0)} | {ok(x['gate_chart'])} | {ok(x['gate_flow'])} | "
                 f"{ok(x['gate_structure'])} | `{x['address']}` |")
        n += 1
if not n:
    L.append("| — | | | | | | | | | | | | |")
L.append("")

TOP = 30
for key, title in (("top_buy", f"Top {TOP} bought"), ("top_sell", f"Top {TOP} sold")):
    L += [f"## {title}", ""]
    for c in CHAINS:
        L += [f"### {CN[c]}", "",
              "| # | Coin | Bought | Sold | Net | Buy/sell wallets | SM net buy/sell | Main wallets | CA |",
              "|---|---|---|---|---|---|---|---|---|"]
        for i, t in enumerate(S[c][key][:TOP], 1):
            sym = t["symbol"][:14] + (" ⚠️ not a meme" if t.get("non_meme") else "")
            L.append(f"| {i} | {sym} | {usd(t['buy_usd'])} | {usd(t['sell_usd'])} | {usd(t['net_usd'])} | "
                     f"{t['buy_wallets']}/{t['sell_wallets']} | {t.get('sm_net_buyers', 0)}/{t.get('sm_net_sellers', 0)} | "
                     f"{'、'.join(nm(w) for w in t['top_wallets'][:2])} | `{t['address']}` |")
        if not S[c][key]:
            L.append("| — | | | | | | | | |")
        L.append("")

L += ["## Method", "",
      "- Source: GMGN `portfolio activity` for every wallet in "
      + " and ".join(f"[`smart-money/{LIST[c]}`](../../smart-money/{LIST[c]}) ({CN[c]})" for c in CHAINS)
      + "; amounts are GMGN's USD value per trade. The window starts where the previous run ended.",
      "- Excluded as not memes: SOL and liquid-staked SOL, BNB and WBNB, stablecoins, wrapped BTC/ETH, tokenized stocks "
      "and pre-IPO shares, and tokens that were only a routing hop inside a swap.",
      "- \"Main wallets\" are the biggest buyers in the bought tables and the biggest sellers in the sold tables.",
      "- SM wallets are the group picked in [smart-money/README.md](../../smart-money/README.md#sm-super-smart-wallets): "
      "over $100K profit, fewer than 10 coins a day, average hold over 3 days. A wallet counts as a net buyer or seller "
      "of a coin when its net is more than $200 (window tables) or $300 (7-day table).",
      "- BSC: flap.sh contracts end in `7777` and four.meme contracts end in `4444`. Names repeat across contracts, so check the CA.",
      "- Wallet names are my own labels, not verified facts about anyone. Nothing here is financial advice.", ""]
open(os.path.join(HERE, "reports", f"{STAMP}.md"), "w", encoding="utf8").write("\n".join(L))

data = {"stamp": STAMP, "cutoff": first["cutoff"], "now": first["now"]}
for c in CHAINS:
    data[c] = {k: v for k, v in S[c].items() if k != "pool"}
    data[c]["screen"] = SCREEN[c]
    if SMJ[c] is not None:
        data[c]["sm_positions"] = SMJ[c]
json.dump(data, open(os.path.join(HERE, "data", f"{STAMP}.json"), "w"), ensure_ascii=False, indent=1)

# index: combined runs first, then the older one-report-per-chain days
names = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, "reports", "20*.md"))}
runs = sorted((n_ for n_ in names if re.fullmatch(r"\d{4}-\d\d-\d\d-\d{4}", n_)), reverse=True)
old = sorted({n_[:10] for n_ in names if n_ not in runs}, reverse=True)
idx = ["# Reports", "", "Newest first. Every 12 hours, one report covers both chains. "
       "On a phone, the PDF is easier to read: tap PDF, then the file opens in GitHub's viewer.", "",
       "| Run (Beijing) | Report | PDF |", "|---|---|---|"]
idx += [f"| {r[:10]} {r[11:13]}:{r[13:15]} | [Solana + BSC]({r}.md) | [PDF](pdf/{r}.pdf) |" for r in runs]
if old:
    idx += ["", "## Earlier: one report per chain per day", "", "| Date | Solana | BSC |", "|---|---|---|"]
    for d in old:
        idx.append(f"| {d} | " + (f"[Solana]({d}.md) · [PDF](pdf/{d}.pdf)" if d in names else "—") + " | "
                   + (f"[BSC]({d}-bsc.md) · [PDF](pdf/{d}-bsc.pdf)" if f"{d}-bsc" in names else "—") + " |")
idx.append("")
open(os.path.join(HERE, "reports", "README.md"), "w", encoding="utf8").write("\n".join(idx))
print("wrote", STAMP)
