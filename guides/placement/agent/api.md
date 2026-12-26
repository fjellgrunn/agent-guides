# Source map · @fjell/placement 0.1.0

Resolve `@fjell/placement` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`PostgresPlacement`](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/src/index.ts#L34) · declaration
- [`S3Objects`](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/src/objects.ts#L41) · declaration
- [`install`](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/src/db.ts#L58) · declaration
- [`PlacementError`](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/src/format.ts#L28) · declaration

Start with a sealed, closed snapshot. Compare complete Items and named views before activating the cold route. Keep reclamation separate.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`cold season reads warm only a roster and can still fetch every full field`](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/tests/integration.test.mjs#L27)
- [`create-only, revision requirements, typed zero, mismatched profiles, scope and tombstones`](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/tests/integration.test.mjs#L94)
- [`only legal fenced transitions proceed, and releases preserve hot bodies across retention`](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/tests/integration.test.mjs#L134)
- [`crash at each committed stage permits verified offline rollback`](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/tests/integration.test.mjs#L168)

The [reference file](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/tests/integration.test.mjs) comes from `c2fd160f671718169098a72f0d89318432720d1e`. Its SHA-256 is `929458f668a2d89ab135d98346a61ae759e2efbb577ea0105c5e6eb09cdaf85c`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Correct the snapshot during an object read. The stale controller must fail with CONFLICT and the new revision must remain in SQL.

[Run the source checks](verify.md) · [Plan an integration](use.md)
