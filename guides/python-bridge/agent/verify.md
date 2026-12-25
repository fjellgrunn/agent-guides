# Verify fjell-bridge 0.1.0

## Reproduce from source

[Baseline 0.1.0 at 0b0e79fc2bc6](https://github.com/fjellgrunn/python-bridge/tree/0b0e79fc2bc63b601f37b83d823db4eeec9e630d) · [Evidence file](https://github.com/fjellgrunn/python-bridge/blob/0b0e79fc2bc63b601f37b83d823db4eeec9e630d/tests/test_bridge.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Start in a fresh Python 3.11+ virtual environment with Git available. Read skipped-test reasons. A skipped service case gives no backend result.

```sh
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q tests/test_bridge.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Plan against a closed source snapshot and an isolated destination. Apply a bounded step, retain its receipt and resume in a second process.
2. **Observe success.** A new record appears once. A matching existing record is preserved. Verification shows the same complete identities and content.
3. **Break one assumption.** Place a different amount at one destination address, then try a rollback after an independent edit. Stop at a conflict and preserve the outside edit.
4. **Check the boundary.** A receipt records checked progress. It cannot supply a cross-store transaction, freeze concurrent writers or authorize source deletion.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Report planned, kept, written and conflicting counts, receipt verification and which records a rollback is still allowed to change.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
