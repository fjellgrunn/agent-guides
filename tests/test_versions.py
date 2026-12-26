"""Test current and archived references without contacting a registry."""

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from guide import Catalog, FILES
from scripts.build import reviewed_releases
from scripts.discovery import discover


class ReleaseSelection(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog()
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "dependencies"

    def test_each_source_edition_keeps_its_own_digests(self):
        for key, item in reviewed_releases().items():
            with self.subTest(component=key):
                row = self.catalog.rows[key]
                self.assertEqual(row["sourceHashes"], item["sourceHashes"])
                contents = {
                    name: self.catalog.raw(key, name) for name in FILES.values()
                }
                self.catalog.compare_set(key, contents)
                self.assertEqual(json.loads(contents["FJELL_AGENT.json"]), item["contract"])
                for prior in row.get("earlier", []):
                    old, _ = self.catalog.select(key, prior["version"])
                    self.assertNotIn("sourceHashes", old)
                    self.assertNotIn("earlier", old)
                    doc = json.loads(self.catalog.read(key, "contract", old["version"]))
                    self.assertEqual(old["reference"], doc["evidence"]["revision"])
                    self.assertEqual(old["surface"], doc["integration"]["surface"])
                    self.assertEqual(old["version"], doc["distribution"]["version"])

    def test_files_cannot_be_mixed_between_two_valid_editions(self):
        key = "placement"
        local = {name: self.catalog.raw(key, name) for name in FILES.values()}
        source = {name: data + b"\n" for name, data in local.items()}
        self.catalog.rows[key]["sourceHashes"] = {
            name: hashlib.sha256(data).hexdigest() for name, data in source.items()
        }
        self.catalog.compare_set(key, source)
        with self.assertRaisesRegex(ValueError, "different editions"):
            self.catalog.compare_set(key, {**local, "AGENTS.md": source["AGENTS.md"]})
        with self.assertRaisesRegex(ValueError, "Different guide"):
            self.catalog.compare_set(key, {**source, "AGENTS.md": b"unknown"})
        with self.assertRaisesRegex(ValueError, "Expected six"):
            self.catalog.compare_set(key, {})

    def lookup(self, row, version):
        ref = row["checkout"]
        name, pin = row["name"], ref["revision"]
        if row["language"] == "python":
            kind = "pip"
            data = f"{name} @ git+{row['origin']}@{pin}"
        elif row["language"] == "rust":
            kind = "cargo"
            data = (
                f'[[package]]\nname="{name}"\nversion="{version}"\n'
                f'source="git+{row["origin"]}?rev={pin}#{pin}"'
            )
        else:
            kind = "npm"
            entry = {"version": version, "resolved": ref["archive"]}
            data = json.dumps({"lockfileVersion": 3, "packages": {"node_modules/" + name: entry}})
        self.path.write_text(data)
        return discover(self.catalog, kind, self.path)["results"][0]

    def test_exact_revision_selects_the_matching_sync_edition(self):
        for key in ("sync", "python-sync", "rust-sync"):
            for version in ("0.1.0", "0.2.0"):
                with self.subTest(component=key, version=version):
                    row, _ = self.catalog.select(key, version)
                    found = self.lookup(row, version)
                    self.assertEqual(found["match"], "guide-revision")
                    self.assertEqual(found["guide"], row["contract"])
                    if row["language"] != "python":
                        self.assertEqual(self.lookup(row, "0.8.0")["match"], "inspect-source")

    def test_unsupported_versions_are_never_substituted(self):
        for key in ("navigator", "lib-sequelize", "sync", "optimizer"):
            with self.subTest(component=key), self.assertRaisesRegex(ValueError, "No exact"):
                self.catalog.select(key, "9.9.9")
