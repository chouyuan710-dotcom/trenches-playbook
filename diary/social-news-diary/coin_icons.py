"""Add small local coin icons to the X diary after sm_red.py, before printing PDF.

python coin_icons.py YYYY-MM-DD-HHMM   (Python 3.10+, Pillow)
Use "### 1. Name · cap · age · Solana" then "CA　`address`" in Markdown
and the corresponding <h3> followed by <p>CA　<code>address</code></p>.
The network and address must occur together in both versions.
Metadata and images stay out of the reporting model. Never fall back to a ticker.
"""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
from http.client import HTTPException
from urllib.request import HTTPRedirectHandler, Request, build_opener

from PIL import Image, ImageOps

# Display name -> DexScreener, GeckoTerminal, OKX Wallet network slugs.
NETWORKS = {
    "solana": ("solana", "solana", "solana"),
    "bnb chain": ("bsc", "bsc", "bsc"),
    "x layer": ("xlayer", "x-layer", "x-layer"),
    "ethereum": ("ethereum", "eth", "ethereum"),
    "base": ("base", "base", "base"),
    "ink": ("ink", "ink", "ink"),
    "robinhood chain": ("robinhood", "robinhood", "robinhood-chain"),
}
ALIASES = {"sol": "solana", "bnb": "bnb chain", "bsc": "bnb chain",
           "bnb smart chain": "bnb chain", "eth": "ethereum", "xlayer": "x layer"}
CDNS = {"cdn.dexscreener.com", "dd.dexscreener.com", "static.datapi.jup.ag",
        "assets.geckoterminal.com", "coin-images.coingecko.com", "assets.coingecko.com",
        "web3.okx.com", "static.okx.com", "www.okx.com"}
MARKUP = '<img src="icons/{}.png" width="28" height="28" align="middle" alt=""> '
PREFIX = r'(?P<num>\d+[.、] +)(?:' + re.escape(MARKUP).replace(r'\{\}', '[0-9a-f]{12}') + r')?'
MD = re.compile(r'(?m)^### ' + PREFIX + r'(?P<title>[^\n]+)\n(?:[ \t]*\n)*(?:🔴 *)?CA[\s:：]*`(?P<ca>[a-zA-Z0-9]+)`')
HTML = re.compile(r'<h3\b[^>]*>' + PREFIX + r'(?P<title>[^<]+)</h3>\s*<p\b[^>]*>(?:🔴 *)?CA[\s:：]*<code>(?P<ca>[a-zA-Z0-9]+)</code>')


def key(match):
    title = match["title"].split("🔴")[0].strip(" ·")
    name = title.rsplit("·", 1)[-1].strip().lower()
    chain = ALIASES.get(name, name)
    ca = match["ca"]
    if chain == "solana" and re.fullmatch("[1-9A-HJ-NP-Za-km-z]{32,44}", ca):
        return chain, ca
    if chain in NETWORKS and chain != "solana" and re.fullmatch("0x[0-9a-fA-F]{40}", ca):
        return chain, ca.lower()


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def read(url, limit):
    req = Request(url, headers={"User-Agent": "SocialNewsDiary/1.0 (token icon lookup)"})
    with build_opener(NoRedirect).open(req, timeout=6) as response:
        data = response.read(limit + 1)
        if len(data) > limit:
            raise ValueError("oversized response")
        return data


def metadata(batch):
    chain, addresses = batch
    dex, gecko, _ = NETWORKS[chain]
    ids = ",".join(addresses)
    found = defaultdict(list)

    def add(ca, url):
        if isinstance(ca, str) and isinstance(url, str) and url:
            ca = ca if chain == "solana" else ca.lower()
            if ca in addresses:
                found[chain, ca].append(url)

    def fetch(url, kind=list):
        try:
            result = json.loads(read(url, 4000000))
            return result if isinstance(result, kind) else None
        except (OSError, ValueError, HTTPException):
            return None

    if chain == "solana":
        for row in fetch("https://api.jup.ag/tokens/v2/search?query=" + ids) or []:
            if isinstance(row, dict):
                add(row.get("id"), row.get("icon"))
    for pair in fetch(f"https://api.dexscreener.com/tokens/v1/{dex}/{ids}") or []:
        if not isinstance(pair, dict) or pair.get("chainId") != dex:
            continue
        base, info = pair.get("baseToken"), pair.get("info")
        if isinstance(base, dict) and isinstance(info, dict):
            add(base.get("address"), info.get("imageUrl"))
    data = fetch(f"https://api.geckoterminal.com/api/v2/networks/{gecko}/tokens/multi/{ids}", dict)
    if isinstance(data, dict) and isinstance(data.get("data"), list):
        for row in data["data"]:
            if not isinstance(row, dict) or not isinstance(row.get("attributes"), dict):
                continue
            attrs = row["attributes"]
            ca = attrs.get("address")
            if row.get("id") == f"{gecko}_{ca}":
                add(ca, attrs.get("image_url"))
    return found


def okx_logo(chain, ca):
    # Use only the exact contract's token logo. An OG image is a share card.
    slug = NETWORKS[chain][2]
    page = read(f"https://web3.okx.com/token/{slug}/{ca}", 1800000).decode("utf8")
    page = page.replace(r'\"', '"').replace(r'\/', '/')
    for addr, url in re.findall(r'"tokenContractAddress":"(\w+)"[^{}]{0,1600}?"tokenLogoUrl":"([^"]+)"', page):
        if (addr if chain == "solana" else addr.lower()) == ca and '/currency/token/' in url:
            return url


def thumbnail(url):
    dest = urlsplit(url)
    if dest.scheme != 'https' or dest.netloc not in CDNS or 'placeholder' in url.lower():
        return
    with Image.open(BytesIO(read(url, 4000000)), formats=["JPEG", "PNG", "WEBP", "GIF"]) as im:
        if min(im.size) < 16 or max(im.size) > 3072 or max(im.size) > 2 * min(im.size):
            return
        icon = ImageOps.pad(im.convert('RGBA'), (64, 64), method=Image.Resampling.LANCZOS)
        if not icon.getbbox() or icon.getcolors(1):
            return
        buf = BytesIO()
        icon.save(buf, 'PNG', optimize=True)
        return buf.getvalue()


def build(folder):
    docs = [(folder / name, pattern) for name, pattern in (("README.md", MD), ("report.html", HTML))]
    texts = [path.read_text(encoding="utf8") for path, _ in docs]
    sets = [{k for m in pat.finditer(text) if (k := key(m))} for (_, pat), text in zip(docs, texts)]
    keys = sets[0] & sets[1]
    out = folder / 'icons'
    names = {k: sha256(':'.join(k).encode()).hexdigest()[:12] for k in keys}
    urls = {}
    missing = defaultdict(list)
    for k in sorted(keys):
        if not (out / (names[k] + '.png')).is_file():
            missing[k[0]].append(k[1])
    batches = [(chain, ids[i:i+25]) for chain, ids in missing.items() for i in range(0, len(ids), 25)]

    def save(k):
        path = out / (names[k] + '.png')
        if path.is_file():
            return k
        for url in [*dict.fromkeys(urls.get(k, ())), None]:
            try:
                image = thumbnail(url or okx_logo(*k) or "")
            except (OSError, ValueError, HTTPException, SyntaxError, Image.DecompressionBombError):
                continue
            if image:
                out.mkdir(exist_ok=True)
                path.write_bytes(image)
                return k

    with ThreadPoolExecutor(max_workers=5) as pool:
        for group in pool.map(metadata, batches):
            urls.update(group)
        ready = set(filter(None, pool.map(save, sorted(keys))))

    def place(m):
        k = key(m)
        tag = MARKUP.format(names[k]) if k in ready else ''
        return m[0][:m.end('num')-m.start()] + tag + m[0][m.start('title')-m.start():]

    for (path, pat), text in zip(docs, texts):
        updated = pat.sub(place, text)
        if updated != text:
            path.write_text(updated, encoding="utf8")
    print(f"Coin icons: {len(ready)}/{len(sets[0] | sets[1])} unique supported contracts")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
