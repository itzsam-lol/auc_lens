"""Read only the pinned inputs needed to typeset the saved report."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from auctionlens.verify import read


def summary():
    audit = (ROOT / "results/verified.json").read_bytes()
    if hashlib.sha256(audit).hexdigest() != '5d36e2a7df50668e75e7f70a763b5703e28e1781bd14fc9b81d326677397fd82':
        raise ValueError("Changed audit summary")
    return json.loads(audit)


def example(rows):
    # Original selected example. The date alone matches two auctions.
    raw = (ROOT / "results/example.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != "57b89eb7e775204ffc9c465d50061bc0949de5c2c751c58d74cf22174b84f9d1":
        raise ValueError("Changed example key")
    key = json.loads(raw)
    row, = [r for r in rows if all(r[k] == v for k, v in key.items())]
    return row
