# Source map · fjell-time 0.1.0

Check `fjell-time` in Cargo.lock. The default crate name in source is `fjell_time`. Check for a local dependency rename in Cargo.toml.

## Start here

- [`history`](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/src/lib.rs#L100) · declaration
- [`append`](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/src/lib.rs#L138) · declaration
- [`as_of`](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/src/lib.rs#L170) · declaration
- [`snapshot_at`](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/src/lib.rs#L177) · declaration
- [`timeline`](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/src/lib.rs#L208) · declaration

Build the checked history before answering a time query. Exercise the instants on either side of a correction. Retain the event order and explicit knowledge cutoff when projecting a snapshot.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`beliefs`](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/tests/ledger.rs#L10)
- [`append_integrity`](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/tests/ledger.rs#L57)
- [`expiry`](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/tests/ledger.rs#L92)
- [`bounded_corrections_and_reversed_intervals`](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/tests/ledger.rs#L116)

The [reference file](https://github.com/fjellgrunn/rust-time/blob/5bf0231c92ef6163289b503f6c0c1421b7f4ccb4/tests/ledger.rs) comes from `5bf0231c92ef6163289b503f6c0c1421b7f4ccb4`. Its SHA-256 is `958dd8d7f9881423a9c3b77f78bfd530e2a01e92ad8fbfaea3bd9c6c214096dc`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Choose a cutoff immediately before the correction was recorded. If the new value appears, the query has used future knowledge.

[Run the source checks](verify.md) · [Plan an integration](use.md)
