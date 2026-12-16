#!/usr/bin/env python3
"""Screen sub-$500k coins your wallets are net buying against the playbook's gates (live GMGN data).

usage: screen.py WORKDIR [CHAIN]      reads WORKDIR/summary.json, writes WORKDIR/screen.json

Gates 2 (chart) and 4 (structure) are in gates.py. Gate 1, "catalyst still ahead", needs a human read.
  3 flow      followed wallets net buying >= $300 in the last 6h, more net buyers than net sellers
SM wallets count first: coins that SM wallets net bought are checked before the rest, and the
"SM" column says how many SM wallets net bought / net sold it in the window.
"""
import json, os, sys
from gates import check

WORK = sys.argv[1]
CHAIN = sys.argv[2] if len(sys.argv) > 2 else "sol"
MAX_MCAP, MIN_MCAP, LIMIT = 500_000, 5_000, 15
s = json.load(open(os.path.join(WORK, "summary.json")))

cands = [t for t in s["pool"] if not t["non_meme"] and t["approx_mcap"] and MIN_MCAP < t["approx_mcap"] < MAX_MCAP * 1.2
         and (t["net_buyers"] - t["net_sellers"] >= 1 or t["sm_net_buyers"] > t["sm_net_sellers"])]
cands.sort(key=lambda t: (t["sm_net_buyers"] - t["sm_net_sellers"], t["net_buyers"] - t["net_sellers"], t["net_usd"]),
           reverse=True)

out, todo, retry = [], cands[: LIMIT * 2], []
while todo and len(out) < LIMIT:
    t = todo.pop(0)
    x = check(CHAIN, t["address"])
    if not x and t["address"] not in retry:  # GMGN did not answer: try once more at the end
        retry.append(t["address"]); todo.append(t)
        continue
    if not x or x.get("not_meme") or x["mcap"] > MAX_MCAP:
        continue
    g3 = t["recent6h_net_usd"] >= 300 and t["net_buyers"] > t["net_sellers"]
    x.update({
        "flow_net_usd": t["net_usd"], "flow_6h_net_usd": t["recent6h_net_usd"],
        "net_buyers": t["net_buyers"], "net_sellers": t["net_sellers"], "net_buyer_names": t["net_buyer_names"],
        "sm_net_buyers": t["sm_net_buyers"], "sm_net_sellers": t["sm_net_sellers"], "sm_net_usd": t["sm_net_usd"],
        "sm_net_buyer_names": t["sm_net_buyer_names"],
        "gate_flow": g3, "gates_passed": int(x["gate_chart"]) + int(g3) + int(x["gate_structure"]),
    })
    out.append(x)
out.sort(key=lambda x: (x["gates_passed"], x["sm_net_buyers"] - x["sm_net_sellers"], x["flow_6h_net_usd"]), reverse=True)
json.dump(out, open(os.path.join(WORK, "screen.json"), "w"), ensure_ascii=False, indent=1)
for x in out:
    print(x["symbol"], x["mcap"], x["gates_passed"], x["gate_chart"], x["gate_flow"], x["gate_structure"], "SM", x["sm_net_buyers"])
