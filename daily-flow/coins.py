"""Which coins go into the short report, and one line on how the followed wallets did with a coin.

Shared by report.py, about.py, created.py and recheck.py, so that all of them work on the same short list.
"""
import collections, json, os, re
from common import HERE, NONMEME_PREFIX, load_wallets

MAX_COINS = 20       # coins with their own entry, on top of the top five
WITH_FIVE = 25       # enough to cover them whichever coins the top five takes out of the list
MIN_TRADED = 1500    # bought plus sold by the followed wallets, or
MIN_SM = 500         # bought or sold by SM wallets
SLICERS = {"SM 浣熊出货30"}   # buys and sells in fixed half-hour slices: its trades say little about a coin
CHAINS = ("sol", "bsc")


def load(path, default=None):
    return json.load(open(path, encoding="utf8")) if os.path.exists(path) else default


def key(chain, addr):
    return chain, (addr.lower() if addr.startswith("0x") else addr)


def summaries(work):
    return {c: s for c in CHAINS for s in [load(os.path.join(work, c, "summary.json"))] if s}


def flows(work):
    """(chain, address) -> the window's flow of every coin the wallets traded, with its address."""
    return {key(c, a): dict(f, address=a) for c, s in summaries(work).items() for a, f in s["all_flows"].items()}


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


def select(work, skip=(), most=WITH_FIVE):
    """The coins of the short report, most important first; the coins in `skip` (the top five) have their place elsewhere."""
    out = []
    for k, f in flows(work).items():
        if k in skip or NONMEME_PREFIX.get(f["address"][:6]):
            continue
        sm = sum(w["b"] + w["s"] for w in f.get("w") or [] if w["sm"] and w["n"] not in SLICERS)
        if f["b"] + f["s"] >= MIN_TRADED or sm >= MIN_SM:
            out.append((weight(f), k))
    return [k for _, k in sorted(out, key=lambda x: -x[0])[:most]]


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


def usd(x):
    a = abs(x)
    return f"${a/1e6:.2f}M" if a >= 1e6 else f"${a/1000:.1f}k" if a >= 1000 else f"${a:.0f}"


def one_wallet(chain, w, px):
    """'SM jelly阴谋4 bought $2.8k, now -8%' / 'Unfaze车头 in and out, made $673' / 'paid7 sold $1.2k, lost $300'."""
    n, b, s, cost, left, lc = short(chain, w["n"]), w["b"], w["s"], w["cost"], w["left"], w["lc"]
    now = left * px if px else None
    if b and not s:
        return f"{n} bought {usd(b)}" + (f", now {(now / lc - 1) * 100:+.0f}%" if now is not None and lc else "")
    made = None if cost is None else s - cost
    if not b:
        return f"{n} sold {usd(s)}" + ("" if made is None else f", {'made' if made >= 0 else 'lost'} {usd(made)}" + (f" ({made / cost * 100:+.0f}%)" if cost > 0 else ""))
    if cost is not None and cost > 1.3 * b:   # mostly coins it had from before
        return f"{n} sold {usd(s)}, {'made' if made >= 0 else 'lost'} {usd(made)} ({made / cost * 100:+.0f}%)"
    if left and lc >= 0.2 * b and made is not None and now is not None:
        total = made + now - lc
        return f"{n} bought {usd(b)}, sold {usd(s)}, {'up' if total >= 0 else 'down'} {usd(total)} so far"
    return f"{n} in and out for {usd(b)}" + ("" if made is None else f", {'made' if made >= 0 else 'lost'} {usd(made)}")


def wallet_line(chain, f, px, pos=None, most=4):
    """One line on the followed wallets: totals, then the wallets that matter most, SM first, each with its result."""
    if not f:
        return "none of the followed wallets traded it."
    many = lambda n: f"{n} wallet" + ("" if n == 1 else "s")
    bits = [f"{many(f['bw'])} bought {usd(f['b'])}"] * (f["b"] >= 1) + [f"{many(f['sw'])} sold {usd(f['s'])}"] * (f["s"] >= 1)
    ws = sorted((w for w in f.get("w") or [] if w["b"] + w["s"] >= 200), key=lambda w: (not w["sm"] or w["n"] in SLICERS, -(w["b"] + w["s"])))[:most]
    line = ", ".join(bits) + "." + (" " + " · ".join(one_wallet(chain, w, px) for w in ws) + "." if ws else "")
    if pos and pos.get("sm_buyers"):
        line += f" SM over 7 days: {pos['sm_holding']} of {pos['sm_buyers']} still in, bought at about {usd(pos['sm_avg_entry_mcap'])}."
    return line
