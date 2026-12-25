# Source map · fjell-registry 0.1.0-alpha.1

Check `fjell-registry` in Cargo.lock. The default crate name in source is `fjell_registry`. Check for a local dependency rename in Cargo.toml.

## Start here

- [`Registry`](https://github.com/fjellgrunn/rust-registry/blob/a64de8951554f4fc14690a2f9b87557ae84cc225/src/lib.rs#L9) · declaration

Register the coordinate and reader with an explicit scope lifetime. Bring the Reader trait into scope for dispatch. Verify that the selected implementation cannot substitute another parent's Item.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`dispatch_and_reject_mismatches`](https://github.com/fjellgrunn/rust-registry/blob/a64de8951554f4fc14690a2f9b87557ae84cc225/tests/contract.rs#L14)

The [reference file](https://github.com/fjellgrunn/rust-registry/blob/a64de8951554f4fc14690a2f9b87557ae84cc225/tests/contract.rs) comes from `a64de8951554f4fc14690a2f9b87557ae84cc225`. Its SHA-256 is `df9f514a16985a95068bb39f970e6919129e18d38283a93f7cd6e82619ef5db9`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Try to register the same coordinate twice or dispatch a missing coordinate. Require an explicit failure and verify that the original choice still works.

[Run the source checks](verify.md) · [Plan an integration](use.md)
