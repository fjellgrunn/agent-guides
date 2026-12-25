# Verify fjell-registry 0.1.0a1

## Reproduce from source

[Baseline 0.1.0a1 at cae8657bd393](https://github.com/fjellgrunn/python-registry/tree/cae8657bd393d78ae7a17c924be76a0054dab63a) · [Evidence file](https://github.com/fjellgrunn/python-registry/blob/cae8657bd393d78ae7a17c924be76a0054dab63a/tests/test_contract.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Start in a fresh Python 3.11+ virtual environment with Git available. Read skipped-test reasons. A skipped service case gives no backend result.

```sh
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q tests/test_contract.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Wire two readers to distinct coordinates in a fresh registry. Ask for an entry under the supported parent and trace which reader answers.
2. **Observe success.** The selected reader handles the valid coordinate once. The unrelated reader receives no calls.
3. **Break one assumption.** Try to register the same coordinate twice or dispatch a missing coordinate. Require an explicit failure and verify that the original choice still works.
4. **Check the boundary.** A registry selects an implementation. It has no basis for granting account access or deciding the caller's identity.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Include the registration keys, the duplicate or missing result and the two reader counts.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
