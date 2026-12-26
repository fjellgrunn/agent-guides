# Relational storage in TypeScript · @fjell/lib-sequelize 5.3.0

Relational uniqueness must match the Item's identity. Decide whether the adapter maps existing columns or owns a dedicated representation.

## Check the fit

A report over an existing view can use a query directly when it does not reconstruct or mutate Items.

SQLite and PostgreSQL use different locking and driver behavior. Name the engine actually tested. Never infer a production schema migration from a demonstration. Observation collects bounded dry-run metrics only. The host authorizes every request.

## Locate the implementation

Look in the exact installed package directory selected by the consumer's lockfile. Multiple copies can coexist. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/lib-sequelize/tree/2ed5d6004c73378dcdcac2ea83df3263fd66bdbf). Use the matching guide as an external reference.

Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

## Start with the public surface

`wrapSequelizeInstance`, `createQueryObserver`

Map an actual model with the correct owner constraint. Check what a wrapped instance allows. Use the transaction object for every participating call. Choose and install the real dialect driver explicitly, including SQLite when required by a test. For optional PostgreSQL observation, bind one observer to each trusted tenant and policy scope. Check identical results with collection off, on and stopped.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/lib-sequelize/blob/2ed5d6004c73378dcdcac2ea83df3263fd66bdbf/agent/postgres-observation.mjs) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Read a page under owner zero with observation off and on. Change the ordering value in a second PostgreSQL session, roll back and then commit a separate change.

Keep application policy separate from what a library demonstrates. The authorized page, keys and metadata match before and after rollback. A later commit changes the result on both paths. Stopping purges all events. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed @fjell/lib-sequelize manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Read a page under owner zero with observation off and on. Change the ordering value in a second PostgreSQL session, roll back and then commit a separate change. First propose a failing check. A mismatched host scope must produce no samples. Duplicate creation must preserve the original row. A wrong parent must yield no record. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Return the package version, database version, parity result, redacted shape, scope isolation, rollback outcome and remaining limits.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
