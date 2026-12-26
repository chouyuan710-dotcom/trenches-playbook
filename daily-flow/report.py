#!/usr/bin/env python3
"""Write one report for both chains, coin by coin: reports/STAMP.md and data/STAMP.json; refresh reports/README.md.

usage: report.py WORKDIR STAMP     STAMP = YYYY-MM-DD-HHMM, Beijing time the window ends

WORKDIR holds one folder per chain (sol/, bsc/) with summary.json, screen.json and sm.json, an optional live.json
(from recheck.py), an optional fomo.json and fomo-notes.md (from fomo.py) and an optional notes.md:

    Opening call, the review of the previous call, and an overview (any markdown).

    ## Coins

    ### <contract address> | <call, e.g. Watch #1>
    My read of this coin (any markdown).

Coins in the notes come first, in the notes' order, each with every signal found for it. Then every other coin
with an SM signal, then the rest of the sub-$500k screen and the most bought and sold coins.
"""
import glob, json, os, re, sys, time
from common import HERE, CHAIN_NAME, THEMES, QUOTE_CLASS, NONMEME_PREFIX, RUDE_NAME, guess_theme

WORK, STAMP = sys.argv[1], sys.argv[2]
CHAINS = [c for c in ("sol", "bsc") if os.path.exists(os.path.join(WORK, c, "summary.json"))]
LIST = {"sol": "solana.csv", "bsc": "evm.csv"}
TOP = 30          # most bought and most sold coins per chain that get their own entry
GMGN = {"sol": "https://gmgn.ai/sol/token/", "bsc": "https://gmgn.ai/bsc/token/"}


def load(path, default=None):
    return json.load(open(path, encoding="utf8")) if os.path.exists(path) else default


S = {c: load(os.path.join(WORK, c, "summary.json")) for c in CHAINS}
SCREEN = {c: load(os.path.join(WORK, c, "screen.json"), []) for c in CHAINS}
SMJ = {c: load(os.path.join(WORK, c, "sm.json")) for c in CHAINS}
LIVE = load(os.path.join(WORK, "live.json"), {})
CREATED = load(os.path.join(HERE, "data", "created.json"), {})   # "chain:address" -> unix time, from created.py
ABOUT = load(os.path.join(HERE, "data", "about.json"), {})       # "chain:address" -> {"text", ...}, written by hand (about.py)
try:   # the fomo guests are an extra: a problem there must never cost the report
    import fomo
    FOMO = fomo.flows(WORK)   # (chain, address) -> (bought, sold, [(guest, net, SM)])
except Exception as e:
    FOMO = {}
    print("fomo lines left out:", repr(e))
NOTES_PATH = os.path.join(WORK, "notes.md")
notes = open(NOTES_PATH, encoding="utf8").read().strip() if os.path.exists(NOTES_PATH) else ""


def usd(x, sign=False):
    if x is None:
        return "?"
    a = abs(x)
    v = f"{a/1e6:.2f}M" if a >= 1e6 else f"{a/1000:.1f}k" if a >= 1000 else f"{a:.0f}"
    return ("−" if x < 0 else "+" if sign and x > 0 else "") + "$" + v


def bj(ts, fmt="%m-%d %H:%M"):
    return time.strftime(fmt, time.gmtime(ts + 8 * 3600))


def pct(x):
    return "?" if x is None else f"{x*100:+.0f}%"


def chain_of(addr):
    return "bsc" if addr.startswith("0x") else "sol"


def key(c, addr):
    return c, (addr.lower() if addr.startswith("0x") else addr)


ok = lambda b: "✅" if b else "❌"
CN = {c: CHAIN_NAME[c] for c in CHAINS}
first = S[CHAINS[0]]
HRS = round((first["now"] - first["cutoff"]) / 3600)

# ---- everything known about each coin, keyed by (chain, address) ----
FLOW, MARKET, POS, SCR = {}, {}, {}, {}
for c in CHAINS:
    for lst in ("pool", "sm_buys", "sm_sells", "top_buy", "top_sell"):
        for t in S[c].get(lst, []):
            k = key(c, t["address"])
            if k not in FLOW or ("wallets" in t and "wallets" not in FLOW[k]):
                FLOW[k] = t
    for x in SCREEN[c]:
        SCR[key(c, x["address"])] = x
        MARKET[key(c, x["address"])] = x
    for p in (SMJ[c] or {}).get("positions", []):
        POS[key(c, p["address"])] = p
        MARKET.setdefault(key(c, p["address"]), p)
for v in LIVE.values():
    if isinstance(v, dict) and v.get("address") and not v.get("not_meme"):
        MARKET[key(v.get("chain") or chain_of(v["address"]), v["address"])] = v   # the latest live check wins
ALL = {c: {key(c, a)[1]: f for a, f in S[c].get("all_flows", {}).items()} for c in CHAINS}

# the previous report's numbers, for "then → now"
PREV, PREV_STAMP, PREV_FLOWS = {}, None, {}
prev_files = sorted(p for p in glob.glob(os.path.join(HERE, "data", "20??-??-??-????.json")) if os.path.basename(p)[:-5] < STAMP)
if prev_files:
    d = load(prev_files[-1])
    PREV_STAMP = d.get("stamp")
    for c in CHAINS:
        dc = d.get(c) or {}
        PREV_FLOWS[c] = {key(c, a_)[1]: f_ for a_, f_ in (dc.get("all_flows") or {}).items()}
        for lst in ("top_buy", "top_sell", "sm_buys", "sm_sells", "screen"):   # older runs have no ticker in all_flows
            for t in dc.get(lst, []):
                f_ = PREV_FLOWS[c].get(key(c, t["address"])[1])
                if f_ is not None and not f_.get("sym"):
                    f_["sym"] = t.get("symbol")
        for lst in ("top_buy", "top_sell", "sm_buys", "sm_sells"):
            for t in dc.get(lst, []):
                if t.get("approx_mcap"):
                    PREV.setdefault(key(c, t["address"]), t["approx_mcap"])
        for x in dc.get("screen", []) + (dc.get("sm_positions") or {}).get("positions", []):
            PREV[key(c, x["address"])] = x["mcap"]
    for x in (d.get("live") or {}).values():
        if isinstance(x, dict) and x.get("address") and x.get("mcap"):
            PREV[key(x.get("chain") or chain_of(x["address"]), x["address"])] = x["mcap"]

# ---- the notes: intro, then one block per coin ----
intro, _, coin_part = notes.partition("\n## Coins")
# optional "## Meta" paragraph at the top of the notes: 2-3 sentences on market meta and narrative rotation, shown first
META = ""
m_ = re.match(r"\s*## Meta[^\n]*\n+(.*?)(?=\n\s*\n|\n## |\Z)", intro, flags=re.S)   # one paragraph
if m_:
    META, intro = m_.group(1).strip(), intro[m_.end():]
NOTE = {}
for block in re.split(r"^### ", coin_part, flags=re.M)[1:]:
    head, _, body = block.partition("\n")
    addr, _, call = (s.strip() for s in head.partition("|"))
    NOTE[key(chain_of(addr), addr)] = (call, body.strip())
NOTE = {k: v for k, v in NOTE.items() if k[0] in CHAINS}

def mcap_of(k):
    m, f = MARKET.get(k), FLOW.get(k)
    mc = (m or {}).get("mcap") or (f or {}).get("approx_mcap")
    return mc if mc and mc < 1e12 else None   # a broken price can give an impossible market cap: show none


def created_of(k):
    ts = CREATED.get(f"{k[0]}:{k[1]}") or (MARKET.get(k) or {}).get("created")
    return int(ts) if ts else None


def age(k):
    """(short age like '19h' or '6.7d', label new / young / old) at the end of the window, or (None, None)."""
    ts = created_of(k)
    if not ts:
        return None, None
    d = max(0, first["now"] - ts) / 86400
    short = f"{d * 24:.0f}h" if d < 1 else f"{d:.1f}d" if d < 60 else f"{d:.0f}d"
    return short, "new" if d < 3 else "young" if d <= 15 else "old"


# ---- which coins get an entry, in what order ----
MIN_TRADED = 1000   # a coin from the most bought / sold lists needs at least this much bought or sold to get an entry
cands = []          # (group, rank, key): group 0 = SM signal, 1 = screen, 2 = most bought / sold
for c in CHAINS:
    for p in (SMJ[c] or {}).get("positions", []):
        cands.append((0, -p["sm_holding"] * 1e9 - p["sm_net_usd_7d"], key(c, p["address"])))
    for t in S[c].get("sm_buys", []) + S[c].get("sm_sells", []):
        cands.append((0, 1e12 - abs(t["sm_net_usd"]), key(c, t["address"])))
    for x in SCREEN[c]:
        cands.append((1, -x.get("flow_net_usd", 0), key(c, x["address"])))
    for t in S[c].get("top_buy", [])[:TOP] + S[c].get("top_sell", [])[:TOP]:
        if max(t["buy_usd"], t["sell_usd"]) >= MIN_TRADED:
            cands.append((2, -abs(t["net_usd"]), key(c, t["address"])))
best = {}
for g, r, k in cands:
    if k not in best or (g, r) < best[k]:
        best[k] = (g, r)
order = list(NOTE)
for k, (g, r) in sorted(best.items(), key=lambda kv: ((mcap_of(kv[0]) or 0) > 500_000, kv[1])):
    f = FLOW.get(k)
    if k not in order and not (f and f.get("non_meme")):
        order.append(k)


def gate3(k):
    if k in SCR:
        return SCR[k]["gate_flow"]
    a = ALL.get(k[0], {}).get(k[1])
    if a:
        return a["r6"] >= 300 and a["nb"] > a["ns"]
    f = FLOW.get(k)
    return bool(f and f["recent6h_net_usd"] >= 300 and f["net_buyers"] > f["net_sellers"])


def auto_call(k):
    m, f, mc = MARKET.get(k), FLOW.get(k), mcap_of(k)
    if mc and mc > 500_000:
        return "above $500k"
    if m and m.get("gate_chart") and m.get("gate_structure") and gate3(k):
        return "gates 2–4 pass"
    if f and f["sm_net_buyers"] > f["sm_net_sellers"]:
        return "SM buying"
    if f and f["sm_net_sellers"] > f["sm_net_buyers"]:
        return "SM selling"
    if k in POS:
        return "SM holding" if POS[k]["sm_holding"] else "SM sold out"
    if f:
        return "wallets buying" if f["net_usd"] > 0 else "wallets selling"
    return "no call"


def names_line(ws, sign, strip_sm=False):
    picked = [w for w in ws if (w["net"] > 0) == (sign > 0)][:6]
    nm = lambda n: (n.removeprefix("SM ") or "SM") if strip_sm else n
    return ", ".join(f"{nm(w['name'])} {usd(w['net'], True)}" for w in picked)


def plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def entry(i, k):
    c, addr = k
    m, p, f, a = MARKET.get(k), POS.get(k), FLOW.get(k), ALL.get(k[0], {}).get(k[1])
    call, body = NOTE.get(k, (None, None))
    sym = (m or p or f or {}).get("symbol") or addr[:6]
    name = (m or p or {}).get("name") or ""
    if RUDE_NAME.search(name):
        name = ""
    title = sym + (f" · {name}" if name and name.lower() != sym.lower() else "")
    L = [f'<a id="coin-{i}"></a>', "", f"### {i}. {title} · {CN[c]} — {call or auto_call(k)}", "", f"**CA** `{addr}`", ""]
    ts = created_of(k)
    if ts:
        a_short, a_label = age(k)
        d = (first["now"] - ts) / 86400
        alive = f"{d * 24:.0f} hours" if d < 1 else f"{d:.1f} days" if d < 60 else f"{d:.0f} days"
        L += [f"**Created** {time.strftime('%Y-%m-%d %H:%M', time.gmtime(ts + 8 * 3600))} Beijing · alive {alive} · **{a_label} coin**", ""]
    else:
        L += ["**Created** unknown (GMGN gave no creation time)", ""]
    about = (ABOUT.get(f"{c}:{k[1]}") or {}).get("text")
    L += [f"**About:** {about}" if about else "**About:** not written yet.", ""]

    # market
    mc = mcap_of(k)
    if m:
        bits = [f"[{usd(m['mcap'])}]({GMGN[c]}{addr}) market cap", f"ATH {usd(m.get('ath_mcap'))}"]
        if m.get("hi24"):
            bits.append(f"24h high {usd(m['hi24'])}")
        bits += [f"liquidity {usd(m.get('liquidity'))}", f"{m['holders']:,} holders" if m.get("holders") else "holders ?"]
        mline = " · ".join(bits)
        cs = (m.get("candles_4h") or [])[-6:]
        if cs:
            mline += "<br>4h closes (Beijing): " + " → ".join(f"{bj(x['t'], '%d %H:%M')} {usd(x['close'])}" for x in cs)
    elif mc:
        mline = f"[~{usd(mc)}]({GMGN[c]}{addr}) market cap, from the last trade price (not checked live)"
    else:
        mline = f"[GMGN]({GMGN[c]}{addr}) · not checked live"
    if PREV.get(k) and mc:
        mline += (f"<br>Last report ({PREV_STAMP[5:10]} {PREV_STAMP[11:13]}:{PREV_STAMP[13:]}): "
                  f"{usd(PREV[k])} → now {usd(mc)} ({pct(mc / PREV[k] - 1)})")
    L += [mline, ""]

    # all followed wallets, this window
    if a:
        line = (f"**All followed wallets, last {HRS}h:** bought {usd(a['b'])} · sold {usd(a['s'])} · "
                f"**net {usd(a['b'] - a['s'], True)}** · {plural(a['nb'], 'net buyer')} / {plural(a['ns'], 'net seller')} · last 6h {usd(a['r6'], True)}")
    elif f:
        line = (f"**All followed wallets, last {HRS}h:** bought {usd(f['buy_usd'])} · sold {usd(f['sell_usd'])} · "
                f"**net {usd(f['net_usd'], True)}** · {plural(f['net_buyers'], 'net buyer')} / {plural(f['net_sellers'], 'net seller')} · "
                f"last 6h {usd(f['recent6h_net_usd'], True)}")
    else:
        line = f"**All followed wallets, last {HRS}h:** no trades."
    if f and f.get("wallets"):
        b, s = names_line(f["wallets"], 1), names_line(f["wallets"], -1)
        line += (f"<br>Buyers: {b}" if b else "") + (f"<br>Sellers: {s}" if s else "")
    elif f and f.get("net_buyer_names"):
        line += "<br>Net buyers: " + ", ".join(f["net_buyer_names"])
    L += [line, ""]

    # SM wallets, this window
    smb, sms = (a["smb"], a["sms"]) if a else ((f["sm_buy_usd"], f["sm_sell_usd"]) if f else (0, 0))
    if smb or sms:
        line = f"**SM wallets, last {HRS}h:** bought {usd(smb)} · sold {usd(sms)} · net {usd(smb - sms, True)}"
        if f and f.get("wallets"):
            sw = [w for w in f["wallets"] if w["sm"]]
            b, s = names_line(sw, 1, True), names_line(sw, -1, True)
            line += (f"<br>SM buyers: {b}" if b else "") + (f"<br>SM sellers: {s}" if s else "")
        elif f:
            if f["sm_net_buyer_names"]:
                line += "<br>SM net buyers: " + ", ".join(n.removeprefix("SM ") for n in f["sm_net_buyer_names"])
            if f["sm_net_seller_names"]:
                line += "<br>SM net sellers: " + ", ".join(n.removeprefix("SM ") for n in f["sm_net_seller_names"])
    else:
        line = f"**SM wallets, last {HRS}h:** none traded it."
    L += [line, ""]

    # wallets of the fomo show's guests, this window: not tested, so only shown (no gate, no call)
    if k in FOMO:
        fb, fs, fw = FOMO[k]
        fl = lambda sign: ", ".join(f"{n}{' (SM)' if sm else ''} {usd(v, True)}" for n, v, sm in sorted(fw, key=lambda w: -abs(w[1])) if v * sign > 0)
        L += [f"**fomo wallets (not tested yet), last {HRS}h:** bought {usd(fb)} · sold {usd(fs)} · net {usd(fb - fs, True)}"
              + (f"<br>fomo buyers: {fl(1)}" if fl(1) else "") + (f"<br>fomo sellers: {fl(-1)}" if fl(-1) else ""), ""]

    # SM wallets, last 7 days
    if p:
        hold = [w for w in p["wallets"] if w["still_holding"]]
        gone = [w for w in p["wallets"] if not w["still_holding"]]
        line = (f"**SM wallets, last 7 days:** {p['sm_holding']} of {p['sm_buyers']} still hold · net {usd(p['sm_net_usd_7d'], True)} · "
                f"average entry {usd(p['sm_avg_entry_mcap'])} (now {pct(p['vs_sm_entry'])}) · "
                f"first SM buy {bj(p['sm_first_buy']) if p['sm_first_buy'] else '?'}")
        if hold:
            line += "<br>Holding: " + ", ".join(f"{w['name'].removeprefix('SM ')} ({usd(w['net_usd'])}, {w['held_share']*100:.0f}% left)" for w in hold)
        if gone:
            line += "<br>Sold out or nearly: " + ", ".join(f"{w['name'].removeprefix('SM ')} ({usd(w['net_usd'])})" for w in gone)
        if p.get("sm_seller_names"):
            line += "<br>Net sold over the 7 days: " + ", ".join(n.removeprefix("SM ") for n in p["sm_seller_names"])
        L += [line, ""]

    # gates
    g3 = gate3(k)
    if m and "gate_chart" in m:
        dev = {"creator_close": "dev sold out", "creator_hold": "dev still holds"}.get(m.get("dev_status") or "", "dev status unknown")
        liq = (f", liquidity {m['liquidity'] / m['mcap'] * 100:.0f}% of market cap"
               if m.get("mcap") and m.get("liquidity") is not None else "")
        L += [f"**Gates:** 1 Catalyst: by hand · 2 Chart {ok(m['gate_chart'])} · 3 Flow {ok(g3)} · 4 Structure {ok(m['gate_structure'])} "
              f"({dev}, top 10 {m.get('top10', 0)*100:.0f}%, bots {m.get('bots', 0)*100:.0f}%, "
              f"bundlers {m.get('bundlers', 0)*100:.0f}%{liq})", ""]
    else:
        why = "above $500k, outside the book's range" if mc and mc > 500_000 else "not checked live"
        L += [f"**Gates:** 3 Flow {ok(g3)} · 2 and 4 {why}.", ""]

    if body:
        L += [("**My read.** " + body) if not body.startswith(("**", "|", "-")) else ("**My read.**\n\n" + body), ""]
    return L


def theme_of(c, addr, sym=""):
    """(theme, guessed): the hand tag from data/about.json, else a guess from the ticker, else _untagged."""
    if NONMEME_PREFIX.get(addr[:6]):
        return "_notmeme", False
    th = (ABOUT.get(f"{c}:{addr}") or {}).get("theme")
    if th:
        return th, False
    g = guess_theme(sym, addr)
    return (g, True) if g else ("_untagged", False)


THEME_ROW = dict(THEMES, _untagged="No tag (small coins, ticker says nothing)",
                 _notmeme="Not memes (pre-IPO shares, PUMP, ZEC)")


def sym_of(c, addr, f):
    k = (c, addr)
    return f.get("sym") or (ALL.get(c, {}).get(addr) or {}).get("sym") or (MARKET.get(k) or FLOW.get(k) or {}).get("symbol") or ""


def theme_totals(flows):
    """flows: {chain: {addr: flow}} -> {theme: {"vol", "net", "sm", "coins": [(vol, chain, addr)]}}"""
    t = {}
    for c, fl in flows.items():
        for addr, f in fl.items():
            th, guessed = theme_of(c, addr, sym_of(c, addr, f))
            x = t.setdefault(th, {"vol": 0.0, "net": 0.0, "sm": 0.0, "coins": [], "guessed": 0.0})
            v = f["b"] + f["s"]
            x["guessed"] += v if guessed else 0
            x["vol"] += v; x["net"] += f["b"] - f["s"]; x["sm"] += f["smb"] - f["sms"]
            x["coins"].append((v, c, addr))
    return t


def themes_section():
    """What the wallets are trading: volume by theme (tags in data/about.json) and by what each meme is paired against."""
    pos = {k: i for i, k in enumerate(order, 1)}
    t = theme_totals(ALL)
    tot = sum(x["vol"] for x in t.values()) or 1
    pt = theme_totals(PREV_FLOWS) if PREV_FLOWS else {}
    ptot = sum(x["vol"] for x in pt.values())
    ranked = sorted(t, key=lambda th: (th.startswith("_"), -t[th]["vol"]))
    top3 = [th for th in ranked if not th.startswith("_") and th != "unclear"][:3]
    L = ["## What they are trading · themes", "",
         "Everything the followed wallets traded on both chains in the window, bought plus sold, by topic. Coins with an "
         "entry below are tagged by hand (`data/about.json`); the many small coins without one are guessed from the ticker, "
         "shown in the Guessed column. Treat the guessed part as rough.", ""]
    if top3:
        L += ["**Biggest themes:** " + ", then ".join(f"{THEME_ROW[th]} ({t[th]['vol'] / tot * 100:.0f}%)" for th in top3) + ".", ""]
    L += ["| Theme | Coins | Traded | Share | Guessed | Net | SM net | Share last report | Biggest coins |", "|---|---|---|---|---|---|---|---|---|"]
    for th in ranked:
        x = t[th]
        big = []
        for v, c, addr in sorted(x["coins"], reverse=True)[:3]:
            k = (c, addr)
            sym = (ALL[c][addr].get("sym") or (MARKET.get(k) or FLOW.get(k) or {}).get("symbol") or addr[:6]).strip()[:14]
            sym = f"[{sym}](#coin-{pos[k]})" if k in pos else sym
            big.append(sym + (" (BSC)" if c == "bsc" else ""))
        last = f"{pt[th]['vol'] / ptot * 100:.0f}%" if ptot and th in pt else "—"
        gs = f"{x['guessed'] / x['vol'] * 100:.0f}%" if x["vol"] and x["guessed"] else "—"
        L.append(f"| {THEME_ROW[th]} | {len(x['coins'])} | {usd(x['vol'])} | {x['vol'] / tot * 100:.0f}% | {gs} | {usd(x['net'], True)} | "
                 f"{usd(x['sm'], True)} | {last} | {', '.join(big)} |")
    L += [""]

    # what the memes were paired against
    mix = {c: S[c].get("quote_mix") or {} for c in CHAINS}
    if any(mix.values()):
        L += ["### What they pay with", "",
              "Each trade's pool pairs the meme with something: SOL or BNB, a stablecoin, or a tokenized stock. "
              "A meme whose pool is paired with a stock (an xStock like NVDAx, or a pre-IPO share like SpaceX or Anthropic) "
              "is a stock-paired meme. Share of each chain's meme volume:", "",
              "| Paired against | " + " | ".join(CN[c] for c in CHAINS) + " |", "|---|" + "---|" * len(CHAINS)]
        ctot = {c: sum(mix[c].values()) or 1 for c in CHAINS}
        for q in sorted(QUOTE_CLASS, key=lambda q: -sum(mix[c].get(q, 0) for c in CHAINS)):
            if any(mix[c].get(q) for c in CHAINS):
                L.append(f"| {QUOTE_CLASS[q]} | " + " | ".join(
                    f"{usd(mix[c].get(q, 0))} ({mix[c].get(q, 0) / ctot[c] * 100:.0f}%)" for c in CHAINS) + " |")
        L += [""]
        st = sorted(((v, s_, c) for c in CHAINS for s_, q, v in S[c].get("quote_top", []) if q == "stock"), reverse=True)[:10]
        if st:
            L += ["Stock pairs used most: " + ", ".join(f"{s_} {usd(v)}" + (" (BSC)" if c == "bsc" else "") for v, s_, c in st) + ".", ""]
        sc = sorted(((f.get("q", {}).get("stock", 0), c, addr) for c in CHAINS for addr, f in ALL[c].items()), reverse=True)
        sc = [x for x in sc if x[0] >= 500][:8]
        if sc:
            bits = []
            for v, c, addr in sc:
                k, f = (c, addr), ALL[c][addr]
                sym = (f.get("sym") or addr[:6]).strip()[:14]
                sym = f"[{sym}](#coin-{pos[k]})" if k in pos else sym
                bits.append(f"{sym}{' (BSC)' if c == 'bsc' else ''} {usd(v)} ({v / ((f['b'] + f['s']) or 1) * 100:.0f}% of its volume)")
            L += ["Memes traded most against stocks: " + ", ".join(bits) + ".", ""]
    return L


# ---- write the report ----
L = [f"# Smart-money flow · {STAMP[:10]} {STAMP[11:13]}:{STAMP[13:15]} Beijing", "",
     f"Window: Beijing {bj(first['cutoff'])} → {bj(first['now'])} ({HRS}h), both chains. "
     "Every coin has its own entry below, with all of its signals in one place.", ""]
if META:
    L += ["## Market Meta & Narrative Rotation", "", META, ""]
L += [
     "| | " + " | ".join(CN[c] for c in CHAINS) + " |", "|---|" + "---|" * len(CHAINS),
     "| Followed wallets scanned / traded | " + " | ".join(f"{S[c]['wallets_scanned']:,} / {S[c]['wallets_active']}" for c in CHAINS) + " |",
     "| Memecoins bought / sold | " + " | ".join(f"{usd(S[c]['total_buy_usd'])} / {usd(S[c]['total_sell_usd'])}" for c in CHAINS) + " |",
     "| **Net** | " + " | ".join(f"**{usd(S[c]['total_buy_usd'] - S[c]['total_sell_usd'], True)}**" for c in CHAINS) + " |",
     "| SM wallets traded | " + " | ".join(f"{S[c]['sm_active']} of {S[c]['sm_total']}" for c in CHAINS) + " |",
     "| SM bought / sold | " + " | ".join(f"{usd(S[c]['sm_buy_usd'])} / {usd(S[c]['sm_sell_usd'])}" for c in CHAINS) + " |",
     "| **SM net** | " + " | ".join(f"**{usd(S[c]['sm_buy_usd'] - S[c]['sm_sell_usd'], True)}**" for c in CHAINS) + " |", ""]
for c in CHAINS:
    if S[c]["wallets_capped"]:
        L += [f"{CN[c]}: only the latest 6,000 trades were counted for {', '.join(S[c]['wallets_capped'])}.", ""]
    if S[c]["wallets_error"]:
        L += [f"{CN[c]}: {S[c]['wallets_error']} wallets could not be read.", ""]
L += themes_section()
L += ["## Analyst notes", "", intro.strip() or "_No analyst notes for this run._", ""]
try:   # an extra section: a problem here must never cost the report
    L += fomo.section(WORK, {k: i for i, k in enumerate(order, 1)})
except Exception as e:
    print("fomo guests section left out:", repr(e))

L += [f"## Coins, one by one · {len(order)}", "",
      "The coins I have a call on come first. Then the other coins under $500k: those with an SM signal first, then the "
      "screen, then the most bought and sold. Coins above $500k come last. Tap a name to jump to it.", "",
      "| # | Coin | Chain | Age | MCap | Call |", "|---|---|---|---|---|---|"]
for i, k in enumerate(order, 1):
    m, p, f = MARKET.get(k), POS.get(k), FLOW.get(k)
    sym = ((m or p or f or {}).get("symbol") or k[1][:6])[:16]
    a_short, a_label = age(k)
    L.append(f"| {i} | [{sym}](#coin-{i}) | {CN[k[0]]} | {f'{a_short} {a_label}' if a_short else '?'} | {usd(mcap_of(k))} | "
             f"{NOTE.get(k, (None,))[0] or auto_call(k)} |")
L.append("")
for i, k in enumerate(order, 1):
    L += entry(i, k)

L += ["## Method", "",
      "- Source: GMGN `portfolio activity` for every wallet in "
      + " and ".join(f"[`smart-money/{LIST[c]}`](../../smart-money/{LIST[c]}) ({CN[c]})" for c in CHAINS)
      + "; amounts are GMGN's USD value per trade. The window starts where the previous run ended.",
      "- Excluded as not memes: SOL and liquid-staked SOL, BNB and WBNB, stablecoins, wrapped BTC/ETH, tokenized stocks "
      "and pre-IPO shares, and tokens that were only a routing hop inside a swap.",
      "- A wallet counts as a net buyer or seller of a coin when its net is more than $200 in the window, or $300 over 7 days. "
      "Buyer and seller lists show the biggest wallets on each side, with their net.",
      "- SM wallets are the group picked in [smart-money/README.md](../../smart-money/README.md#sm-super-smart-wallets): "
      "over $100K profit, fewer than 10 coins a day, average hold over 3 days. Their last 7 days are scanned too; "
      "\"still hold\" means the wallet has at least 20% of what it net bought, asked live per wallet.",
      "- fomo wallets belong to guests of fomo's show ([smart-money/README.md](../../smart-money/README.md#fomo-wallets-of-the-shows-guests)). "
      "They are not tested yet. The ones I followed before count as followed wallets, as always. The new ones are read only for "
      "the fomo lines and count in no gate and no total.",
      "- Gates: 1 catalyst still ahead (by hand, in my read). 2 chart: at least half the 24h high, and near the ATH or "
      "making a higher 12h high. 3 flow: the wallets net bought at least $300 in the last 6h, with more net buyers than "
      "sellers. 4 structure: dev sold out, top 10 under 30%, liquidity at least 10% of market cap, bots under 60%, "
      "bundlers under 30%. Only a coin passing all four is a pick.",
      "- Themes: each coin with an entry gets one topic tag by hand, from what its name, links and the Social News Diary show. "
      "The theme table sums all trades of the window by tag; coins too small for an entry are not tagged. "
      "\"What they pay with\" groups trades by the pool's quote token: tokenized stocks are xStocks, Backpack and PreStocks "
      "pre-IPO shares on Solana, and the tokenized stocks and ETFs paired on BSC (SPCXB, ANTB, HOODB, FXIon ...).",
      "- Age is the time from the coin's creation (GMGN) to the end of the window: new is under 3 days, young is 3 to 15 days, "
      "old is over 15 days.",
      "- Market data comes from the live check closest to the report time. Coins without one show the price of their last trade.",
      "- BSC: flap.sh contracts end in `7777` and four.meme contracts end in `4444`. Names repeat across contracts, so check the CA.",
      "- Wallet names are my own labels, not verified facts about anyone. Nothing here is financial advice.", ""]
open(os.path.join(HERE, "reports", f"{STAMP}.md"), "w", encoding="utf8").write("\n".join(L))

data = {"stamp": STAMP, "cutoff": first["cutoff"], "now": first["now"]}
for c in CHAINS:
    data[c] = {k_: v for k_, v in S[c].items() if k_ != "pool"}
    data[c]["screen"] = SCREEN[c]
    if SMJ[c] is not None:
        data[c]["sm_positions"] = SMJ[c]
data["live"] = LIVE
if os.path.exists(os.path.join(WORK, "fomo.json")):
    data["fomo_guests"] = load(os.path.join(WORK, "fomo.json"))
json.dump(data, open(os.path.join(HERE, "data", f"{STAMP}.json"), "w"), ensure_ascii=False, indent=1)

# index: combined runs first, then the older one-report-per-chain days
names = {os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, "reports", "20*.md"))}
runs = sorted((n_ for n_ in names if re.fullmatch(r"\d{4}-\d\d-\d\d-\d{4}", n_)), reverse=True)
old = sorted({n_[:10] for n_ in names if n_ not in runs}, reverse=True)
def pdf_link(n_):  # phone PDFs were only made up to the 2026-12-26 05:13 run
    return f"[PDF](pdf/{n_}.pdf)" if os.path.exists(os.path.join(HERE, "reports", "pdf", n_ + ".pdf")) else "—"


idx = ["# Reports", "", "Newest first. Every 12 hours, one report covers both chains. "
       "Runs up to 2026-12-26 05:13 also have a phone PDF.", "",
       "| Run (Beijing) | Report | PDF |", "|---|---|---|"]
idx += [f"| {r[:10]} {r[11:13]}:{r[13:15]} | [Solana + BSC]({r}.md) | {pdf_link(r)} |" for r in runs]
if old:
    idx += ["", "## Earlier: one report per chain per day", "", "| Date | Solana | BSC |", "|---|---|---|"]
    for d in old:
        idx.append(f"| {d} | " + (f"[Solana]({d}.md) · [PDF](pdf/{d}.pdf)" if d in names else "—") + " | "
                   + (f"[BSC]({d}-bsc.md) · [PDF](pdf/{d}-bsc.pdf)" if f"{d}-bsc" in names else "—") + " |")
idx.append("")
open(os.path.join(HERE, "reports", "README.md"), "w", encoding="utf8").write("\n".join(idx))
print("wrote", STAMP, len(order), "coins")
