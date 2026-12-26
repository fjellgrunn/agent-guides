"""Look up Fjell guides locally. Python 3.11+. No runtime imports from inspected packages."""

import argparse
import hashlib
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LANGUAGES = ["typescript", "python", "rust", "general"]
FILES = {
    "contract": "FJELL_AGENT.json",
    "start": "AGENTS.md",
    "api": "agent/api.md",
    "use": "agent/use.md",
    "verify": "agent/verify.md",
    "skill": "agent/SKILL.md",
}
SECTIONS = [*FILES, "prompt"]
SLUG = re.compile("[a-z0-9][a-z0-9-]*")
LIMIT = 256 * 1024


def serialize(data):
    return json.dumps(data, ensure_ascii=False, indent=2)


def read_file(root, name):
    """Only consume small ordinary files under the supplied root."""
    path = root / name
    if not path.resolve().is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError("Missing or external file: " + name)
    with path.open("rb") as f:
        raw = f.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise ValueError("Too large: " + name)
    return raw


class Catalog:
    def __init__(self, root=ROOT):
        self.root = root
        index = json.loads(read_file(root, "index.json"))
        if index["format"] != "fjell.agent-index/1":
            raise ValueError("Unsupported guide index")
        self.rows = {}
        for item in index["components"]:
            key = item["id"]
            if key in self.rows or not SLUG.fullmatch(key):
                raise ValueError("Invalid or duplicate component ID")
            self.rows[key] = item

    def select(self, key, version=None):
        if not isinstance(key, str) or key not in self.rows:
            raise ValueError("Unknown component. List available IDs first.")
        row = self.rows[key]
        root = "guides/" + key
        if version is not None and row["version"] != version:
            matching = next(
                (x for x in row.get("earlier", []) if x["version"] == version), None
            )
            if not matching or not re.fullmatch(r"[0-9]+[.][0-9]+[.][0-9]+", version):
                raise ValueError(
                    "No exact guide for that version. Inspect the installed public interface."
                )
            row = {**row, **matching}
            row.pop("sourceHashes", None)
            if "reference" in matching and "checkout" not in matching:
                row.pop("checkout", None)
            row.pop("earlier", None)
            row.pop("githubAsset", None)
            root = "earlier/" + key + "/" + version
        return row, root

    def list(self, language=None, query=""):
        if language is not None and language not in LANGUAGES:
            raise ValueError("Unknown language")
        if not isinstance(query, str) or len(query) > 120:
            raise ValueError("Use at most 120 characters")
        tokens = query.casefold().split()
        for row in self.rows.values():
            if language and language != row["language"]:
                continue
            info = {
                k: row[k]
                for k in (
                    "id",
                    "language",
                    "title",
                    "role",
                    "name",
                    "channel",
                    "version",
                    "when",
                    "surface",
                )
            }
            if "githubAsset" in row:
                info["githubAsset"] = row["githubAsset"]
            text = " ".join(str(v) for v in info.values()).casefold()
            if all(t in text for t in tokens):
                yield info

    def raw(self, key, name, version=None):
        row, root = self.select(key, version)
        if name not in FILES.values():
            raise ValueError("Unknown section")
        data = read_file(self.root, root + "/" + name)
        if hashlib.sha256(data).hexdigest() != row["hashes"].get(name):
            raise ValueError(f"Guide digest mismatch for {key}/{name}")
        return data

    def read(self, key, section="contract", version=None):
        if section not in SECTIONS:
            raise ValueError("Unknown section")
        if section == "prompt":
            # The integration guide contains the same prompt, ready to copy.
            text = self.read(key, "use", version)
            return prompt_from(text)
        return self.raw(key, FILES[section], version).decode("utf-8").strip()

    def packet(self, key, version=None):
        """Prepare a small, self-contained Markdown reference for a file-based handoff."""
        data = json.loads(self.read(key, "contract", version))
        distribution = data["distribution"]
        source = data["evidence"]
        decision = data["decision"]
        exercise = data["exercise"]
        label = distribution["name"]
        if distribution["version"]:
            label += " " + distribution["version"]
        sections = [
            f"# {label} · {data['language']}",
            f"Component `{key}` · {distribution['channel']} · guide format {data['format']}",
            "Reference material only. Confirm the consumer's actual package before changing code. Use synthetic records and report any unverified assumptions.",
            "## Suggested task",
            "> " + self.read(key, "prompt", version),
            "## Decide whether it fits",
            decision["when"],
            decision["skip"],
            decision["boundary"],
            "## Public entry points",
            ", ".join(f"`{s}`" for s in data["integration"]["surface"]),
            data["integration"]["approach"],
            f"Read [the referenced example]({source['url']}) at `{source['revision']}`. File SHA-256 `{source['sha256']}`.",
            "## Evidence to return",
            exercise["accept"],
            exercise["reject"],
            exercise["report"],
            "## Reproduce the source check",
            "These steps apply to the reference checkout. Read the files and confirm prerequisites and permissions first.",
            source["requirements"],
        ]
        if source["sourceCommands"]:
            sections.append("```sh\n" + "\n".join(source["sourceCommands"]) + "\n```")
        row, _ = self.select(key, version)
        if release := row.get("githubAsset"):
            sections[1] = (
                f"Component `{key}` · GitHub release asset · guide format {data['format']}"
            )
            sections.insert(
                2,
                f"Use the [GitHub package]({release['url']}) at `{release['revision']}`. This guide covers the downloaded archive. Check its integrity `{release['integrity']}`. Registry availability is separate.",
            )
        if checkout := row.get("checkout"):
            sections.extend(
                [
                    "## Reviewed source and verification",
                    f"[Reviewed checkout]({row['origin']}/tree/{checkout['revision']}) · [CI]({checkout['check']}). It includes the component’s local instructions. Compare the guide at the matching version. Keep the application’s existing source pin unless a version change is part of the task.",
                ]
            )
        return "\n\n".join(sections)

    def compare_text(self, key, name, got, version=None):
        expected = self.raw(key, name, version)
        # Separately authored editions have independently verified source files.
        # The released files and the generated local reference are both pinned.
        row, _ = self.select(key, version)
        if source := row.get("sourceHashes"):
            if got != expected and hashlib.sha256(got).hexdigest() != source[name]:
                raise ValueError(f"Different guide: {name}. Check the revision and version.")
            return
        # Project notes may follow the exact packaged opening.
        note = b"\n---\n\n## Working in the source repository\n"
        extra = name == FILES["start"] and got.startswith(expected + note)
        if not extra and got != expected:
            raise ValueError(
                f"Different guide: {name}. Check the revision and version."
            )

    def compare_set(self, key, contents, version=None):
        """Require one complete source edition, even when some files coincide."""
        if set(contents) != set(FILES.values()):
            raise ValueError("Expected six guide files")
        row, _ = self.select(key, version)
        for name, data in contents.items():
            self.compare_text(key, name, data, version)
        if source := row.get("sourceHashes"):
            digests = {
                name: hashlib.sha256(data).hexdigest()
                for name, data in contents.items()
            }
            if digests != source and digests != row["hashes"]:
                raise ValueError("Guide files are from different editions")

    def compare(self, key, root, version=None):
        """Compare only the guide set. Host applications still need to verify their lockfile."""
        row, _ = self.select(key, version)
        base = (
            Path() if (root / FILES["contract"]).exists() else Path(row["entry"]).parent
        )
        contents = {
            name: read_file(root, (base / name).as_posix()) for name in FILES.values()
        }
        self.compare_set(key, contents, version)
        metadata = []
        if row["version"] is not None:
            which = {
                "rust": "Cargo.toml",
                "python": "pyproject.toml",
                "typescript": "package.json",
            }.get(row["language"])
            if which and (root / which).is_file():
                raw = read_file(root, which)
                values = (
                    json.loads(raw)
                    if which.endswith("json")
                    else tomllib.loads(raw.decode())[
                        "package" if which == "Cargo.toml" else "project"
                    ]
                )
                if any(values.get(k) != row[k] for k in ("name", "version")):
                    raise ValueError(
                        "Manifest name or version differs from the selected guide"
                    )
                metadata.append(which)
        return {
            "component": key,
            "version": row["version"],
            "guides": len(FILES),
            "matchingManifests": metadata,
            "scope": "Six guide texts only. Check the resolved code, source pin and any appended maintainer instructions separately.",
        }


def prompt_from(text):
    lines = [
        line.removeprefix("> ") for line in text.splitlines() if line.startswith("> ")
    ]
    if len(lines) != 1:
        raise ValueError("Missing task prompt")
    return lines[0]


def cli():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True, dest="command")
    search = sub.add_parser(
        "list", help="List by language and words in the component summary"
    )
    search.add_argument("--language", choices=LANGUAGES)
    search.add_argument("--query", default="")
    search.add_argument("--json", action="store_true")
    for name in ("read", "prompt", "check", "packet", "artifact", "export-skill"):
        command = sub.add_parser(name)
        command.add_argument("id")
        command.add_argument(
            "--version", help="Require an exact documented package version"
        )
        if name == "read":
            command.add_argument("--section", choices=SECTIONS, default="contract")
        if name == "export-skill":
            command.add_argument(
                "output", type=Path, help="New .zip file for one portable skill"
            )
        if name == "artifact":
            command.add_argument(
                "path", type=Path, help="Local .tgz, .crate, .tar.gz or .whl package"
            )
            command.add_argument(
                "--npm-integrity",
                action="store_true",
                help="Also require the recorded npm archive SHA-512",
            )
        if name == "check":
            command.add_argument(
                "directory",
                type=Path,
                help="Repository, installed package or directory containing the six guides",
            )
    discovery = sub.add_parser(
        "discover",
        help="Look up one npm lockfile, Cargo.lock or pip requirements file locally",
    )
    discovery.add_argument("kind", choices=["npm", "cargo", "pip"])
    discovery.add_argument("path", type=Path)
    brief_parser = sub.add_parser(
        "brief",
        help="Prepare a review brief from one dependency file for one to four components",
    )
    brief_parser.add_argument("kind", choices=["npm", "cargo", "pip"])
    brief_parser.add_argument("path", type=Path)
    brief_parser.add_argument("ids", nargs="+", metavar="ID")
    sub.add_parser("mcp", help="Run the optional read-only standard I/O server")
    practice = sub.add_parser(
        "practice", help="Print a review exercise or check one JSON prediction locally"
    )
    practice.add_argument("case", choices=("node", "python", "rust"))
    practice.add_argument(
        "--check", action="store_true", help="Compare a JSON object on standard input"
    )
    args = parser.parse_args()
    if args.command == "practice":
        from scripts.practice import LIMIT as INPUT_LIMIT
        from scripts.practice import compare, exercise

        if not args.check:
            sys.stdout.buffer.write(exercise(args.case).encode("utf-8"))
            return
        try:
            report = compare(args.case, sys.stdin.buffer.read(INPUT_LIMIT + 1))
        except ValueError as exc:
            parser.error(str(exc))
        print(serialize(report))
        sys.exit(0 if report["matched"] else 1)
    catalog = Catalog()
    if args.command in ("discover", "brief"):
        from scripts.discovery import discover

        try:
            packet = discover(catalog, args.kind, args.path)
        except (ValueError, TypeError, RecursionError):
            sys.exit(
                "Cannot parse input. Check the file format, supported syntax and size."
            )
        if args.command == "brief":
            from scripts.brief import brief

            print(brief(catalog, packet, args.ids))
        else:
            print(serialize(packet))
        return
    if args.command == "mcp":
        from scripts.server import serve

        return serve(catalog, LANGUAGES, SECTIONS)
    if args.command == "list":
        rows = list(catalog.list(args.language, args.query))
        if args.json:
            print(serialize(rows))
        else:
            for row in rows:
                print(
                    "\t".join(
                        [
                            row["id"],
                            row["language"],
                            "github-asset" if "githubAsset" in row else row["channel"],
                            row["version"] or "unversioned",
                            row["title"],
                        ]
                    )
                )
    elif args.command == "packet":
        print(catalog.packet(args.id, args.version))
    elif args.command == "export-skill":
        from scripts.skill import skill_zip

        if args.output.suffix != ".zip":
            raise ValueError("Use a new file ending in .zip")
        content = skill_zip(catalog, args.id, args.version)
        with args.output.open("xb") as f:
            f.write(content)
        print(
            serialize(
                {
                    "skill": "fjell-" + args.id,
                    "sha256": hashlib.sha256(content).hexdigest(),
                }
            )
        )
    elif args.command == "artifact":
        from scripts.artifact import inspect

        print(
            serialize(
                inspect(
                    catalog,
                    args.id,
                    args.path,
                    FILES.values(),
                    args.version,
                    args.npm_integrity,
                )
            )
        )
    elif args.command == "check":
        print(serialize(catalog.compare(args.id, args.directory, args.version)))
    else:
        print(catalog.read(args.id, getattr(args, "section", "prompt"), args.version))


if __name__ == "__main__":
    try:
        cli()
    except (OSError, ValueError, KeyError) as err:
        sys.exit("Guide unavailable: " + str(err))
