# Using @fjell/lib 5.0.4 with an agent

A business rule shared by several adapters belongs at the operation boundary. Make its ordering and failure behavior observable.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `createOperationContext`, `contextManager`. Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

Use a fresh operation context for each request and run concurrent test promises. Inspect each in-progress set before marking the operation complete. Add a separate check for policy around the storage call.

**Skip it when appropriate.** A pure projection over an already authorized record can stay a function.

**First test.** Deny an otherwise well-formed request. No write or success notification may escape. Overlap requests for A and B to expose shared context.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
