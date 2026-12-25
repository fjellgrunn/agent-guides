# Verify fjell-http-api 0.1.0-alpha.1

## Reproduce from source

[Baseline 0.1.0-alpha.1 at 498540b438e8](https://github.com/fjellgrunn/rust-http-api/tree/498540b438e82639729866843aef83e8643cbca2) · [Evidence file](https://github.com/fjellgrunn/rust-http-api/blob/498540b438e82639729866843aef83e8643cbca2/tests/contract.rs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use Rust 1.89+ and the checked lockfile. Inspect feature flags and ignored cases. Test optional drivers independently.

```sh
cargo test --locked --test contract
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Document one GET from encoded URL to typed key and back. Define the application response for a missing entry, permission denial and transport failure.
2. **Observe success.** A valid route reconstructs entry 0 under the intended account. A successful response has the agreed fields and content type.
3. **Break one assumption.** Return a server failure or interrupt the request. The client must not cache a missing entry or treat this as an empty success.
4. **Check the boundary.** Paths usually run from the root to the child. The key's location list starts at the closest parent. Test the reversal at one explicit boundary.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Give the synthetic route, reconstructed key and a table of observed statuses or typed errors.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
