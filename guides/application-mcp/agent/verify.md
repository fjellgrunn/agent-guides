# Verify @fjell/application-mcp 0.1.0

## Reproduce from source

[Baseline 0.1.0 at 356da7466c49](https://github.com/fjellgrunn/application-mcp/tree/356da7466c49b9fce21758c05444d4a3f55dea71) · [Evidence file](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/tests/session.test.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use a clean source checkout with Node.js 22.14+ or 24. Review the scripts and lockfile first.

```sh
npm ci
npm test
npm run example
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Ask for Build 84 at Linux 2, Mac 2 and Windows 1. Refine the answer, then deliver Linux 3 as a summary before its detail.
2. **Observe success.** Two failures out of nine stay confirmed. Withdraw the old Linux identity and its suggestion. Retain Mac 2.
3. **Break one assumption.** Replaying Linux 2 must never restore a withdrawn diagnosis. Revoking the grant must remove access.
4. **Check the boundary.** A suggestion carries a revision and evidence receipt. Only the owner can approve it. No tool can alter a source record.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Record revisions, gaps, confirmed counts, event counts and evidence costs. Omit excerpts, private identifiers and receipts.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
