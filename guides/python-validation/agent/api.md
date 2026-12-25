# Source map · fjell-validation 0.1.0a1

Inspect `fjell_validation`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`validate_coordinate`](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/src/fjell_validation/__init__.py#L8) · declaration
- [`validate_result`](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/src/fjell_validation/__init__.py#L13) · declaration
- [`same_identity`](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/src/fjell_validation/__init__.py#L17) · declaration
- [`validate_snapshot`](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/src/fjell_validation/__init__.py#L27) · declaration

Validate the result against the requested key. Before a closed export, validate the whole snapshot as well. Test a missing owner and an independent reference cycle separately.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_complete_and_cyclic`](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/tests/test_contract.py#L18)
- [`test_incomplete`](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/tests/test_contract.py#L34)
- [`test_owner_and_coordinate`](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/tests/test_contract.py#L39)
- [`test_page_boundaries`](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/tests/test_contract.py#L54)

The [reference file](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/tests/test_contract.py) comes from `f35f435b939695f5b3b4d2dd4ee6f919e76302f2`. Its SHA-256 is `a9d908e501818c3591ac86926496c679398c408a8b6993a79863309fdce563d3`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Reverse the two locations while retaining all values. Check that the reader call count stays zero for the rejected input.

[Run the source checks](verify.md) · [Plan an integration](use.md)
