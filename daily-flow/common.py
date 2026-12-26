"""Shared paths and helpers for the daily smart-money flow scan."""
import csv, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
WALLETS_CSV = os.path.join(REPO, "smart-money", "solana.csv")
# chain -> follow-list file. The EVM list holds the BSC wallets (same people as the Solana list, different addresses).
CHAIN_CSV = {"sol": WALLETS_CSV, "bsc": os.path.join(REPO, "smart-money", "evm.csv")}
CHAIN_NAME = {"sol": "Solana", "bsc": "BSC"}
FOMO_CSV = os.path.join(REPO, "smart-money", "fomo-wallets.csv")


def fomo_only():
    """Wallets that are on the follow lists only because of their "fomo" label: I did not follow them before."""
    try:
        with open(FOMO_CSV, encoding="utf-8") as f:
            return {(r.get("address") or "").strip().lower() for r in csv.DictReader(f) if r.get("followed_before") == "no"}
    except OSError:
        return set()


def load_wallets(chain="sol", group=None):
    """Return {address: name} from the chain's follow list (name,address,groups); only one group if given.

    Without a group, wallets that came onto the list only with the "fomo" label are left out. They are not tested yet, so they
    are not scanned with the rest and count in no gate and no total; fomo.py reads them for the fomo guests section.
    """
    out, new = {}, fomo_only() if group is None else ()
    with open(CHAIN_CSV[chain], encoding="utf8") as f:
        for r in csv.DictReader(f):
            a = (r.get("address") or "").strip()
            if r.get("groups") == "fomo" and a.lower() in new:
                continue
            if a and (group is None or group in (r.get("groups") or "").split(";")):
                out[a] = (r.get("name") or "").strip()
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
              "BABAB", "SPYB", "NVDAB", "DJTB", "AAPLB"}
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


# full names that are never printed (a slur, a crude joke about people); the ticker and the CA are enough
RUDE_NAME = re.compile(r"n[i1]gg(a|er|uh)|lesbian", re.I)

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


def excluded(addr, sym):
    """True for coins that are not memes (stables, SOL/BNB and wrapped majors, tokenized stocks)."""
    key = addr.lower() if addr.startswith("0x") else addr
    return key in EXCLUDE or (sym or "").upper() in EXCLUDE_SYMBOLS or bool(XSTOCK.match(sym or ""))
