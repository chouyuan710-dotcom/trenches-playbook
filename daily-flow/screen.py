#!/usr/bin/env python3
"""Screen sub-$500k coins your wallets are net buying against the playbook's gates (live GMGN data).

usage: screen.py WORKDIR [CHAIN]      reads WORKDIR/summary.json, writes WORKDIR/screen.json

Gates checked automatically (gate 1, "catalyst still ahead", needs a human read):
  2 chart     not fading (price >= 50% of the last-24h high) and either near ATH (>= 70%)
              or the last 12h high is above the 12h before it
  3 flow      followed wallets net buying >= $300 in the last 6h, more net buyers than net sellers
  4 structure dev sold out, top-10 < 30%, liquidity >= 10% of market cap,
              bots < 60%, bundlers < 30%
"""
import json, os, subprocess, sys, time

WORK = sys.argv[1]
CHAIN = sys.argv[2] if len(sys.argv) > 2 else "sol"
MAX_MCAP, MIN_MCAP, LIMIT = 500_000, 5_000, 12
s = json.load(open(os.path.join(WORK, "summary.json")))


def cli(args):
    for attempt in range(5):
        p = subprocess.run(["gmgn-cli"] + args + ["--raw"], capture_output=True, text=True, timeout=120)
        if p.returncode == 0:
            try:
                return json.loads(p.stdout)
            except json.JSONDecodeError:
                pass
        time.sleep(8 * (attempt + 1))
    return None


cands = [t for t in s["pool"] if not t["non_meme"] and t["approx_mcap"] and MIN_MCAP < t["approx_mcap"] < MAX_MCAP * 1.2
         and t["net_buyers"] - t["net_sellers"] >= 1]
cands.sort(key=lambda t: (t["net_buyers"] - t["net_sellers"], t["net_usd"]), reverse=True)

out = []
for t in cands[: LIMIT * 2]:
    if len(out) >= LIMIT:
        break
    info = cli(["token", "info", "--chain", CHAIN, "--address", t["address"]])
    time.sleep(2)
    if not info:
        continue
    price = float(info["price"]["price"])
    supply = float(info.get("circulating_supply") or info["total_supply"])
    mcap = price * supply
    if mcap > MAX_MCAP:
        continue
    now = int(time.time())
    k = cli(["market", "kline", "--chain", CHAIN, "--address", t["address"], "--resolution", "4h",
             "--from", str(now - 3 * 86400), "--to", str(now)]) or {}
    time.sleep(2)
    candles = [{"t": c["time"] // 1000, "c": float(c["close"]) * supply, "h": float(c["high"]) * supply,
                "v": float(c["volume"])} for c in (k.get("list") or [])]
    st, dev, tags, link = info.get("stat", {}), info.get("dev", {}), info.get("wallet_tags_stat", {}), info.get("link", {})
    ath = float(info.get("ath_price") or 0) * supply
    liq = float(info.get("liquidity") or 0)
    hi24 = max([c["h"] for c in candles[-6:]] or [mcap])
    last12, prev12 = [c["h"] for c in candles[-3:]], [c["h"] for c in candles[-6:-3]]
    rising = bool(last12 and prev12 and max(last12) > max(prev12))
    near_ath = ath > 0 and mcap >= 0.7 * ath
    g2 = mcap >= 0.5 * hi24 and (near_ath or rising)
    g3 = t["recent6h_net_usd"] >= 300 and t["net_buyers"] > t["net_sellers"]
    top10 = float(st.get("top_10_holder_rate") or 0)
    bots = float(st.get("bot_degen_rate") or 0)
    bund = float(st.get("top_bundler_trader_percentage") or 0)
    g4 = (dev.get("creator_token_status") == "creator_close" and top10 < 0.30 and mcap and liq / mcap >= 0.10
          and bots < 0.60 and bund < 0.30)
    out.append({
        "symbol": info.get("symbol"), "name": info.get("name"), "address": t["address"],
        "mcap": round(mcap), "ath_mcap": round(ath), "liquidity": round(liq), "holders": info.get("holder_count"),
        "age_days": round((now - info.get("creation_timestamp", now)) / 86400, 1),
        "top10": top10, "bots": bots, "bundlers": bund,
        "entrapment": float(st.get("top_entrapment_trader_percentage") or 0),
        "smart_wallets": tags.get("smart_wallets"), "renowned_wallets": tags.get("renowned_wallets"),
        "dev_status": dev.get("creator_token_status"),
        "twitter": link.get("twitter_username"), "website": link.get("website"),
        "flow_net_usd": t["net_usd"], "flow_6h_net_usd": t["recent6h_net_usd"],
        "net_buyers": t["net_buyers"], "net_sellers": t["net_sellers"], "net_buyer_names": t["net_buyer_names"],
        "hi24": round(hi24), "rising": rising, "near_ath": near_ath,
        "candles_4h": [{"t": c["t"], "close": round(c["c"]), "high": round(c["h"]), "vol": round(c["v"])} for c in candles[-12:]],
        "gate_chart": g2, "gate_flow": g3, "gate_structure": bool(g4),
        "gates_passed": int(g2) + int(g3) + int(bool(g4)),
    })
out.sort(key=lambda x: (x["gates_passed"], x["flow_6h_net_usd"]), reverse=True)
json.dump(out, open(os.path.join(WORK, "screen.json"), "w"), ensure_ascii=False, indent=1)
for x in out:
    print(x["symbol"], x["mcap"], x["gates_passed"], x["gate_chart"], x["gate_flow"], x["gate_structure"])
