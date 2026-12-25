# Source map · fjell-client-api 0.1.0-alpha.1

Check `fjell-client-api` in Cargo.lock. The default crate name in source is `fjell_client_api`. Check for a local dependency rename in Cargo.toml.

## Start here

- [`Client`](https://github.com/fjellgrunn/rust-client-api/blob/e580172809e3701b54402ae8a73379f7b63ae33b/src/lib.rs#L9) · declaration

Inject a recording send closure. Use the Reader trait to exercise decoding. Match Ok(None) separately from a failing transport or a mismatched key and test that distinction at the service edge.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`success_and_path_validation`](https://github.com/fjellgrunn/rust-client-api/blob/e580172809e3701b54402ae8a73379f7b63ae33b/tests/contract.rs#L17)
- [`mismatch_and_errors`](https://github.com/fjellgrunn/rust-client-api/blob/e580172809e3701b54402ae8a73379f7b63ae33b/tests/contract.rs#L34)

The [reference file](https://github.com/fjellgrunn/rust-client-api/blob/e580172809e3701b54402ae8a73379f7b63ae33b/tests/contract.rs) comes from `e580172809e3701b54402ae8a73379f7b63ae33b`. Its SHA-256 is `cd47e3c5c35820e2ed41fb82516151d8546407651c1a4d2bf0ba841ec4aaf328`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Make the response carry the key of a different account. Require rejection at the client boundary before state or cache changes.

[Run the source checks](verify.md) · [Plan an integration](use.md)
