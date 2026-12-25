# Source map · fjell-bridge 0.1.0

Inspect `fjell_bridge`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`plan`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/src/fjell_bridge/__init__.py#L69) · declaration
- [`advance`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/src/fjell_bridge/__init__.py#L197) · declaration
- [`verify`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/src/fjell_bridge/__init__.py#L222) · declaration
- [`rollback`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/src/fjell_bridge/__init__.py#L213) · declaration
- [`pack`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/src/fjell_bridge/__init__.py#L237) · declaration
- [`unpack`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/src/fjell_bridge/__init__.py#L256) · declaration

Use the supplied memory fixture before adapting a store. Interrupt between two advances, serialize the receipt, reopen it and check the complete target before compensation.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_document`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/tests/test_bridge.py#L23)
- [`test_resume_rollback`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/tests/test_bridge.py#L38)
- [`test_safety`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/tests/test_bridge.py#L69)
- [`test_sqlite_reopen_and_rollback`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/tests/test_bridge.py#L103)
- [`test_file_generation`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/tests/test_bridge.py#L119)
- [`test_cycle`](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/tests/test_bridge.py#L131)

The [reference file](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/tests/test_bridge.py) comes from `0b0e79fc2bc63b601f37b83d823db4eeec9e630d`. Its SHA-256 is `d077b9877ccea2b8b1374af37c5ffd4d58b04c6ba75871c7f29f7e1c672e991c`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Place a different amount at one destination address, then try a rollback after an independent edit. Stop at a conflict and preserve the outside edit.

[Run the source checks](verify.md) · [Plan an integration](use.md)
