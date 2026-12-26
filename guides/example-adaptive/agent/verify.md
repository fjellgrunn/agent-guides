# Verify fjell-adaptive-examples 0.1.0

## Reproduce from source

[Baseline 0.1.0 at 241bad388b6d](https://github.com/fjellgrunn/example-adaptive/tree/241bad388b6db024bc3ecf3c546838d606039401) · [Evidence file](https://github.com/fjellgrunn/example-adaptive/blob/241bad388b6db024bc3ecf3c546838d606039401/tests/examples.test.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Node.js 22.14+ or 24 with npm 10 or 11. Bash, curl and local Docker Engine 28+ are required only for the two database exercises.

```sh
npm ci --ignore-scripts
npm test
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Run the short, repeat and wrong-order query scenarios on the locked consumer.
2. **Observe success.** The short forecast abstains, the repeated forecast recommends a narrow index and all generations remain zero.
3. **Break one assumption.** The wrong order must trigger a parity abort before costs can select a candidate.
4. **Check the boundary.** Browser results are synthetic replays. Costs are simulated for the planner and measured for the local object fixture.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Give the Node.js version, command, scenario, action, evidence source and any missing driver.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
