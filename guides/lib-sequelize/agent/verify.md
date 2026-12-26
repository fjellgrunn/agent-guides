# Verify @fjell/lib-sequelize 5.3.0

## Reproduce from source

[Baseline 5.3.0 at 2ed5d6004c73](https://github.com/fjellgrunn/lib-sequelize/tree/2ed5d6004c73378dcdcac2ea83df3263fd66bdbf) · [Evidence file](https://github.com/fjellgrunn/lib-sequelize/blob/2ed5d6004c73378dcdcac2ea83df3263fd66bdbf/agent/postgres-observation.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use Node 24, the source lockfile and a disposable loopback PostgreSQL database named observer. Supply FJELL_TEST_POSTGRES_URL through the test environment. The integration script creates and drops one synthetic table.

```sh
npm ci
npm run build
npm test
npm run test:postgres
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Read a page under owner zero with observation off and on. Change the ordering value in a second PostgreSQL session, roll back and then commit a separate change.
2. **Observe success.** The authorized page, keys and metadata match before and after rollback. A later commit changes the result on both paths. Stopping purges all events.
3. **Break one assumption.** A mismatched host scope must produce no samples. Duplicate creation must preserve the original row. A wrong parent must yield no record.
4. **Check the boundary.** SQLite and PostgreSQL use different locking and driver behavior. Name the engine actually tested. Never infer a production schema migration from a demonstration. Observation collects bounded dry-run metrics only. The host authorizes every request.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Return the package version, database version, parity result, redacted shape, scope isolation, rollback outcome and remaining limits.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
