"""Check public review exercises against local, versioned book sources without executing them."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from guide import Catalog
from scripts.discovery import discover

LESSONS = ROOT / "examples/reviews"
CASES = {
    "node": ("npm", "package-lock.json", ["types", "lib-fs"]),
    "python": ("pip", "first.txt", ["python-types", "python-lib"]),
    "rust": ("cargo", "Cargo.lock", ["rust-core", "rust-lib-sql"]),
}


def check(books, directory=LESSONS):
    catalog = Catalog()
    meta = json.loads((directory / "sources.json").read_bytes())
    rev = meta["revision"]
    if not re.fullmatch("[a-f0-9]{40}", rev):
        raise ValueError("Unexpected book revision")
    url = f"https://github.com/fjellgrunn/books/blob/{rev}/"
    files = {}
    for path, digest in meta["sha256"].items():
        if not re.fullmatch(
            r"examples/(?:rust|node|python)/(?:src/bin/)?[\w-]+\.[\w-]+", path
        ):
            raise ValueError("Unexpected source path")
        file = books / path
        if (
            not file.resolve().is_relative_to(books.resolve())
            or not file.is_file()
            or file.stat().st_size > 512 * 1024
        ):
            raise ValueError("Check the book example directory")
        raw = file.read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError("Book source changed. Check " + path)
        files[path] = raw.decode().splitlines()
    seen = set()
    count = 0
    for slug, (kind, file, keys) in CASES.items():
        text = (directory / (slug + ".md")).read_text()
        pin = "examples/" + slug + "/" + file
        if pin not in files or (url + pin + ")") not in text:
            raise ValueError("Missing dependency input")
        seen.add(pin)
        matches = discover(catalog, kind, books / pin)["results"]
        if re.findall(r"Guide ID `([a-z-]+)`", text) != keys:
            raise ValueError("Missing or stale guide ID")
        for key in keys:
            (hit,) = [r for r in matches if r.get("id") == key]
            row, _ = catalog.select(key, hit["version"])
            guide = json.loads(catalog.read(key, "contract", hit["version"]))
            if (
                not hit["guide"]
                or row["name"] + " " + row["version"] not in text
                or guide["evidence"]["url"] not in text
                or (hit.get("revision") and hit["revision"] not in text)
            ):
                raise ValueError("Guide evidence changed")
        extracts = re.findall(
            re.escape(url) + r"(examples/[^#]+)#L(\d+)-L(\d+)\)\n\n```\w+\n(.*?)\n```",
            text,
            re.DOTALL,
        )
        if not extracts or len(extracts) * 2 != text.count("```"):
            raise ValueError("Uncited snippet")
        for path, start, end, listing in extracts:
            i, j = int(start), int(end)
            if (
                not path.startswith("examples/" + slug + "/")
                or not 1 <= i <= j <= len(files[path])
                or "\n".join(files[path][i - 1 : j]) != listing
            ):
                raise ValueError("Excerpt mismatch")
            seen.add(path)
            count += 1
    if seen != files.keys():
        raise ValueError("Unused book input")
    return count


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("books", type=Path)
    print(check(parser.parse_args().books), "excerpts checked")
