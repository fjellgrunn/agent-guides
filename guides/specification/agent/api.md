# Source map · specification

Follow the source paths in the checked revision and the setup instructions for this project.

## Start here

- [`domain.schema.json`](https://github.com/fjellgrunn/specification/blob/4931cc1cf4cb42e805f864cba996c14c080fec74/domain.schema.json) · file
- [`check.py`](https://github.com/fjellgrunn/specification/blob/4931cc1cf4cb42e805f864cba996c14c080fec74/check.py) · file

Read the schema beside the valid and rejected examples. Use the repository checker to distinguish structural acceptance from agreement on the query results.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [Open `check.py`](https://github.com/fjellgrunn/specification/blob/4931cc1cf4cb42e805f864cba996c14c080fec74/check.py)

The [reference file](https://github.com/fjellgrunn/specification/blob/4931cc1cf4cb42e805f864cba996c14c080fec74/check.py) comes from `4931cc1cf4cb42e805f864cba996c14c080fec74`. Its SHA-256 is `a8675477b0bb90c07f41ecad262726ea8a5352f46214647f08a86e219de2600e`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Change the declared identifier type or use an unknown view name. The consuming implementation must detect the disagreement.

[Run the source checks](verify.md) · [Plan an integration](use.md)
