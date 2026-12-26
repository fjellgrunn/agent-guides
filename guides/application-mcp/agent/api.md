# Source map · @fjell/application-mcp 0.1.0

Resolve `@fjell/application-mcp` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`application`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/src/index.ts#L49) · interface
- [`Session`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/src/session.ts#L45) · interface
- [`Journal`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/src/journal.ts#L197) · interface
- [`ask`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/src/index.ts#L21) · interface
- [`refine`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/src/index.ts#L22) · interface
- [`excerpt`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/src/index.ts#L24) · interface
- [`propose`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/src/index.ts#L26) · interface
- [`poll`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/src/index.ts#L28) · interface

Create a separate session per client and bind the grant on the host. Register a count watch and an identity watch. Resume with the last applied cursor.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`a hypothesis requires a session-local authorized read, stays separate, and is retry-safe`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/tests/session.test.mjs#L34)
- [`count is quiet, identity loses Linux support and retains Mac on rerun`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/tests/session.test.mjs#L74)
- [`durable watch survives restart, limits pages, deduplicates retry, resnapshots expired cursors`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/tests/session.test.mjs#L123)
- [`closed tool inputs and typed parent, tenant, policy and grant isolation`](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/tests/session.test.mjs#L168)

The [reference file](https://github.com/fjellgrunn/application-mcp/blob/356da7466c49b9fce21758c05444d4a3f55dea71/tests/session.test.mjs) comes from `356da7466c49b9fce21758c05444d4a3f55dea71`. Its SHA-256 is `b5e5f71dee1d0a131dd2804a2ca115f491f5650ca93ded51ebe1d823c7b482ad`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Replaying Linux 2 must never restore a withdrawn diagnosis. Revoking the grant must remove access.

[Run the source checks](verify.md) · [Plan an integration](use.md)
