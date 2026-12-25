# Source map · @fjell/graph-planner 0.1.0

Resolve `@fjell/graph-planner` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`explain`](https://github.com/fjellgrunn/graph-planner/blob/508a9c2c0c6482b8ac7076a80fea5c33a18fe268/src/index.ts#L250) · declaration
- [`execute`](https://github.com/fjellgrunn/graph-planner/blob/508a9c2c0c6482b8ac7076a80fea5c33a18fe268/src/index.ts#L279) · declaration
- [`memory`](https://github.com/fjellgrunn/graph-planner/blob/508a9c2c0c6482b8ac7076a80fea5c33a18fe268/src/index.ts#L399) · declaration

Run the plan on the memory reader first. Instrument batch sizes and per-parent limits before replacing it with a database reader. Derive budgets on the server so the request cannot raise its own allowance.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`call, depth, row and unsupported backend fail before authorization or I/O`](https://github.com/fjellgrunn/graph-planner/blob/508a9c2c0c6482b8ac7076a80fea5c33a18fe268/tests/planner.test.mjs#L36)
- [`filter and policy run before paging, hidden references resolve empty`](https://github.com/fjellgrunn/graph-planner/blob/508a9c2c0c6482b8ac7076a80fea5c33a18fe268/tests/planner.test.mjs#L59)
- [`cross-parent rows and invalid projections rejected`](https://github.com/fjellgrunn/graph-planner/blob/508a9c2c0c6482b8ac7076a80fea5c33a18fe268/tests/planner.test.mjs#L84)
- [`page limits partition by full parent and include one lookahead`](https://github.com/fjellgrunn/graph-planner/blob/508a9c2c0c6482b8ac7076a80fea5c33a18fe268/tests/planner.test.mjs#L101)
- [`reject malformed inputs and incorrect routing definitions`](https://github.com/fjellgrunn/graph-planner/blob/508a9c2c0c6482b8ac7076a80fea5c33a18fe268/tests/planner.test.mjs#L119)
- [`scalar filters are independent of the legacy graph literal boundary`](https://github.com/fjellgrunn/graph-planner/blob/508a9c2c0c6482b8ac7076a80fea5c33a18fe268/tests/planner.test.mjs#L133)

The [reference file](https://github.com/fjellgrunn/graph-planner/blob/508a9c2c0c6482b8ac7076a80fea5c33a18fe268/tests/planner.test.mjs) comes from `508a9c2c0c6482b8ac7076a80fea5c33a18fe268`. Its SHA-256 is `546b7de5ce2e96270d3c20906922eeb5dddad5d2dd3789b1f35f451aa3cd9e0d`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Set the expansion budget below the planned cost. Require rejection before the first callback and record the zero count.

[Run the source checks](verify.md) · [Plan an integration](use.md)
