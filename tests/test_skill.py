"""Every standalone skill works without the catalog, a server or an installation."""

import hashlib
import io
import json
import posixpath
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from guide import ROOT, Catalog
from scripts.skill import skill_zip


class Skill(unittest.TestCase):
    def test_every_documented_version(self):
        catalog = Catalog()
        for key, row in catalog.rows.items():
            for entry in [row, *row.get("earlier", [])]:
                with self.subTest(key=key, version=entry["version"]):
                    version = entry["version"]
                    content = skill_zip(catalog, key, version)
                    self.assertEqual(content, skill_zip(catalog, key, version))
                    root = "fjell-" + key
                    with zipfile.ZipFile(io.BytesIO(content)) as archive:
                        self.assertIsNone(archive.testzip())
                        self.assertCountEqual(
                            archive.namelist(),
                            [
                                root + "/SKILL.md",
                                *[
                                    root + "/references/" + f
                                    for f in (
                                        "AGENTS.md",
                                        "FJELL_AGENT.json",
                                        "api.md",
                                        "use.md",
                                        "verify.md",
                                    )
                                ],
                            ],
                        )
                        raw = archive.read(root + "/references/FJELL_AGENT.json")
                        self.assertEqual(
                            raw, catalog.raw(key, "FJELL_AGENT.json", version)
                        )
                        skill = archive.read(root + "/SKILL.md").decode()
                        front, body = skill.split("\n---\n", maxsplit=1)
                        self.assertEqual(
                            front.splitlines()[:2], ["---", "name: " + root]
                        )
                        description = json.loads(
                            front.splitlines()[2].removeprefix("description: ")
                        )
                        self.assertIn(row["name"], description)
                        self.assertIn(json.loads(raw)["exercise"]["reject"], body)
                        if version:
                            self.assertIn(version, body)
                        for member in archive.infolist():
                            self.assertEqual(
                                (member.external_attr >> 16) & 0o777, 0o644
                            )
                            if not member.filename.endswith(".md"):
                                continue
                            text = archive.read(member).decode()
                            for link in re.findall(r"\]\(([^)]+)\)", text):
                                if not link.startswith("https://"):
                                    path = posixpath.normpath(
                                        posixpath.join(
                                            posixpath.dirname(member.filename), link
                                        )
                                    )
                                    self.assertIn(path, archive.namelist())

    def test_cli_requires_new_zip_and_preserves_existing_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            path = folder / "one.zip"
            cmd = [
                sys.executable,
                ROOT / "guide.py",
                "export-skill",
                "types",
                "--version",
                "5.0.0",
            ]
            info = json.loads(subprocess.check_output([*cmd, path], cwd=folder))
            self.assertEqual(info["skill"], "fjell-types")
            self.assertEqual(
                info["sha256"], hashlib.sha256(path.read_bytes()).hexdigest()
            )
            path.write_text("user file")
            for attempt in [path, folder / "one.txt"]:
                out = subprocess.run(
                    [*cmd, attempt], cwd=folder, capture_output=True, check=False
                )
                self.assertNotEqual(out.returncode, 0)
                self.assertIn(b"Guide unavailable", out.stderr)
            self.assertEqual(path.read_text(), "user file")
            self.assertEqual(list(folder.iterdir()), [path])
