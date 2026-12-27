#!/usr/bin/env python3
"""Write the wallet report for both chains, reports/STAMP.md and data/STAMP.json, and refresh reports/README.md.

usage: report.py WORKDIR STAMP     STAMP = YYYY-MM-DD-HHMM, Beijing time the window ends

The report has three parts only (since 2026-12-27): the narrative now and what could be big next; my top five with a review of the
last five; and every coin the wallets traded most, with its CA, its age, what it is doing and how the wallets did with it.

WORKDIR holds one folder per chain (sol/, bsc/) with summary.json, screen.json and sm.json, an optional live.json (from
recheck.py) and notes.md, written by hand:

    ## Note
    One line under the header, only when something about this run needs saying (optional).

    ## Now
    What the wallets trade now, in two to four short bullets.

    ## Next
    Narratives that could become big, one bullet each: the date or the sign to wait for, and the coin.

    ## Five
    One or two sentences above the top five: which of my checks they pass (optional).

    ## Review
    上期判断复盘｜这次学到了什么, three or four short sentences in Chinese with a link to the previous report (see CLAUDE.md).

    ## Coins

    ### <contract address>
    What is new with this coin in this window, one or two sentences (optional). It is printed after its "About" text.

The top five and how the last five did come from diary/picks/picks.json (picks.py), the "About" texts from data/about.json (about.py).
"""
import glob, json, os, re, sys, time
from common import HERE, REPO, CHAIN_NAME, THEMES, NONMEME_PREFIX, guess_theme
import coins
sys.path.insert(0, os.path.join(REPO, "diary", "picks"))
import picks  # noqa: E402

WORK, STAMP = sys.argv[1], sys.argv[2]
load, key = coins.load, coins.key
S = coins.summaries(WORK)
CHAINS = list(S)
FLOW = coins.flows(WORK)
SCREEN = {c: load(os.path.join(WORK, c, "screen.json"), []) for c in CHAINS}
SMJ = {c: load(os.path.join(WORK, c, "sm.json")) for c in CHAINS}
LIVE = load(os.path.join(WORK, "live.json"), {})
CREATED = load(os.path.join(HERE, "data", "created.json"), {})   # "chain:address" -> unix time, from created.py
ABOUT = load(os.path.join(HERE, "data", "about.json"), {})       # "chain:address" -> {"text", "theme", ...}, written by hand
first = S[CHAINS[0]]


def usd(x, sign=False):
    a = abs(x)
    v = f"{a/1e6:.2f}M" if a >= 1e6 else f"{a/1000:.0f}k" if a >= 1e5 else f"{a/1000:.1f}k" if a >= 1000 else f"{a:.0f}"
    return ("−" if x < 0 else "+" if sign and x > 0 else "") + "$" + v


# ---- market data: the latest live check wins, else the last trade in the window ----
MARKET, POS = {}, {}
for c in CHAINS:
    for p in (SMJ[c] or {}).get("positions", []):
        POS[key(c, p["address"])] = MARKET[key(c, p["address"])] = p
    for x in SCREEN[c]:
        MARKET[key(c, x["address"])] = x
for v in LIVE.values():
    if isinstance(v, dict) and v.get("address") and not v.get("not_meme"):
        MARKET[key(v.get("chain") or ("bsc" if v["address"].startswith("0x") else "sol"), v["address"])] = v


def price(k):
    return float((MARKET.get(k) or {}).get("price") or (FLOW.get(k) or {}).get("px") or 0)


def mcap(k):
    m, f = MARKET.get(k), FLOW.get(k) or {}
    try:
        return (m or {}).get("mcap") or float(f.get("px") or 0) * float(f.get("supply") or 0)
    except ValueError:
        return 0


# the previous report: market caps and flows, for "since the last report"
PREV, PREV_FLOWS = {}, {}
files = sorted(p for p in glob.glob(os.path.join(HERE, "data", "20??-??-??-????.json")) if os.path.basename(p)[:-5] < STAMP)
if files:
    d = load(files[-1])
    for c in CHAINS:
        dc = d.get(c) or {}
        PREV_FLOWS[c] = {key(c, a)[1]: f for a, f in (dc.get("all_flows") or {}).items()}
        for t in dc.get("top_buy", []) + dc.get("top_sell", []) + dc.get("sm_buys", []) + dc.get("sm_sells", []):
            if t.get("approx_mcap"):
                PREV.setdefault(key(c, t["address"]), t["approx_mcap"])
        for x in dc.get("screen", []) + (dc.get("sm_positions") or {}).get("positions", []):
            PREV[key(c, x["address"])] = x["mcap"]
    for x in (d.get("live") or {}).values():
        if isinstance(x, dict) and x.get("address") and x.get("mcap"):
            PREV[key(x.get("chain") or ("bsc" if x["address"].startswith("0x") else "sol"), x["address"])] = x["mcap"]


def age(k):
    ts = CREATED.get(f"{k[0]}:{k[1]}") or (MARKET.get(k) or {}).get("created")
    if not ts:
        return "age unknown"
    d = max(0, ((MARKET.get(k) or {}).get("checked_at") or first["now"]) - int(ts)) / 86400   # at the time of the price
    if d < 1 / 24 * 1.5:
        return "1 hour"
    return f"{d * 24:.0f} hours" if d < 1 else f"{d:.1f} days" if d < 10 else f"{d:.0f} days"


# ---- topics: what share of the wallets' trading went where ----
def theme_of(k, sym):
    if NONMEME_PREFIX.get(k[1][:6]):
        return None
    return (ABOUT.get(f"{k[0]}:{k[1]}") or {}).get("theme") or guess_theme(sym, k[1])


def topics(flows_):
    t, total = {}, 0
    for k, f in flows_:
        v, th = f["b"] + f["s"], theme_of(k, f.get("sym"))
        total += v
        if th and th != "unclear":
            t[th] = t.get(th, 0) + v
    return {th: v / total * 100 for th, v in t.items()} if total else {}


now_, then_ = topics(FLOW.items()), topics(((c, a), f) for c, fl in PREV_FLOWS.items() for a, f in fl.items())
TOPICS = " · ".join(f"{THEMES[th].split(' (')[0]} {v:.0f}%" + (f" (was {then_.get(th, 0):.0f}%)" if then_ else "")
                    for th, v in sorted(now_.items(), key=lambda x: -x[1])[:5])

# ---- the notes ----
path = os.path.join(WORK, "notes.md")
notes = open(path, encoding="utf8").read() if os.path.exists(path) else ""
part = {m[1].strip(): m[2].strip() for m in re.finditer(r"^## ([^\n]+)\n(.*?)(?=^## |\Z)", notes, flags=re.M | re.S)}
NEWS = {}
for block in re.split(r"^### ", part.get("Coins", ""), flags=re.M)[1:]:
    head, _, body = block.partition("\n")
    a = head.split("|")[0].strip()
    NEWS[key("bsc" if a.startswith("0x") else "sol", a)] = body.strip()


def text(k):
    about = (ABOUT.get(f"{k[0]}:{k[1]}") or {}).get("text") or "About: not written yet."
    return about + (" " + NEWS[k] if NEWS.get(k) else "")


def wallets(k):
    return coins.wallet_line(k[0], FLOW.get(k), price(k), POS.get(k))


def coin(chain, addr):   # for the top five
    k = key(chain, addr)
    return {"head": f"{age(k)} · {CHAIN_NAME[chain]}", "text": text(k), "wallets": wallets(k)}


# ---- the report ----
d_ = picks.load()
FIVE = [key(p["chain"], p["address"]) for p in picks.picks_in(d_, picks.of(d_, "wallet")[-1])]
SHOW = coins.select(WORK, skip=FIVE, most=coins.MAX_COINS)
total = lambda f: sum(S[c][f] for c in CHAINS)
hrs = round((first["now"] - first["cutoff"]) / 3600)
at = [(MARKET.get(k) or {}).get("checked_at") or first["now"] for k in FIVE + SHOW]
at = picks.bj(max(at), "%H:%M") if max(at) - min(at) < 600 else f"{picks.bj(min(at), '%H:%M')} to {picks.bj(max(at), '%H:%M')}"
L = [f"# Smart-money flow · {STAMP[:10]} {STAMP[11:13]}:{STAMP[13:15]} Beijing", "",
     f"The {hrs} hours before {STAMP[11:13]}:{STAMP[13:15]}, Solana and BSC. {total('wallets_active')} of {total('wallets_scanned'):,} followed wallets traded: "
     f"bought {usd(total('total_buy_usd'))}, sold {usd(total('total_sell_usd'))}. SM wallets: {usd(total('sm_buy_usd') - total('sm_sell_usd'), True)}." + f" Prices from {at}.", "",
     *([part["Note"], ""] if part.get("Note") else []),
     "## 1. The narrative", "", "### Now", "", part.get("Now", "_not written yet_"), "", f"Share of the wallets' trading: {TOPICS}.", "",
     "### Could be big next", "", part.get("Next", "_not written yet_"), "",
     "## 2. My top five", "", *([part["Five"], ""] if part.get("Five") else [])]
L += picks.five(d_, "wallet", coin)
L += ["### 上期判断复盘｜这次学到了什么", ""] + picks.review(d_, "wallet", zh=True) + [part.get("Review", "_not written yet_"), ""]
mine = [p for p in picks.group(d_, "wallet") if p["t"] < picks.of(d_, "wallet")[-1]["t"]]   # without the ones that start now
sc = [("This report's picks", picks.score(mine)), ("My four lists of December 21 to 25", picks.score(picks.group(d_, "chat")))]
L += ["**Score so far.** " + " ".join(f"{n}: {picks.score_line(s)}" for n, s in sc if s) + " [All picks](../../diary/picks/README.md)", ""]
L += [f"## 3. The other coins · {len(SHOW)}", "",
      "The coins the wallets traded most, SM wallets counted double. The change is since the last report. \"Now\" is each wallet's result at the last price.", ""]
for k in SHOW:
    f, mc = FLOW[k], mcap(k)
    ch = f" ({(mc / PREV[k] - 1) * 100:+.0f}%)" if PREV.get(k) and mc else ""
    sym = (MARKET.get(k) or {}).get("symbol") or f["sym"] or k[1][:6]
    L += [f"### {sym} · {usd(mc)}{ch} · {age(k)} · {CHAIN_NAME[k[0]]}", "", f"`{f['address']}`", "", text(k), "", f"**Wallets:** {wallets(k)}", ""]
bad = [f"{CHAIN_NAME[c]}: {S[c]['wallets_error']} wallets could not be read." for c in CHAINS if S[c]["wallets_error"]]
L += ["---", "", " ".join(bad + [f"Every other coin and all numbers: [data](../data/{STAMP}.json) · [how this is made](../README.md) · not financial advice."]), ""]
open(os.path.join(HERE, "reports", f"{STAMP}.md"), "w", encoding="utf8").write("\n".join(L))
missing = [f"{k[0]}:{k[1]}" for k in FIVE + SHOW if f"{k[0]}:{k[1]}" not in ABOUT]
print(f"{STAMP}: {len(SHOW)} coins and {len(FIVE)} picks, {sum(map(len, L)):,} characters", "| no About text:" if missing else "", *missing)

# ---- everything behind it, for the next run ----
data = {"stamp": STAMP, "cutoff": first["cutoff"], "now": first["now"]}
for c in CHAINS:
    data[c] = {a: v for a, v in S[c].items() if a not in ("pool", "all_flows")}
    keep = {k[1] for k in FIVE + SHOW if k[0] == c}
    data[c]["all_flows"] = {a: v if key(c, a)[1] in keep else {x: y for x, y in v.items() if x != "w"} for a, v in S[c]["all_flows"].items()}
    data[c]["screen"] = SCREEN[c]
    if SMJ[c] is not None:
        data[c]["sm_positions"] = SMJ[c]
data["live"] = LIVE
json.dump(data, open(os.path.join(HERE, "data", f"{STAMP}.json"), "w"), ensure_ascii=False, indent=1)

# index: combined runs first, then the older one-report-per-chain days
names = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, "reports", "20*.md"))}
runs = sorted((n for n in names if re.fullmatch(r"\d{4}-\d\d-\d\d-\d{4}", n)), reverse=True)
old = sorted({n[:10] for n in names if n not in runs}, reverse=True)


def pdf_link(n):   # phone PDFs were only made up to the 2026-12-26 05:13 run
    return f"[PDF](pdf/{n}.pdf)" if os.path.exists(os.path.join(HERE, "reports", "pdf", n + ".pdf")) else "—"


idx = ["# Reports", "", "Newest first. Every 12 hours, one report covers both chains. "
       "Runs up to 2026-12-26 05:13 also have a phone PDF.", "",
       "| Run (Beijing) | Report | PDF |", "|---|---|---|"]
idx += [f"| {r[:10]} {r[11:13]}:{r[13:15]} | [Solana + BSC]({r}.md) | {pdf_link(r)} |" for r in runs]
if old:
    idx += ["", "## Earlier: one report per chain per day", "", "| Date | Solana | BSC |", "|---|---|---|"]
    for d in old:
        idx.append("| " + " | ".join([d] + [f"[{t}]({n}.md) · [PDF](pdf/{n}.pdf)" if n in names else "—" for t, n in (("Solana", d), ("BSC", d + "-bsc"))]) + " |")
open(os.path.join(HERE, "reports", "README.md"), "w", encoding="utf8").write("\n".join(idx) + "\n")
