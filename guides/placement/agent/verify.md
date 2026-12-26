# Verify @fjell/placement 0.1.0

## Reproduce from source

[Baseline 0.1.0 at c2fd160f6717](https://github.com/fjellgrunn/placement/tree/c2fd160f671718169098a72f0d89318432720d1e) · [Evidence file](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/tests/integration.test.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use a trusted Node.js 22.14+ or 24 source checkout, npm, Bash, curl and Docker on Linux. The lab starts disposable services on loopback.

```sh
npm ci
npm audit
npm run lint
npm test
npm run lab
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Move a synthetic partition to a snapshot. Read the projection for record 0 twice, fetch the full record and roll back.
2. **Observe success.** The projected bytes and revision match the SQL result. The second lookup uses the projection. A full read after rollback returns every original field.
3. **Break one assumption.** Correct the snapshot during an object read. The stale controller must fail with CONFLICT and the new revision must remain in SQL.
4. **Check the boundary.** The trusted host authorizes each partition, Item and view. PostgreSQL remains the only write authority. Object versions must be retained.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Report revision, transfer and range byte counts, cache behavior and rollback equality. Omit credentials, private keys and complete records.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
