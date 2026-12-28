#!/usr/bin/env python3
"""List the coins with a full paragraph in the report that have no "About" description yet, with what is known about each.

usage: about.py WORKDIR [--all] [--fetch [--lines]]   writes WORKDIR/about-todo.json and prints it
  --fetch  ask GMGN for the name, X link and website of coins the run has no details for (cached in data/coin-info.json;
           one call per coin, about 2 seconds each, so run it only when no scan is running)
  --lines  the same for the one-line coins, which show the X link when they have no text (10 to 15 minutes, in the background)
Descriptions live in data/about.json ("chain:address" -> {"text", "basis", "date", "theme"}; theme is a key of
common.THEMES) and are written by hand
(2 or 3 sentences: what the coin is about, what it wants to express, why it caught on). They are kept across
runs, so each coin needs one only once, and no age, "today" or "this week" belongs in them; --all lists every coin, described or not.
Facts come from the run's own data (name, X link, website, launchpad, age; dex.json) and from the Social News Diary's
tokens.csv files, whose 叙事 column has a researched one-line narrative for the coins it covers.
"""
import csv, glob, json, os, sys, time
from common import HERE, THEMES
import coins as short_list

WORK = sys.argv[1]
ALLC = "--all" in sys.argv
ABOUT = json.load(open(os.path.join(HERE, "data", "about.json"), encoding="utf8")) if os.path.exists(os.path.join(HERE, "data", "about.json")) else {}
CREATED = json.load(open(os.path.join(HERE, "data", "created.json"))) if os.path.exists(os.path.join(HERE, "data", "created.json")) else {}


def k(c, a):
    return f"{c}:{a.lower() if a.startswith('0x') else a}"


# the Social News Diary's narratives, newest report last so it wins
diary = {}
for p in sorted(glob.glob(os.path.join(HERE, "..", "diary", "social-news-diary", "20*", "tokens.csv"))):
    for r in csv.DictReader(open(p, encoding="utf-8-sig")):
        ca, chain = (r.get("CA") or "").strip(), (r.get("链") or "")
        c = "bsc" if ca.startswith("0x") and "BSC" in chain.upper() else "sol" if "Solana" in chain else None
        if c and ca and r.get("叙事"):
            diary[k(c, ca)] = {"diary": r["叙事"], "diary_report": os.path.basename(os.path.dirname(p))}

# the coins with a full paragraph and the open picks, with the facts the run collected
F, quotes = short_list.flows(WORK), short_list.market(WORK)
d = short_list.load(os.path.join(HERE, "..", "diary", "picks", "picks.json"), {"picks": []})
want = [(c, F[(c, a)]["address"]) for c, a in short_list.full(WORK)] + [(p["chain"], p["address"]) for p in d["picks"] if not p.get("closed") and short_list.eligible_pick(p, quotes, F)]
coins = {k(c, a): {"chain": c, "address": a, "symbol": (F.get(short_list.key(c, a)) or {}).get("sym")} for c, a in want}
for c in ("sol", "bsc"):
    for x in short_list.load(os.path.join(WORK, c, "screen.json"), []) + (short_list.load(os.path.join(WORK, c, "sm.json")) or {}).get("positions", []):
        e = coins.get(k(c, x["address"]))
        for f in ("symbol", "name", "twitter", "website", "launchpad"):
            if e and x.get(f) and not e.get(f):
                e[f] = x[f]
for kk, x in short_list.dex(WORK).items():
    if kk in coins:
        for f, v in (("symbol", x["symbol"]), ("name", x["name"]), ("twitter", (x["x"] or [None])[0]), ("website", (x["web"] or [None])[0])):
            if v and not coins[kk].get(f):
                coins[kk][f] = v
        coins[kk]["mcap"] = round(x["mcap"])
live = os.path.join(WORK, "live.json")
for x in (json.load(open(live)).values() if os.path.exists(live) else []):
    if isinstance(x, dict) and x.get("address"):
        c = x.get("chain") or ("bsc" if x["address"].startswith("0x") else "sol")
        e = coins.get(k(c, x["address"]))
        for f in ("symbol", "name", "twitter", "website"):
            if e and x.get(f) and not e.get(f):
                e[f] = x[f]
# fill in name, X link and website from GMGN for coins the run did not check live (kept in data/coin-info.json)
INFO_PATH = os.path.join(HERE, "data", "coin-info.json")
INFO = json.load(open(INFO_PATH, encoding="utf8")) if os.path.exists(INFO_PATH) else {}
if "--fetch" in sys.argv:
    import gates
    ask = [(kk, e["chain"], e["address"]) for kk, e in coins.items()
           if (kk not in ABOUT or ALLC) and not e.get("twitter") and not e.get("website") and kk not in INFO]
    if "--lines" in sys.argv:   # the one-line coins without a text get a link to their X post or account instead
        D = short_list.dex(WORK)
        ask += [("%s:%s" % x, x[0], F[x]["address"]) for x in short_list.everything(WORK) if F[x]["b"] + F[x]["s"] >= 1
                and not short_list.is_full(F[x]) and "%s:%s" % x not in ABOUT and "%s:%s" % x not in INFO and not (D.get("%s:%s" % x) or {}).get("x")]
    save = lambda: json.dump(INFO, open(INFO_PATH, "w", encoding="utf8"), ensure_ascii=False, indent=0, sort_keys=True)
    print(len(ask), "coins to ask GMGN about", flush=True)
    for n, (kk, chain, addr) in enumerate(ask, 1):
        info = gates.cli(["token", "info", "--chain", chain, "--address", addr])
        time.sleep(1.1)
        if not info:
            continue
        link = info.get("link") or {}
        INFO[kk] = {"symbol": info.get("symbol"), "name": info.get("name"), "twitter": link.get("twitter_username"),
                    "website": link.get("website"), "telegram": link.get("telegram"),
                    "launchpad_platform": info.get("launchpad_platform")}
        if n % 25 == 0:
            save()
    save()
for kk, e in coins.items():
    for f, v in (INFO.get(kk) or {}).items():
        if v and not e.get(f):
            e[f] = v

todo = []
for kk, e in coins.items():
    if kk in ABOUT and not ALLC:
        continue
    ts = CREATED.get(kk)
    e["age_days"] = round((time.time() - ts) / 86400, 1) if ts else None
    e.update(diary.get(kk, {}))
    if kk in ABOUT:
        e["about"] = ABOUT[kk]["text"]
        e["theme"] = ABOUT[kk].get("theme")
    todo.append(e)
json.dump(todo, open(os.path.join(WORK, "about-todo.json"), "w"), ensure_ascii=False, indent=1)
print(f"{len(todo)} coins without a description" if not ALLC else f"{len(todo)} coins")
print("themes:", ", ".join(f"{k} = {v}" for k, v in THEMES.items()))
for e in todo:
    print(json.dumps(e, ensure_ascii=False))
