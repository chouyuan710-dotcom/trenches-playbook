"""Shared paths and helpers for the daily smart-money flow scan."""
import collections, csv, os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
WALLETS_CSV = os.path.join(REPO, "smart-money", "solana.csv")
# chain -> follow-list file. The EVM list holds the BSC wallets (same people as the Solana list, different addresses).
CHAIN_CSV = {"sol": WALLETS_CSV, "bsc": os.path.join(REPO, "smart-money", "evm.csv")}
CHAIN_NAME = {"sol": "Solana", "bsc": "BSC"}


def load_wallets(chain="sol", group=None):
    """Return {address: name} from the chain's follow list (name,address,groups); only one group if given."""
    out = {}
    with open(CHAIN_CSV[chain], encoding="utf8") as f:
        for r in csv.DictReader(f):
            a = (r.get("address") or "").strip()
            if a and (group is None or group in (r.get("groups") or "").split(";")):
                name = (r.get("name") or "").strip()
                out[a] = f"SM {a[:6]}" if name == "SM" else name   # labelled SM but without a name
    return out


def sm_wallets(chain="sol"):
    """The SM ("super smart") wallets: see smart-money/README.md for how they were picked."""
    return load_wallets(chain, "SM")


def workdir(name):
    d = os.path.join(HERE, "work", name)
    os.makedirs(d, exist_ok=True)
    return d


# stables, SOL/LSTs, wrapped majors and tokenized stocks are not memes
EXCLUDE = {
    "So11111111111111111111111111111111111111112",   # wSOL
    "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",  # USDC
    "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB",  # USDT
    "USD1ttGY1N17NEEHLmELoaybftRBUSErhqYiQzvEmuB",   # USD1
    "J1toso1uCk3RLmjorhTtrVwY9HJ7X8V9yYac6Y7kGCPn",  # JitoSOL
    "mSoLzYCxHdYgdzU16g5QSh3i5K3z3KZK7ytfqcJm7So",   # mSOL
    "jupSoLaHXQiZZTSfEWMTRRgpnyFm8f6sZdosWBjx93v",   # JupSOL
    "LSTxxxnJzKDFSLr4dUkPcmCf5VyryEqzPLz5j4bpxFp",   # LST (marginfi staked SOL)
    # BSC (lower case)
    "0x0000000000000000000000000000000000000000",    # BNB
    "0x205812cdbed920aff76c6580abd681a46d11efc7",    # QQQB (tokenized QQQ)
    "0x9b8e987e6fec8cf1380c4dca7071e2c7853aeea1",    # FXIon (tokenized China large-cap ETF)
    "0xbb4cdb9cbd36b01bd1cbaebf2de08d9173bc095c",    # WBNB
    "0x55d398326f99059ff775485246999027b3197955",    # USDT
    "0x8ac76a51cc950d9822d68b83fe1ad97b32cd580d",    # USDC
    "0xe9e7cea3dedca5984780bafc599bd69add087d56",    # BUSD
    "0xc5f0f7b66764f6ec8c8dff7ba683102295e16409",    # FDUSD
    "0x8d0d000ee44948fc98c9b98a4fa4921476f08b0d",    # USD1
    "0x7130d2a12b9bcbfae4f2634d864a1ee1ce3ead9c",    # BTCB
    "0x2170ed0880ac9a755fd29b2688956bd959f933f8",    # ETH (Binance-peg)
}
EXCLUDE_SYMBOLS = {"SOL", "WSOL", "USDC", "USDT", "USD1", "PYUSD", "USDG", "USDS", "JITOSOL", "MSOL", "JUPSOL",
                   "BNSOL", "INF", "CBBTC", "BNB", "WBNB", "BUSD", "FDUSD", "BTCB", "USDE", "SLISBNB", "ASBNB", "WBTC", "ZBTC", "TBTC", "WETH", "ETH", "JLP", "JUP", "XAUT0"}
XSTOCK = re.compile(r"^[A-Z]{1,6}x$")  # NVDAx, TSLAx, SPYx ...
NONMEME_PREFIX = {"pumpCm": "PUMP", "KMNo3n": "KMNO", "A7bdiY": "ZEC",
                  "ANTBTZ": "Anthropic pre-IPO share", "PreweJ": "OpenAI pre-IPO share"}  # flagged, not removed
# more tokens of real projects and wrapped coins; the coin list of the report shows them apart from the memes, see non_meme()
NONMEME = {
    "98sMhvDwXj1RQi5c5Mndm3vPe9cBqPrbLaufMXFNMh5g": "Hyperliquid", "HsRpHQn6VbyMs5b5j5SV6xQ2VvpvvCCzu19GjytVSCoz": "Starknet",
    "BPxxfRCXkUVhig4HS1Lh7kZqV6SPJhzfEk4x6fVBjPCy": "Backpack", "ZBCNpuD7YMXzTHB2fhGkGi78MNsHGLRXUhRewNRm9RU": "Zebec",
    "7JA5eZdCzztSfQbJvS8aVVxMFfd81Rs9VvwnocV1mKHu": "Geodnet", "CARDSccUMFKoPRZxt5vt3ksUbxEFEcnZ3H2pd3dKxYjp": "Collector Crypt",
    "HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3": "Pyth", "4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R": "Raydium",
    "HzwqbKZw8HxMN6bF2yFZNrht3c2iXXzpKcFu7uBEDKtr": "a euro coin", "CASHx9KJUStyftLFWGvEVf59SGeG9sh5FfcnZMVPCASH": "a dollar coin",
    "bSo13r4TkiE4KumL71LsHTPpL2euBYLFx6h9HP3piy1": "staked SOL", "WXMRyRZhsa19ety5erZhHg4N3xj3EVN92u94422teJp": "wrapped Monero",
    "he1iusmfkpAdwvxLNGV8Y1iSbj4rUy6yMhEA3fotn9A": "staked SOL", "METvsvVRapdj9cFLzq4Tr43xK4tAjQfwX76z3n6mWQL": "Meteora",
    "0x1d2f0da169ceb9fc7b3144628db156f3f6c60dbe": "XRP", "0x3f53de71c126bdabae20f9cd64848d317f6c3238": "tokenized stock",
    "0xca750ef65f295bbecd685abf54e82caf297bdb61": "tokenized stock", "0x7963058465890e128be95c14c432ae740cbbc31a": "tokenized stock",
    "5Y8NV33Vv7WbnLfq3zBcKSdYPrk7g2KoiQoe7M2tcxp5": "a reinsurance yield token",
    "SKRbvo6Gf7GondiT3BbTfuRDPqLWei4j2Qy2NPGZhW3": "Solana Mobile",
    "0x1ba42e5193dfa8b03d15dd1b86a3113bbbef8eeb": "Zcash", "0xba2ae424d960c26247dd6c32edc70b295c744c43": "Dogecoin",
}


# what a meme was bought or sold against (its pool's quote token), for "what they pay with"
QUOTE_CLASS = {"native": "SOL / BNB", "stable": "Stablecoins", "stock": "Tokenized stocks and pre-IPO shares",
               "btc": "Wrapped BTC", "gold": "Gold token", "alt": "Other coins (PUMP, ZEC, JTO ...)", "meme": "Other memes"}
_NATIVE = {"SOL", "WSOL", "BNB", "WBNB"}
_STABLE = {"USDC", "USDT", "USD1", "PYUSD", "USDG", "USDS", "USDE", "FDUSD", "BUSD", "U"}
_BTC = {"WBTC", "BTCB", "CBBTC", "ZBTC", "TBTC"}
_GOLD = {"XAUT", "XAUT0", "PAXG"}
_ALT = {"PUMP", "ZEC", "JTO", "DOGE", "ETH", "WETH", "JUP", "KMNO", "JLP", "JITOSOL", "MSOL", "JUPSOL", "INF"}
_STOCK_SYM = {"SPCX", "SPCXB", "ANT", "ANTB", "HOODB", "BNCB", "QQQB", "POPMARTB", "OOPENAI", "OPENAI", "XOPAI", "METAB",
              "IBM", "IBMB", "MRNA", "MRNAB", "EWJB", "EWYB", "FXION", "SGOVON", "DKNG", "TTWO", "AMD", "WTCENTX",
              "BABAB", "SPYB", "NVDAB", "DJTB", "AAPLB", "TSLAB", "COSTB", "QNTB", "OANTHROPIC"}
_STOCK_NAME = re.compile(r"xStock|Backpack Securities|PreStocks|Tokenized|\bETF\b|\bSPV\b", re.I)


def quote_class(sym, name=""):
    """Class of a pool's quote token: native, stable, stock, btc, gold, alt or meme."""
    u = (sym or "").upper()
    if u in _NATIVE:
        return "native"
    if u in _STABLE:
        return "stable"
    if u in _BTC:
        return "btc"
    if u in _GOLD:
        return "gold"
    if u in _STOCK_SYM or XSTOCK.match(sym or "") or _STOCK_NAME.search(name or ""):
        return "stock"
    if u in _ALT:
        return "alt"
    return "meme"


LAUNCHPAD_END = ("pump", "bonk", "7777", "4444", "ffff", "8888")   # a coin from a launchpad may borrow the ticker of a stock or of SOL


def non_meme(addr, sym="", name=""):
    """What a token is when it is not a meme (a project's own coin, a wrapped coin, a tokenized stock), else None."""
    key = addr.lower() if addr.startswith("0x") else addr
    stock = not key.endswith(LAUNCHPAD_END) and ((sym or "").upper() in _STOCK_SYM or _STOCK_NAME.search(name or ""))
    return NONMEME.get(key) or NONMEME_PREFIX.get(addr[:6]) or ("tokenized stock" if stock else None)


# names that are never printed (slurs, crude jokes about people, extremists, adverts for chat groups); the CA is enough
RUDE_NAME = re.compile(r"n[i1!]gg|\b(p|w|sm)[i1]gger|f[a@]gg?[o0]t|\bk[i1]kes?\b|ch[i1]nk|retard|tr[o0]{2}n|trann(y|ies)|lesbian|jew(?!el)|"
                       r"hitler|nazi|\bpedo|\brape|slave|slrv|consensual|\bcnc|titty|\btits\b|puss(y|ies)|fuck|(?<!moby )\bdick\b|\bpiss|eat children|na[xh]uy|eblan|"
                       r"黑鬼|尼哥|群\s*\d|\d{8,}", re.I)


def printable(name):
    """A coin's name or ticker, safe to put in a Markdown page; empty when it must not be printed."""
    s = "".join(ch for ch in name or "" if unicodedata.category(ch) not in ("Cf", "Cc") and ch != "\u034f")
    s = re.sub(r"\s+", " ", s).strip()
    if not s or RUDE_NAME.search(s):
        return ""
    s = s[0] + s[1:].replace("$", "＄")   # a dollar sign inside a line could start a formula on GitHub
    return re.sub(r"([\\`*_\[\]<>#|~])", r"\\\1", s[:40])

# topic of each coin, set by hand in data/about.json ("theme"), summed in the report's theme table
THEMES = {
    "ai": "AI and tech",
    "btc": "Bitcoin runes and Bitcoin culture (Etchy)",
    "zcash": "Zcash and privacy coins",
    "goat": "Goat and sheep wave (BSC, Year of the Goat)",
    "cz": "CZ and Binance",
    "stocks": "Stocks and trading jokes",
    "animals": "Animals and characters",
    "culture": "Internet culture and slang",
    "famous": "Famous people and single posts",
    "platform": "Platforms, launchpads and projects",
    "jelly": "Jelly wave (JellyJelly and Help Somebody)",
    "xmas": "Christmas and the holidays",
    "unclear": "Unclear (only a name and links)",
}


# rough guess from the ticker alone, for the many small coins that have no hand-written entry (shown as "guessed")
THEME_GUESS = [
    ("jelly", r"JELLY|RACCT|WOBBLE|^HELP$|^JA$"),
    ("famous", r"ELON|MUSK|KEKIUS|TRUMP|SAYLOR|VITALIK|KANYE|DRAKE|SAMA|ALTMAN|LUIGI|XQC"),
    ("xmas", r"SANTA|XMAS|CHRISTMAS|JESUS|GRINCH|^ELF|REINDEER|SNOW|NOEL|GIFT|圣诞"),
    ("zcash", r"ZCASH|^(ZCAT|ZANT|BCAT|TCAT|NOTE|SAPLING|ZGOAT|PQC|QZEC|ZETCH|隐私狗|SOPHISTICAT)$"),
    ("goat", r"GOAT|SHEEP|LAMB|羊"),
    ("cz", r"^CZ|BINANCE|BNB|BIBI|币安|何一"),
    ("stocks", r"STONK|STOCK|股|IPO|NASDAQ|WALLST"),
    ("ai", r"(^|[^A-Z])AI([^A-Z]|$)|AGI|GPT|CLAUDE|OPENAI|ANTHROP|NEURO|AGENT|KLING|GROK|LLM|DEEPSEEK|ROBO|SKYNET|SINGULAR"),
    ("btc", r"BTC|BITCOIN|SATS$|RUNE|ORDI|HODL|SATOSHI|ETCH"),
    ("animals", r"CAT|DOG|INU|PEPE|FROG|HARE|BUNNY|RABBIT|PELICAN|CRAB|MONKEY|PUNCH|SHIBA|WIF$|PIG|DUCK|PENGU|HAMSTER|FOX|"
                r"WOLF|LION|TIGER|PANDA|BIRD|FISH|SHARK|WHALE|蚂蚁|猫|狗|猪|兔|鸡|鸭|鱼|熊"),
    ("culture", r"SLOP|GYAT|NEET|UNC$|RAGEBAIT|VIBE|^BRO$|LOOKSMAX|MOG|SIGMA|RIZZ|BASED|COPE|JOB|CHAD|GIGA|WOJAK|NPC|SKIBIDI|"
                r"^GM$|WAGMI|NGMI|BUTT"),
]
_GUESS = [(t, re.compile(p_, re.I)) for t, p_ in THEME_GUESS]


def guess_theme(sym, addr=""):
    """Theme guessed from a ticker (and an Etchy CA ending in ETCH), or None."""
    if addr.endswith("ETCH"):
        return "btc"
    for t, rx in _GUESS:
        if rx.search(sym or ""):
            return t
    return None


def routing(rows):
    """Returns is_hop(row): the swap only went through this coin on the way to another one, so the row is not a trade.

    GMGN writes one row per leg. A coin that a swap goes through is the quote of another row. But on BSC, since 2026-12-28, so is the coin somebody
    chose: for a pair with a tokenized stock or fund there is a third row, "sold the fund for the coin". So look at both directions: a swap
    takes a hop in and gives it away again in the same transaction. A coin that only came in, or only went out, was bought or sold.
    """
    quotes, ways = collections.defaultdict(set), collections.defaultdict(set)
    for r in rows:
        tx, w, quote, buy = r["tx_hash"], r["wallet"], r.get("quote_address") or "", r["event_type"] == "buy"
        quotes[tx].add(quote)
        if r["event_type"] in ("buy", "sell"):
            ways[tx, w, r["token"]["address"]].add(buy)
            ways[tx, w, quote].add(not buy)

    def is_hop(r):
        tx, addr = r["tx_hash"], r["token"]["address"]
        return addr in quotes[tx] and addr != r.get("quote_address") and len(ways[tx, r["wallet"], addr]) == 2
    return is_hop


def excluded(addr, sym):
    """True for money, not coins: stables, SOL/BNB and wrapped majors, tokenized stocks. A launchpad coin with such a ticker is a meme."""
    key = addr.lower() if addr.startswith("0x") else addr
    return key in EXCLUDE or not key.endswith(LAUNCHPAD_END) and ((sym or "").upper() in EXCLUDE_SYMBOLS or bool(XSTOCK.match(sym or "")))
