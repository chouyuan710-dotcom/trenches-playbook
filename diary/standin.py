#!/usr/bin/env python3
"""Is a report missing on GitHub, and who writes it then? The rule is in AGENTS.md.

usage: standin.py                    the newest edition of both reports: published, being written, not due yet, or MISSING
       standin.py take REPORT NAME   REPORT is wallet or x, NAME is Claude or Codex: adds a line to stand-ins.md. Commit and push it
                                     before any other work and run standin.py again: the first line on main wins

All times are Beijing time. It reads main on GitHub, not the local files. When GitHub can't be read it stops: then nobody knows whether
a report is missing, and nobody steps in.
"""
import os, re, subprocess, sys
from datetime import datetime, timedelta, timezone

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = "diary/stand-ins.md"
# its writer, the stand-in, start of an edition -> when it counts as missing, hours the work takes, and its page
REPORTS = {
    "wallet": ("Claude", "Codex", {"05:13": "08:00", "17:13": "20:00"}, 3, r"daily-flow/reports/(\d{4}-\d\d-\d\d-\d{4})\.md"),
    "x": ("Codex", "Claude", {"07:31": "08:45", "19:31": "20:45"}, 2, r"diary/social-news-diary/(\d{4}-\d\d-\d\d-\d{4})/README\.md"),
}
# A temporary handover: this writer covers both reports, for editions that start before HANDOVER_ENDS (None: until the owner ends it).
# The last one went from December 30 to January 2 (AGENTS.md). Set TEMPORARY_WRITER to None for the usual rotation.
TEMPORARY_WRITER, HANDOVER_ENDS = "Codex", "2027-01-03 05:13"
EARLY = timedelta(minutes=30)   # a run may start a little before its planned time
HOLDS = timedelta(hours=4)      # a line without a report keeps the other one away for this long


def at(day, clock):
    return datetime.strptime(f"{day:%Y-%m-%d} {clock}", "%Y-%m-%d %H:%M")


def covering(start):
    """Who covers both reports for an edition that starts then, or None: the usual rotation."""
    return TEMPORARY_WRITER if HANDOVER_ENDS is None or start < datetime.strptime(HANDOVER_ENDS, "%Y-%m-%d %H:%M") else None


def state(report, now, files, log):
    """(state, start of the newest edition, what to say)"""
    writer, second, times, hours, page = REPORTS[report]
    starts = [at(now + timedelta(d), t) for d in (-1, 0, 1) for t in times]
    start, after = max(s for s in starts if s <= now), min(s for s in starts if s > now)
    due = at(start, times[f"{start:%H:%M}"])
    for f in files:
        m = re.fullmatch(page, f)
        if m and start - EARLY <= datetime.strptime(m[1], "%Y-%m-%d-%H%M") < after - EARLY:
            return "published", start, f"published, nothing to do ({f})"
    line = rf"(?m)^\| {start:%Y-%m-%d %H:%M} \| {report} \| (\w+) \| (\d{{4}}-\d\d-\d\d \d\d:\d\d) \| being written \|"
    for who, since in re.findall(line, log):
        if now - datetime.strptime(since, "%Y-%m-%d %H:%M") < HOLDS:
            return "taken", start, f"{who} is writing it since {since[11:]}"
    if now < due:
        return "open", start, f"not there yet, counts as missing from {due:%H:%M} on"
    if now > after - timedelta(hours=hours):
        return "over", start, f"missed, and too late to write it now: the next one starts at {after:%H:%M}"
    if cover := covering(start):
        return "missing", start, f"MISSING. {cover} is covering this edition: python3 diary/standin.py take {report} {cover}"
    return "missing", start, f"MISSING. {writer} did not publish it, so {second} writes it: python3 diary/standin.py take {report} {second}"


def github():
    """The report pages and the text of stand-ins.md on main, as GitHub has them now."""
    def git(*a):
        p = subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True)
        return p.stdout if p.returncode == 0 and p.stdout or a[0] == "fetch" and p.returncode == 0 else sys.exit(
            f"GitHub can't be read, so nobody steps in now: git {a[0]}: {p.stderr.strip()[-200:]}")
    git("fetch", "-q", "origin", "main")
    return git("ls-tree", "-r", "--name-only", "FETCH_HEAD", "daily-flow/reports", "diary/social-news-diary").splitlines(), git("show", f"FETCH_HEAD:{LOG}")


def main(args):
    take = len(args) == 3 and args[0] == "take" and args[1] in REPORTS and args[2] in REPORTS[args[1]][:2]
    if args and not take:
        sys.exit(__doc__)
    files, log = github()
    now = datetime.now(timezone(timedelta(hours=8))).replace(tzinfo=None)
    if not take:
        print(f"{now:%Y-%m-%d %H:%M} Beijing")
        for r in REPORTS:
            _, start, text = state(r, now, files, log)
            print(f"{r} report of {start:%m-%d %H:%M}: {text}")
        return
    _, report, who = args
    what, start, text = state(report, now, files, log)
    cover = covering(start)
    if cover and who != cover:
        sys.exit(f"no line added. {cover} is covering this edition")
    if what != "missing" and not (what == "open" and who == (cover or REPORTS[report][0])):   # a writer who is late takes the own edition early
        sys.exit(f"no line added. {report} report of {start:%m-%d %H:%M}: {text}")
    with open(os.path.join(REPO, LOG), "a", encoding="utf8") as f:
        f.write(f"| {start:%Y-%m-%d %H:%M} | {report} | {who} | {now:%Y-%m-%d %H:%M} | being written |\n")
    print(f"line added for {who}. Commit and push {LOG} now, then run standin.py again")


if __name__ == "__main__":
    main(sys.argv[1:])
