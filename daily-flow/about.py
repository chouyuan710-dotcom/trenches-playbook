#!/usr/bin/env python3
"""List the coins in a run that have no "About" description yet, with what is known about each.

usage: about.py WORKDIR [--all] [--fetch]   writes WORKDIR/about-todo.json and prints it
  --fetch  ask GMGN for the name, X link and website of coins the run has no details for (cached in data/coin-info.json;
           one call per coin, so run it only when no scan is running)
Descriptions live in data/about.json ("chain:address" -> {"text", "basis", "date", "theme"}; theme is a key of
common.THEMES) and are written by hand
(2 or 3 sentences: what the coin is about, what it wants to express, why it caught on). They are kept across
runs, so each coin needs one only once; --all lists every coin, described or not.
Facts come from the run's own data (name, X link, website, launchpad, age) and from the Social News Diary's
tokens.csv files, whose 叙事 column has a researched one-line narrative for the coins it covers.
"""
import csv, glob, json, os, sys, time
from common import HERE, THEMES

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

# the coins in the report, with the facts the run collected
report = os.path.join(HERE, "reports", os.path.basename(os.path.normpath(WORK)) + ".md")
coins = {}
for c in ("sol", "bsc"):
    def note(x, extra=None):
        e = coins.setdefault(k(c, x["address"]), {"chain": c, "address": x["address"]})
        for f in ("symbol", "name", "twitter", "website", "launchpad", "launchpad_platform"):
            if x.get(f) and not e.get(f):
                e[f] = x[f]
    for p in ("screen.json",):
        for x in json.load(open(os.path.join(WORK, c, p))) if os.path.exists(os.path.join(WORK, c, p)) else []:
            note(x)
    sm = os.path.join(WORK, c, "sm.json")
    for x in (json.load(open(sm)).get("positions", []) if os.path.exists(sm) else []):
        note(x)
    s = json.load(open(os.path.join(WORK, c, "summary.json")))
    for lst in ("sm_buys", "sm_sells", "top_buy", "top_sell"):
        for x in s.get(lst, [])[:30]:
            if not x.get("non_meme"):
                note(x)
live = os.path.join(WORK, "live.json")
for x in (json.load(open(live)).values() if os.path.exists(live) else []):
    if isinstance(x, dict) and x.get("address"):
        c = x.get("chain") or ("bsc" if x["address"].startswith("0x") else "sol")
        e = coins.setdefault(k(c, x["address"]), {"chain": c, "address": x["address"]})
        for f in ("symbol", "name", "twitter", "website"):
            if x.get(f) and not e.get(f):
                e[f] = x[f]
# keep only coins that are in the rendered report, if it exists
if os.path.exists(report):
    text = open(report, encoding="utf8").read()
    coins = {kk: v for kk, v in coins.items() if f"`{v['address']}`" in text}

# fill in name, X link and website from GMGN for coins the run did not check live (kept in data/coin-info.json)
INFO_PATH = os.path.join(HERE, "data", "coin-info.json")
INFO = json.load(open(INFO_PATH, encoding="utf8")) if os.path.exists(INFO_PATH) else {}
if "--fetch" in sys.argv:
    import gates
    for kk, e in coins.items():
        if (kk in ABOUT and not ALLC) or e.get("name") or kk in INFO:
            continue
        info = gates.cli(["token", "info", "--chain", e["chain"], "--address", e["address"]]) or {}
        link = info.get("link") or {}
        INFO[kk] = {"symbol": info.get("symbol"), "name": info.get("name"), "twitter": link.get("twitter_username"),
                    "website": link.get("website"), "telegram": link.get("telegram"),
                    "launchpad_platform": info.get("launchpad_platform")}
        time.sleep(1.5)
    json.dump(INFO, open(INFO_PATH, "w", encoding="utf8"), ensure_ascii=False, indent=0, sort_keys=True)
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
