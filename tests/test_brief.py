import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from guide import ROOT, Catalog


class ReviewBrief(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = Catalog()
        cls.types = cls.catalog.rows["types"]
        cls.current = {
            "version": cls.types["version"],
            "integrity": cls.types["integrity"],
        }
        cls.previous = {k: cls.types["earlier"][0][k] for k in cls.current}

    def run_cli(self, kind, text, *ids, error=None):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "private-dependency-file"
            path.write_text(text, encoding="utf-8")
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "guide.py"),
                    "brief",
                    kind,
                    str(path),
                    *ids,
                ],
                check=False,
                text=True,
                capture_output=True,
                cwd=tmp,
                timeout=15,
            )
        self.assertNotIn("private-", result.stdout + result.stderr)
        if error:
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
            self.assertIn(error, result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stderr, "")
        return result.stdout

    def npm(self, entries, *ids, **kwargs):
        return self.run_cli(
            "npm",
            json.dumps({"lockfileVersion": 3, "packages": entries}),
            *ids,
            **kwargs,
        )

    def test_two_guide_versions_in_one_file(self):
        row = self.catalog.rows["logging"]
        text = self.npm(
            {
                "node_modules/@fjell/types": self.previous,
                "node_modules/private-alias": {
                    "name": row["name"],
                    "version": row["version"],
                    "integrity": row["integrity"],
                },
                "node_modules/private-service": {
                    "name": "private-client",
                    "version": "2.0.0",
                },
            },
            "logging",
            "types",
        )
        self.assertLess(text.index("## @fjell/logging"), text.index("## @fjell/types"))
        self.assertIn("earlier/types/5.0.0/FJELL_AGENT.json", text)
        self.assertIn("guides/logging/FJELL_AGENT.json", text)
        self.assertIn(self.previous["integrity"], text)
        self.assertNotIn(self.current["integrity"], text)
        self.assertEqual(text.count("**Counterexample."), 2)
        self.assertIn("predictions", text)
        self.assertNotIn("Partial input", text)

    def test_no_guess_about_nested_dependencies(self):
        for nested in (self.current, self.previous, {}):
            self.npm(
                {
                    "node_modules/@fjell/types": self.current,
                    "node_modules/private-alias/node_modules/@fjell/types": nested,
                },
                "types",
                error="Multiple records",
            )

    def test_no_partial_result_if_a_requested_component_is_ambiguous(self):
        valid = {"node_modules/@fjell/types": self.current}
        self.npm(valid, "types", "core", error="No dependency record")
        self.npm(valid, "types", "private-alias", error="Unknown component")
        for version in (
            {},
            {"version": "5.0.0"},
            {"version": "5.0.0", "integrity": self.current["integrity"]},
        ):
            self.npm(
                {**valid, "node_modules/@fjell/logging": version},
                "types",
                "logging",
                error="no exact match",
            )
        self.npm(valid, "types", "types", error="distinct")
        self.npm(
            valid, "types", "core", "lib", "cache", "registry", error="one to four"
        )

    def test_pip_source_includes_show_a_warning_without_copying_content(self):
        row = self.catalog.rows["python-schema"]
        rev = row["checkout"]["revision"]
        text = self.run_cli(
            "pip",
            f"-r private-local.txt\nfjell-schema @ git+{row['origin']}@{rev}\n",
            row["id"],
        )
        self.assertIn("Partial input", text)
        self.assertIn(rev, text)
        self.assertIn(row["entry"], text)
        self.assertIn(row["contract"], text)
        self.run_cli(
            "pip", f"fjell-schema=={row['version']}", row["id"], error="no exact match"
        )

    def test_cargo_git_pin_and_unmatched_local_application(self):
        row = self.catalog.rows["rust-types"]
        rev = row["reference"]
        toml = f"""
[[package]]
name="fjell-private-app"
version="0.1.0"
[[package]]
name="{row["name"]}"
version="{row["version"]}"
source="git+{row["origin"]}?rev={rev}#{rev}"
"""
        text = self.run_cli("cargo", toml, row["id"])
        self.assertIn(rev, text)
        self.assertIn("Partial input", text)
        self.assertIn(row["contract"], text)
        self.run_cli(
            "cargo", toml.replace(rev, "0" * 40), row["id"], error="no exact match"
        )
        self.run_cli("cargo", "private-invalid", row["id"], error="Cannot parse")
