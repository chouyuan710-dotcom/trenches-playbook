"""Shared paths and helpers for the daily smart-money flow scan."""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
WALLETS_CSV = os.path.join(REPO, "smart-money", "solana.csv")


def load_wallets():
    """Return {address: name} from smart-money/solana.csv (name,address,groups)."""
    out = {}
    with open(WALLETS_CSV, encoding="utf8") as f:
        for r in csv.DictReader(f):
            a = (r.get("address") or "").strip()
            if a:
                out[a] = (r.get("name") or "").strip()
    return out


def workdir(name):
    d = os.path.join(HERE, "work", name)
    os.makedirs(d, exist_ok=True)
    return d
