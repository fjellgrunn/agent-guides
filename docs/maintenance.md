# Maintain a component guide

A useful guide answers a small number of questions. What can the component do? What belongs in application code? Which exact public entry point applies? What observation would show a convincing answer is wrong?

## Add or revise one implementation

1. Identify its primary operation, package name, distribution channel and language. Inspect its actual release or source revision. Record the public repository, immutable commit, example path and SHA-256 in [references.json](../editorial/references.json). A version field alone is insufficient evidence of publication.
2. Edit [decisions.txt](../editorial/decisions.txt) for a new role. Put the role in square brackets on its own line. Follow with one line each for the choice, simpler alternative, task, acceptance result, counterexample, boundary, evidence to report and space-separated related roles.
3. Add one entry to [implementations.txt](../editorial/implementations.txt). Separate ID, public names, example path or `auto`, and language-specific advice with vertical bars. In [api.json](../editorial/api.json) record where those names appear and which existing tests exercise them. Check the pinned paths, symbol names and line numbers in the public repository.
4. Teach [the builder](../scripts/build.py) which checks to propose. Use the package's existing toolchain and a disposable source checkout. Explain which checks need a database or credentials. Provide an isolated fixture and state which claims it cannot verify.
5. For a candidate npm release, prepare the new guides in the candidate tree first. Reserve [targets.json](../editorial/targets.json) and [integrity.json](../editorial/integrity.json) for versions whose stable registry archive, integrity and tag have been verified. Retain the prior version's files under `earlier` so older projects can still look up their exact reference.

## Rebuild and inspect

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 -m unittest discover
python3 guide.py list --query sql
git diff --check
```

Review every changed decision and API name. Confirm the counterexample distinguishes a plausible faulty implementation. Run the corresponding example in its own repository and report skipped checks. The tests here verify the reader and data. A consumer test supplies the behavioral evidence.

## Check what ships

- **npm** — inspect the result of `npm pack` in a temporary checkout. Install the archive in a second empty project, check the public entry points and run `python3 guide.py check types /path/to/node_modules/@fjell/types` with the component ID you used. Confirm every documentation file is present in the archive.
- **Python** — build an sdist, build a wheel from it and install the wheel in an isolated environment. Find the package under `importlib.metadata.distribution(name).files`. Compare the exact six files inside its guides folder. Verify the separately installed module comes from that environment.
- **Rust** — inspect `cargo package --list` in the crate root, check the dependency source and selected features, then compile a consumer at the pinned revision. A package list demonstrates inclusion only. Check publishability and the actual registry separately.
- **Source projects** — read back the intended commit and guide files. Verify the documented example and any service prerequisites. Avoid treating a repository version as a registry release.

If any check differs, keep the current verified version visible, describe the mismatch precisely, and stop the affected publication. Include the component ID, reference version, observed version, public path and smallest synthetic reproducer in a report. Never include customer data or credentials.
