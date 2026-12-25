# Source map · fjell-lib-duckdb 0.1.0

Check `fjell-lib-duckdb` in Cargo.lock. The default crate name in source is `fjell_lib_duckdb`. Check for a local dependency rename in Cargo.toml.

## Start here

- [`DuckArchive`](https://github.com/fjellgrunn/rust-lib-duckdb/blob/25626dd6c0647f65b3511b30447deadc88f29a8a/src/lib.rs#L16) · declaration
- [`Edition`](https://github.com/fjellgrunn/rust-lib-duckdb/blob/25626dd6c0647f65b3511b30447deadc88f29a8a/src/lib.rs#L79) · declaration

Initialize the archive over a private connection and hold each Edition within the archive lifetime. Check the native DuckDB version used to link the test and verify the edition after reopen.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`capture_and_reopen`](https://github.com/fjellgrunn/rust-lib-duckdb/blob/25626dd6c0647f65b3511b30447deadc88f29a8a/tests/archive.rs#L23)
- [`closed_editions_and_empty_sets`](https://github.com/fjellgrunn/rust-lib-duckdb/blob/25626dd6c0647f65b3511b30447deadc88f29a8a/tests/archive.rs#L82)
- [`partial_failure_rolls_back_the_header_and_items`](https://github.com/fjellgrunn/rust-lib-duckdb/blob/25626dd6c0647f65b3511b30447deadc88f29a8a/tests/archive.rs#L97)
- [`safe_totals`](https://github.com/fjellgrunn/rust-lib-duckdb/blob/25626dd6c0647f65b3511b30447deadc88f29a8a/tests/archive.rs#L115)
- [`detect_damage`](https://github.com/fjellgrunn/rust-lib-duckdb/blob/25626dd6c0647f65b3511b30447deadc88f29a8a/tests/archive.rs#L138)
- [`one_winner_for_concurrent_captures`](https://github.com/fjellgrunn/rust-lib-duckdb/blob/25626dd6c0647f65b3511b30447deadc88f29a8a/tests/archive.rs#L160)

The [reference file](https://github.com/fjellgrunn/rust-lib-duckdb/blob/25626dd6c0647f65b3511b30447deadc88f29a8a/tests/archive.rs) comes from `25626dd6c0647f65b3511b30447deadc88f29a8a`. Its SHA-256 is `afb52a7a767718846e9367b6c42cc90c9b32b4e5df91e0d704712624bbe642cb`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Ask for a nonexistent edition and for an existing empty edition. Distinguish absence from an empty answer. Refuse to overwrite a closed edition.

[Run the source checks](verify.md) · [Plan an integration](use.md)
