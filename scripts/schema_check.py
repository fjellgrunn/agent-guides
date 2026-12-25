"""Validate the current guides and retained versions with JSON Schema 2020-12."""

import json
from pathlib import Path

from jsonschema import Draft202012Validator

root = Path(__file__).resolve().parents[1]


def main():
    schema = json.loads((root / "fjell-agent.schema.json").read_bytes())
    Draft202012Validator.check_schema(schema)
    check = Draft202012Validator(schema)
    paths = [
        p
        for folder in ("guides", "earlier")
        for p in (root / folder).rglob("FJELL_AGENT.json")
    ]
    if not paths:
        raise ValueError("No guides found")
    paths.append(root / "FJELL_AGENT.json")
    for path in sorted(paths):
        check.validate(json.loads(path.read_bytes()))
    print(len(paths), "component contracts validated")


if __name__ == "__main__":
    main()
