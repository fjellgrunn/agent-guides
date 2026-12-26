"""Inspect one local Fjell package. No archive extraction, imports or network calls."""

import base64
import gzip
import hashlib
import hmac
import io
import json
import re
import stat
import tarfile
import tomllib
import zipfile
import zlib
from email import policy
from email.parser import BytesHeaderParser
from pathlib import PurePosixPath

MAX_ARCHIVE = 32 * 1024 * 1024
MAX_TAR = 64 * 1024 * 1024
MAX_FILES = 8192
MAX_TEXT = 256 * 1024


def bounded(stream, limit):
    data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Archive or document exceeds the reader's size limit")
    return data


def check_path(name, seen):
    if (
        not name
        or "\\" in name
        or any(p in ("", ".", "..") for p in name.split("/"))
        or name in seen
        or len(seen) >= MAX_FILES
    ):
        raise ValueError("Unexpected or repeated package path or too many entries")
    seen.add(name)


def from_tar(raw, expected, prefix):
    with gzip.GzipFile(fileobj=io.BytesIO(raw)) as src:
        data = bounded(src, MAX_TAR)
    seen = set()
    documents = {}
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        for member in archive:
            check_path(member.name, seen)
            parent, _, name = member.name.partition("/")
            if parent != prefix or not (member.isdir() or member.isfile()):
                raise ValueError("Unexpected package root or entry type")
            if name in expected:
                if not member.isfile() or member.size > MAX_TEXT:
                    raise ValueError("Expected a small regular file")
                with archive.extractfile(member) as f:
                    documents[name] = bounded(f, MAX_TEXT)
    return documents


def from_wheel(raw, expected):
    documents = {}
    seen = set()
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        for member in archive.infolist():
            name = member.filename.removesuffix("/")
            check_path(name, seen)
            mode = stat.S_IFMT(member.external_attr >> 16)
            if mode not in (0, stat.S_IFDIR, stat.S_IFREG):
                raise ValueError("Unexpected wheel entry type")
            if name in expected:
                if (
                    member.is_dir()
                    or mode == stat.S_IFDIR
                    or member.file_size > MAX_TEXT
                ):
                    raise ValueError("Expected a small regular file")
                with archive.open(member) as f:
                    documents[name] = bounded(f, MAX_TEXT)
    return documents


def identity(raw, filename):
    if filename.endswith("/METADATA"):
        message = BytesHeaderParser(policy=policy.default).parsebytes(raw)
        if message.defects or any(
            len(message.get_all(k, [])) != 1 for k in ("Name", "Version")
        ):
            raise ValueError("Ambiguous wheel metadata")
        return {"name": message["Name"], "version": message["Version"]}
    if filename == "package.json":
        return json.loads(raw)
    project = "package" if filename == "Cargo.toml" else "project"
    return tomllib.loads(raw.decode())[project]


def inspect(catalog, key, path, files, version=None, require_registry=False):
    row, _ = catalog.select(key, version)
    name, release = row["name"], row["version"]
    if release is None or not path.is_file():
        raise ValueError("Provide a local package and an exact versioned component")
    language = row["language"]
    wheel = language == "python" and path.name.endswith(".whl")
    module = re.sub(r"[-_.]+", "_", name).lower()
    base = PurePosixPath(row["entry"]).parent if wheel else PurePosixPath(".")
    if language == "typescript" and path.name.endswith(".tgz"):
        prefix, manifest = "package", "package.json"
    elif language == "rust" and path.name.endswith(".crate"):
        prefix, manifest = f"{name}-{release}", "Cargo.toml"
    elif language == "python" and path.name.endswith(".tar.gz"):
        prefix, manifest = f"{module}-{release}", "pyproject.toml"
    elif wheel:
        manifest = f"{module}-{release}.dist-info/METADATA"
    else:
        raise ValueError("Select the component for this npm, Rust or Python package")
    wanted = {manifest, *((base / item).as_posix() for item in files)}
    with path.open("rb") as f:
        raw = bounded(f, MAX_ARCHIVE)
    asset = row.get("githubAsset")
    if asset:
        actual = "sha512-" + base64.b64encode(hashlib.sha512(raw).digest()).decode()
        if not hmac.compare_digest(actual, asset["integrity"]):
            raise ValueError("Archive differs from the verified GitHub asset")
    if require_registry:
        expected = row.get("integrity")
        digest = "sha512-" + base64.b64encode(hashlib.sha512(raw).digest()).decode()
        if (
            row["channel"] != "npm"
            or not expected
            or not hmac.compare_digest(digest, expected)
        ):
            raise ValueError("Archive does not match a verified npm release")
    try:
        docs = from_wheel(raw, wanted) if wheel else from_tar(raw, wanted, prefix)
        missing = wanted - docs.keys()
        if missing:
            raise ValueError("Missing from package: " + ", ".join(sorted(missing)))
        meta = identity(docs[manifest], manifest)
        if not isinstance(meta, dict) or any(
            meta.get(k) != row[k] for k in ("name", "version")
        ):
            raise ValueError("Package identity differs from the selected guide")
    except (
        tarfile.TarError,
        zipfile.BadZipFile,
        EOFError,
        KeyError,
        RuntimeError,
        zlib.error,
        TypeError,
        RecursionError,
        IndexError,
    ) as err:
        raise ValueError("Cannot read package or manifest") from err
    catalog.compare_set(
        key, {item: docs[(base / item).as_posix()] for item in files}, version
    )
    return {
        "component": key,
        "version": release,
        "guides": len(files),
        "manifest": manifest,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "npmIntegrityChecked": require_registry,
        "githubAssetChecked": bool(asset),
        "scope": "Checked the manifest and six guide texts. Review appended project instructions and test the installed code separately.",
    }
