#!/usr/bin/env python3
"""Has money left Adam Back's Bitcoin address? One line at the top of both reports.

The owner, 2027-01-03: "yes, check the address in every report". The ADAM coin and a few others made on Etchy send their fees straight to
this address. On 2026-12-18 Adam Back wrote "There's an idea donate that if not too much is eaten by fees..."
(https://x.com/adam3us/status/2133868703305318588), so a payment out of it would be the first sign.

usage: adam_fees.py         read the blocks that are new since the last check, save data/adam-fees.json, print the line for both reports
       adam_fees.py show    print the line from the saved file, without the network

The reports take the line from line("en") and line("zh"). Commit data/adam-fees.json together with the report.

The source is Amazon's public copy of the Bitcoin chain, a few minutes behind: one small file for each block of the running day, one big
file for each finished day. Only the columns needed are read, about 30 MB for 12 hours. Every block is read once. The numbers of blocks
that Amazon has not delivered yet stay in "missing" and are tried again. The chain shows where money went, not why: a payment out of
the address is not yet a donation.
"""
import concurrent.futures, http.client, io, json, os, re, subprocess, sys, time, urllib.request
from datetime import datetime, timedelta, timezone

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "adam-fees.json")
ADDRESS = "1Adam3usQMbQWScA5AXnnDsRMeZeCh6ovu"
FIRST_DAY = "2026-12-05"   # the first day ever read; the first fee payment came on December 7
CHAIN = "https://aws-public-blockchain.s3.us-east-2.amazonaws.com/"
DAY = "v1.0/btc/transactions/date=%s/"
WBTC = "3NZ9JMVBmGAqocybic2c7LQCJScmgsAZ6vQqTDzcqmJh"   # Bitcoin on Solana, for the price
EXPLORER = "https://mempool.space/"
BEIJING = timezone(timedelta(hours=8))


def load():
    return json.load(open(FILE, encoding="utf8")) if os.path.exists(FILE) else None


# ---- the line for the reports ----
def line(lang="en"):
    """One Markdown paragraph from the saved file, or "" when nothing is saved yet."""
    s, en = load(), lang == "en"
    if not s:
        return ""

    def day(t):
        d = datetime.fromtimestamp(t, BEIJING)
        return f"{d:%B} {d.day}" if en else f"{d.month} 月 {d.day} 日"

    def clock(t):
        return f"{day(t)}{', ' if en else ' '}{datetime.fromtimestamp(t, BEIJING):%H:%M}"

    def btc(sat):
        return f"{sat / 1e8:.{2 if sat >= 1e7 else 4}f} BTC"

    def usd(sat):
        v = sat / 1e8 * s["price"]
        v = f"{round(v, -2) if v >= 1000 else v:,.0f}"
        return f"about ${v}" if en else f"约 {v} 美元"

    out, link = s["out"], EXPLORER + "address/" + ADDRESS
    total, last = sum(p[1] for p in s["in"]), sum(p[1] for p in s["in"] if p[0] > s["time"] - 86400)
    if out:
        p, all_ = out[-1], btc(sum(o["sat"] for o in out))
        to, tx = p["to"], f"{EXPLORER}tx/{p['txid']}"
    if en:
        news = "**nothing has left it.**"
        if out:
            news = f"**{btc(p['sat'])} left it on {clock(p['time'])}**" + (f", to `{to[0][0]}`" if to else "") + (f" and {len(to) - 1} more" if len(to) > 1 else "")
            news += f" ([the payment]({tx}))." + (f" {len(out)} payments have left it so far, {all_} together." if len(out) > 1 else "")
        got = (f"{btc(total)} of fees" + (f", {usd(total)}," if s["price"] else "") + f" has come in since {day(s['in'][0][0])}, "
               + (f"{usd(last) if s['price'] else btc(last)} of it" if last else "nothing") + " in the last 24 hours.")
        return f"**Adam Back's Bitcoin address** (the fees of the ADAM coin go there): {news} {got} Checked until {clock(s['time'])}, [see for yourself]({link})."
    news = "**还没有钱转出**。"
    if out:
        news = f"**{clock(p['time'])} 转出 {btc(p['sat'])}**" + (f"，转给 `{to[0][0]}`" if to else "") + (f" 等 {len(to)} 个地址" if len(to) > 1 else "")
        news += f"（[这笔转账]({tx})）。" + (f"到现在一共转出 {len(out)} 笔，合计 {all_}。" if len(out) > 1 else "")
    got = (f"{day(s['in'][0][0])}以来一共收到手续费 {btc(total)}，" + (f"{usd(total)}，" if s["price"] else "")
           + (f"其中最近 24 小时{usd(last) if s['price'] else ' ' + btc(last)}。" if last else "最近 24 小时没有收到。"))
    return f"**Adam Back 的比特币地址**（ADAM 币的手续费打到这里）：{news}{got}查到 {clock(s['time'])}，[自己看]({link})。"


# ---- the check ----
def get(url, piece=None):
    """The bytes of a page or of a piece (first, last byte) of it; waits and tries again when the connection fails."""
    for wait in (2, 5, 15, None):
        try:
            head = {"User-Agent": "chain-reader/1.0", **({"Range": f"bytes={piece[0]}-{piece[1]}"} if piece else {})}
            return urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=60).read()
        except (OSError, http.client.HTTPException) as e:
            if wait is None:
                raise OSError(f"{url[:120]}: {e}") from None
            time.sleep(wait)


class Remote(io.RawIOBase):
    """A file on the web that is read piece by piece, so that only the columns needed travel."""
    loaded = 0

    def __init__(self, url, size):
        self.url, self.size, self.at = url, size, 0

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.at

    def seek(self, n, whence=0):
        self.at = n + (0, self.at, self.size)[whence]
        return self.at

    def read(self, n=-1):
        n = self.size - self.at if n is None or n < 0 else min(n, self.size - self.at)
        b = get(self.url, (self.at, self.at + n - 1)) if n > 0 else b""
        if len(b) != max(n, 0):
            raise OSError(f"{len(b)} bytes instead of {n}")
        self.at += len(b)
        Remote.loaded += len(b)
        return b

    def readinto(self, buffer):
        b = self.read(len(buffer))
        buffer[:len(b)] = b
        return len(b)


def files(day):
    """[(key, size)] of one day (UTC)."""
    page = get(f"{CHAIN}?list-type=2&max-keys=1000&prefix={DAY % day}").decode()
    if "<IsTruncated>true" in page:
        raise SystemExit(f"more than 1,000 files on {day}: read the list in parts")
    return [(k, int(n)) for k, n in re.findall(r"<Key>([^<]+\.parquet)</Key>.*?<Size>(\d+)</Size>", page, re.S)]


def read(key, size, need, address=ADDRESS):
    """One file: the time of each needed block in it, and every transaction of these blocks that has the address on either side."""
    import pyarrow.compute as pc, pyarrow.parquet as pq
    f = pq.ParquetFile(Remote(CHAIN + key, size))
    number = [f.metadata.schema.column(i).path for i in range(f.metadata.num_columns)].index("block_number")
    seen, found = {}, []
    for g in range(f.metadata.num_row_groups):
        st = f.metadata.row_group(g).column(number).statistics
        if st and st.has_min_max and not any(need(n) for n in range(st.min, st.max + 1)):
            continue   # a part of the day that an earlier check has read
        sides = ["inputs.list.element.address", "outputs.list.element.address"]
        t = f.read_row_group(g, columns=["block_number", "block_timestamp"] + sides).combine_chunks()
        for n, at in {(r["block_number"], r["block_timestamp"]) for r in t.select(["block_number", "block_timestamp"]).group_by(["block_number", "block_timestamp"]).aggregate([]).to_pylist()}:
            if need(n):
                seen[n] = int(at.replace(tzinfo=timezone.utc).timestamp())
        rows = set()
        for side in ("inputs", "outputs"):
            for chunk in t.column(side).chunks:   # one chunk after combine_chunks()
                hit = pc.fill_null(pc.equal(pc.struct_field(chunk.flatten(), "address"), address), False)
                rows |= set(pc.list_parent_indices(chunk).filter(hit).to_pylist())
        rows = sorted(rows)
        if rows:
            wanted = ["txid", "block_number", "inputs.list.element.value", "outputs.list.element.value"] + sides
            found += [r for r in f.read_row_group(g, columns=wanted).take(rows).to_pylist() if need(r["block_number"])]
    return seen, found


def payment(r, at, address=ADDRESS):
    """("in", [time, satoshis]) or ("out", {...}) for one transaction that touches the address."""
    sat = lambda side, mine: sum(round(x["value"] * 1e8) for x in r[side] or [] if (x["address"] == address) == mine)
    if not any(x["address"] == address for x in r["inputs"] or []):
        return "in", [at, sat("outputs", True)]
    to = sorted(([x["address"], round(x["value"] * 1e8)] for x in r["outputs"] if x["address"] != address and x["value"]), key=lambda x: -x[1])
    return "out", {"time": at, "sat": sat("inputs", True) - sat("outputs", True), "txid": r["txid"], "block": r["block_number"], "to": to[:20]}


def check():
    try:
        import pyarrow.parquet   # noqa: F401
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pyarrow"], check=True)
    began, s = time.time(), load() or {"address": ADDRESS, "first_block": None, "block": 0, "time": None, "price": None, "missing": [], "in": [], "out": []}
    missing, done = set(s["missing"]), s["block"]
    need = lambda n: n > done or n in missing
    # a block may carry a slightly earlier time than the one before it, so start a little earlier; a late block gets one more day
    day = datetime.fromtimestamp(s["time"] - 3 * 3600 - (86400 if missing else 0), timezone.utc).date() if s["time"] else datetime.strptime(FIRST_DAY, "%Y-%m-%d").date()
    jobs = []
    while day <= datetime.now(timezone.utc).date():
        for key, size in files(day):
            n = re.search(r"/(\d+)\.[a-z]+\.parquet$", key)   # the running day: the file name is the block's number
            if not n or need(int(n[1])):
                jobs.append((key, size))
        day += timedelta(1)
    seen, found = {}, {}
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for a, b in pool.map(lambda j: read(*j, need), jobs):
            seen.update(a)
            found.update({r["txid"]: r for r in b})
    if seen:
        s["first_block"] = s["first_block"] or min(seen)
        s["block"] = max(done, *seen)
        s["time"] = seen.get(s["block"], s["time"])
        s["missing"] = [n for n in range(s["first_block"], s["block"] + 1) if need(n) and n not in seen]
    new = {"in": [], "out": []}
    for r in found.values():
        kind, p = payment(r, seen[r["block_number"]])
        new[kind].append(p)
    s["in"] = sorted(s["in"] + new["in"])
    s["out"] = sorted(s["out"] + new["out"], key=lambda p: p["time"])
    try:
        pools = [p for p in json.loads(get("https://api.dexscreener.com/tokens/v1/solana/" + WBTC)) if p["baseToken"]["address"] == WBTC]
        s["price"] = float(max(pools, key=lambda p: (p.get("liquidity") or {}).get("usd") or 0)["priceUsd"])
    except (OSError, ValueError, KeyError) as e:
        print("no Bitcoin price, the last one stays:", e)
    with open(FILE + ".new", "w", encoding="utf8") as f:
        f.write(re.sub(r"\[\s+(\d+),\s+(\d+)\s+\]", r"[\1, \2]", json.dumps(s, indent=1)) + "\n")   # one payment per line
    os.replace(FILE + ".new", FILE)
    print(f"{len(seen)} new blocks up to {s['block']}, {len(new['in'])} payments in, {len(new['out'])} out "
          f"({Remote.loaded / 1e6:.0f} MB, {time.time() - began:.0f} s)" + (f". NOT READ, Amazon lacks them so far: {s['missing']}" if s["missing"] else ""))
    for p in new["out"]:
        print("!!! MONEY HAS LEFT THE ADDRESS, say it first in the reply and look where it went:", json.dumps(p))


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["show"]):
        sys.exit(__doc__)
    if not sys.argv[1:]:
        check()
    print(line("en"), line("zh"), sep="\n")
