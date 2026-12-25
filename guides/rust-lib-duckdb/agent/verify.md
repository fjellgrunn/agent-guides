# Verify fjell-lib-duckdb 0.1.0

## Reproduce from source

[Baseline 0.1.0 at 25626dd6c064](https://github.com/fjellgrunn/rust-lib-duckdb/tree/25626dd6c0647f65b3511b30447deadc88f29a8a) · [Evidence file](https://github.com/fjellgrunn/rust-lib-duckdb/blob/25626dd6c0647f65b3511b30447deadc88f29a8a/tests/archive.rs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use Rust 1.89+ and the checked lockfile. Inspect feature flags and ignored cases. Test optional drivers independently. Check the native DuckDB dependency. Use only a private database or an in-memory connection.

```sh
cargo test --locked --test archive
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Capture two named editions that differ by one amount. Reopen the database, query the earlier edition again and compare grouped totals.
2. **Observe success.** The first total stays fixed. The second reflects the change. Only child entries of the chosen kind, account and currency contribute.
3. **Break one assumption.** Ask for a nonexistent edition and for an existing empty edition. Distinguish absence from an empty answer. Refuse to overwrite a closed edition.
4. **Check the boundary.** Supply a consistent authorized input snapshot. A query engine cannot reconstruct the authorization or observation boundary that produced it.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Report edition labels, included record counts, currency and the amounts on both sides of reopen.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
