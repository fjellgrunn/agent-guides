"""Exercise the dependency handoff without installing or importing a package."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from guide import ROOT, Catalog
from scripts.discovery import discover


class Project(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog()
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.file = Path(folder.name) / "dependencies"

    def scan(self, kind, text):
        self.file.write_text(text)
        return discover(self.catalog, kind, self.file)

    def npm(self, entries):
        return self.scan(
            "npm", json.dumps({"lockfileVersion": 3, "packages": entries})
        )["results"]

    def test_github_asset_requires_the_documented_release_and_integrity(self):
        row = self.catalog.rows["types"]
        url = "https://github.com/fjellgrunn/types/releases/download/v5.0.1/fjell-types-5.0.1.tgz"
        digest = row.pop("integrity")
        row["githubAsset"] = {
            "url": url,
            "version": row["version"],
            "integrity": digest,
            "revision": "a" * 40,
        }
        record = {"version": row["version"], "resolved": url, "integrity": digest}

        def match(data):
            return self.npm({"node_modules/@fjell/types": data})[0]

        self.assertEqual(match(record)["match"], "github-asset")
        self.assertEqual(
            match({**record, "resolved": "file:other.tgz"})["match"], "inspect-source"
        )
        self.assertEqual(
            match({**record, "integrity": "wrong"})["match"], "integrity-mismatch"
        )
        self.assertIn("GitHub release asset", self.catalog.packet("types"))
        self.assertNotIn("GitHub release asset", self.catalog.packet("types", "5.0.0"))
        prior = row["earlier"][0]
        self.assertEqual(
            match({"version": prior["version"], "integrity": prior["integrity"]})[
                "match"
            ],
            "version-integrity",
        )

    def test_two_versions_and_an_alias(self):
        row = self.catalog.rows["types"]
        old = row["earlier"][0]
        found = self.npm(
            {
                "node_modules/@fjell/types": {
                    "version": row["version"],
                    "integrity": row["integrity"],
                },
                "node_modules/parent/node_modules/@fjell/types": {
                    "version": old["version"],
                    "integrity": old["integrity"],
                },
                "node_modules/the-alias": {
                    "name": "@fjell/types",
                    "version": row["version"],
                    "integrity": "not-the-release",
                },
                "node_modules/unrelated": {"version": "0.0.0"},
            }
        )
        self.assertEqual([r["occurrences"] for r in found], [3, 3, 3])
        self.assertEqual(
            [r["match"] for r in found],
            ["version-integrity", "version-integrity", "integrity-mismatch"],
        )
        self.assertEqual(found[0]["guide"], row["contract"])
        self.assertEqual(found[1]["guide"], old["contract"])
        self.assertIsNone(found[2]["guide"])

    def test_unknown_versions_do_not_use_current_guides(self):
        found = self.npm(
            {
                "node_modules/@fjell/types": {"version": "42.0.0"},
                "node_modules/@fjell/never-published": {"version": "0.0.0"},
                "node_modules/@fjell/core": {
                    "version": self.catalog.rows["core"]["version"]
                },
                "node_modules/@fjell/migration": {"version": "4.3.2"},
            }
        )
        self.assertEqual(
            [r["match"] for r in found],
            ["undocumented-version", "unknown", "missing-integrity", "archived"],
        )
        self.assertFalse(any(r["guide"] for r in found))
        self.assertEqual(found[3]["notice"], "ARCHIVE.md")

    def test_source_tarball_repository_and_digest(self):
        row = self.catalog.rows["schema"]
        link = (
            f"https://codeload.github.com/fjellgrunn/schema/tar.gz/{row['reference']}"
        )
        for url, matched in [
            (link, True),
            (link.replace("schema", "other"), False),
            (link[:-1], False),
        ]:
            r = self.npm(
                {
                    "node_modules/@fjell/schema": {
                        "version": row["version"],
                        "resolved": url,
                    }
                }
            )
            self.assertEqual(bool(r[0]["guide"]), matched)

    def test_pip_never_follows_includes_or_outputs_source_urls(self):
        row = self.catalog.rows["python-core"]
        expected = f"git+{row['origin']}@{row['reference']}"
        packet = self.scan(
            "pip",
            f"""-r file-that-does-not-exist.txt
fjell_core @ {expected}
fjell-core @ git+https://example.invalid/other@{row["reference"]}
FJELL.CORE=={row["version"]}
fjell-core>=0.0.1
""",
        )
        self.assertEqual(len(packet["warnings"]), 2)
        self.assertNotIn("example.invalid", json.dumps(packet))
        self.assertEqual(
            [x["match"] for x in packet["results"]],
            [
                "reference-revision",
                "inspect-source",
                "inspect-source",
                "inspect-source",
            ],
        )

    def test_cargo_source_and_version_must_agree(self):
        r = self.catalog.rows["rust-core"]
        pin = r["reference"]
        url = f"git+{r['origin']}?rev={pin}#{pin}"
        for version, source, matched in [
            (r["version"], url, True),
            ("0.0.1", url, False),
            (r["version"], url.replace(pin, "0" * 40, 1), False),
            (r["version"], "registry+https://example.invalid", False),
        ]:
            result = self.scan(
                "cargo",
                f'[[package]]\nname="fjell-core"\nversion="{version}"\nsource="{source}"',
            )
            self.assertEqual(bool(result["results"][0]["guide"]), matched)

    def test_source_distributions_with_bundled_guides(self):
        checked = 0
        for row in self.catalog.rows.values():
            if "checkout" not in row:
                continue
            ref = row["checkout"]
            with self.subTest(component=row["id"]):
                self.assertIn(ref["revision"], self.catalog.packet(row["id"]))
                self.assertNotEqual(row["reference"], ref["revision"])
                if row["language"] == "general" or row["channel"] == "example":
                    continue
                name = row["name"]
                pin = ref["revision"]
                if row["language"] == "python":
                    result = self.scan("pip", f"{name} @ git+{row['origin']}@{pin}")[
                        "results"
                    ]
                elif row["language"] == "rust":
                    result = self.scan(
                        "cargo",
                        f'[[package]]\nname="{name}"\nversion="{row["version"]}"\n'
                        f'source="git+{row["origin"]}?rev={pin}#{pin}"',
                    )["results"]
                else:
                    result = self.npm(
                        {
                            "node_modules/" + name: {
                                "version": row["version"],
                                "resolved": ref["archive"],
                            }
                        }
                    )
                self.assertEqual(result[0]["match"], "guide-revision")
                self.assertEqual(result[0]["guide"], row["contract"])
                checked += 1
        self.assertGreaterEqual(checked, 63)

    def test_an_invalid_lock_version_is_not_a_source_match(self):
        record = self.catalog.rows["schema"]
        for bad in [False, "not-a-version", None, "0.0.99"]:
            entry = {"version": bad, "resolved": record["checkout"]["archive"]}
            result = self.npm({"node_modules/@fjell/schema": entry})[0]
            self.assertEqual(result["match"], "inspect-source")
            self.assertIsNone(result["guide"])

    def test_api_name_search(self):
        matches = list(self.catalog.list("rust", "PostgresStore"))
        self.assertIn("rust-lib-sql", {row["id"] for row in matches})
        self.assertFalse(list(self.catalog.list("python", "isPriKeyEqualNormalized")))

    def test_bad_inputs_fail_without_echoing_the_file(self):
        self.file.write_text("not-json-fixture")
        for kind in ["cargo", "npm"]:
            p = subprocess.run(
                [sys.executable, "guide.py", "discover", kind, self.file],
                cwd=ROOT,
                text=True,
                check=False,
                capture_output=True,
            )
            self.assertNotEqual(p.returncode, 0)
            self.assertNotIn("not-json-fixture", p.stderr)
            self.assertNotIn("Traceback", p.stderr)

    def test_syntax_and_bounds(self):
        for text in ['{"lockfileVersion":1}', "null", "{}"]:
            with self.assertRaises(ValueError):
                self.scan("npm", text)
        with self.assertRaises(ValueError):
            self.scan("other", "")
        with self.file.open("wb") as out:
            out.truncate(16 * 1024 * 1024 + 1)
        with self.assertRaises(ValueError):
            discover(self.catalog, "pip", self.file)
