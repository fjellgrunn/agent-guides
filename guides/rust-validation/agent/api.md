# Source map · fjell-validation 0.1.0-alpha.1

Check `fjell-validation` in Cargo.lock. The default crate name in source is `fjell_validation`. Check for a local dependency rename in Cargo.toml.

## Start here

- [`validate_coordinate`](https://github.com/fjellgrunn/rust-validation/blob/3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f/src/lib.rs#L7) · declaration
- [`validate_result`](https://github.com/fjellgrunn/rust-validation/blob/3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f/src/lib.rs#L15) · declaration
- [`validate_snapshot`](https://github.com/fjellgrunn/rust-validation/blob/3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f/src/lib.rs#L32) · declaration
- [`same_identity`](https://github.com/fjellgrunn/rust-validation/blob/3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f/src/lib.rs#L18) · declaration

Validate shape and scope at the edge. Use same_identity for a conditional edit and validate_snapshot for an export with complete parent records. Pass errors back rather than dropping a failed row.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`closed_snapshots`](https://github.com/fjellgrunn/rust-validation/blob/3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f/tests/contract.rs#L8)
- [`scope_and_identity`](https://github.com/fjellgrunn/rust-validation/blob/3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f/tests/contract.rs#L22)
- [`page_bounds`](https://github.com/fjellgrunn/rust-validation/blob/3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f/tests/contract.rs#L39)

The [reference file](https://github.com/fjellgrunn/rust-validation/blob/3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f/tests/contract.rs) comes from `3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f`. Its SHA-256 is `9f0b37a022c28b756f4f8f914b403ac7cd9f3cb286c03dde02e77bf744c1acc7`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Reverse the two locations while retaining all values. Check that the reader call count stays zero for the rejected input.

[Run the source checks](verify.md) · [Plan an integration](use.md)
