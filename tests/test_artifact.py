"""Read package contents without unpacking or loading them."""

import base64
import hashlib
import io
import json
import subprocess
import sys
import tarfile
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from guide import FILES, ROOT, Catalog
from scripts.artifact import inspect


class Artifacts(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name)

    def read(self, key, path, **options):
        return inspect(self.catalog, key, path, FILES.values(), **options)

    def docs(self, key):
        return {file: self.catalog.raw(key, file) for file in FILES.values()}

    def tar(self, docs, prefix="package", suffix=".tgz", repeat=None):
        path = self.directory / ("fixture" + suffix)
        with tarfile.open(path, "w:gz") as out:
            for name in list(docs) + ([repeat] if repeat else []):
                entry = tarfile.TarInfo(f"{prefix}/{name}")
                entry.size = len(docs[name])
                out.addfile(entry, io.BytesIO(docs[name]))
        return path

    def npm(self):
        row = self.catalog.rows["types"]
        return {
            **self.docs("types"),
            "package.json": json.dumps(
                {"name": row["name"], "version": row["version"], "main": "fail.js"}
            ).encode(),
            "fail.js": b"throw Error('must not load this module')",
        }

    def test_npm_cli_and_integrity_gate(self):
        docs = self.npm()
        path = self.tar(docs)
        cmd = [sys.executable, ROOT / "guide.py", "artifact", "types", path]
        out = json.loads(subprocess.check_output(cmd, cwd=self.directory))
        self.assertFalse(out["npmIntegrityChecked"])
        self.assertEqual(out["guides"], 6)
        self.assertEqual(out["sha256"], hashlib.sha256(path.read_bytes()).hexdigest())
        self.assertEqual(list(self.directory.iterdir()), [path])
        with self.assertRaisesRegex(ValueError, "verified npm"):
            self.read("types", path, require_registry=True)
        sri = (
            "sha512-"
            + base64.b64encode(hashlib.sha512(path.read_bytes()).digest()).decode()
        )
        self.catalog.rows["types"]["integrity"] = sri
        self.assertTrue(
            self.read("types", path, require_registry=True)["npmIntegrityChecked"]
        )
        docs["fail.js"] = b""
        with self.assertRaisesRegex(ValueError, "verified npm"):
            self.read("types", self.tar(docs), require_registry=True)

    def test_github_asset_is_checked_separately_from_the_registry(self):
        docs = self.npm()
        path = self.tar(docs)
        row = self.catalog.rows["types"]
        row.pop("integrity")
        row["githubAsset"] = {
            "version": row["version"],
            "integrity": "sha512-"
            + base64.b64encode(hashlib.sha512(path.read_bytes()).digest()).decode(),
        }
        info = self.read("types", path)
        self.assertTrue(info["githubAssetChecked"])
        self.assertFalse(info["npmIntegrityChecked"])
        with self.assertRaisesRegex(ValueError, "verified npm"):
            self.read("types", path, require_registry=True)
        prior, _ = self.catalog.select("types", "5.0.0")
        self.assertNotIn("githubAsset", prior)
        self.assertIn("integrity", prior)
        docs["other.txt"] = b"package changed"
        with self.assertRaisesRegex(ValueError, "GitHub asset"):
            self.read("types", self.tar(docs))

    def test_missing_or_different_guide(self):
        for name in FILES.values():
            with self.subTest(path=name):
                docs = self.npm()
                del docs[name]
                with self.assertRaisesRegex(ValueError, "Missing"):
                    self.read("types", self.tar(docs))
                docs[name] = b"not the guide"
                with self.assertRaisesRegex(ValueError, "Different"):
                    self.read("types", self.tar(docs))

    def test_repeated_and_misplaced_documents(self):
        docs = self.npm()
        with self.assertRaisesRegex(ValueError, "repeated"):
            self.read("types", self.tar(docs, repeat="agent/api.md"))
        with self.assertRaisesRegex(ValueError, "root"):
            self.read("types", self.tar(docs, prefix="other"))
        docs["agent/../agent/verify.md"] = b""
        with self.assertRaises(ValueError):
            self.read("types", self.tar(docs))

    def test_manifest_and_format_must_match(self):
        docs = self.npm()
        docs["package.json"] = b'{"name":"other","version":"1.0"}'
        with self.assertRaisesRegex(ValueError, "identity"):
            self.read("types", self.tar(docs))
        with self.assertRaisesRegex(ValueError, "component"):
            self.read("rust-types", self.tar(docs))
        with self.assertRaisesRegex(ValueError, "identity"):
            self.read("types", self.tar(self.npm()), version="5.0.0")

    def test_sizes_are_bounded(self):
        path = self.tar(self.npm())
        for limit in ["MAX_ARCHIVE", "MAX_TAR", "MAX_FILES", "MAX_TEXT"]:
            with (
                self.subTest(limit=limit),
                patch("scripts.artifact." + limit, 1),
                self.assertRaises(ValueError),
            ):
                self.read("types", path)

    def test_rust_and_python_source(self):
        for key, suffix, manifest, section in [
            ("rust-types", ".crate", "Cargo.toml", "package"),
            ("python-types", ".tar.gz", "pyproject.toml", "project"),
        ]:
            row = self.catalog.rows[key]
            name, version = row["name"], row["version"]
            normalized = name.replace("-", "_") if suffix == ".tar.gz" else name
            prefix = f"{normalized}-{version}"
            docs = self.docs(key)
            docs[manifest] = (
                f'[{section}]\nname="{name}"\nversion="{version}"\n'.encode()
            )
            path = self.tar(docs, prefix, suffix)
            self.assertEqual(self.read(key, path)["manifest"], manifest)
            with self.assertRaisesRegex(ValueError, "verified npm"):
                self.read(key, path, require_registry=True)

    def test_wheel_and_ambiguous_metadata(self):
        path = self.directory / "fixture.whl"
        key = "python-types"
        row = self.catalog.rows[key]
        release = row["version"]
        manifest = f"fjell_types-{release}.dist-info/METADATA"
        metadata = f"Metadata-Version: 2.4\nName: fjell-types\nVersion: {release}\n"
        for extra in ["", "Version: 2.0\n"]:
            with zipfile.ZipFile(path, "w") as archive:
                for file, text in self.docs(key).items():
                    archive.writestr("fjell_types/guides/" + file, text)
                archive.writestr(manifest, metadata + extra)
            if extra:
                with self.assertRaisesRegex(ValueError, "Ambiguous"):
                    self.read(key, path)
            else:
                self.assertEqual(self.read(key, path)["manifest"], manifest)

    def test_bad_archives_report_errors(self):
        for key, suffix in [("types", ".tgz"), ("python-types", ".whl")]:
            path = self.directory / ("fixture" + suffix)
            path.write_bytes(b"incomplete")
            result = subprocess.run(
                [sys.executable, ROOT / "guide.py", "artifact", key, path],
                cwd=self.directory,
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Guide unavailable", result.stderr)
            self.assertNotIn("Traceback", result.stderr)
