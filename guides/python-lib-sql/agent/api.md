# Source map · fjell-lib-sql 0.1.0a1

Inspect `fjell_lib_sql`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`SqlStore`](https://github.com/fjellgrunn/python-lib-sql/blob/f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3/src/fjell_lib_sql/__init__.py#L18) · declaration

Use a fresh SQLite connection for the first test. Check schema initialization and reopen after rollback. For PostgreSQL use the dedicated factory and repeat under the actual driver. Treat the JSON Item schema as a distinct mapping.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_crud_and_rollback`](https://github.com/fjellgrunn/python-lib-sql/blob/f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3/tests/test_contract.py#L44)
- [`test_paging_and_stored_identity`](https://github.com/fjellgrunn/python-lib-sql/blob/f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3/tests/test_contract.py#L54)
- [`test_two_connections_one_winner`](https://github.com/fjellgrunn/python-lib-sql/blob/f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3/tests/test_contract.py#L74)
- [`test_postgres`](https://github.com/fjellgrunn/python-lib-sql/blob/f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3/tests/test_contract.py#L117)
- [`test_sql_uses_original_representation_for_guard`](https://github.com/fjellgrunn/python-lib-sql/blob/f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3/tests/test_contract.py#L131)
- [`test_sql_numeric_reencoding_preserves_guards`](https://github.com/fjellgrunn/python-lib-sql/blob/f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3/tests/test_contract.py#L145)

The [reference file](https://github.com/fjellgrunn/python-lib-sql/blob/f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3/tests/test_contract.py) comes from `f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3`. Its SHA-256 is `e9792405b8d253744645fad657c493f73218bbce18eee56cac2b123eb98aa0ac`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Insert the same complete identity twice. An explicit duplicate outcome must leave one row and preserve the original body.

[Run the source checks](verify.md) · [Plan an integration](use.md)
