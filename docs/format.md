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

## Comparing source and catalog copies

`hashes` covers the six files rendered by this catalog. Some projects also distribute their own documentation. For those projects, `sourceHashes` covers all six files at the recorded source release. The comparison accepts a complete set matching either edition. Mixing editions fails even if each file individually matches one of the two. For older projects that append contributor instructions, compare the exact guide prefix and review the additional instructions separately.

Selecting an earlier version also selects its reference revision, API surface, source checkout when available and npm integrity where applicable. A missing version or digest mismatch requires an explicit review.

## Dependency discovery

`guide.py discover` reads one explicit file up to 16 MiB. `occurrences` records how often that name appears. A duplicate may come from a different workspace or a nested version.

| Match | Interpretation |
| --- | --- |
| `github-asset` | The npm lock names a specific GitHub release download and matches its SHA-512. Verify this archive against the release. |
| `version-integrity` | The npm version and recorded integrity match. Confirm the application actually loaded this installation. |
| `reference-revision` | The source repository and revision match. A supplied version must agree too. |
| `guide-revision` | The dependency uses a verified checkout containing all six files. The reference checkout has the corresponding implementation and test. |
| `inspect-source` | The pin is different, unresolved or local. Inspect the source before using the guide. |
| `missing-integrity` or `integrity-mismatch` | The lockfile does not establish the expected npm archive. No guide is selected. |
| `undocumented-version` | No entry for the requested npm version. |
| `archived` | See the [archive record](../ARCHIVE.md). |
| `unknown` | An unrecognized package, possibly a local project with the same prefix. |

The command recognizes package-lock formats 2 and 3, Cargo.lock package records, and simple single-line pip requirements using a named Git URL with an exact revision. A Python `==` pin alone cannot certify a Git source. Markers, options, included files, editable installs, overrides, symlinks and feature selections need separate review. Supply included files individually. Empty output cannot prove the absence of dependencies.

`sourceCommands` applies to the referenced source checkout. Check prerequisites and review executable content before use. Documentation grants no access to services.

## GitHub package downloads

A package can use the npm format without being available by registry version. When an entry contains `githubAsset`, use its `url`, `revision`, `version` and `integrity` together. Its guide covers that exact download. The catalog reserves the top-level `integrity` field for verified registry releases. The CLI uses `github-asset` in the printed list, and the JSON list includes the asset record. Check an earlier version independently. A GitHub release does not replace the registry's `latest` tag.

`artifact` checks the complete SHA-512 automatically for a GitHub asset. `--npm-integrity` requires a verified registry archive and will stop for a GitHub-only package.

## Source archives

For a project with a `checkout` record, `checkout.revision` identifies the Git source that carries these guides. `checkout.archive` is its commit archive, `checkout.sha256` is the observed download digest and `checkout.check` points to a successful run. The separate `reference` revision pins the code and tests used in the guide. A documentation change can update packaging lists without changing runtime code. Use the checksums in `hashes` for individual guide files. Source repositories can also append contributor notes to `AGENTS.md`.

A commit archive is a source distribution. It does not imply a new PyPI, crates.io or npm release. For an existing consumer keep its exact dependency pin. For a project that needs the files in the source tree, inspect the reviewed checkout and build with that repository's documented toolchain.
