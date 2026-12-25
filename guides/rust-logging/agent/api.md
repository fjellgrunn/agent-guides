# Source map · fjell-logging 0.1.0-alpha.1

Check `fjell-logging` in Cargo.lock. The default crate name in source is `fjell_logging`. Check for a local dependency rename in Cargo.toml.

## Start here

- [`Operation`](https://github.com/fjellgrunn/rust-logging/blob/d1687c7cae0b01e9143d5eb0c73eff31b743f9d8/src/lib.rs#L5) · declaration
- [`Outcome`](https://github.com/fjellgrunn/rust-logging/blob/d1687c7cae0b01e9143d5eb0c73eff31b743f9d8/src/lib.rs#L24) · declaration
- [`emit`](https://github.com/fjellgrunn/rust-logging/blob/d1687c7cae0b01e9143d5eb0c73eff31b743f9d8/src/lib.rs#L45) · declaration

Pass only the typed operation and outcome labels. Capture the host logger in the test harness and inspect the final rendered event. Keep the application's error context separate.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`log_only_the_two_labels`](https://github.com/fjellgrunn/rust-logging/blob/d1687c7cae0b01e9143d5eb0c73eff31b743f9d8/tests/contract.rs#L18)

The [reference file](https://github.com/fjellgrunn/rust-logging/blob/d1687c7cae0b01e9143d5eb0c73eff31b743f9d8/tests/contract.rs) comes from `d1687c7cae0b01e9143d5eb0c73eff31b743f9d8`. Its SHA-256 is `15a2ad14920171808fbf0b154aa58fa8b9f7e8e504144c409abfa9da27a3e5ce`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Search the serialized events for the synthetic value, nested exception text and a raw key. All three must be absent, including on the failure path.

[Run the source checks](verify.md) · [Plan an integration](use.md)
