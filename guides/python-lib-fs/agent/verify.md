# Verify fjell-lib-fs 0.1.0a1

## Reproduce from source

[Baseline 0.1.0a1 at 0fe32363c9d3](https://github.com/fjellgrunn/python-lib-fs/tree/0fe32363c9d360e31f6ad09454b572d5aa213c83) · [Evidence file](https://github.com/fjellgrunn/python-lib-fs/blob/0fe32363c9d360e31f6ad09454b572d5aa213c83/tests/test_contract.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Start in a fresh Python 3.11+ virtual environment with Git available. Read skipped-test reasons. A skipped service case gives no backend result.

```sh
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q tests/test_contract.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Create two entries numbered 0 under different owners in a fresh temporary directory. Reopen the store and verify both contents.
2. **Observe success.** The two locations remain distinct after reopen and A's original value is readable.
3. **Break one assumption.** Race two creates for the same address with different amounts. Require a single winner and an unchanged winner on a subsequent duplicate.
4. **Check the boundary.** Test on the filesystem and process model you intend to use. Cross-process locking, crash recovery and network mounts require separate evidence.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Report a directory-relative layout, the two results and the read after reopening. Discard only the test directory.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
