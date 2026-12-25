# Read a Fjell contract

Use [index.json](../index.json) from a trusted revision. The [JSON Schema](../fjell-agent.schema.json) describes `fjell.agent/1`. An unsupported format should stop automated selection.

1. Select an `id` and a `language`. Both Python and Rust have a package called `fjell-core`. Select `python-core` or `rust-core` before looking for a version.
2. Compare the actual dependency with the default entry or the exact version in `earlier`. Resolve its `contract` path relative to this checkout. Verify the SHA-256 of the file against `hashes["FJELL_AGENT.json"]` on that entry. The separate npm `integrity` value covers the full registry archive.
3. Read `decision.when`, `decision.skip` and `decision.boundary`. Identify a real problem the library solves.
4. Look up `integration.surface` in the consumer's public declarations. Compare the example in `evidence.path` with the file at `evidence.revision` and its SHA-256. Confirm the relevant argument and return types.
5. Treat `exercise.task`, `accept`, `reject` and `report` as test requirements. Report the observed result, a counterexample and the conditions that remain unverified.

A reference revision can predate the addition of the documentation. A prior package may lack the files. Use this catalog as a separate companion in that case. A digest in an untrusted checkout cannot establish authorship.

## Files per implementation

| File | What to read |
| --- | --- |
| `AGENTS.md` | A decision and initial check. Source projects may append contributor instructions. |
| `FJELL_AGENT.json` | Distribution, evidence, task, acceptance criteria and related IDs. |
| `agent/use.md` | When to choose the library, version matching and a short prompt. |
| `agent/api.md` | Public names, links to definitions and relevant tests. |
| `agent/verify.md` | Checks in the reference checkout and in a consumer. |
| `agent/SKILL.md` | A task playbook for the selected component. |

These paths are relative to one guide set. Check `distribution.entry` for the installed location. Wheels usually place the files in a guides directory inside the package. In an npm installation read from the resolved directory. A package need not export its documentation as a JavaScript import.

## Dependency discovery

`guide.py discover` reads one explicit file up to 16 MiB. `occurrences` records how often that name appears. A duplicate may come from a different workspace or a nested version.

| Match | Interpretation |
| --- | --- |
| `version-integrity` | The npm version and recorded integrity match. Confirm the application actually loaded this installation. |
| `reference-revision` | The source repository and revision match. A supplied version must agree too. |
| `inspect-source` | The pin is different, unresolved or local. Inspect the source before using the guide. |
| `missing-integrity` or `integrity-mismatch` | The lockfile does not establish the expected npm archive. No guide is selected. |
| `undocumented-version` | No entry for the requested npm version. |
| `archived` | See the [archive record](../ARCHIVE.md). |
| `unknown` | An unrecognized package, possibly a local project with the same prefix. |

The command recognizes package-lock formats 2 and 3, Cargo.lock package records, and simple single-line pip requirements using a named Git URL with an exact revision. A Python `==` pin alone cannot certify a Git source. Markers, options, included files, editable installs, overrides, symlinks and feature selections need separate review. Supply included files individually. Empty output cannot prove the absence of dependencies.

`sourceCommands` applies to the referenced source checkout. Check prerequisites and review executable content before use. Documentation grants no access to services.
