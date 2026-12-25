# Verify fjell-studio 0.1.0

## Reproduce from source

[Baseline 0.1.0 at f63014d80ec7](https://github.com/fjellgrunn/studio/tree/f63014d80ec7710b0eb8dd8d91d8998fdd149dcc) · [Evidence file](https://github.com/fjellgrunn/studio/blob/f63014d80ec7710b0eb8dd8d91d8998fdd149dcc/tests/core.test.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use a clean source checkout with Node.js 22.14+ or 24. Review the scripts and lockfile first.

```sh
npm ci
npm test
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Load an included dataset, record a lookup and switch one representation or query rule at a time. Reproduce the changed answer in a test.
2. **Observe success.** Equivalent representations preserve the typed address and expected answer for the selected query.
3. **Break one assumption.** Choose a current relationship when the query asks about a past event. Observe the incorrect attribution even if the score stays constant.
4. **Check the boundary.** The browser uses isolated data and local simulations. Performance and access guarantees belong to the real service implementation.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Report the fixture name, selected representation, changed rule and an assertion a backend test can reuse.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
