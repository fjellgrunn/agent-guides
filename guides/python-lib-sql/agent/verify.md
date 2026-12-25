# Verify fjell-lib-sql 0.1.0a1

## Reproduce from source

[Baseline 0.1.0a1 at f3514bd8d2ba](https://github.com/fjellgrunn/python-lib-sql/tree/f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3) · [Evidence file](https://github.com/fjellgrunn/python-lib-sql/blob/f3514bd8d2bae6df3c2cd7302bc0349d8c1404b3/tests/test_contract.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Start in a fresh Python 3.11+ virtual environment with Git available. Read skipped-test reasons. A skipped service case gives no backend result. The first check is local. A PostgreSQL claim requires a PostgreSQL run with the actual driver.

```sh
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q tests/test_contract.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Build an isolated SQL fixture containing entry 0 under A and B. Verify round trips. Change A inside a transaction and deliberately abort it.
2. **Observe success.** A read after rollback returns the two original amounts. A separate committed update affects only A.
3. **Break one assumption.** Insert the same complete identity twice. An explicit duplicate outcome must leave one row and preserve the original body.
4. **Check the boundary.** SQLite and PostgreSQL use different locking and driver behavior. Name the engine actually tested. Never infer a production schema migration from a demonstration.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Return the identity constraint, parameter bindings using synthetic inputs and a read from outside the transaction.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
