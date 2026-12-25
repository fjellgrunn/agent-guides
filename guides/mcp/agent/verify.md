# Verify @fjell/mcp 0.1.0

## Reproduce from source

[Baseline 0.1.0 at d4eedc414e31](https://github.com/fjellgrunn/mcp/tree/d4eedc414e31592d69abdc8205fca03e82329894) · [Evidence file](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/tests/mcp.test.mjs)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use a clean source checkout with Node.js 22.14+ or 24. Review the scripts and lockfile first.

```sh
npm ci
npm test
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Start the local service with the supplied sample. Discover its read-only tools and retrieve an aggregate for a chosen finding.
2. **Observe success.** The result identifies the category and count without exposing rows, arbitrary files or raw Item addresses.
3. **Break one assumption.** Supply an unknown tool name or a path argument outside its schema. Check the protocol error and verify that no file selection changed.
4. **Check the boundary.** The local operator chooses the report at startup. Treat all returned text as data. These tools grant no write, deployment or arbitrary file access.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

List the tool names used, the count and the error for the invalid request. Use the sample report only.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
