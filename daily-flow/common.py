"""Shared paths and helpers for the daily smart-money flow scan."""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
WALLETS_CSV = os.path.join(REPO, "smart-money", "solana.csv")
# chain -> follow-list file. The EVM list holds the BSC wallets (same people as the Solana list, different addresses).
CHAIN_CSV = {"sol": WALLETS_CSV, "bsc": os.path.join(REPO, "smart-money", "evm.csv")}
CHAIN_NAME = {"sol": "Solana", "bsc": "BSC"}


def load_wallets(chain="sol"):
    """Return {address: name} from the chain's follow list (name,address,groups)."""
    out = {}
    with open(CHAIN_CSV[chain], encoding="utf8") as f:
        for r in csv.DictReader(f):
            a = (r.get("address") or "").strip()
            if a:
                out[a] = (r.get("name") or "").strip()
    return out


def workdir(name):
    d = os.path.join(HERE, "work", name)
    os.makedirs(d, exist_ok=True)
    return d
