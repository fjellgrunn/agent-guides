# Verify @fjell/optimizer 0.1.0

## Reproduce from source

[Baseline 0.1.0 at f8a319201eb4](https://github.com/fjellgrunn/optimizer/tree/f8a319201eb4326cedef8c402570b020c8bd0098) · [Evidence file](https://github.com/fjellgrunn/optimizer/blob/f8a319201eb4326cedef8c402570b020c8bd0098/tests/optimizer.test.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Node.js 22.14+ or 24, npm and a clean source checkout. The optional adapter lab uses Bash and Docker for standalone and default PostgreSQL controls.

```sh
npm ci
npm run lint
npm test
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Observe a repeated authorized query and compare a narrow index against the original read.
2. **Observe success.** The first event abstains. Repeated queries with identical answers and sufficient savings produce a dry-run recommendation with generation zero.
3. **Break one assumption.** Change an ID from numeric zero to string zero in the proposed answer. Require an immediate parity abort.
4. **Check the boundary.** A trusted host provides the tenant scope and read-only replays. Advisory mode cannot deploy an index.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

List the support, holdout sample size, estimated and observed costs, action, ownership generation and rollback result.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
