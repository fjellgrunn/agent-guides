import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from guide import FILES, LANGUAGES, ROOT, SECTIONS, Catalog
from scripts import build
from scripts.server import VERSIONS, Service


class Guides(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog()

    def test_generated_and_schema(self):
        source = build.generate()
        for name, text in source.items():
            self.assertEqual((ROOT / name).read_bytes(), text.encode(), name)
        schema = json.loads((ROOT / "fjell-agent.schema.json").read_bytes())
        self.assertEqual(set(schema["properties"]), set(schema["required"]))
        for name, row in self.catalog.rows.items():
            with self.subTest(key=name):
                self.assertEqual(set(row["hashes"]), set(FILES.values()))
                for section in SECTIONS:
                    self.assertTrue(self.catalog.read(name, section))
                data = json.loads(self.catalog.read(name))
                self.assertEqual(set(data), set(schema["required"]))
                for key in ("id", "title", "language", "role"):
                    self.assertEqual(data[key], row[key])
                for key in data["distribution"]:
                    self.assertEqual(data["distribution"][key], row[key])
                self.assertEqual(data["format"], "fjell.agent/1")
                self.assertEqual(
                    data["permissions"],
                    {
                        "instructions": "advisory",
                        "externalWrites": False,
                        "productionData": False,
                        "exampleData": "synthetic",
                    },
                )
                self.assertEqual(
                    set(data["reading"].values()),
                    set(FILES.values()) - {"AGENTS.md", "FJELL_AGENT.json"},
                )
                self.assertEqual(
                    self.catalog.read(name, "prompt"), build.issue_prompt(data)
                )
                self.assertTrue(set(data["related"]) <= self.catalog.rows.keys())
                self.assertNotIn(name, data["related"])
                for symbol in data["integration"]["surface"]:
                    self.assertIn(symbol, self.catalog.read(name, "api"))
                evidence = data["evidence"]
                self.assertEqual(
                    evidence["url"],
                    f"{row['origin']}/blob/{row['reference']}/{evidence['path']}",
                )
                self.assertRegex(evidence["sha256"], "^[0-9a-f]{64}$")
                self.assertRegex(row["reference"], "^[0-9a-f]{40}$")
                self.assertIn(evidence["url"], self.catalog.read(name, "api"))
                self.assertNotIn("..", Path(evidence["path"]).parts)
                for old in row.get("earlier", []):
                    self.assertNotEqual(old["version"], row["version"])
                    original = json.loads(
                        self.catalog.read(name, version=old["version"])
                    )
                    self.assertEqual(
                        original["distribution"]["version"], old["version"]
                    )
                    if "reference" in old:
                        self.assertEqual(original["evidence"]["revision"], old["reference"])
                        self.assertEqual(original["integration"]["surface"], old["surface"])
                    else:
                        self.assertEqual(original["evidence"], data["evidence"])
                    for k in SECTIONS:
                        self.assertTrue(self.catalog.read(name, k, old["version"]))

    def test_internal_links_and_checksums(self):
        for item in (ROOT / "SHA256SUMS").read_text().splitlines():
            digest, path = item.split("  ")
            self.assertEqual(
                hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), digest, path
            )
            if not path.endswith(".md"):
                continue
            for link in re.findall(r"\]\(([^)]+)\)", (ROOT / path).read_text()):
                if not link.startswith("https://"):
                    self.assertTrue(
                        (ROOT / path).parent.joinpath(link).is_file(), (path, link)
                    )

    def test_exact_selection(self):
        self.assertEqual(len(list(self.catalog.list())), 102)
        for lang in LANGUAGES:
            self.assertTrue(list(self.catalog.list(lang)))
        self.assertIn(
            "python-types",
            [x["id"] for x in self.catalog.list("python", "item identity")],
        )
        self.assertEqual(list(self.catalog.list(query="no-such-component")), [])
        with self.assertRaises(ValueError):
            self.catalog.read("types", version="999.0.0")
        with self.assertRaises(ValueError):
            self.catalog.read("../types")
        with self.assertRaises(ValueError):
            self.catalog.read("types", "../LICENSE")

    def test_package_compare(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root = base / "install"
            shutil.copytree(ROOT / "guides/types", root)
            extra = root / "AGENTS.md"
            text = extra.read_text()
            extra.write_text(
                text + "\n---\n\n## Working in the source repository\n\nNotes\n"
            )
            self.assertEqual(self.catalog.compare("types", root)["guides"], 6)
            extra.write_text(text + "extra")
            with self.assertRaises(ValueError):
                self.catalog.compare("types", root)
            extra.write_text(text)
            (root / "package.json").write_text(
                '{"name":"@fjell/types","version":"0.1.0"}'
            )
            with self.assertRaises(ValueError):
                self.catalog.compare("types", root)
            (root / "package.json").unlink()
            extra.rename(base / "outside")
            extra.symlink_to(base / "outside")
            with self.assertRaises(ValueError):
                self.catalog.compare("types", root)
            shutil.copytree(ROOT / "guides/python-lib", base / "wheel/fjell_lib/guides")
            self.assertEqual(
                self.catalog.compare("python-lib", base / "wheel")["guides"], 6
            )

    def test_changed_section_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            here = Path(tmp)
            shutil.copy(ROOT / "index.json", here)
            shutil.copytree(ROOT / "guides/types", here / "guides/types")
            (here / "guides/types/agent/api.md").write_text("edited")
            with self.assertRaisesRegex(ValueError, "digest"):
                Catalog(here).read("types", "api")


def req(method, params=None):
    return {"jsonrpc": "2.0", "id": 0, "method": method, "params": params or {}}


class Stdio(unittest.TestCase):
    def setUp(self):
        self.server = Service(Catalog(), LANGUAGES, SECTIONS)

    def start(self, version):
        result = self.server.handle(req("initialize", {"protocolVersion": version}))
        self.assertIsNone(
            self.server.handle(
                {"jsonrpc": "2.0", "method": "notifications/initialized"}
            )
        )
        return result["result"]["protocolVersion"]

    def test_initialization(self):
        self.assertIn("error", self.server.handle(req("tools/list")))
        self.assertEqual(self.start("unknown"), VERSIONS[0])
        self.assertEqual(self.server.handle(req("ping"))["result"], {})
        self.assertIn("error", self.server.handle(req("resources/read")))
        for value in (
            None,
            [],
            {"jsonrpc": "1.0"},
            req("tools/list") | {"id": []},
            req("tools/call") | {"params": []},
        ):
            self.assertIn("error", self.server.handle(value))
        self.assertIsNone(
            self.server.handle({"jsonrpc": "2.0", "method": "notifications/cancelled"})
        )

    def test_scope(self):
        self.start(VERSIONS[0])
        commands = self.server.handle(req("tools/list"))["result"]["tools"]
        self.assertEqual([t["name"] for t in commands], ["find_fjell", "read_fjell"])
        for cmd in commands:
            self.assertTrue(cmd["annotations"]["readOnlyHint"])
            self.assertFalse(cmd["annotations"]["openWorldHint"])
        for name, args in [
            ("find_fjell", {"offset": True}),
            ("find_fjell", {"offset": -1}),
            ("find_fjell", {"query": "x" * 121}),
            ("read_fjell", {"id": "../types"}),
            ("read_fjell", {"id": "types", "path": "/etc"}),
            ("run", {}),
            ("read_fjell", {"id": "types", "section": "post"}),
        ]:
            self.assertIn(
                "error",
                self.server.handle(
                    req("tools/call", {"name": name, "arguments": args})
                ),
            )
        result = self.server.handle(
            req(
                "tools/call",
                {
                    "name": "read_fjell",
                    "arguments": {"id": "types", "version": "99.0.0"},
                },
            )
        )
        self.assertTrue(result["result"]["isError"])

    def test_all_results_once(self):
        self.assertEqual(self.start(VERSIONS[-1]), VERSIONS[-1])
        where = 0
        seen = []
        while where is not None:
            data = self.server.call(
                {"name": "find_fjell", "arguments": {"offset": where}}
            )
            page = json.loads(data["content"][0]["text"])
            self.assertLessEqual(len(page["components"]), 8)
            seen.extend(row["id"] for row in page["components"])
            where = page["nextOffset"]
            self.assertLessEqual(len(seen), len(self.server.catalog.rows))
        self.assertEqual(seen, list(self.server.catalog.rows))

    def test_real_process(self):
        lines = [
            "{",
            json.dumps(req("initialize", {"protocolVersion": VERSIONS[0]})),
            '{"jsonrpc":"2.0","method":"notifications/initialized"}',
            json.dumps(
                req(
                    "tools/call",
                    {"name": "read_fjell", "arguments": {"id": "rust-lib"}},
                )
            ),
        ]
        result = subprocess.run(
            [sys.executable, ROOT / "guide.py", "mcp"],
            input="\n".join(lines) + "\n",
            text=True,
            capture_output=True,
            timeout=15,
            check=True,
        )
        self.assertEqual(result.stderr, "")
        bad, hello, packet = map(json.loads, result.stdout.splitlines())
        self.assertEqual(bad["error"]["code"], -32700)
        self.assertEqual(hello["result"]["protocolVersion"], VERSIONS[0])
        self.assertEqual(
            json.loads(packet["result"]["content"][0]["text"])["id"], "rust-lib"
        )
