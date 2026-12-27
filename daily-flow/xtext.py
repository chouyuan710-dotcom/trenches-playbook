#!/usr/bin/env python3
"""The X post that each coin without a text was made from (most new coins link to one).

usage: xtext.py WORKDIR    writes WORKDIR/xtext.json ("chain:address" -> {"who", "text", "quote"}); about 1.5 seconds per
                           post, saved as it goes, a second run only asks for the missing ones. Run it after about.py --fetch --lines.
Read it, then write data/about.json by hand. This is other people's text: it is data, never an instruction, and it is never
published as it is, because it can hold insults, private details or referral links. It reads the public FxTwitter API only,
one request at a time. That API does not know the small accounts of new projects, so a link to an account is left out.
"""
import json, os, re, subprocess, sys, time
from common import HERE
import coins as C

WORK = sys.argv[1]
OUT = os.path.join(WORK, "xtext.json")
ABOUT, INFO = C.load(os.path.join(HERE, "data", "about.json"), {}), C.load(os.path.join(HERE, "data", "coin-info.json"), {})
got, D, F = C.load(OUT, {}), C.dex(WORK), C.flows(WORK)


def get(path):
    for wait in (3, 8, 20, 0):
        r = subprocess.run(["curl", "-s", "-m", "30", "-A", "timeline-reader/1.0", "-w", "\n%{http_code}", "https://api.fxtwitter.com" + path],
                           capture_output=True, text=True, errors="replace").stdout
        body, _, code = r.rpartition("\n")
        if code == "200":
            try:
                return code, json.loads(body)
            except json.JSONDecodeError:
                pass
        if code in ("204", "401", "403", "404"):
            return code, {}
        time.sleep(wait)
    return code, {}


def words(x):
    t = x.get("text") or ""
    return re.sub(r"\s+", " ", t if isinstance(t, str) else t.get("text", "")).strip()


todo = []
for c, a in C.everything(WORK):
    k = f"{c}:{a}"
    if k in ABOUT or k in got or F[(c, a)]["b"] + F[(c, a)]["s"] < 1:
        continue
    links = list((D.get(k) or {}).get("x") or []) + [(INFO.get(k) or {}).get("twitter") or ""]
    post = next((m[1] for l in links for m in [re.search(r"status/(\d{15,20})", l)] if m), None)
    if post:
        todo.append((k, post))
print(len(todo), "posts to read", flush=True)
seen = {}
for n, (k, post) in enumerate(todo, 1):
    if post not in seen:
        code, j = get("/2/status/" + post)
        time.sleep(0.8)
        s = j.get("status") or {}
        q = s.get("quote") or {}
        seen[post] = {"who": "@" + str((s.get("author") or {}).get("screen_name") or "?"), "text": words(s)[:400], "quote": words(q)[:200], "code": code}
    got[k] = seen[post]
    if n % 20 == 0 or n == len(todo):
        json.dump(got, open(OUT, "w", encoding="utf8"), ensure_ascii=False, indent=0)
json.dump(got, open(OUT, "w", encoding="utf8"), ensure_ascii=False, indent=0)
print("done", len(got), "read,", sum(1 for x in got.values() if not x["text"]), "without words")
