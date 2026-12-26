# Maintain a component guide

A useful guide answers a small number of questions. What can the component do? What belongs in application code? Which exact public entry point applies? What observation would show a convincing answer is wrong?

## Add or revise one implementation

1. Identify its primary operation, package name, distribution channel and language. Inspect its actual release or source revision. Record the public repository, immutable commit, example path and SHA-256 in [references.json](../editorial/references.json). A version field alone is insufficient evidence of publication.
2. Edit [decisions.txt](../editorial/decisions.txt) for a new role. Put the role in square brackets on its own line. Follow with one line each for the choice, simpler alternative, task, acceptance result, counterexample, boundary, evidence to report and space-separated related roles.
3. Add one entry to [implementations.txt](../editorial/implementations.txt). Separate ID, public names, example path or `auto`, and language-specific advice with vertical bars. In [api.json](../editorial/api.json) record where those names appear and which existing tests exercise them. Check the pinned paths, symbol names and line numbers in the public repository.
4. Teach [the builder](../scripts/build.py) which checks to propose. Use the package's existing toolchain and a disposable source checkout. Explain which checks need a database or credentials. Provide an isolated fixture and state which claims it cannot verify.
5. For a candidate npm release, prepare the new guides in the candidate tree first. Reserve [targets.json](../editorial/targets.json) and [integrity.json](../editorial/integrity.json) for versions whose stable registry archive, integrity and tag have been verified. Retain the prior version's files under `earlier` so older projects can still look up their exact reference.

For a source distribution, compare the implementation with the pinned API reference. After the source job passes, download the public commit archive and verify all six guide files. Record the revision, archive URI, observed SHA-256 and successful CI run in [checkouts.json](../editorial/checkouts.json). A later change to an implementation requires a fresh review. Keep the reference test revision separate from the documentation update. Never change a source release tag in place.

When a packable release is available only as a GitHub asset, independently download the asset and compare it to the reviewed build. Verify the release commit and retained package files. Record that exact version and digest in [github-assets.json](../editorial/github-assets.json) and select its guide in `targets.json`. Never put an unpublished archive in `integrity.json`. If the registry publishes the release, check its bytes again before changing the availability record.

## Add a separately maintained source release

Record the reviewed contract, public declarations, test evidence and revision in [releases.json](../editorial/releases.json). For each of the six source files, compute the SHA-256 directly from the distributed bytes. Retain the verified source archive or npm integrity separately. The catalog renders portable Markdown with its own digests. The reader [checks the six files as one edition](format.md#comparing-source-and-catalog-copies).

When superseding a version, retain the complete earlier guide, its evidence and its source or registry metadata. Test both versions with exact pins and a mismatched version. Use the catalog reader to check that previous six-file digests still match the published release.

## Change a review exercise

The [exercises](../examples/reviews/README.md) pair an incomplete excerpt with a prediction a reader can check. Give the selected Markdown file to the agent first. Keep observations separate. Each answer must follow from a run with the specified dependency versions. Use a new directory for the Node.js store, a fresh Python store for each case and explicit reads before and after the Rust rollback. Record how an independent reader can repeat any check that goes beyond the printed program.

When the code changes, verify the book revision and attribution in [sources.json](../examples/reviews/sources.json) and check every excerpt. Read the assertions again before changing [observations.json](../examples/reviews/observations.json) and the independent expectations in the tests. The offline page is generated from the three prompts, those observations, the cover and a local [template](../scripts/practice.template.html). It does not fetch data or execute pasted text.

```sh
python3 scripts/check_reviews.py /path/to/books
python3 -m scripts.render_practice
python3 -m scripts.render_practice --check
python3 -m unittest tests.test_practice
```

Open the generated HTML locally, switch exercises and try a correct reply, an unknown field value and a wrong type. Compare with `guide.py practice` using the same input. With JavaScript turned off, the prompts, references, observations and commands should still be readable.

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

## Check an archive without installing it

Run from a trusted checkout of this repository. Give the reader one package you built or downloaded. Replace the example path with a local filename.

```sh
python3 guide.py artifact types /tmp/fjell-types-5.0.1.tgz --npm-integrity
python3 guide.py artifact python-types /tmp/fjell_types-0.1.0a1.tar.gz
python3 guide.py artifact python-types /tmp/fjell_types-0.1.0a1-py3-none-any.whl
python3 guide.py artifact rust-types /tmp/fjell-types-0.1.0-alpha.1.crate
```

The command compares the name and version in the package with the selected catalog entry. It reads all six documents from their expected locations, including the Python module's `guides` folder in a wheel. It never installs a package, extracts an archive to disk, executes package code or contacts a registry. It prints a JSON result including the archive SHA-256 and exits unsuccessfully on a discrepancy. Use `--version` to select an earlier documented version. An old release may predate the six files.

- For a local build, omit `--npm-integrity`. A pass establishes that this package carries the expected guide texts. Review any contributor notes appended to `AGENTS.md` separately.
- For a published npm package, add `--npm-integrity`. This also compares the complete archive with the catalog's verified SHA-512 value. Do this before using a package as release evidence. A successful guide comparison alone says nothing about the rest of the code.
- For a Python preview, inspect both build outputs and then check the installed module. A working local build does not establish availability on PyPI.
- Rust previews use Git revisions. The logging, schema and types projects also support local `.crate` inspection. Projects depending on unpublished Git packages can only supply a packaging list until their dependencies have registry versions. Keep the original pins, inspect `cargo package --list --locked` and run `python3 guide.py check rust-core /path/to/rust-core` with the appropriate project. Compile the real consumer with its chosen features. Do not change dependencies to make a packaging check pass.

The reader is intended for ordinary Fjell packages. Limits include 32 MiB of input, 64 MiB of decompressed tar data, 8,192 entries and 256 KiB per checked file. When a package exceeds these limits, inspect the build outputs separately. An unreadable file is never a successful verification.

## Import an independently versioned guide

Use `editorial/releases.json` when a repository ships a new contract and API at a different revision. Record the exact contract, source revision, declaration paths and lines, reference test and the six source file hashes. Verify each source path at the cited commit. For a GitHub checkout, verify its archive and successful workflow. For an npm package, check the tag, registry integrity and tarball against the installed files.

The builder retains previous documents under `earlier/<component>/<version>` with their own evidence. Compare every retained file against the previous release. Check source revision discovery for both versions and reject a mismatched revision. `hashes` identifies the portable reference. `sourceHashes` identifies the separately published local files.
