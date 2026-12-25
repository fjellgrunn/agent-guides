# Verify fjell-time 0.1.0

## Reproduce from source

[Baseline 0.1.0 at 5bf0231c92ef](https://github.com/fjellgrunn/rust-time/tree/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4) · [Evidence file](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/tests/ledger.rs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use Rust 1.89+ and the checked lockfile. Inspect feature flags and ignored cases. Test optional drivers independently.

```sh
cargo test --locked --test ledger
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Record a fact effective on Monday, then append a correction learned on Friday that also applies to Monday. Query Monday using two knowledge cutoffs.
2. **Observe success.** An earlier cutoff preserves the original belief. A later cutoff includes the correction without erasing the earlier observation.
3. **Break one assumption.** Choose a cutoff immediately before the correction was recorded. If the new value appears, the query has used future knowledge.
4. **Check the boundary.** Document the time zone, exact boundary convention and tie rule. A last-updated timestamp alone cannot reconstruct a prior belief.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Return the four instants and two answers, with a check immediately on each boundary.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
