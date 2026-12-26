# Source map · fjell-sync 0.2.0

Check `fjell-sync` in Cargo.lock. The default crate name in source is `fjell_sync`. Check for a local dependency rename in Cargo.toml.

## Start here

- [`start`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/src/lib.rs#L76) · declaration
- [`checkout`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/src/lib.rs#L207) · declaration
- [`edit`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/src/lib.rs#L215) · declaration
- [`reconcile`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/src/lib.rs#L236) · declaration
- [`read1::Provider::new`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/src/read1.rs#L185) · declaration
- [`read1::Provider::accept`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/src/read1.rs#L219) · declaration
- [`read1::Provider::merge`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/src/read1.rs#L242) · declaration
- [`read1::Provider::read`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/src/read1.rs#L265) · declaration

Use the updated authority returned by reconciliation. Test a valid replay, reused ID with changed intent and an unauthorized attempt. Keep persistence outside the deterministic state transition. Bind each reader to one grant, use exact owner revisions and invalidate dependent claims when support changes.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`newer_count_with_same_value_withdraws_old_ids`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/tests/cut.rs#L24)
- [`exact_fixture_all_steps_counts_and_identities`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/tests/cut.rs#L52)
- [`all_1024_two_way_partitions_and_reordered_retries_converge`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/tests/cut.rs#L125)
- [`inconsistent_count_total_or_list_is_sticky_across_forwarding`](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/tests/cut.rs#L166)

The [reference file](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/tests/cut.rs) comes from `a44bfa702567fe746c7b7b89f079ba32b4ea63e7`. Its SHA-256 is `151e8e3bf3fe59380020393c74a29b01232f8d00f402a854e478bfbf151c34ff`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Revoke the grant before continuing a read or replaying an edit. Do not return protected metadata or apply a second change.

[Run the source checks](verify.md) · [Plan an integration](use.md)
