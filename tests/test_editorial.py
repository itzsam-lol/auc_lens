"""Document and join integrity only. No score or model calls."""
import csv
import hashlib
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def text(name):
    return (ROOT / name).read_text(encoding="utf-8")


def key(row):
    return row["auction"], int(row["term"]), row["issue"]


class Editorial(unittest.TestCase):
    def test_projection_keys_and_saved_case(self):
        rows = json.loads(text("results/frozen.json"))["rows"]
        order = (ROOT / "results/event_order.csv").read_bytes()
        self.assertEqual(hashlib.sha256(order).hexdigest(),
                         "11a1dc0a87c8007154b04eae27cc105c39f963c58ebf20735341af388d4eb493")
        sidecar = list(csv.DictReader(order.decode().splitlines()))
        self.assertEqual(list(map(key, rows)), list(map(key, sidecar)))
        self.assertEqual(len(set(map(key, rows))), len(rows))
        self.assertEqual(sorted(int(r["tie_order"]) for r in sidecar), list(range(1, len(rows) + 1)))
        case = json.loads(text("results/example.json"))
        self.assertIn(key(case), {key(r) for r in rows if r["approved"]})
        for field, value in case.items():
            self.assertIn(f'data-{field}="{value}"', text("demo/index.html"))

    def test_demo_alignment(self):
        payload = text("demo/records.js").strip().removeprefix("const research = ")
        data = json.loads(payload.removesuffix(";"))
        rows = json.loads(text("results/frozen.json"))["rows"]
        for now, later, row in zip(data["now"], data["later"], rows, strict=True):
            self.assertEqual(set(later), {"y", "gap", "release", "approved"})
            self.assertTrue(set(now).isdisjoint(later))
            self.assertEqual(now | later, row)

    def test_text_and_tables(self):
        md = text("paper/paper.md")
        self.assertNotIn("$$", md)
        self.assertEqual(re.findall(r"\\tag\{(\d+)\}", md), list(map(str, range(1, 13))))
        for file in ("paper/paper.md", "paper/tables/selection.tex"):
            self.assertIn("Approved misses", text(file))
            self.assertIn("Provisional misses", text(file))
        self.assertIn("We selected the shared penalty using Q0 validation loss.", md)
        self.assertIn("reporting edition recomputes losses and intervals", md)
        self.assertIn("0009-0004-4487-3564", md)


if __name__ == "__main__":
    unittest.main()
