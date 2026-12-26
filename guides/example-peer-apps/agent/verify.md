# Verify example-peer-apps 0.1.0

## Reproduce from source

[Baseline ca3af49a81cc](https://github.com/fjellgrunn/example-peer-apps/tree/ca3af49a81ccb738eeef3d46dae2d4213a39aedb) · [Evidence file](https://github.com/fjellgrunn/example-peer-apps/blob/ca3af49a81ccb738eeef3d46dae2d4213a39aedb/tests/apps.test.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. The linked baseline predates this documentation package. Repeat the check on the installed version before claiming it passed there. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Git and Node.js 24.2 or later with npm. Use only synthetic inputs.

```sh
npm ci --ignore-scripts
npm test
npm run board -- detail rerun replay zero
npm run watch
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Read Build 84 and deliver a new Linux summary, an old replay and fresh detail.
2. **Observe success.** Only Linux 0 and Mac 2 are supported at the end. The count stays at two during the rerun.
3. **Break one assumption.** Do not restore Linux 1 from the old report or attach its suggestion to Linux 0.
4. **Check the boundary.** The host owns authentication, visibility and write authority. Browser replays use synthetic input.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Record versions, the command, count and supported IDs. Exclude excerpts, receipts and cursors.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
