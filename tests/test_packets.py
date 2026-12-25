"""Verify the files used for handoff without any model or external service."""

import json
import re
import unittest
from urllib.parse import urlsplit

from guide import ROOT, Catalog


class PacketTests(unittest.TestCase):
    def test_self_contained_packets(self):
        catalog = Catalog()
        for name, entry in catalog.rows.items():
            for record in [entry, *entry.get("earlier", [])]:
                version = record["version"]
                with self.subTest(name=name, version=version):
                    text = catalog.packet(name, version)
                    doc = json.loads(catalog.read(name, version=version))
                    self.assertLess(len(text), 6500)
                    for part in [
                        doc["decision"]["skip"],
                        doc["exercise"]["reject"],
                        doc["evidence"]["url"],
                        doc["evidence"]["sha256"],
                        catalog.read(name, "prompt", version),
                    ]:
                        self.assertIn(part, text)
        with self.assertRaises(ValueError):
            catalog.packet("types", "0.0.1")

    def test_local_destinations(self):
        paths = list(ROOT.glob("*.md")) + [ROOT / "llms.txt"]
        for folder in ("docs", "skills", "examples", "earlier", "guides"):
            paths.extend((ROOT / folder).rglob("*.md"))
        for path in paths:
            for href in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                parsed = urlsplit(href)
                if parsed.scheme:
                    self.assertEqual(parsed.scheme, "https")
                elif parsed.path:
                    target = (path.parent / parsed.path).resolve()
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.exists(), (path.relative_to(ROOT), href))

    def test_fixture_shares_an_immediate_parent_number(self):
        left, right = json.loads((ROOT / "examples/keys.json").read_bytes())
        for field in ("pk", "kt"):
            self.assertEqual(left[field], right[field])
        self.assertEqual(left["pk"], 0)
        self.assertIs(type(left["pk"]), int)
        self.assertEqual(left["loc"][0], right["loc"][0])
        self.assertNotEqual(left["loc"][1], right["loc"][1])
        self.assertEqual(["season", "team"], [p["kt"] for p in left["loc"]])
