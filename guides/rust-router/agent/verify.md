# Verify fjell-router 0.1.0-alpha.1

## Reproduce from source

[Baseline 0.1.0-alpha.1 at 6f4b3e274ac1](https://github.com/fjellgrunn/rust-router/tree/6f4b3e274ac1b4edabcd86568efbf7112e12c906) · [Evidence file](https://github.com/fjellgrunn/rust-router/blob/6f4b3e274ac1b4edabcd86568efbf7112e12c906/tests/contract.rs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use Rust 1.89+ and the checked lockfile. Inspect feature flags and ignored cases. Test optional drivers independently.

```sh
cargo test --locked --test contract
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Read the principal from a trusted request context. Resolve the path and compare any body identity with it before dispatch.
2. **Observe success.** The allowed route for A/0 reaches the correct operation and returns only the fields permitted by the response contract.
3. **Break one assumption.** Send a body naming B/0 to the route for A/0. Observe a rejection and zero calls to the writer. Repeat without permission.
4. **Check the boundary.** Business policy belongs to the service. Installing routing or request-parsing middleware alone cannot enforce containment or projection.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Record the handler test, its response shape and call counts, including the denied path.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
