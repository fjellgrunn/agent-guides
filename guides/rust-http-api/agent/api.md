# Source map · fjell-http-api 0.1.0-alpha.1

Check `fjell-http-api` in Cargo.lock. The default crate name in source is `fjell_http_api`. Check for a local dependency rename in Cargo.toml.

## Start here

- [`IdType`](https://github.com/fjellgrunn/rust-http-api/blob/498540b438e82639729866843aef83e8643cbca2/src/lib.rs#L6) · declaration
- [`Segment`](https://github.com/fjellgrunn/rust-http-api/blob/498540b438e82639729866843aef83e8643cbca2/src/lib.rs#L11) · declaration
- [`Route`](https://github.com/fjellgrunn/rust-http-api/blob/498540b438e82639729866843aef83e8643cbca2/src/lib.rs#L49) · declaration
- [`Response`](https://github.com/fjellgrunn/rust-http-api/blob/498540b438e82639729866843aef83e8643cbca2/src/lib.rs#L94) · declaration

Set an IdType on each segment and build the route from root to leaf. Exercise path and parse in both directions. Reject a noncanonical encoding before choosing a storage record.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`paths_are_root_first_and_typed`](https://github.com/fjellgrunn/rust-http-api/blob/498540b438e82639729866843aef83e8643cbca2/tests/contract.rs#L15)
- [`private_responses_and_bad_coordinates`](https://github.com/fjellgrunn/rust-http-api/blob/498540b438e82639729866843aef83e8643cbca2/tests/contract.rs#L36)

The [reference file](https://github.com/fjellgrunn/rust-http-api/blob/498540b438e82639729866843aef83e8643cbca2/tests/contract.rs) comes from `498540b438e82639729866843aef83e8643cbca2`. Its SHA-256 is `99dfd23650787e37337fe9404d04aa22857459dac767f6b476043f2fcb47063d`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Return a server failure or interrupt the request. The client must not cache a missing entry or treat this as an empty success.

[Run the source checks](verify.md) · [Plan an integration](use.md)
