# Verify fjell-validation 0.1.0a1

## Reproduce from source

[Baseline 0.1.0a1 at f35f435b9396](https://github.com/fjellgrunn/python-validation/tree/f35f435b939695f5b3b4d2dd4ee6f919e76302f2) · [Evidence file](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/tests/test_contract.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Start in a fresh Python 3.11+ virtual environment with Git available. Read skipped-test reasons. A skipped service case gives no backend result.

```sh
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q tests/test_contract.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Add validation before the adapter is called. Include a child of a statement inside an account, with two different kinds of parent.
2. **Observe success.** A key whose nearest location is the statement and whose next location is the account reaches the reader once.
3. **Break one assumption.** Reverse the two locations while retaining all values. Check that the reader call count stays zero for the rejected input.
4. **Check the boundary.** A structurally valid key may still be outside the principal's scope. A separate authorization decision is required.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Return the malformed fixture, the rejection category and counts from the fake reader.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
