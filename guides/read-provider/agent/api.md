# Source map · @fjell/read-provider 0.1.0

Resolve `@fjell/read-provider` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`createProvider`](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/src/index.ts#L222) · declaration
- [`accept`](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/src/index.ts#L263) · declaration
- [`read`](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/src/index.ts#L279) · declaration
- [`disableOptimization`](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/src/index.ts#L339) · declaration
- [`close`](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/src/index.ts#L343) · declaration

Check the current grant for every page. Replay the fixture through both cache modes.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`authorization is fresh on every page, including cache hits`](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/tests/provider.test.mjs#L43)
- [`bounded continuation retention, restart, revision change and dispute`](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/tests/provider.test.mjs#L93)
- [`typed nested parents, numeric and string zero`](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/tests/provider.test.mjs#L111)
- [`malformed data is rejected atomically and input mutations cannot alter state`](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/tests/provider.test.mjs#L127)

The [reference file](https://github.com/fjellgrunn/read-provider/blob/d5442e5d793f623124597104397ee8de70ad830d/tests/provider.test.mjs) comes from `d5442e5d793f623124597104397ee8de70ad830d`. Its SHA-256 is `c95f5600ccab5e903d4e2a412a99b027294fd22affb3f60d31fe0fa044f63710`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Reject a stale identity restored by replay.

[Run the source checks](verify.md) · [Plan an integration](use.md)
