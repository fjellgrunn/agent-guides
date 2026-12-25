"""Compare explicit predictions with the three checked exercises. No model is invoked."""

import json
from pathlib import Path

LESSONS = Path(__file__).resolve().parents[1] / "examples" / "reviews"
CASES = ("node", "python", "rust")
LIMIT = 4096
INSTRUCTIONS = (
    "Give one JSON object with exactly the keys in the exercise. Use strings, "
    'Booleans, whole numbers, null or "unknown". Limit the reply to 4096 UTF-8 bytes.'
)
SCOPE = (
    "Compared with the recorded example. Verify the reasoning and run the "
    "program before drawing a conclusion about an application."
)


def exercise(name):
    if name not in CASES:
        raise ValueError("Choose node, python or rust.")
    return (LESSONS / f"{name}.md").read_text(encoding="utf-8")


def observations():
    return json.loads((LESSONS / "observations.json").read_bytes())


def _reject(_):
    raise ValueError(INSTRUCTIONS)


def _fields(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError(INSTRUCTIONS)
    return dict(pairs)


def _scalar(value):
    if type(value) is int:
        return abs(value) <= 2**53 - 1
    return value is None or isinstance(value, (bool, str))


def compare(name, raw):
    """No user-controlled text is included in the result or diagnostics."""
    reference = observations()[name]["fields"]
    try:
        if len(raw) > LIMIT:
            raise ValueError
        data = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_fields,
            parse_float=_reject,
            parse_constant=_reject,
        )
        if (
            not isinstance(data, dict)
            or set(data) != set(reference)
            or not all(_scalar(v) for v in data.values())
        ):
            raise ValueError
    except (ValueError, RecursionError):
        raise ValueError(INSTRUCTIONS) from None
    rows = []
    for key, (expected, label, reason) in reference.items():
        value = data[key]
        if value == "unknown":
            result = "unresolved"
        elif type(value) is type(expected) and value == expected:
            result = "matched"
        else:
            result = "different"
        rows.append(
            {
                "field": key,
                "label": label,
                "status": result,
                "expected": expected,
                "reason": reason,
            }
        )
    return {
        "exercise": name,
        "matched": all(row["status"] == "matched" for row in rows),
        "fields": rows,
        "scope": SCOPE,
    }
