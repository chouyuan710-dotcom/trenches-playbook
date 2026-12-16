"""Shared paths and helpers for the daily smart-money flow scan."""
import csv, os, re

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
    # BSC (lower case)
    "0x0000000000000000000000000000000000000000",    # BNB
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


def excluded(addr, sym):
    """True for coins that are not memes (stables, SOL/BNB and wrapped majors, tokenized stocks)."""
    key = addr.lower() if addr.startswith("0x") else addr
    return key in EXCLUDE or (sym or "").upper() in EXCLUDE_SYMBOLS or bool(XSTOCK.match(sym or ""))
