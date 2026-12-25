# Source map · fjell-router 0.1.0a1

Inspect `fjell_router`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`Endpoint`](https://github.com/fjellgrunn/python-router/blob/7b978cc3b2605e10f9aa390e633394d8adbc7471/src/fjell_router/__init__.py#L12) · declaration

Exercise Endpoint.get with a counting reader. Test access before lookup and check the projection of an allowed result. Independently deny a related record.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_check_before_read`](https://github.com/fjellgrunn/python-router/blob/7b978cc3b2605e10f9aa390e633394d8adbc7471/tests/test_contract.py#L39)
- [`test_projection`](https://github.com/fjellgrunn/python-router/blob/7b978cc3b2605e10f9aa390e633394d8adbc7471/tests/test_contract.py#L51)
- [`test_invalid_projection`](https://github.com/fjellgrunn/python-router/blob/7b978cc3b2605e10f9aa390e633394d8adbc7471/tests/test_contract.py#L67)

The [reference file](https://github.com/fjellgrunn/python-router/blob/7b978cc3b2605e10f9aa390e633394d8adbc7471/tests/test_contract.py) comes from `7b978cc3b2605e10f9aa390e633394d8adbc7471`. Its SHA-256 is `42c40356b670761c406723da0f89bbedd2fe00a5c8de883210e36556208b0b8e`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Send a body naming B/0 to the route for A/0. Observe a rejection and zero calls to the writer. Repeat without permission.

[Run the source checks](verify.md) · [Plan an integration](use.md)
