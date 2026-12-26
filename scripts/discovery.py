"""Match explicit, local dependency files to guide versions. Never install or import the packages."""

import json
import re
import tomllib
from collections import Counter
from pathlib import Path

MAXIMUM = 16 * 1024 * 1024
SHA = r"[0-9a-f]{40}"
NAME = r"[a-z0-9]+(?:-[a-z0-9]+)*"
VERSION = re.compile(r"[0-9]+[A-Za-z0-9.+-]{0,63}")


def ordinary(path):
    if not path.is_file():
        raise ValueError("Expected a regular file")
    with path.open("rb") as f:
        raw = f.read(MAXIMUM + 1)
    if len(raw) > MAXIMUM:
        raise ValueError("Input is larger than 16 MiB")
    return raw.decode("utf-8-sig")


def source_revision(url, repository):
    """Only attribute a source pin to its actual Fjell repository, never by suffix alone."""
    if not isinstance(url, str):
        return None
    org = "https://github.com/fjellgrunn/"
    if not repository.startswith(org):
        return None
    patterns = [
        rf"git\+{re.escape(repository)}(?:\.git)?@({SHA})",
        rf"git\+{re.escape(repository)}(?:\.git)?(?:\?rev={SHA})?#({SHA})",
        rf"https://codeload\.github\.com/fjellgrunn/{re.escape(repository[len(org) :])}/tar\.gz/({SHA})",
    ]
    for pattern in patterns:
        if match := re.fullmatch(pattern, url):
            if "?rev=" in url and not url.endswith(f"?rev={match[1]}#{match[1]}"):
                return None
            return match[1]
    return None


def npm_packages(text, documented):
    data = json.loads(text)
    if (
        not isinstance(data, dict)
        or data.get("lockfileVersion") not in (2, 3)
        or not isinstance(data.get("packages"), dict)
    ):
        raise ValueError("Use an npm v2 or v3 lockfile")
    for path, row in data["packages"].items():
        if not path:
            continue
        if not isinstance(row, dict):
            raise TypeError("Invalid npm packages entry")
        name = row.get("name", path.rsplit("node_modules/", 1)[-1])
        if not isinstance(name, str):
            raise TypeError("Invalid npm package name")
        if name in documented or re.fullmatch("@fjell/" + NAME, name):
            yield name, row.get("version"), row.get("resolved"), row.get("integrity")


def cargo_packages(text):
    data = tomllib.loads(text)
    rows = data.get("package")
    if not isinstance(rows, list):
        raise TypeError("Use a Cargo.lock file")
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("name"), str):
            raise TypeError("Invalid Cargo package")
        name = row["name"]
        if name == "fjell" or re.fullmatch("fjell-" + NAME, name):
            yield name, row.get("version"), row.get("source"), None


def python_packages(text, warnings):
    """Read a conservative subset of pip requirements, without expanding includes or variables."""
    for number, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("-"):
            warnings.append(
                {
                    "line": number,
                    "reason": "Skipped option or include. Supply each file separately.",
                }
            )
            continue
        m = re.match(r"([A-Za-z0-9_.-]+)(.*)", line)
        if not m:
            warnings.append({"line": number, "reason": "Unrecognized requirement"})
            continue
        name = re.sub(r"[-_.]+", "-", m[1].lower())
        if name != "fjell" and not re.fullmatch("fjell-" + NAME, name):
            continue
        constraint = re.split(r"\s+#", m[2], maxsplit=1)[0].strip()
        if constraint.startswith("@"):
            yield name, None, constraint[1:].strip(), None
        elif constraint.startswith("==") and VERSION.fullmatch(constraint[2:].strip()):
            yield name, constraint[2:].strip(), None, None
        else:
            warnings.append(
                {"line": number, "reason": "Unpinned or unsupported Fjell requirement"}
            )
            yield name, None, None, None


def discover(catalog, kind, path):
    text = ordinary(Path(path))
    warnings = []
    if kind == "npm":
        language = "typescript"
        rows = npm_packages(
            text,
            {r["name"] for r in catalog.rows.values() if r["language"] == language},
        )
    elif kind == "cargo":
        language = "rust"
        rows = cargo_packages(text)
    elif kind == "pip":
        language = "python"
        rows = python_packages(text, warnings)
    else:
        raise ValueError("Expected npm, cargo or pip")
    known = {r["name"]: r for r in catalog.rows.values() if r["language"] == language}
    results = []
    for name, version, url, integrity in rows:
        valid_version = isinstance(version, str) and bool(VERSION.fullmatch(version))
        # A pip VCS requirement can supply a commit alone. An invalid lockfile
        # version must never be promoted to a verified source match.
        source_eligible = valid_version or (kind == "pip" and version is None)
        if not valid_version:
            version = None
        data = {"package": name, "version": version, "match": "unknown", "guide": None}
        results.append(data)
        row = known.get(name)
        if language == "typescript" and name == "@fjell/migration":
            data.update(match="archived", notice="ARCHIVE.md")
            continue
        if not row:
            continue
        data["id"] = row["id"]
        data["match"] = "inspect-source"
        if row["channel"] == "npm" and version is not None:
            try:
                chosen, folder = catalog.select(row["id"], version)
            except ValueError:
                data["match"] = "undocumented-version"
                continue
            asset = chosen.get("githubAsset")
            if integrity is None:
                data["match"] = "missing-integrity"
            elif asset:
                if url != asset["url"]:
                    data["match"] = "inspect-source"
                elif integrity != asset["integrity"]:
                    data["match"] = "integrity-mismatch"
                else:
                    data.update(
                        match="github-asset", guide=folder + "/FJELL_AGENT.json"
                    )
            elif integrity != chosen.get("integrity"):
                data["match"] = "integrity-mismatch"
            else:
                data.update(
                    match="version-integrity", guide=folder + "/FJELL_AGENT.json"
                )
        else:
            pin = source_revision(url, row["origin"])
            if pin:
                data["revision"] = pin
                if not source_eligible:
                    continue
                for variant in [row, *row.get("earlier", ())]:
                    selected, _ = catalog.select(row["id"], variant["version"])
                    if version is not None and version != selected["version"]:
                        continue
                    if pin == selected["reference"]:
                        data.update(match="reference-revision", guide=selected["contract"])
                        break
                    if pin == selected.get("checkout", {}).get("revision"):
                        data.update(match="guide-revision", guide=selected["contract"])
                        break
    counts = Counter(item["package"] for item in results)
    for item in results:
        item["occurrences"] = counts[item["package"]]
    return {
        "format": "fjell.discovery/1",
        "language": language,
        "scope": "Declared dependencies only. Verify the actual installation, source, lock integrity and enabled features separately.",
        "results": results,
        "warnings": warnings,
    }
