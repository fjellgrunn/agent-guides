# Verify fjell-router 0.1.0a1

## Reproduce from source

[Baseline 0.1.0a1 at 7b978cc3b260](https://github.com/fjellgrunn/python-router/tree/7b978cc3b2605e10f9aa390e633394d8adbc7471) · [Evidence file](https://github.com/fjellgrunn/python-router/blob/7b978cc3b2605e10f9aa390e633394d8adbc7471/tests/test_contract.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Start in a fresh Python 3.11+ virtual environment with Git available. Read skipped-test reasons. A skipped service case gives no backend result.

```sh
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q tests/test_contract.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Read the principal from a trusted request context. Resolve the path and compare any body identity with it before dispatch.
2. **Observe success.** The allowed route for A/0 reaches the correct operation and returns only the fields permitted by the response contract.
3. **Break one assumption.** Send a body naming B/0 to the route for A/0. Observe a rejection and zero calls to the writer. Repeat without permission.
4. **Check the boundary.** Business policy belongs to the service. Installing routing or request-parsing middleware alone cannot enforce containment or projection.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Record the handler test, its response shape and call counts, including the denied path.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
