# Source map · @fjell/bridge 0.1.0

Resolve `@fjell/bridge` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`plan`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/src/index.ts#L103) · declaration
- [`advance`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/src/index.ts#L210) · declaration
- [`rollback`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/src/index.ts#L227) · declaration
- [`verify`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/src/index.ts#L240) · declaration
- [`pack`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/src/index.ts#L282) · declaration
- [`unpack`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/src/index.ts#L309) · declaration

Separate the pure plan from the store operations. Persist and reload a receipt using the supplied format, then verify current target content before the next step or a compensating action.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`stale, mismatched scope, corrupt plan, wrong progress and changed target stop`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/tests/bridge.test.mjs#L82)
- [`concurrent attempts have one winner; failed readback cannot be acknowledged`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/tests/bridge.test.mjs#L102)
- [`SQLite persists full typed keys across reopen and protects other tenants`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/tests/bridge.test.mjs#L112)
- [`cyclic references never produce a broken checkpoint`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/tests/bridge.test.mjs#L142)
- [`rollback requires the receipt even with an untouched target`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/tests/bridge.test.mjs#L159)
- [`two writers cannot both advance the same receipt`](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/tests/bridge.test.mjs#L165)

The [reference file](https://github.com/fjellgrunn/bridge/blob/d8b6d8161f5ac32e226963d7f018bf12caddc0c3/tests/bridge.test.mjs) comes from `d8b6d8161f5ac32e226963d7f018bf12caddc0c3`. Its SHA-256 is `6d9502925c923f1b1ae8d774d60aa75240748909f59c3123f1d6de03ee3819d0`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Place a different amount at one destination address, then try a rollback after an independent edit. Stop at a conflict and preserve the outside edit.

[Run the source checks](verify.md) · [Plan an integration](use.md)
