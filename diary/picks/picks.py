#!/usr/bin/env python3
"""The top five of each report, graded with live prices, so that the next five can be better than the last.

usage: picks.py grade [wallet|x]  refresh prices and results of every open pick, or only those of one report (GMGN, about 5 seconds a coin)
       picks.py set FILE          make FILE the new top five of its report; its older picks that are not in FILE end at the live price
       picks.py page              write README.md, the scoreboard

The wallet report and the X report each have their own list, so the score also shows which of the two finds better coins.
FILE is JSON, coins in rank order, texts in the language of the report:
  {"by": "wallet" or "x", "list": "2026-12-27 12:30",
   "picks": [{"chain", "address", "symbol", "out": exit line in dollars of market cap, "why", "risk"}, ...],
   "review": {"SYMBOL": "why this pick of the last list worked or failed", ...}, "lesson": "what I change from now on"}

How a pick is graded, the same for all:
- It starts at the live market cap when it enters the list. Staying on the list is not a new pick.
- It ends when a 4-hour candle closes under its exit line (at that close), or when it leaves the list (at the live price then).
- "Half off" is the same pick with half of it sold at +30%.
- From December 29, 20:00 on, the exit line of a pick that has reached +30% is its start price, so that a win does not become a loss again.
- For picks made from January 2, 2027, 23:00 on: once a pick has doubled, its exit line is half its highest price, so that a big win is not given back. Older picks keep their lines.
- The lists I gave in chat from December 21 to 25 end at their exit line or after 48 hours.
Nothing here is a trade. Run it only when no other GMGN job is running.
"""
import json, os, statistics, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "daily-flow"))
import gates  # noqa: E402

PATH = os.path.join(HERE, "picks.json")
OLD_HOURS, HALF = 48, 30
RAISE_FROM = 1798545600   # 2026-12-29 20:00 Beijing: from here on the line of a pick that reached +30% is its start price
TRAIL, TRAIL_FROM = 100, 1798902000   # picks made from 2027-01-02 23:00 Beijing on: once doubled, the line is half the highest price; older picks keep their lines


def load():
    return json.load(open(PATH, encoding="utf8")) if os.path.exists(PATH) else {"lists": [], "picks": []}


def save(d):
    json.dump(d, open(PATH, "w", encoding="utf8"), ensure_ascii=False, indent=1)


def bj(ts, fmt="%m-%d %H:%M"):
    return time.strftime(fmt, time.gmtime(ts + 8 * 3600))


def usd(x, zh=False):
    if x is None:
        return "?"
    if zh:
        return f"{x/1e8:.1f} 亿" if x >= 1e8 else f"{x/1e4:.0f} 万" if x >= 1e6 else f"{x/1e4:.1f} 万"
    return f"${x/1e6:.2f}M" if x >= 1e6 else f"${x/1000:.0f}k" if x >= 100_000 else f"${x/1000:.1f}k"


# ---- prices ----
def hours(chain, addr, start, end):
    """Hourly candles (start, high, low, close) in price; GMGN gives at most 100 per call."""
    out = {}
    while end > start:
        k = gates.cli(["market", "kline", "--chain", chain, "--address", addr, "--resolution", "1h", "--from", str(start), "--to", str(end)]) or {}
        time.sleep(1.5)
        got = [(c["time"] // 1000, float(c["high"]), float(c["low"]), float(c["close"])) for c in k.get("list") or []]
        new = [c for c in got if c[0] not in out]
        out.update({c[0]: c for c in new})
        if len(got) < 100 or not new:
            break
        end = min(out)
    return [out[t] for t in sorted(out)]


def live(p):
    i = gates.cli(["token", "info", "--chain", p["chain"], "--address", p["address"]])
    time.sleep(1.5)
    if not i:
        return None, None
    supply = float(i.get("circulating_supply") or i["total_supply"])
    return float(i["price"]["price"]) * supply, supply


def grade_one(p):
    """Update one open pick: the price now, the highest price since the pick, its exit line, and the 24h and 48h marks."""
    now, (mc, supply) = int(time.time()), live(p)
    if not supply:
        print("no data", p["symbol"])
        return
    L = [(t, h * supply, l * supply, c * supply) for t, h, l, c in hours(p["chain"], p["address"], p["t"] // 3600 * 3600, now)]
    last_day, closed, half_off, top = p["t"] + OLD_HOURS * 3600, None, False, 0
    for t, h, l, c in L:   # 4-hour candles end at 00, 04, 08, 12, 16 and 20 Beijing time
        e = t + 3600
        half_off = half_off or t >= p["t"] and h >= p["mcap"] * (1 + HALF / 100)
        top = max(top, h) if t >= p["t"] else top
        out = max(p.get("out") or 0, p["mcap"]) if half_off and e >= RAISE_FROM and not p.get("old") else p.get("out")
        if top >= p["mcap"] * (1 + TRAIL / 100) and p["t"] >= TRAIL_FROM:
            out = max(out or 0, top / 2)
        if p["t"] < e <= (min(now, last_day) if p.get("old") else now) and (e // 3600) % 4 == 0 and out and c < out:
            closed = {"t": e, "mcap": round(c), "why": "exit line"}
            break
    if not closed and p.get("old") and now >= last_day:
        x = [x for x in L if x[0] + 3600 <= last_day]
        closed = {"t": last_day, "mcap": round(x[-1][3] if x else mc), "why": "48 hours"}
    stop = closed["t"] if closed else now
    span = [x for x in L if p["t"] <= x[0] < stop]   # the hour of the pick itself is left out: its high may be older than the pick
    hi = max(span, key=lambda x: x[1]) if span else None
    p["hi"] = {"t": hi[0], "mcap": round(hi[1])} if hi and hi[1] > p["mcap"] else {"t": p["t"], "mcap": p["mcap"]}
    for h_ in (24, 48):
        m = [x for x in L if x[0] + 3600 <= p["t"] + h_ * 3600]
        if now >= p["t"] + h_ * 3600 and m:
            p[f"h{h_}"] = round(m[-1][3])
    p["now"] = {"t": now, "mcap": round(mc)}
    if closed:
        p["closed"] = closed


# ---- results ----
def result(p):
    """Percent from the pick to its end, or to the last price while it is open."""
    x = p.get("closed") or p.get("now")
    return (x["mcap"] / p["mcap"] - 1) * 100 if x else None


def best(p):
    return (p["hi"]["mcap"] / p["mcap"] - 1) * 100 if p.get("hi") else 0


def half(p):
    r = result(p)
    return r if r is None or best(p) < HALF else (HALF + r) / 2


def line(p):
    """The exit line that holds now: the line of the pick, its start price once half is off, half its highest price once it has doubled."""
    if p.get("old") or best(p) < HALF:
        return p.get("out")
    return max(p.get("out") or 0, p["mcap"], p["hi"]["mcap"] / 2 if best(p) >= TRAIL and p["t"] >= TRAIL_FROM else 0)


def kind(p, zh=False):
    """What the exit line is, when it is not the line of the pick itself."""
    if line(p) == p.get("out"):
        return ""
    if line(p) == p["mcap"]:
        return "（选入价）" if zh else ", its start price"
    return "（最高价的一半）" if zh else ", half its highest price"


def score(ps):
    ps = [p for p in ps if result(p) is not None]
    r = [result(p) for p in ps]
    return {"n": len(r), "up": sum(x > 0 for x in r), "avg": statistics.mean(r), "med": statistics.median(r), "best": max(r), "worst": min(r),
            "half": statistics.mean(half(p) for p in ps), "hit": sum(best(p) >= HALF for p in ps)} if r else None


# ---- lists ----
def of(d, by):
    return [x for x in d["lists"] if x["by"] == by or by == "wallet" and x["by"] == "chat"]


def picks_in(d, lst):
    by_id = {p["id"]: p for p in d["picks"]}
    return [by_id[i] for i in lst["order"]]


def new_list(d, spec):
    now, order, by = int(time.time()), [], spec["by"]
    if of(d, by) and of(d, by)[-1]["list"] == spec["list"]:   # the same list once more is a correction, not a new list
        d["lists"].remove(of(d, by)[-1])
    last = of(d, by)[-1] if of(d, by) else None
    for x in spec["picks"]:
        same = lambda p: p["chain"] == x["chain"] and p["address"].lower() == x["address"].lower()
        p = next((p for p in d["picks"] if p.get("by") == by and not p.get("closed") and same(p)), None)
        if not p:
            mc, _ = live(x)
            p = {"id": f"{x['symbol']} {by} {spec['list']}", "by": by, "symbol": x["symbol"], "chain": x["chain"], "address": x["address"],
                 "t": now, "mcap": round(mc), "now": {"t": now, "mcap": round(mc)}}
            d["picks"].append(p)
        p.setdefault("out", x.get("out"))   # a pick that stays keeps its exit line
        if x.get("out") != p["out"]:
            print(p["symbol"], "keeps its exit line", p["out"])
        p.update(why=x["why"], risk=x["risk"])
        order.append(p["id"])
    for p in d["picks"]:
        if p.get("by") == by and not p.get("closed") and p["id"] not in order:
            mc, _ = live(p)
            if mc:
                p["now"] = {"t": now, "mcap": round(mc)}
                p["closed"] = {"t": now, "mcap": round(mc), "why": "left the list"}
    names = {p["symbol"]: p["id"] for p in picks_in(d, last)} if last else {}
    d["lists"].append({"by": by, "list": spec["list"], "t": now, "order": order, "lesson": spec.get("lesson", ""),
                       "review": {names.get(k, k): v for k, v in (spec.get("review") or {}).items()}})


# ---- what the reports print ----
def five(d, by, coin, zh=False):
    """The current five of one report. coin(chain, address) gives {"head": age and so on, "text": what it does, "wallets" or "posts": line or ""}."""
    L, lst = [], of(d, by)[-1]
    for i, p in enumerate(picks_in(d, lst), 1):
        c, mc, r = coin(p["chain"], p["address"]), (p.get("now") or p)["mcap"], result(p)
        L += [f"### {i}. {p['symbol']} · {usd(mc, zh)} · {c['head']}", "", f"`{p['address']}`", "", c["text"], ""]
        if c.get("wallets"):
            L += [("**钱包**　" if zh else "**Wallets:** ") + c["wallets"], ""]
        if c.get("posts"):
            L += ["**原帖**　" + c["posts"], ""]
        kept = p["t"] < lst["t"]
        up = usd(p["mcap"] * (1 + HALF / 100), zh)
        if zh:
            L += [f"**为什么选**　{p['why']}", "", f"**风险**　{p['risk']}", "",
                  "**计划**　" + (f"{bj(p['t'])} 在 {usd(p['mcap'], zh)}选入，到现在 {r:+.0f}%，继续留着。" if kept else f"新选入，{usd(p['mcap'], zh)}。")
                  + (f"已经到过 +{HALF}%，一半落袋；剩下的，" if best(p) >= HALF else f"涨 {HALF}%（{up}）先卖一半，")
                  + (f"4 小时收在 {usd(line(p), zh)}{kind(p, zh)}下方就放下。" if line(p) else "没有放下线。"), ""]
        else:
            L += [f"**Why:** {p['why']}", "", f"**Risk:** {p['risk']}", "",
                  "**Plan:** " + (f"kept since {bj(p['t'])}, {r:+.0f}% from {usd(p['mcap'])}. " if kept else f"new, at {usd(p['mcap'])}. ")
                  + (f"It passed +{HALF}%, so half is off. The rest goes" if best(p) >= HALF else f"Half off at {up} (+{HALF}%). Out")
                  + (f" on a 4-hour close under {usd(line(p))}{kind(p)}." if line(p) else " without an exit line."), ""]
    return L


WHY = {"exit line": ("closed under its line", "收在放下线下方"), "48 hours": ("after 48 hours", "满 48 小时"), "left the list": ("left the list", "移出")}


def review(d, by, zh=False):
    """The five before the current ones, one line each: price then and now, the highest price, and why it worked or failed.

    The wallet report prints it in Chinese too, but with the dollar amounts of the rest of that report.
    """
    usd = lambda x, zh=False: globals()["usd"](x, zh and by == "x")
    lists = of(d, by)
    if len(lists) < 2:
        return []
    now, L = lists[-1], []
    for p in picks_in(d, lists[-2]):
        x, r = p.get("closed") or p["now"], result(p)
        text = (now.get("review") or {}).get(p["id"], "")
        if zh:
            end = f"{bj(x['t'])} {WHY[x['why']][1]}，{usd(x['mcap'], zh)}" if p.get("closed") else f"现在 {usd(x['mcap'], zh)}"
            L.append(f"- **{p['symbol']} {r:+.0f}%**　{usd(p['mcap'], zh)} → {end}，最高 {best(p):+.0f}%。{text}")
        else:
            end = f"{usd(x['mcap'])} ({WHY[x['why']][0]}, {bj(x['t'])})" if p.get("closed") else f"{usd(x['mcap'])} now"
            L.append(f"- **{p['symbol']} {r:+.0f}%** · {usd(p['mcap'])} → {end}, high {best(p):+.0f}%. {text}")
    return L + [""]


def group(d, by):
    return [p for p in d["picks"] if p.get("by") == by and result(p) is not None]


def score_line(s, zh=False):
    if zh:
        return (f"{s['n']} 枚，{s['up']} 枚上涨，平均 {s['avg']:+.0f}%，中位数 {s['med']:+.0f}%。{s['hit']} 枚曾涨过 {HALF}%，如果那时先卖一半，平均 {s['half']:+.0f}%。")
    return (f"{s['n']} picks, {s['up']} up, average {s['avg']:+.0f}%, middle {s['med']:+.0f}%. {s['hit']} of them rose {HALF}% or more first; "
            f"with half sold there the average is {s['half']:+.0f}%.")


def page(d):
    row = lambda p: (f"| {bj(p['t'])} | [{p['symbol']}](https://gmgn.ai/{p['chain']}/token/{p['address']}) | {usd(p['mcap'])} | {best(p):+.0f}% | "
                     + (f"{usd(p['closed']['mcap'])} · {bj(p['closed']['t'])} · {p['closed']['why']}" if p.get("closed") else f"{usd(p['now']['mcap'])} · open")
                     + f" | **{result(p):+.0f}%** | {half(p):+.0f}% |")
    L = ["# Top five: the scoreboard", "",
         "The top five of both reports, all graded the same way, so I can see what works and change what does not.", ""]
    for by, name in (("wallet", "Wallet report, since December 27"), ("x", "X report, since December 27"), ("chat", "Lists I gave in chat, December 21 to 25")):
        ps = group(d, by)
        if ps:
            old = [p for p in ps if p["now"]["t"] > p["t"]]
            L += [f"## {name}", "", score_line(score(old)) if old else "They have just started, so there is no score yet.", "", "| Picked | Coin | At | Highest | End | Result | Half off |", "|---|---|---|---|---|---|---|"]
            L += [row(p) for p in sorted(ps, key=lambda p: -p["t"])] + [""]
    ls = list({(x["by"], x["list"]): x for x in d["lists"] if x.get("lesson")}.values())[::-1]
    if ls:
        L += ["## What I changed, newest first", ""] + [f"- **{x['list'][5:]}, {'X' if x['by'] == 'x' else 'wallet'} report.** {x['lesson']}" for x in ls] + [""]
    L += ["## How a pick is graded", "",
          "- It starts at the live market cap when it enters the list. Staying on the list is not a new pick.",
          "- It ends when a 4-hour candle closes under its exit line, at that close, or when it leaves the list, at the live price then.",
          f"- \"Half off\" is the same pick with half of it sold at +{HALF}%.",
          f"- Since December 29, 20:00: once a pick has reached +{HALF}%, its exit line is its start price, so that a win does not become a loss again.",
          "- For picks made since January 2, 2027, 23:00: once a pick has doubled, its exit line is half its highest price, so that a big win is not given back. Older picks keep their lines.",
          f"- The lists given in chat end at their exit line or after {OLD_HOURS} hours. The first one had no exit lines.",
          "- The highest price leaves out the hour of the pick. Fees and thin pools are not counted, so a real trade would have done worse.",
          "- A pick is an idea to watch, not a trade I made, and not financial advice.", "",
          "Data: [picks.json](picks.json) · script: [picks.py](picks.py)", ""]
    open(os.path.join(HERE, "README.md"), "w", encoding="utf8").write("\n".join(L))


if __name__ == "__main__":
    d, cmd = load(), sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "grade":
        only = sys.argv[2] if len(sys.argv) > 2 else None   # the records of the other report stay as they are
        if only not in (None, "wallet", "x"):
            sys.exit(__doc__)
        for p in d["picks"]:
            if not p.get("closed") and only in (None, p.get("by")):
                grade_one(p)
                print(p.get("by"), p["symbol"], usd(p["mcap"]), "->", p.get("closed") or p.get("now"), f"{result(p) or 0:+.0f}%", "high", f"{best(p):+.0f}%", flush=True)
        save(d)
    elif cmd == "set":
        spec = json.load(open(sys.argv[2], encoding="utf8"))
        new_list(d, spec)
        save(d)
        print("top five:", [(p["symbol"], p["mcap"], p["out"]) for p in picks_in(d, of(d, spec["by"])[-1])])
    elif cmd != "page":
        sys.exit(__doc__)
    page(d)
