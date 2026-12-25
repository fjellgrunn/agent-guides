# Source map · @fjell/sync 0.1.0

Resolve `@fjell/sync` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`start`](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/src/index.ts#L97) · declaration
- [`checkout`](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/src/index.ts#L233) · declaration
- [`edit`](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/src/index.ts#L243) · declaration
- [`reconcile`](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/src/index.ts#L278) · declaration

Keep authority state on the trusted side and give the device only its issued checkout. Submit one identified edit. Store the returned state and replay the operation against that state.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`portable offline series includes replay, stale edits, opt-in merge, ABA and no-op`](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/tests/reconcile.test.mjs#L16)
- [`replay after later changes returns the original outcome without another write`](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/tests/reconcile.test.mjs#L44)
- [`untrusted envelope, unauthorized field, lifecycle and server clock`](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/tests/reconcile.test.mjs#L70)
- [`explicit guard couples balance and currency without exposing category`](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/tests/reconcile.test.mjs#L108)
- [`reject partial or inconsistent saved receipts before replaying a reply`](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/tests/reconcile.test.mjs#L141)
- [`an actor`](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/tests/reconcile.test.mjs#L181)

The [reference file](https://github.com/fjellgrunn/sync/blob/df4181e4dbfc80c2eb192cc0e66774dade368020/tests/reconcile.test.mjs) comes from `df4181e4dbfc80c2eb192cc0e66774dade368020`. Its SHA-256 is `a38adf07e692fa0a5d9b58dba1877a228fd750bed8d84f6160a29e91db14ab25`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Revoke the grant before delivery or advance the authoritative revision. A stale or disallowed change must not overwrite the newer value.

[Run the source checks](verify.md) · [Plan an integration](use.md)
