# Using @fjell/lib-sequelize 5.3.0 with an agent

Relational uniqueness must match the Item's identity. Decide whether the adapter maps existing columns or owns a dedicated representation.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `wrapSequelizeInstance`, `createQueryObserver`. Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

Map an actual model with the correct owner constraint. Check what a wrapped instance allows. Use the transaction object for every participating call. Choose and install the real dialect driver explicitly, including SQLite when required by a test. For optional PostgreSQL observation, bind one observer to each trusted tenant and policy scope. Check identical results with collection off, on and stopped.

**Skip it when appropriate.** A report over an existing view can use a query directly when it does not reconstruct or mutate Items.

**First test.** A mismatched host scope must produce no samples. Duplicate creation must preserve the original row. A wrong parent must yield no record.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
