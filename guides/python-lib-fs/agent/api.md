# Source map · fjell-lib-fs 0.1.0a1

Inspect `fjell_lib_fs`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`FileStore`](https://github.com/fjellgrunn/python-lib-fs/blob/0fe32363c9d360e31f6ad09454b572d5aa213c83/src/fjell_lib_fs/__init__.py#L15) · declaration
- [`save_snapshot`](https://github.com/fjellgrunn/python-lib-fs/blob/0fe32363c9d360e31f6ad09454b572d5aa213c83/src/fjell_lib_fs/__init__.py#L62) · declaration

Resolve a path using the store and a synthetic key, then reopen in another instance. A complete snapshot export and a conditional single-record change have different failure cases. Test both if the application uses both.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_reopen_retry_and_stale_writes`](https://github.com/fjellgrunn/python-lib-fs/blob/0fe32363c9d360e31f6ad09454b572d5aa213c83/tests/test_contract.py#L14)
- [`test_stale_file_and_readback`](https://github.com/fjellgrunn/python-lib-fs/blob/0fe32363c9d360e31f6ad09454b572d5aa213c83/tests/test_contract.py#L40)
- [`test_only_one_concurrent_file_writer`](https://github.com/fjellgrunn/python-lib-fs/blob/0fe32363c9d360e31f6ad09454b572d5aa213c83/tests/test_contract.py#L53)

The [reference file](https://github.com/fjellgrunn/python-lib-fs/blob/0fe32363c9d360e31f6ad09454b572d5aa213c83/tests/test_contract.py) comes from `0fe32363c9d360e31f6ad09454b572d5aa213c83`. Its SHA-256 is `e87b940f51ca7e9d3bcae8e37f2e7a3c961e52885c383ed3ac94fafaa25bca2e`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Race two creates for the same address with different amounts. Require a single winner and an unchanged winner on a subsequent duplicate.

[Run the source checks](verify.md) · [Plan an integration](use.md)
