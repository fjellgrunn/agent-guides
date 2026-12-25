# Source map · fjell-contracts 0.1.0

Inspect `fjell_contracts`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`facts`](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/src/fjell_contracts/__init__.py#L163) · declaration
- [`verify`](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/src/fjell_contracts/__init__.py#L190) · declaration
- [`audit`](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/src/fjell_contracts/__init__.py#L210) · declaration
- [`compare`](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/src/fjell_contracts/__init__.py#L214) · declaration

Use the fixture and a parameterized SQL query as two sources of answers. Compare the complete result mapping, retaining explicit nulls, numeric types and array order.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_transfer`](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/tests/test_contracts.py#L25)
- [`test_historical_sql`](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/tests/test_contracts.py#L35)
- [`test_wrong_scorer`](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/tests/test_contracts.py#L84)
- [`test_answer_types`](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/tests/test_contracts.py#L92)
- [`test_atomic_rejection`](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/tests/test_contracts.py#L119)
- [`test_overflow`](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/tests/test_contracts.py#L126)

The [reference file](https://github.com/fjellgrunn/python-contracts/blob/1318a917e36d4bb5a64c1a18084a320f49326063/tests/test_contracts.py) comes from `1318a917e36d4bb5a64c1a18084a320f49326063`. Its SHA-256 is `bcbb97b70db5ae7c3f034ea9a5e200dd08f7f16133e2b67a0f0ad36b4ad4481a`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Deliberately join to the current owner rather than the owner at the event. Keep the grand total constant and demonstrate a failed comparison.

[Run the source checks](verify.md) · [Plan an integration](use.md)
