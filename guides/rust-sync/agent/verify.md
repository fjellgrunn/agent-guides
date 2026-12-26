# Verify fjell-sync 0.2.0

## Reproduce from source

[Baseline 0.2.0 at a44bfa702567](https://github.com/fjellgrunn/rust-sync/tree/a44bfa702567fe746c7b7b89f079ba32b4ea63e7) · [Evidence file](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/tests/cut.rs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use Rust 1.89+ and the checked lockfile. Inspect feature flags and ignored cases. Test optional drivers independently.

```sh
cargo test --locked --all-targets
cargo run --locked --example read1 < fixtures/build-84.json
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Replay the seven synthetic Build 84 cuts. Also retry an identified offline edit.
2. **Observe success.** Linux r3 withdraws Linux 1 while retaining Mac 2. The count stays two. A repeated edit preserves the first accepted outcome.
3. **Break one assumption.** Revoke the grant before continuing a read or replaying an edit. Do not return protected metadata or apply a second change.
4. **Check the boundary.** The host authenticates each issuer, rechecks live permissions, persists receipts and restores trusted snapshots after restart.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Report revisions, confirmed counts, gaps, withdrawals and the number of committed effects. Use synthetic data.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
