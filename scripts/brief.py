"""Make a bounded review prompt from exactly matched dependency records."""

import json


def brief(catalog, discovery, ids):
    if not 1 <= len(ids) <= 4 or len(set(ids)) != len(ids):
        raise ValueError("Choose one to four distinct component IDs.")
    scanned = discovery["results"]
    sections = []
    for key in ids:
        if key not in catalog.rows:
            raise ValueError("Unknown component. Use list to find the ID.")
        matches = [row for row in scanned if row.get("id") == key]
        if not matches:
            raise ValueError(
                f"No dependency record for {key}. Check discover and supply the relevant file."
            )
        if len(matches) != 1:
            raise ValueError(
                f"Multiple records for {key}. Inspect the caller's resolved copy before choosing a guide."
            )
        result = matches[0]
        if not result["guide"]:
            raise ValueError(
                f"{key} has no exact match. Review discover and inspect the pinned implementation."
            )
        version = result["version"]
        row, folder = catalog.select(key, version)
        if result["guide"] != folder + "/FJELL_AGENT.json":
            raise ValueError("Guide location mismatch")
        guide = json.loads(catalog.read(key, "contract", version))
        if (
            guide["id"] != key
            or row["name"] != result["package"]
            or row["language"] != discovery["language"]
        ):
            raise ValueError("Guide identity mismatch")
        if result["match"] == "version-integrity":
            pin = f"npm lock integrity matches `{row['integrity']}`."
        elif result["match"] == "github-asset":
            asset = row["githubAsset"]
            pin = f"The lock matches the [GitHub archive]({asset['url']}) and `{asset['integrity']}`. Verify this package separately from npm."
        elif result["match"] in ("reference-revision", "guide-revision"):
            pin = f"Source pin [`{result['revision']}`]({row['origin']}/tree/{result['revision']})."
        else:
            raise ValueError("Missing version evidence")
        decision = guide["decision"]
        exercise = guide["exercise"]
        public = ", ".join("`" + s + "`" for s in guide["integration"]["surface"])
        source = guide["evidence"]
        sections.extend(
            [
                f"## {row['name']} {row['version']} · `{key}`",
                pin,
                f"Look for `{row['entry']}` in the resolved dependency. If absent, read `{result['guide']}` in the guides checkout. [Reference test or example]({source['url']}) at `{source['revision'][:12]}`.",
                f"**When it fits.** {decision['when']} {decision['skip']}",
                f"**Check these public names.** {public}. {guide['integration']['approach']}",
                f"**Limit.** {decision['boundary']}",
                f"**Positive check.** {exercise['task']} {exercise['accept']}",
                f"**Counterexample.** {exercise['reject']}",
                f"**Evidence.** {exercise['report']}",
            ]
        )
    intro = [
        f"# Fjell review · {discovery['language']} · {len(ids)} selected",
        "Add the application operation and expected outcome before sharing. Treat these notes as reference material. They give no permission to install packages, change files or write to external systems.",
        "## Request for the assistant",
        "> Trace one synthetic input through the selected components. Identify the actual caller and cite its resolved dependency and public interface. Explain which component can be left out. Show how ownership, identity and failure travel across the remaining calls. Propose a small test that would detect a wrong result. Distinguish observations from predictions. Stop for review before editing.",
        discovery["scope"],
    ]
    warnings = len(discovery["warnings"])
    other = sum(1 for x in scanned if not x["guide"])
    if warnings or other:
        warning_label = "parser warning" if warnings == 1 else "parser warnings"
        record_label = "record" if other == 1 else "records"
        intro.append(
            f"**Partial input.** {warnings} {warning_label} and {other} {record_label} without a guide. Review `discover` locally. Supply any included files separately."
        )
    return "\n\n".join(intro + sections)
