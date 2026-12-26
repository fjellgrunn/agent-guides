# Verify @fjell/read-provider 0.1.0

## Reproduce from source

[Baseline 0.1.0 at d5442e5d793f](https://github.com/fjellgrunn/read-provider/tree/d5442e5d793f623124597104397ee8de70ad830d) · [Evidence file](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/tests/provider.test.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use a clean source checkout with Node.js 22.14+ or 24. Review the scripts and lockfile first.

```sh
npm ci --ignore-scripts
npm test
npm run example
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Advance Linux to count only revision three.
2. **Observe success.** Retain Mac detail and withdraw Linux detail.
3. **Break one assumption.** Reject a stale identity restored by replay.
4. **Check the boundary.** The trusted host authenticates grant, source and record visibility.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Compare both complete answers and the first differing owner.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
