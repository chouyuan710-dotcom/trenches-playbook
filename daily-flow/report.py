#!/usr/bin/env python3
"""Write the wallet report for both chains, reports/STAMP.md and data/STAMP.json, and refresh reports/README.md.

usage: report.py WORKDIR STAMP     STAMP = YYYY-MM-DD-HHMM, Beijing time the window ends

The report has three parts only (since 2026-12-27): the narrative now and what could be big next; my top five with a review of the
last five; and EVERY coin the followed wallets traded in the last 24 hours, with its CA, its age, what it is doing and how every
wallet did with it. The owner's fixed rule: no coin is left out. The bigger coins get a full paragraph, the others one line.

WORKDIR holds one folder per chain (sol/, bsc/) with summary.json, screen.json and sm.json, dex.json (prices.py), an optional
live.json (from recheck.py) and notes.md, written by hand:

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
from common import HERE, REPO, CHAIN_NAME, RUDE_NAME, THEMES, guess_theme, non_meme, printable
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
INFO = load(os.path.join(HERE, "data", "coin-info.json"), {})    # "chain:address" -> X link and website, from about.py --fetch
first = S[CHAINS[0]]


def usd(x, sign=False):
    a = abs(x)
    v = f"{a/1e6:.2f}M" if a >= 1e6 else f"{a/1000:.0f}k" if a >= 1e5 else f"{a/1000:.1f}k" if a >= 1000 else f"{a:.0f}"
    return ("−" if x < 0 else "+" if sign and x > 0 else "") + "$" + v


# ---- market data: the newest of the live check, DexScreener and the run's own checks wins, else the last trade in the window ----
MARKET, POS = {}, {}
for c in CHAINS:
    for p in (SMJ[c] or {}).get("positions", []):
        POS[key(c, p["address"])] = MARKET[key(c, p["address"])] = p
    for x in SCREEN[c]:
        MARKET[key(c, x["address"])] = x
for v in LIVE.values():
    if isinstance(v, dict) and v.get("address") and not v.get("not_meme"):
        MARKET[key(v.get("chain") or ("bsc" if v["address"].startswith("0x") else "sol"), v["address"])] = v
DEX = coins.dex(WORK)
for k in FLOW:
    d, m = DEX.get("%s:%s" % k), MARKET.get(k) or {}
    if d and d["price"] and (m.get("checked_at") or first["now"]) < (d.get("at") or DEX["at"]):
        MARKET[k] = {"symbol": d["symbol"], "price": d["price"], "mcap": d["mcap"], "created": m.get("created") or d["opened"], "checked_at": d.get("at") or DEX["at"]}


def price(k):
    return float((MARKET.get(k) or {}).get("price") or 0)


def mcap(k):
    m, f = MARKET.get(k), FLOW.get(k) or {}
    try:
        return (m or {}).get("mcap") or float(f.get("px") or 0) * float(f.get("supply") or 0)
    except ValueError:
        return 0


# the previous report's flows, for the topics' "was"
PREV_FLOWS = {}
files = sorted(p for p in glob.glob(os.path.join(HERE, "data", "20??-??-??-????.json")) if os.path.basename(p)[:-5] < STAMP)
if files:
    d = load(files[-1])
    for c in CHAINS:
        PREV_FLOWS[c] = {key(c, a)[1]: f for a, f in ((d.get(c) or {}).get("all_flows") or {}).items()}


def seconds(k):
    """Age of a coin in seconds at the time of its price, or None."""
    ts = CREATED.get("%s:%s" % k) or (MARKET.get(k) or {}).get("created") or (DEX.get("%s:%s" % k) or {}).get("opened")
    return max(0, ((MARKET.get(k) or {}).get("checked_at") or first["now"]) - int(ts)) if ts else None


def age(k):
    d = seconds(k)
    if d is None:
        return "age unknown"
    d /= 86400
    if d < 1 / 24 * 1.5:
        return "1 hour"
    return f"{d * 24:.0f} hours" if d < 1 else f"{d:.1f} days" if d < 10 else f"{d:.0f} days"


# ---- topics: what share of the wallets' trading went where ----
def theme_of(k, sym):
    if non_meme(k[1], sym):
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
SHOW = coins.everything(WORK, skip=FIVE)       # every coin, most important first
FULL = [k for k in SHOW if coins.is_full(FLOW[k])]
LINES = [k for k in SHOW if not coins.is_full(FLOW[k]) and not coins.is_dust(FLOW[k])]
DUST = [k for k in SHOW if not coins.is_full(FLOW[k]) and coins.is_dust(FLOW[k])]
OTHER = sorted((k for k in FLOW if coins.other_token(WORK, k, FLOW)), key=lambda k: -FLOW[k]["b"] - FLOW[k]["s"])
total = lambda f: sum(S[c][f] for c in CHAINS)
hrs = round((first["now"] - first["cutoff"]) / 3600)
at = [MARKET[k].get("checked_at") or first["now"] for k in FIVE + SHOW if MARKET.get(k)] or [first["now"]]
at = picks.bj(max(at), "%H:%M") if max(at) - min(at) < 600 else f"{picks.bj(min(at), '%H:%M')} to {picks.bj(max(at), '%H:%M')}"
L = [f"# Smart-money flow · {STAMP[:10]} {STAMP[11:13]}:{STAMP[13:15]} Beijing", "",
     f"The {hrs} hours before {STAMP[11:13]}:{STAMP[13:15]}, Solana and BSC. {total('wallets_active')} of {total('wallets_scanned'):,} followed wallets traded {len(FLOW):,} coins: "
     f"bought {usd(total('total_buy_usd'))}, sold {usd(total('total_sell_usd'))}. SM wallets bought {usd(total('sm_buy_usd'))}, sold {usd(total('sm_sell_usd'))}." + f" Prices from {at}.", "",
     *([part["Note"], ""] if part.get("Note") else []),
     "## 1. The narrative", "", "### Now", "", part.get("Now", "_not written yet_"), "", f"Share of the wallets' trading: {TOPICS}.", "",
     "### Could be big next", "", part.get("Next", "_not written yet_"), "",
     "## 2. My top five", "", *([part["Five"], ""] if part.get("Five") else [])]
L += picks.five(d_, "wallet", coin)
L += ["### 上期判断复盘｜这次学到了什么", ""] + picks.review(d_, "wallet", zh=True) + [part.get("Review", "_not written yet_"), ""]
mine = [p for p in picks.group(d_, "wallet") if p["t"] < picks.of(d_, "wallet")[-1]["t"]]   # without the ones that start now
sc = [("This report's picks", picks.score(mine)), ("My four lists of December 21 to 25", picks.score(picks.group(d_, "chat")))]
L += ["**Score so far.** " + " ".join(f"{n}: {picks.score_line(s)}" for n, s in sc if s) + " [All picks](../../diary/picks/README.md)", ""]


def name(k):
    """Ticker, and the full name when it says more. Names that must not be printed stay out; the CA is there."""
    d = DEX.get("%s:%s" % k) or {}
    raw = FLOW[k]["sym"] or d.get("symbol") or (MARKET.get(k) or {}).get("symbol") or ""
    sym, full_ = printable(raw), printable(d.get("name"))
    plain = lambda s: re.sub(r"\W+", "", s).lower()
    return sym or (k[1][:6] if not raw else "(name not printed)"), full_ if sym and full_ and plain(full_) != plain(sym) else ""


def cap(k):
    """Market cap with its change over 24 hours; coins younger than a day have no such change."""
    m, d, s = MARKET.get(k), DEX.get("%s:%s" % k) or {}, seconds(k)
    if not m and not d:
        return "price unknown"
    if not m or not mcap(k):
        return "no pool left"
    ch = f" ({d['h24']:+.0f}%)" if isinstance(d.get("h24"), (int, float)) and s and s >= 86400 else ""
    return usd(mcap(k)) + ch


def brief(k):
    """The coin's About text for the one-line coins: as many whole sentences as fit in 230 characters, at least the first."""
    parts = [p.strip() for p in re.split(r"(?<=[a-z0-9)\"”’']\.) |(?<=。)", (ABOUT.get("%s:%s" % k) or {}).get("text") or "") if p.strip()]
    s = parts[0] if parts else ""
    for p in parts[1:]:
        if len(s) + len(p) >= 230:
            break
        s += " " + p
    s = s if len(s) <= 230 else s[:230].rsplit(" ", 1)[0] + " …"
    return s + ("" if not s or s[-1] in ".。…!?" else ".")


# hosts that are not a project's own site: networks, launchpads, news, code pages
NO_SITE = re.compile(r"(^|\.)(x|twitter|tiktok|douyin|youtube|youtu|instagram|facebook|reddit|google|github|pump|axiom|dexscreener|t|discord|qq|linktr|telegram|xhslink|weibo|"
                     r"bilibili|wikipedia|bit|solscan|bscscan|gmgn|stonkfun|bonk|letsbonk|bonkit|bags|flap|four|antgentic|medium|substack|luma|warosu|yahoo|livedoor)"
                     r"\.(com|be|me|gg|ee|fun|trade|org|io|ly|cn|tv|ai|net|xyz|app|fm|sh|meme|co\.jp)$|\b18\b|porn|xxx|nsfw")


def source(k):
    """The coin's own X post or account, and its site as plain text, for a coin without an About text. Nobody has checked these."""
    if name(k)[0].startswith("(name not"):
        return ""   # a name that is not printed: no links either, the CA is enough
    d, i, out_ = DEX.get("%s:%s" % k) or {}, INFO.get("%s:%s" % k) or {}, []
    x = (d.get("x") or [None])[0] or i.get("twitter") or ""
    m = re.fullmatch(r"(?:https?://(?:www\.|mobile\.)?(?:x|twitter)\.com/)?@?((\w{1,15})(?:/status/\d+)?|i/communities/\d+)/?(?:\?.*)?", x.strip())
    if m and not (m[2] and (RUDE_NAME.search(m[2]) or m[2].lower() in ("search", "home", "notifications", "explore"))):
        out_.append(f"[{'X post' if '/status/' in m[1] else 'X community' if not m[2] else 'X'}](https://x.com/{m[1]})")
    host = re.sub(r"^www\.", "", (re.match(r"https?://([^/?#\s]+)", ((d.get("web") or [None])[0] or i.get("website") or "").strip().lower()) or [None, ""])[1])
    if host and re.fullmatch(r"[a-z0-9.-]{4,40}", host) and not NO_SITE.search(host) and not RUDE_NAME.search(host):
        out_.append(f"site {host}")
    return " · ".join(out_)


L += [f"## 3. Every coin our wallets traded in {hrs} hours · {len(SHOW) + len(FIVE):,}", "",
      f"Sorted by money, SM wallets counted double. {len(FULL)} coins with ${coins.FULL_TRADED:,} or more traded, or ${coins.FULL_SM} or more by SM wallets, "
      f"have a paragraph. {len(LINES):,} more have one line each, below, and {len(DUST)} were traded for under $1. Every wallet is named with its result at the last price. "
      "The percentage after the market cap is the change over 24 hours. X links and sites are the coins' own: nobody has checked them, so don't connect a wallet there. "
      "The top five above are not repeated.", ""]
for k in FULL:
    sym, long_ = name(k)
    L += [f"### {sym} · {cap(k)} · {age(k)} · {CHAIN_NAME[k[0]]}", "", f"`{FLOW[k]['address']}`", "", text(k), "", f"**Wallets:** {wallets(k)}", ""]
L += [f"### All other coins, one line each · {len(LINES):,}", ""]
for k in LINES:
    sym, long_ = name(k)
    plain = brief(k) or ("" if source(k) else "Only the name is known." if not sym.startswith("(name not") else "Its name is offensive, so it is not printed.")
    what = plain or source(k)
    L += [" · ".join([f"- **{sym}**" + (f" {long_}" if long_ else ""), cap(k), age(k), CHAIN_NAME[k[0]], f"`{FLOW[k]['address']}`"] + [what] * bool(what))
          + (" " if plain else " · ") + coins.wallet_list(k[0], FLOW[k], price(k))]
if DUST:
    L += ["", f"### Traded for under $1 · {len(DUST)}", "", "Tiny test buys. They say nothing about what a wallet believes in.", ""]
    by = {}
    for k in DUST:
        by.setdefault(" + ".join(sorted(coins.md(coins.short(k[0], w["n"])) for w in FLOW[k]["w"])), []).append(k)
    L += [f"- {who}: " + " · ".join(f"**{name(k)[0]}** {cap(k)}, {age(k)}, `{FLOW[k]['address']}`" for k in ks) for who, ks in sorted(by.items(), key=lambda x: -len(x[1]))]
if OTHER:
    L += ["", f"### Also traded, but not memes · {len(OTHER)}", ""]
    L += [f"- **{name(k)[0]}** {coins.other_token(WORK, k, FLOW)} · `{FLOW[k]['address']}` · {coins.wallet_list(k[0], FLOW[k], price(k))}" for k in OTHER]
PASSED = coins.passed(WORK)


def size_age(k):
    """Market cap and age, when DexScreener gives a cap that makes sense (more than what lies in the pool)."""
    d = DEX.get("%s:%s" % k) or {}
    return f"{usd(d['mcap'])}, {age(k)}," if d.get("mcap") and d["mcap"] > d["liquidity"] else ""


if PASSED:
    L += ["", f"### Only passed through · {len(PASSED)}", "", "A wallet's swap went through these on the way to another coin, or the wallet paid with them. It did not choose them.", ""]
    by = {}
    for k, o in sorted(PASSED.items(), key=lambda x: -x[1]["usd"]):
        by.setdefault(" + ".join(sorted(coins.md(coins.short(k[0], w)) for w in o["w"])), []).append((k, o))
    for who, ks in by.items():
        L += [f"- {who}: " + " · ".join(" ".join(x for x in (
            f"**{printable(o['sym']) or '(name not printed)'}**", o["what"] or (printable(o["name"]) if o["name"].strip().lower() != o["sym"].strip().lower() else ""),
            size_age(k) if not o["what"] else "", f"`{o['address']}`") if x) for k, o in ks)]
L += [""]
bad = [f"{CHAIN_NAME[c]}: {S[c]['wallets_error']} wallets could not be read." for c in CHAINS if S[c]["wallets_error"]]
L += ["---", "", " ".join(bad + [f"Not counted: swaps of SOL, BNB, dollar coins, wrapped coins and tokenized stocks ({usd(total('excluded_usd'))}; " + ", ".join(coins.money(WORK)) + ").",
                             f"[All numbers](../data/{STAMP}.json) · [how this is made](../README.md) · not financial advice."]), ""]
open(os.path.join(HERE, "reports", f"{STAMP}.md"), "w", encoding="utf8").write("\n".join(L))
missing = ["%s:%s" % k for k in FIVE + FULL if "%s:%s" % k not in ABOUT]
size = len("\n".join(L).encode())   # GitHub stops showing a page as text at 512,000 bytes
print(f"{STAMP}: {len(FIVE)} picks, {len(FULL)} coins with a paragraph, {len(LINES)} with a line, {len(DUST)} under $1, {len(OTHER)} not memes; {size:,} bytes",
      "TOO LONG FOR GITHUB: raise coins.FULL_TRADED, never drop a coin" if size > 480_000 else "", f"| {len(missing)} without an About text:" if missing else "", *missing)

# ---- everything behind it, for the next run ----
data = {"stamp": STAMP, "cutoff": first["cutoff"], "now": first["now"]}
for c in CHAINS:
    data[c] = {a: v for a, v in S[c].items() if a not in ("pool", "all_flows")}
    keep = {k[1] for k in FIVE + FULL if k[0] == c}
    data[c]["all_flows"] = {a: v if key(c, a)[1] in keep else {x: y for x, y in v.items() if x != "w"} for a, v in S[c]["all_flows"].items()}
    data[c]["screen"] = SCREEN[c]
    if SMJ[c] is not None:
        data[c]["sm_positions"] = SMJ[c]
data["live"] = LIVE
json.dump(data, open(os.path.join(HERE, "data", f"{STAMP}.json"), "w"), ensure_ascii=False, separators=(",", ":"))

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

# the user's fixed rule: every coin the wallets traded in the 24 hours stands on the page
page = "\n".join(L)
lost = [f["address"] for f in [*FLOW.values(), *PASSED.values()] if f["address"] not in page]
if lost:
    sys.exit(f"NOT COMPLETE: {len(lost)} traded coins are missing from the page: " + " ".join(lost))
print(f"complete: all {len(FLOW):,} traded coins are on the page, and {len(PASSED)} that swaps only went through")
