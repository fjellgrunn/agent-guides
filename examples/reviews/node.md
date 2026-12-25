# Can a retried create change the stored amount?

Fjell · TypeScript · local review · synthetic data

## Request for the assistant

> The next operation is `store.create(record(a, 1), { key: a })`. Predict the outcome and the two amounts on a fresh read. Give one assertion about the error and two about the data. Explain why an assertion that accepts every rejection could pass for the wrong reason. What would you add to check persistence across a restart?

Work from these excerpts first. Separate predictions, assumptions and observations. If you need more context, name the precise definition you would inspect. Stop after the proposal. No commands, source changes, service access or customer data are needed.

## Inputs

The store is new and isolated. A record has its key, event timestamps, cents and a fixed memo. The calls use a real filesystem adapter in a temporary directory.

[`lookup.ts`, lines 12–21](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/node/lookup.ts#L12-L21)

```typescript
export function entry(
  account: string,
  id: number,
): ComKey<"entry", "account"> {
  return {
    kt: "entry",
    pk: id,
    loc: [{ kt: "account", lk: account }],
  };
}
```

[`storage.ts`, lines 35–40](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/node/storage.ts#L35-L40)

```typescript
  const library = createContainedFilesystemLibrary<
    Entry,
    "entry",
    "account"
  >(["entry", "account"], ["entries", "accounts"], dir);
  const store = library.operations;
```

[`storage.ts`, lines 44–47](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/node/storage.ts#L44-L47)

```typescript
  const a: EntryKey = entry("A", 0);
  const b: EntryKey = entry("B", 0);
  await store.create(record(a, 1250), { key: a });
  await store.create(record(b, 900), { key: b });
```

## Pinned public interfaces

These are selected public names and examples for the [dependency file](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/node/package-lock.json). The excerpts above omit the answer checks and some setup.

**[@fjell/types 5.0.0](https://www.npmjs.com/package/@fjell/types/v/5.0.0)** · `PriKey`, `ComKey`, `Item`, `isPriKey`, `isComKey`

Guide ID `types`. [Reference check](https://github.com/fjellgrunn/types/blob/33d0bcf046746e91f8fee864c3bb07fd0815b86b/tests/key/keys.test.ts).

**[@fjell/lib-fs 5.0.1](https://www.npmjs.com/package/@fjell/lib-fs/v/5.0.1)** · `createContainedFilesystemLibrary` for the one-parent example. The guide also covers `createContainedFilesystemLibrary2` for two parents

Guide ID `lib-fs`. [Reference check](https://github.com/fjellgrunn/lib-fs/blob/0a0c2c0aad95726b12854fa537a1c7c0599caab7/tests/operations/contained-create.test.ts).

After the prediction, compare it with [the worked explanation](https://getfjell.com/library/html/node.html#task-7).

Example code excerpted from [Fjell Field Library v0.3.0](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/README.md) by Timothy O’Brien, Discursive. [Apache License 2.0](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/LICENSE).
