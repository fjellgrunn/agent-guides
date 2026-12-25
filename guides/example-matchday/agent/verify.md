# Verify example-matchday

## Reproduce from source

[Baseline 12bcbc6f7cb1](https://github.com/fjellgrunn/example-matchday/tree/12bcbc6f7cb111b7b8f50816b6966fbb22266a70) · [Evidence file](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/tests/test_desk.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use a new virtual environment. Some cases require isolated Redis and MongoDB. Count any skipped service tests.

```sh
python -m pip install -r requirements.txt
python -m pytest -q
python matchday.py --check
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Use the synthetic desk to publish the two example states. Read the earlier edition again after the later one exists.
2. **Observe success.** The corrected report shows the change and the old report is still reproducible.
3. **Break one assumption.** Try attributing the same event through the current registration. A credit check must fail even if the match total is identical.
4. **Check the boundary.** A live UI, expiring data and a closed report have separate freshness policies. A rerender is not proof of a committed edition.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Return the edition labels, per-owner credit and aggregate totals with the tests that compare them.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
