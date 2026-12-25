# Verify fjell-logging 0.1.0a1

## Reproduce from source

[Baseline 0.1.0a1 at e883770bd291](https://github.com/fjellgrunn/python-logging/tree/e883770bd29160a8bf5370c15a8b6988415ddb27) · [Evidence file](https://github.com/fjellgrunn/python-logging/blob/e883770bd29160a8bf5370c15a8b6988415ddb27/tests/test_contract.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Start in a fresh Python 3.11+ virtual environment with Git available. Read skipped-test reasons. A skipped service case gives no backend result.

```sh
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q tests/test_contract.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Capture the final sink in a test. Emit one successful lookup and one rejected write. Use a conspicuous synthetic value in the request body.
2. **Observe success.** The sink distinguishes the two operations and their results using a small, stable vocabulary.
3. **Break one assumption.** Search the serialized events for the synthetic value, nested exception text and a raw key. All three must be absent, including on the failure path.
4. **Check the boundary.** Treat logging transport, sampling, retention and access policy as host decisions. Scrubbing only the happy path is insufficient.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Return the permitted field names and the assertions over captured bytes, with no production logs.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
