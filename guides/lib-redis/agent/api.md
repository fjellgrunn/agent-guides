# Source map · @fjell/lib-redis 0.1.0

Resolve `@fjell/lib-redis` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`RedisStore`](https://github.com/fjellgrunn/lib-redis/blob/979799c3334c8c07696edc094ccdddf304a5b514/src/index.ts#L28) · declaration

Use a disposable endpoint with scripting and KEEPTTL support. Exercise expiry and conditional writes on the same key. Close the client even when an assertion fails.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`full snapshot operations, typed identities and isolated scopes`](https://github.com/fjellgrunn/lib-redis/blob/979799c3334c8c07696edc094ccdddf304a5b514/tests/store.test.mjs#L47)
- [`request and write values are captured before yielding to I/O`](https://github.com/fjellgrunn/lib-redis/blob/979799c3334c8c07696edc094ccdddf304a5b514/tests/store.test.mjs#L73)
- [`racing clients produce one winner per distinct edit`](https://github.com/fjellgrunn/lib-redis/blob/979799c3334c8c07696edc094ccdddf304a5b514/tests/store.test.mjs#L84)
- [`expiry belongs to the key and replacement cannot resurrect it`](https://github.com/fjellgrunn/lib-redis/blob/979799c3334c8c07696edc094ccdddf304a5b514/tests/store.test.mjs#L114)
- [`misrouted and malformed values survive guarded writes`](https://github.com/fjellgrunn/lib-redis/blob/979799c3334c8c07696edc094ccdddf304a5b514/tests/store.test.mjs#L130)
- [`unexpected protocol responses are never treated as success`](https://github.com/fjellgrunn/lib-redis/blob/979799c3334c8c07696edc094ccdddf304a5b514/tests/store.test.mjs#L152)

The [reference file](https://github.com/fjellgrunn/lib-redis/blob/979799c3334c8c07696edc094ccdddf304a5b514/tests/store.test.mjs) comes from `979799c3334c8c07696edc094ccdddf304a5b514`. Its SHA-256 is `d20859cbef099c8ecbd6d7dc20e828c4f1e56b4a83674c5288608bf6eca22679`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Race two creates or replay a stale remove. Check one winner and no unintended deletion. Expire the copy and verify that the authority still holds the Item.

[Run the source checks](verify.md) · [Plan an integration](use.md)
