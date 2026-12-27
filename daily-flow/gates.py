"""Live GMGN checks for the playbook's chart and structure gates (gates 2 and 4), shared by screen.py and sm.py.

  2 chart     not fading (price >= 50% of the last-24h high) and either near ATH (>= 70%)
              or the last 12h high is above the 12h before it
  4 structure dev sold out, top-10 < 30%, liquidity >= 10% of market cap,
              bots < 60%, bundlers < 30%
Gate 3 (flow) depends on whose flow you look at, so each caller decides it.
"""
import json, re, subprocess, time

# tokenized stocks and pre-IPO shares trade like memes on Solana but are not memes
NOT_MEME_NAME = re.compile(r"prestocks?|securities|xstock|tokenized", re.I)


def cli(args, tries=8):
    for attempt in range(tries):
        p = subprocess.run(["gmgn-cli"] + args + ["--raw"], capture_output=True, text=True, timeout=120)
        if p.returncode == 0:
            try:
                return json.loads(p.stdout)
            except json.JSONDecodeError:
                pass
        m = re.search(r"~(\d+)s remaining", p.stderr or "")  # rate-limit ban: wait it out instead of extending it
        if m or attempt + 1 < tries:
            time.sleep(int(m.group(1)) + 3 if m else 8 * (attempt + 1))
    return None


def check(chain, address):
    """Return live market data and gate 2/4 results for one coin, or None if GMGN has no data."""
    info = cli(["token", "info", "--chain", chain, "--address", address])
    time.sleep(2)
    if not info:
        return None
    if NOT_MEME_NAME.search(info.get("name") or ""):
        return {"symbol": info.get("symbol"), "name": info.get("name"), "address": address, "not_meme": True}
    price = float(info["price"]["price"])
    supply = float(info.get("circulating_supply") or info["total_supply"])
    mcap = price * supply
    now = int(time.time())
    k = cli(["market", "kline", "--chain", chain, "--address", address, "--resolution", "4h",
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
    top10 = float(st.get("top_10_holder_rate") or 0)
    bots = float(st.get("bot_degen_rate") or 0)
    bund = float(st.get("top_bundler_trader_percentage") or 0)
    g4 = (dev.get("creator_token_status") == "creator_close" and top10 < 0.30 and mcap and liq / mcap >= 0.10
          and bots < 0.60 and bund < 0.30)
    return {
        "symbol": info.get("symbol"), "name": info.get("name"), "address": address,
        "price": price, "supply": supply,
        "mcap": round(mcap), "ath_mcap": round(ath), "liquidity": round(liq), "holders": info.get("holder_count"),
        "age_days": round((now - info.get("creation_timestamp", now)) / 86400, 1),
        "created": info.get("creation_timestamp"),
        "top10": top10, "bots": bots, "bundlers": bund,
        "entrapment": float(st.get("top_entrapment_trader_percentage") or 0),
        "smart_wallets": tags.get("smart_wallets"), "renowned_wallets": tags.get("renowned_wallets"),
        "dev_status": dev.get("creator_token_status"),
        "twitter": link.get("twitter_username"), "website": link.get("website"),
        "hi24": round(hi24), "rising": rising, "near_ath": near_ath,
        "candles_4h": [{"t": c["t"], "close": round(c["c"]), "high": round(c["h"]), "vol": round(c["v"])} for c in candles[-12:]],
        "gate_chart": g2, "gate_structure": bool(g4),
    }
