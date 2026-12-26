# Source map · @fjell/lib-sequelize 5.3.0

Resolve `@fjell/lib-sequelize` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`wrapSequelizeInstance`](https://github.com/fjellgrunn/lib-sequelize/blob/2ed5d6004c73378dcdcac2ea83df3263fd66bdbf/src/util/SequelizeInstanceWrapper.ts#L50) · declaration
- [`createQueryObserver`](https://github.com/fjellgrunn/lib-sequelize/blob/2ed5d6004c73378dcdcac2ea83df3263fd66bdbf/src/metrics/QueryObserver.ts#L55) · declaration

Map an actual model with the correct owner constraint. Check what a wrapped instance allows. Use the transaction object for every participating call. Choose and install the real dialect driver explicitly, including SQLite when required by a test. For optional PostgreSQL observation, bind one observer to each trusted tenant and policy scope. Check identical results with collection off, on and stopped.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [Open `agent/postgres-observation.mjs`](https://github.com/fjellgrunn/lib-sequelize/blob/2ed5d6004c73378dcdcac2ea83df3263fd66bdbf/agent/postgres-observation.mjs)

The [reference file](https://github.com/fjellgrunn/lib-sequelize/blob/2ed5d6004c73378dcdcac2ea83df3263fd66bdbf/agent/postgres-observation.mjs) comes from `2ed5d6004c73378dcdcac2ea83df3263fd66bdbf`. Its SHA-256 is `5cb20ccda44f8647fa76967f9983bdac6d303f5c084b96bfecc76d4a9c927cc2`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

A mismatched host scope must produce no samples. Duplicate creation must preserve the original row. A wrong parent must yield no record.

[Run the source checks](verify.md) · [Plan an integration](use.md)
