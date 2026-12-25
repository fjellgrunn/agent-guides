# Source map · fjell-logging 0.1.0a1

Inspect `fjell_logging`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`Operation`](https://github.com/fjellgrunn/python-logging/blob/e883770bd29160a8bf5370c15a8b6988415ddb27/src/fjell_logging/__init__.py#L9) · declaration
- [`Outcome`](https://github.com/fjellgrunn/python-logging/blob/e883770bd29160a8bf5370c15a8b6988415ddb27/src/fjell_logging/__init__.py#L17) · declaration
- [`emit`](https://github.com/fjellgrunn/python-logging/blob/e883770bd29160a8bf5370c15a8b6988415ddb27/src/fjell_logging/__init__.py#L26) · declaration

Capture the fjell.operations logger with a test handler and submit the supported enum values. Keep exception formatting at the host boundary so raw exception text cannot enter a label.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_labels`](https://github.com/fjellgrunn/python-logging/blob/e883770bd29160a8bf5370c15a8b6988415ddb27/tests/test_contract.py#L8)
- [`test_no_raw_text`](https://github.com/fjellgrunn/python-logging/blob/e883770bd29160a8bf5370c15a8b6988415ddb27/tests/test_contract.py#L22)

The [reference file](https://github.com/fjellgrunn/python-logging/blob/e883770bd29160a8bf5370c15a8b6988415ddb27/tests/test_contract.py) comes from `e883770bd29160a8bf5370c15a8b6988415ddb27`. Its SHA-256 is `7c5222c396e6f82bd3187144f919565d2fb2fb461f97b86354834767c1d36f67`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Search the serialized events for the synthetic value, nested exception text and a raw key. All three must be absent, including on the failure path.

[Run the source checks](verify.md) · [Plan an integration](use.md)
