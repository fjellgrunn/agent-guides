# Source map · @fjell/lib-mongodb 0.1.0

Resolve `@fjell/lib-mongodb` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`MongoStore`](https://github.com/fjellgrunn/lib-mongodb/blob/bfaf13df3351e153fa62c08abbb60f9fd9653fa0/src/index.ts#L97) · declaration

Initialize the store on a disposable collection. Check the unique storage identity and the child-listing order before comparing a two-client race. Clean up only the explicitly allocated test database.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`full snapshot operations, typed identities and isolated scopes`](https://github.com/fjellgrunn/lib-mongodb/blob/bfaf13df3351e153fa62c08abbb60f9fd9653fa0/tests/store.test.mjs#L47)
- [`request and write values are captured before yielding to I/O`](https://github.com/fjellgrunn/lib-mongodb/blob/bfaf13df3351e153fa62c08abbb60f9fd9653fa0/tests/store.test.mjs#L73)
- [`racing clients produce one winner per distinct edit`](https://github.com/fjellgrunn/lib-mongodb/blob/bfaf13df3351e153fa62c08abbb60f9fd9653fa0/tests/store.test.mjs#L84)
- [`native BSON, token order, strict pages, parents and scope`](https://github.com/fjellgrunn/lib-mongodb/blob/bfaf13df3351e153fa62c08abbb60f9fd9653fa0/tests/store.test.mjs#L109)
- [`one damaged record cannot be exposed, replaced or deleted`](https://github.com/fjellgrunn/lib-mongodb/blob/bfaf13df3351e153fa62c08abbb60f9fd9653fa0/tests/store.test.mjs#L143)
- [`int64 values round trip, unrelated unique constraints propagate`](https://github.com/fjellgrunn/lib-mongodb/blob/bfaf13df3351e153fa62c08abbb60f9fd9653fa0/tests/store.test.mjs#L166)

The [reference file](https://github.com/fjellgrunn/lib-mongodb/blob/bfaf13df3351e153fa62c08abbb60f9fd9653fa0/tests/store.test.mjs) comes from `bfaf13df3351e153fa62c08abbb60f9fd9653fa0`. Its SHA-256 is `fff5a6f47144d89248f6bb78388baacfbe155d202941eb6a5cfe41fb9c90a07f`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Submit the stale delete from the losing client. It must not delete the winner. Exercise a malformed stored identity in a separate isolated fixture.

[Run the source checks](verify.md) · [Plan an integration](use.md)
