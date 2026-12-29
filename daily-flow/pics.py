#!/usr/bin/env python3
"""The picture of every coin the report shows, printed right after its CA (the owner's wish since 2026-12-29).

usage: pics.py WORKDIR                    get the pictures that are not in pics/ yet and put them, numbered, on sheets: WORKDIR/pics/sheet-1.png ...
       pics.py WORKDIR ok [N=reason ...]  after looking at every sheet: move the pictures into pics/, without the numbers named here

Run it after the last prices.py, when the list is final. Nothing gets into pics/, and so onto the public page, before somebody has looked at it.
Leave out sex and nudity, blood and dead people, hate symbols and slurs, private persons and children, and codes or addresses that lead to a chat
or a wallet. The reason, written as the end of "Picture left out: ...", goes to data/nopic.json, and that picture is not fetched again.

The pictures are DexScreener's: about 7 of 10 coins have one there. For the others the icons of the X report are tried, because Codex's coin_icons.py
reads more sources. A coin without a picture is asked for again in the next run. (GMGN has nearly all of them, but its picture server wants proof that
a human is asking, so leave it alone.) No GMGN API calls. Only a small square copy is stored (SIZE pixels, WebP), never the original file. A picture
stays in pics/ and serves every later report too.
"""
import glob, hashlib, html, io, json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from common import HERE, REPO, printable
import coins

SIZE, SHOWN = 192, 96   # pixels stored, and shown on the page: twice as many keep it sharp on a phone
COLS, ROWS = 8, 6       # pictures on one sheet
PICS, NOPIC = os.path.join(HERE, "pics"), os.path.join(HERE, "data", "nopic.json")


def path(k):
    return os.path.join(PICS, k[0], k[1] + ".webp")


def tag(k, alt=""):
    """The line under the CA: the picture, or why there is none."""
    if os.path.exists(path(k)):
        return f'<img src="../pics/{k[0]}/{k[1]}.webp" width="{SHOWN}" height="{SHOWN}" alt="{html.escape(alt)}">'
    why = coins.load(NOPIC, {}).get("%s:%s" % k)
    return f"*Picture left out: {why}.*" if why else "*No picture found yet.*"


def links(ks):
    """(chain, address) -> the picture link DexScreener has for these coins, 30 coins per call."""
    out = {}
    for c, name in (("sol", "solana"), ("bsc", "bsc")):
        a = [k[1] for k in ks if k[0] == c]
        for i in range(0, len(a), 30):
            p = subprocess.run(["curl", "-sf", "-m", "25", f"https://api.dexscreener.com/tokens/v1/{name}/" + ",".join(a[i:i + 30])], capture_output=True, text=True)
            for x in json.loads(p.stdout or "[]"):
                u = (x.get("info") or {}).get("imageUrl") or ""
                if u.startswith("https://cdn.dexscreener.com/"):
                    out[coins.key(c, x["baseToken"]["address"])] = u
            time.sleep(0.3)
    return out


def x_icon(k):
    """The icon the X report has stored for this very contract, if there is one."""
    name = hashlib.sha256(f"{'solana' if k[0] == 'sol' else 'bnb chain'}:{k[1]}".encode()).hexdigest()[:12]
    hits = sorted(glob.glob(os.path.join(REPO, "diary", "social-news-diary", "*", "icons", name + ".png")))
    return hits[-1] if hits else None


def wanted(work):
    """The coins of parts 2 and 3, in the order of the page, with their tickers."""
    sys.path.insert(0, os.path.join(REPO, "diary", "picks"))
    import picks
    d = picks.load()
    five = {coins.key(p["chain"], p["address"]): p["symbol"] for p in picks.picks_in(d, picks.of(d, "wallet")[-1])}
    flow = coins.flows(work)
    return {**five, **{k: flow[k]["sym"] for k in coins.choose(work, skip=list(five))[0]}}


def square(data):
    """A small square copy: the first frame, on white, cut to the middle."""
    from PIL import Image, ImageOps
    Image.MAX_IMAGE_PIXELS = 25_000_000
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(data), formats=("WEBP", "PNG", "JPEG", "GIF"))).convert("RGBA")
    white = Image.new("RGBA", im.size, "white")
    white.alpha_composite(im)
    return ImageOps.fit(white.convert("RGB"), (SIZE, SIZE), Image.LANCZOS)


def get(url):
    """One picture, or the reason why it cannot be had."""
    p = subprocess.run(["curl", "-sSf", "--proto", "=https", "-m", "25", "--max-filesize", "8000000", url], capture_output=True)
    if p.returncode:
        return p.stderr.decode(errors="replace").strip()[:120] or f"curl {p.returncode}"
    try:
        return square(p.stdout)
    except Exception as e:
        return f"not readable: {type(e).__name__}"


def sheets(folder, new):
    """The new pictures with their numbers, COLS x ROWS on a sheet, to look at before they are published."""
    from PIL import Image, ImageDraw, ImageFont
    font, side, out = ImageFont.load_default(15), 128, []
    for s in range(0, len(new), COLS * ROWS):
        part = new[s:s + COLS * ROWS]
        im = Image.new("RGB", (COLS * (side + 6), -(-len(part) // COLS) * (side + 24)), "white")
        d = ImageDraw.Draw(im)
        for i, (n, k, sym) in enumerate(part):
            x, y = i % COLS * (side + 6), i // COLS * (side + 24)
            im.paste(Image.open(os.path.join(folder, f"{k[0]}-{k[1]}.webp")).resize((side, side)), (x, y))
            d.text((x + 2, y + side + 2), f"{n} {sym[:11] if sym.isascii() and printable(sym) else k[1][:6]}", fill="black", font=font)
        out.append(os.path.join(folder, f"sheet-{len(out) + 1}.png"))
        im.save(out[-1])
    return out


def fetch(work):
    folder, coins_, left = os.path.join(work, "pics"), wanted(work), coins.load(NOPIC, {})
    os.makedirs(folder, exist_ok=True)
    need = [k for k in coins_ if not os.path.exists(path(k)) and "%s:%s" % k not in left]
    small = lambda k: os.path.join(folder, f"{k[0]}-{k[1]}.webp")
    link, bad = links([k for k in need if not os.path.exists(small(k))]), {}
    with ThreadPoolExecutor(4) as pool:
        for k, r in zip(link, pool.map(lambda k: get(link[k]), link)):
            if isinstance(r, str):
                bad[k] = r
            else:
                r.save(small(k), "WEBP", quality=80, method=6)
    for k in need:
        icon = None if os.path.exists(small(k)) else x_icon(k)
        if icon:
            square(open(icon, "rb").read()).save(small(k), "WEBP", quality=80, method=6)
    new = [(n, k, coins_[k]) for n, k in enumerate((k for k in need if os.path.exists(small(k))), 1)]
    json.dump({str(n): "%s:%s" % k for n, k, _ in new}, open(os.path.join(folder, "new.json"), "w"))
    print(f"{len(coins_)} coins: {len(coins_) - len(need)} known, {len(new)} new pictures to look at, {len(need) - len(new)} without one")
    for k, why in bad.items():
        print("  not loaded:", k[0], k[1], why)
    print(*sheets(folder, new), sep="\n")


def ok(work, args):
    folder, left = os.path.join(work, "pics"), coins.load(NOPIC, {})
    new, out = json.load(open(os.path.join(folder, "new.json"))), dict(a.split("=", 1) for a in args)
    if set(out) - set(new) or not all(out.values()):
        sys.exit(f"write N=reason with a number from 1 to {len(new)}")
    for n, name in new.items():
        k = tuple(name.split(":", 1))
        if n in out:
            left[name] = out[n].strip().rstrip(".")
            os.remove(os.path.join(folder, f"{k[0]}-{k[1]}.webp"))
        else:
            os.makedirs(os.path.dirname(path(k)), exist_ok=True)
            os.replace(os.path.join(folder, f"{k[0]}-{k[1]}.webp"), path(k))
    if out:
        json.dump(left, open(NOPIC, "w", encoding="utf8"), ensure_ascii=False, indent=1, sort_keys=True)
    os.remove(os.path.join(folder, "new.json"))
    print(f"{len(new) - len(out)} pictures are in pics/ now, {len(out)} left out")


if __name__ == "__main__":
    if len(sys.argv) < 2 or len(sys.argv) > 2 and sys.argv[2] != "ok":
        sys.exit(__doc__)
    ok(sys.argv[1], sys.argv[3:]) if len(sys.argv) > 2 else fetch(sys.argv[1])
