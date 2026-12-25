# Source map · fjell-lib-mongodb 0.1.0

Check `fjell-lib-mongodb` in Cargo.lock. The default crate name in source is `fjell_lib_mongodb`. Check for a local dependency rename in Cargo.toml.

## Start here

- [`MongoStore`](https://github.com/fjellgrunn/rust-lib-mongodb/blob/b254b20370e0614f7366bd2e2b98f822489117bc/src/lib.rs#L51) · declaration

Initialize a disposable collection first. Import the matching store and collection traits. Use two independent writers and observe which guarded replacement commits before reading the ordered children.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`store_contract`](https://github.com/fjellgrunn/rust-lib-mongodb/blob/b254b20370e0614f7366bd2e2b98f822489117bc/tests/store.rs#L51)
- [`concurrent_create_and_compare`](https://github.com/fjellgrunn/rust-lib-mongodb/blob/b254b20370e0614f7366bd2e2b98f822489117bc/tests/store.rs#L87)
- [`indexed_direct_children`](https://github.com/fjellgrunn/rust-lib-mongodb/blob/b254b20370e0614f7366bd2e2b98f822489117bc/tests/store.rs#L126)
- [`reject_misplaced_or_damaged_records`](https://github.com/fjellgrunn/rust-lib-mongodb/blob/b254b20370e0614f7366bd2e2b98f822489117bc/tests/store.rs#L174)
- [`integers_and_unrelated_unique_index`](https://github.com/fjellgrunn/rust-lib-mongodb/blob/b254b20370e0614f7366bd2e2b98f822489117bc/tests/store.rs#L204)

The [reference file](https://github.com/fjellgrunn/rust-lib-mongodb/blob/b254b20370e0614f7366bd2e2b98f822489117bc/tests/store.rs) comes from `b254b20370e0614f7366bd2e2b98f822489117bc`. Its SHA-256 is `fe99e16938d8d71c3c04643682c8c28aa9ab0a039a8a189641e6d2c768478b75`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Submit the stale delete from the losing client. It must not delete the winner. Exercise a malformed stored identity in a separate isolated fixture.

[Run the source checks](verify.md) · [Plan an integration](use.md)
