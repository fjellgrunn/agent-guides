# Verify @fjell/time 0.1.0

## Reproduce from source

[Baseline 0.1.0 at 0c09262a75ca](https://github.com/fjellgrunn/time/tree/0c09262a75caf0a7ac1010b47530610c4954a40e) · [Evidence file](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/tests/time.test.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use a clean source checkout with Node.js 22.14+ or 24. Review the scripts and lockfile first.

```sh
npm ci
npm test
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Record a fact effective on Monday, then append a correction learned on Friday that also applies to Monday. Query Monday using two knowledge cutoffs.
2. **Observe success.** An earlier cutoff preserves the original belief. A later cutoff includes the correction without erasing the earlier observation.
3. **Break one assumption.** Choose a cutoff immediately before the correction was recorded. If the new value appears, the query has used future knowledge.
4. **Check the boundary.** Document the time zone, exact boundary convention and tie rule. A last-updated timestamp alone cannot reconstruct a prior belief.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Return the four instants and two answers, with a check immediately on each boundary.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
