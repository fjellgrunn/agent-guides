# Source map · @fjell/time 0.1.0

Resolve `@fjell/time` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`history`](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/src/index.ts#L117) · declaration
- [`append`](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/src/index.ts#L159) · declaration
- [`asOf`](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/src/index.ts#L186) · declaration
- [`snapshotAt`](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/src/index.ts#L198) · declaration
- [`timeline`](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/src/index.ts#L244) · declaration

Keep effective and recorded instants separate. Query a single key at two knowledge cuts with asOf, then compare the corresponding snapshotAt and timeline boundaries.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`gaps, backdated corrections, future changes, and schedule deletion`](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/tests/time.test.mjs#L20)
- [`delivery, ownership and closed history checks`](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/tests/time.test.mjs#L46)
- [`a finite correction expires and reveals the prior belief`](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/tests/time.test.mjs#L84)
- [`a prior version returns after a bounded correction expires`](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/tests/time.test.mjs#L97)

The [reference file](https://github.com/fjellgrunn/time/blob/0c09262a75caf0a7ac1010b47530610c4954a40e/tests/time.test.mjs) comes from `0c09262a75caf0a7ac1010b47530610c4954a40e`. Its SHA-256 is `c8527cee5a2df23f1e2060f47fa56532a90add70251ba53d53e8ec089f9cad93`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Choose a cutoff immediately before the correction was recorded. If the new value appears, the query has used future knowledge.

[Run the source checks](verify.md) · [Plan an integration](use.md)
