"""核对各资料源约定的基础引用和编码。"""
import hashlib
import json
import unittest

from peer import ROOT, load_fixture


class SourceContractTest(unittest.TestCase):
    def setUp(self):
        self.events = load_fixture(ROOT / "data" / "exchange.json")["events"]

    def stream(self, name):
        return [record["body"] for record in self.events if record["stream"] == name]

    def test_equal_labels_and_scoped_reviews(self):
        assets = self.stream("inventory")
        self.assertEqual(len({a["name"] for a in assets}), 1)
        self.assertEqual(len({a["asset"] for a in assets}), 2)
        for review in self.stream("review"):
            self.assertIn((review["alert"], review["asset"], review["boot"]),
                {(a["alert"], a["asset"], a["boot"]) for a in self.stream("signals")})
