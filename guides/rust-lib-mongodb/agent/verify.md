# Verify fjell-lib-mongodb 0.1.0

## Reproduce from source

[Baseline 0.1.0 at b254b20370e0](https://github.com/fjellgrunn/rust-lib-mongodb/tree/b254b20370e0614f7366bd2e2b98f822489117bc) · [Evidence file](https://github.com/fjellgrunn/rust-lib-mongodb/blob/b254b20370e0614f7366bd2e2b98f822489117bc/tests/store.rs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use Rust 1.89+ and the checked lockfile. Inspect feature flags and ignored cases. Test optional drivers independently. Set FJELL_MONGO_URL only for a disposable loopback MongoDB server. Tests create and remove test data.

```sh
cargo test --locked --test store
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Use a disposable database. Capture one document in two clients, then race different replacements against the same observed content.
2. **Observe success.** One replacement wins and readback agrees with that result. List children under a second parent and verify no overlap.
3. **Break one assumption.** Submit the stale delete from the losing client. It must not delete the winner. Exercise a malformed stored identity in a separate isolated fixture.
4. **Check the boundary.** Document-level atomicity does not freeze a multi-page export. Measure access paths and choose an appropriate snapshot outside the adapter.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Report driver and server versions, matched counts and a post-race read. Never publish a connection string.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
