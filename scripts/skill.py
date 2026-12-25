"""Prepare one optional skill in memory. Never modify a client's settings or skill folders."""

import json
import re
from io import BytesIO
from zipfile import ZIP_STORED, ZipFile, ZipInfo

LINK = re.compile(r"\]\((?!https://)([^)]+)\)")
GUIDE = {
    "FJELL_AGENT.json": "FJELL_AGENT.json",
    "agent/api.md": "api.md",
    "agent/use.md": "use.md",
    "agent/verify.md": "verify.md",
    "agent/SKILL.md": "../SKILL.md",
}
REFERENCE = {
    "../FJELL_AGENT.json": "FJELL_AGENT.json",
    "use.md": "use.md",
    "api.md": "api.md",
    "verify.md": "verify.md",
    "SKILL.md": "../SKILL.md",
}


def relink(text, paths):
    """Only relocate known links in the catalog's reviewed Markdown."""
    return LINK.sub(lambda m: "](" + paths[m[1]] + ")", text)


def skill_zip(catalog, key, version=None):
    """Return a reproducible single-skill archive with a byte-exact source contract."""
    row, _ = catalog.select(key, version)
    name = "fjell-" + key
    if len(name) > 64 or not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", name):
        raise ValueError("Unsupported skill name")
    raw = catalog.raw(key, "FJELL_AGENT.json", version)
    data = json.loads(raw)
    original = catalog.read(key, "skill", version)
    front, sep, body = original.partition("\n---\n")
    if not sep or front.splitlines()[0:2] != ["---", "name: " + name]:
        raise ValueError("Skill identity differs from the component")
    language = {
        "typescript": "TypeScript",
        "python": "Python",
        "rust": "Rust",
        "general": "a Fjell project",
    }[row["language"]]
    api = ", ".join(data["integration"]["surface"][:3])
    description = (
        f"Use when selecting, integrating or testing {row['name']} in {language}. "
        f"Look for {api}. {data['decision']['when']} Check the consumer's revision first."
    )
    if len(description) > 1024 or re.search(r"[<>]", description):
        raise ValueError("Review the skill trigger")
    material = relink(
        body,
        {
            "../FJELL_AGENT.json": "references/FJELL_AGENT.json",
            "use.md": "references/use.md",
            "verify.md": "references/verify.md",
        },
    ).strip()
    identity = row["name"] + " " + (row["version"] or row["reference"][:12])
    text = (
        f"---\nname: {name}\ndescription: {json.dumps(description, ensure_ascii=False)}\n---\n\n"
        f"{material}\n\n## Local references\n\n"
        f"This skill covers {identity}. Begin with [the decision](references/AGENTS.md) "
        "and read [the public API map](references/api.md) before selecting an import. "
        "The JSON contract preserves the paths from the original package. "
        "Use these local links for this copy. A version mismatch requires inspection of the consumer's code.\n"
    )
    if asset := row.get("githubAsset"):
        text += f"\nCheck the [GitHub archive]({asset['url']}) against `{asset['integrity']}`. Its package format alone cannot establish npm availability.\n"
    files = {"SKILL.md": text.encode(), "references/FJELL_AGENT.json": raw}
    for section, path in (
        ("start", "AGENTS.md"),
        ("api", "api.md"),
        ("use", "use.md"),
        ("verify", "verify.md"),
    ):
        doc = catalog.read(key, section, version)
        links = GUIDE if section == "start" else REFERENCE
        files["references/" + path] = (relink(doc, links) + "\n").encode()
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for path, content in sorted(files.items()):
            entry = ZipInfo(name + "/" + path, (2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            entry.compress_type = ZIP_STORED
            archive.writestr(entry, content)
    return buffer.getvalue()
