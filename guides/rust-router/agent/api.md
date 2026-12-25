# Source map · fjell-router 0.1.0-alpha.1

Check `fjell-router` in Cargo.lock. The default crate name in source is `fjell_router`. Check for a local dependency rename in Cargo.toml.

## Start here

- [`Endpoint`](https://github.com/fjellgrunn/rust-router/blob/6f4b3e274ac1b4edabcd86568efbf7112e12c906/src/lib.rs#L12) · declaration

Configure a reader and request-specific policy. Exercise get with a denied parent and an allowed record with a hidden reference. Confirm the policy runs before the denied lookup.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`before_lookup_and_absence`](https://github.com/fjellgrunn/rust-router/blob/6f4b3e274ac1b4edabcd86568efbf7112e12c906/tests/contract.rs#L31)
- [`projections_and_independent_reference_grants`](https://github.com/fjellgrunn/rust-router/blob/6f4b3e274ac1b4edabcd86568efbf7112e12c906/tests/contract.rs#L45)
- [`bad_projection_or_reader`](https://github.com/fjellgrunn/rust-router/blob/6f4b3e274ac1b4edabcd86568efbf7112e12c906/tests/contract.rs#L76)

The [reference file](https://github.com/fjellgrunn/rust-router/blob/6f4b3e274ac1b4edabcd86568efbf7112e12c906/tests/contract.rs) comes from `6f4b3e274ac1b4edabcd86568efbf7112e12c906`. Its SHA-256 is `0c30087430bb2e8e8aab0a29f83c41dbe5bf81b44b35539d5df6d8483b9f7a36`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Send a body naming B/0 to the route for A/0. Observe a rejection and zero calls to the writer. Repeat without permission.

[Run the source checks](verify.md) · [Plan an integration](use.md)
