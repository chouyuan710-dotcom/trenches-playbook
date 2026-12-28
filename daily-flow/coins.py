"""The coins of the report, and one line on how the followed wallets did with a coin.

The followed wallets trade hundreds of coins in 24 hours. The owner wants to read 100 at most, so since 2026-12-29 choose() picks the list to read:
market cap from MIN_MCAP to MAX_MCAP; a new coin when one wallet bought it; an older coin only when an SM wallet, or two or more wallets,
bought it and still hold it. Every coin on the list gets a paragraph with an "About" text. All other coins have one line on a second page.
Meme coins below MIN_MCAP are on neither page, and a wallet that traded less than MIN_TRADED of a coin is not named.
Shared by report.py, about.py, created.py and recheck.py, so that all of them work on the same list.
"""
import collections, json, os, re
from common import HERE, load_wallets, non_meme

MIN_MCAP = 10_000   # USD, inclusive for meme coins
MIN_TRADED = 10      # USD one wallet bought plus sold of one coin, inclusive (the owner's rule since 2026-12-28)
# the list to read (the owner's rules since 2026-12-29, tested on the seven evening reports of 2026-12-20 to 26: see README.md)
MAX_MCAP = 1_000_000 # USD, inclusive: of 147 bigger cases only 2 doubled within two days
NEW_DAYS = 7         # a coin younger than this is new: one buyer is enough
MIN_HELD = 50        # USD a wallet bought to count as a holder; it still has at least half of those tokens
MAX_COINS = 100      # never more, the top five included
CHECKED = 25         # the coins at the top of the list: recheck.py looks at their chart and structure too
SLICERS = {"SM 浣熊出货30"}   # buys and sells in fixed half-hour slices: its trades say little about a coin
CHAINS = ("sol", "bsc")


def load(path, default=None):
    return json.load(open(path, encoding="utf8")) if os.path.exists(path) else default


def key(chain, addr):
    return chain, (addr.lower() if addr.startswith("0x") else addr)


_SUM = {}


def summaries(work):
    if work not in _SUM:
        _SUM[work] = {c: s for c in CHAINS for s in [load(os.path.join(work, c, "summary.json"))] if s}
    return _SUM[work]


def flows(work, every=False):
    """(chain, address) -> the window's flow of every coin the wallets traded, with its address. A wallet that bought plus sold less than
    MIN_TRADED of a coin is taken out of it, and a coin where no wallet reached that is left out. `every` keeps all trades."""
    raw = {key(c, a): dict(f, address=a) for c, s in summaries(work).items() for a, f in s["all_flows"].items()}
    return raw if every else {k: t for k, f in raw.items() for t in [trim(f)] if t["w"]}


def trim(f):
    """A coin's flow with only the wallets that traded MIN_TRADED or more of it, and its totals from them."""
    ws = [w for w in f.get("w") or [] if w["b"] + w["s"] >= MIN_TRADED]
    add = lambda side, sm=False: round(sum(w[side] for w in ws if w["sm"] or not sm), 2)
    return dict(f, w=ws, b=add("b"), s=add("s"), smb=add("b", True), sms=add("s", True), bw=sum(w["b"] >= 1 for w in ws), sw=sum(w["s"] >= 1 for w in ws))


def passed(work):
    """(chain, address) -> the coins that a swap of the wallets only went through, or was paid with. Nobody chose them, but they are on the page too, from MIN_TRADED up."""
    return {key(c, a): dict(o, address=a) for c, s in summaries(work).items() for a, o in s.get("left_out", {}).items() if not o["money"] and o["usd"] >= MIN_TRADED}


def money(work):
    """The tickers of the dollar coins, wrapped coins and tokenized stocks the wallets swapped, biggest first."""
    out = [o for s in summaries(work).values() for o in s.get("left_out", {}).values() if o["money"]]
    return list(dict.fromkeys(o["sym"] for o in sorted(out, key=lambda o: -o["usd"])))


def weight(f):
    """How much a coin deserves a place: dollars traded, SM twice, slicing wallets little, very big coins less."""
    v = f["b"] + f["s"]
    for w in f.get("w") or []:
        t = w["b"] + w["s"]
        v += -0.9 * t if w["n"] in SLICERS else t if w["sm"] else 0
    try:
        mc = float(f.get("px") or 0) * float(f.get("supply") or 0)
    except ValueError:
        mc = 0
    return v * (0.25 if mc > 10e6 else 0.5 if mc > 1e6 else 1)


def market(work):
    """Latest quotes for both the report and its research lists."""
    quotes = {}
    for c, s in summaries(work).items():
        positions = (load(os.path.join(work, c, "sm.json")) or {}).get("positions", [])
        for x in positions + load(os.path.join(work, c, "screen.json"), []):
            quotes[key(c, x["address"])] = dict(x, checked_at=x.get("checked_at") or s["now"])
    for x in load(os.path.join(work, "live.json"), {}).values():
        if isinstance(x, dict) and x.get("address") and not x.get("not_meme"):
            chain = x.get("chain") or ("bsc" if x["address"].startswith("0x") else "sol")
            quotes[key(chain, x["address"])] = x
    prices = dex(work)
    for pair, d in prices.items():
        if pair == "at":
            continue
        k = key(*pair.split(":", 1))
        m = quotes.get(k, {})
        at = d.get("at") or prices.get("at") or 0
        if not m or (d.get("price") and at > (m.get("checked_at") or 0)):
            quotes[k] = dict(d, created=m.get("created") or d.get("opened"), checked_at=at)
    return quotes


def market_cap(quote, flow=None):
    """Use the report quote, falling back to the last trade. Missing inputs are not a measured zero."""
    f = flow or {}
    try:
        if quote and quote.get("mcap"):
            return float(quote["mcap"])
        if f.get("px") and f.get("supply"):
            return float(f["px"]) * float(f["supply"])
        if quote and quote.get("mcap") == 0:
            return 0
    except (ValueError, TypeError):
        return None


def eligible(quote, flow=None):
    cap = market_cap(quote, flow)
    return cap is None or cap >= MIN_MCAP


def eligible_pick(p, quotes, flows):
    k = key(p["chain"], p["address"])
    return eligible(quotes.get(k), flows.get(k)) and eligible(p.get("closed") or p.get("now") or p)


def everything(work, skip=()):
    """Every eligible meme the wallets traded, most important first; the coins in `skip` (the top five) have their place elsewhere."""
    f = flows(work)
    quotes = market(work)
    return sorted((k for k in f if k not in skip and eligible(quotes.get(k), f[k]) and not other_token(work, k, f)),
                  key=lambda k: -weight(f[k]))


def other_token(work, k, f):
    """What a traded token is when it is not a meme, else None."""
    return non_meme(f[k]["address"], f[k].get("sym"), (dex(work).get("%s:%s" % k) or {}).get("name"))


def holders(f):
    """The wallets that bought a coin in the window and still have at least half of it."""
    return [w for w in f.get("w") or [] if w["b"] >= MIN_HELD and w["lc"] >= 0.5 * w["b"] and w["n"] not in SLICERS]


def held(f):
    """How many wallets still hold a coin, SM counted double: 2 or more means an SM wallet or at least two wallets."""
    return sum(2 if w["sm"] else 1 for w in holders(f))


def seconds(work, k, quote=None):
    """Age of a coin in seconds at the time of its price, or None. created.py asks for the day a coin was made; else its first pool counts."""
    pair, quote = "%s:%s" % k, quote or {}
    made = created().get(pair) or quote.get("created") or (dex(work).get(pair) or {}).get("opened")
    return max(0, (quote.get("checked_at") or summaries(work)[k[0]]["now"]) - int(made)) if made else None


def choose(work, skip=()):
    """The list to read, the coins most wallets still hold first, and all other eligible memes by the reason they are not on it."""
    f, quotes = flows(work), market(work)
    fit, rest = [], {"cut": [], "big": [], "old": [], "sold": []}
    for k in everything(work, skip):
        cap, age = market_cap(quotes.get(k), f[k]), seconds(work, k, quotes.get(k))
        new = age is not None and age < NEW_DAYS * 86400
        if cap and cap > MAX_MCAP:
            rest["big"].append(k)
        elif not any(w["b"] >= MIN_TRADED for w in f[k]["w"]):
            rest["sold"].append(k)
        elif new or held(f[k]) >= 2:
            fit.append((k, new))
        else:
            rest["old"].append(k)
    fit = [k for k, new in sorted(fit, key=lambda x: (-held(f[x[0]]), not x[1]))]   # equal ones stay sorted by money
    room = MAX_COINS - len(skip)
    return fit[:room], dict(rest, cut=fit[room:])


def full(work, skip=()):
    """The coins with a full paragraph: the list to read."""
    return choose(work, skip)[0]


_CREATED = {}


def created():
    """data/created.json: "chain:address" -> unix time a coin was made, from created.py."""
    if not _CREATED:
        _CREATED.update(load(os.path.join(HERE, "data", "created.json"), {}))
    return _CREATED


_DEX = {}


def dex(work):
    """What prices.py found: "chain:address" -> name, price, market cap, day the pool opened, change over 24 hours."""
    if work not in _DEX:
        _DEX[work] = load(os.path.join(work, "dex.json"), {})
    return _DEX[work]


# ---- wallet names: the labels carry a wallet's whole history; the first part is enough when it is unique ----
_SHORT = {}


def short(chain, name):
    if chain not in _SHORT:
        names = [n for n in load_wallets(chain).values() if n]
        _SHORT[chain] = collections.Counter(_cut(n) for n in names)
    s = _cut(name)
    return s if _SHORT[chain][s] <= 1 else name.removeprefix("fomo ")[:16] + ("…" if len(name.removeprefix("fomo ")) > 16 else "")


def _cut(name):
    head = "SM " if name.startswith("SM ") else ""
    n = name.removeprefix("SM ").removeprefix("fomo ").strip()
    m = re.match(r"\D+\d+", n)
    return head + (m.group(0) if m and len(m.group(0)) >= 4 else n)[:14].strip()


def md(s):
    return re.sub(r"([\\`*_\[\]<>#|~])", r"\\\1", s)


def usd(x):
    a = abs(x)
    return f"${a/1e6:.2f}M" if a >= 1e6 else f"${a/1000:.1f}k" if a >= 1000 else f"${a:.0f}"


def gain(x, cost=0):
    """'made $673 (+12%)', 'lost $40' or 'broke even'."""
    if abs(x) < 1:
        return "broke even"
    return f"{'made' if x > 0 else 'lost'} {usd(x)}" + (f" ({x / cost * 100:+.0f}%)" if cost > 0 else "")


def one_wallet(chain, w, px):
    """'SM jelly阴谋4 bought $2.8k, now -8%' / 'Unfaze车头 in and out for $900, made $673' / 'paid7 sold $1.2k, lost $300 (-20%)'."""
    n, b, s, cost, left, lc = md(short(chain, w["n"])), w["b"], w["s"], w["cost"], w["left"], w["lc"]
    now = left * px if px else None
    if b >= 1 > s:
        return f"{n} bought {usd(b)}" + (f", now {(now / lc - 1) * 100:+.0f}%" if now is not None and lc else "")
    made = None if cost is None else s - cost
    if b < 1:
        return f"{n} sold {usd(s)}" + ("" if made is None else f", {gain(made, cost)}")
    if cost is not None and cost > 1.3 * b:   # mostly coins it had from before
        return f"{n} sold {usd(s)}, {gain(made, cost)}"
    if left and lc >= 0.2 * b and made is not None and now is not None:
        total = made + now - lc
        return f"{n} bought {usd(b)}, sold {usd(s)}, " + (f"{'up' if total > 0 else 'down'} {usd(total)} so far" if abs(total) >= 1 else "even so far")
    return f"{n} in and out for {usd(b)}" + ("" if made is None else f", {gain(made)}")


def wallet_list(chain, f, px):
    """Every followed wallet on this coin with its result, SM first, then by size."""
    ws = sorted(f.get("w") or [], key=lambda w: (not w["sm"] or w["n"] in SLICERS, -(w["b"] + w["s"])))
    return " · ".join(one_wallet(chain, w, px) for w in ws)


def wallet_line(chain, f, px, pos=None):
    """Totals, then every wallet with its result, then what the SM wallets did over 7 days."""
    if not f:
        return f"no followed wallet traded ${MIN_TRADED} or more of it."
    many = lambda n: f"{n} wallet" + ("" if n == 1 else "s")
    hold = holders(f)
    sm = sum(w["sm"] for w in hold)
    bits = [f"{many(f['bw'])} bought {usd(f['b'])}"] * (f["b"] >= 1) + [f"{many(f['sw'])} sold {usd(f['s'])}"] * (f["s"] >= 1)
    bits += [f"{len(hold)} still hold{'s' * (len(hold) == 1)} it" + (f" ({sm} SM)" if sm else "")] * bool(hold)
    line = (", ".join(bits) + ". " if len(f.get("w") or []) > 1 and bits else "") + wallet_list(chain, f, px) + "."
    if pos and pos.get("sm_buyers"):
        line += f" SM over 7 days: {pos['sm_holding']} of {pos['sm_buyers']} still in, bought at about {usd(pos['sm_avg_entry_mcap'])}."
    return line
