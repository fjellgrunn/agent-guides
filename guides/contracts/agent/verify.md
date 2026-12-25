# Verify @fjell/contracts 0.1.0

## Reproduce from source

[Baseline 0.1.0 at d64bb757c7ed](https://github.com/fjellgrunn/contracts/tree/d64bb757c7edc165b1723b173d36f56ebae78b88) · [Evidence file](https://github.com/fjellgrunn/contracts/blob/d64bb757c7edc165b1723b173d36f56ebae78b88/tests/contracts.test.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use a clean source checkout with Node.js 22.14+ or 24. Review the scripts and lockfile first.

```sh
npm ci
npm test
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Extract facts from one approved fixture. Compare the identifiers and amounts returned by an independent query with the reference answers.
2. **Observe success.** Amounts, membership and ownership agree for the same scope and observation time, including the zero identifier.
3. **Break one assumption.** Deliberately join to the current owner rather than the owner at the event. Keep the grand total constant and demonstrate a failed comparison.
4. **Check the boundary.** Agreement on a selected set of facts only covers those facts. Add a separate question for each decision that could harm a user.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Return one matching answer, one counterexample with an equal total and the first differing fact.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
