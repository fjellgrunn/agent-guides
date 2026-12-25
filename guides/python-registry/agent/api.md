# Source map · fjell-registry 0.1.0a1

Inspect `fjell_registry`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`Registry`](https://github.com/fjellgrunn/python-registry/blob/cae8657bd393d78ae7a17c924be76a0054dab63a/src/fjell_registry/__init__.py#L8) · declaration

Register a reader for one coordinate and return a mismatched Item from a test double. Verify the wrong owner is rejected and a missing result has its own outcome.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_dispatch`](https://github.com/fjellgrunn/python-registry/blob/cae8657bd393d78ae7a17c924be76a0054dab63a/tests/test_contract.py#L23)
- [`test_bad_coordinate_and_owner`](https://github.com/fjellgrunn/python-registry/blob/cae8657bd393d78ae7a17c924be76a0054dab63a/tests/test_contract.py#L39)

The [reference file](https://github.com/fjellgrunn/python-registry/blob/cae8657bd393d78ae7a17c924be76a0054dab63a/tests/test_contract.py) comes from `cae8657bd393d78ae7a17c924be76a0054dab63a`. Its SHA-256 is `8f182751c736f16f144daa88986adff1b3321aa4ec1384dff4f95dbc9da92de8`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Try to register the same coordinate twice or dispatch a missing coordinate. Require an explicit failure and verify that the original choice still works.

[Run the source checks](verify.md) · [Plan an integration](use.md)
