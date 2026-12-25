# Using @fjell/bridge 0.1.0 with an agent

A transfer has at least three possible outcomes for each address. It can be absent, identical or occupied by different content.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `plan`, `advance`, `rollback`, `verify`, `pack`, `unpack`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Separate the pure plan from the store operations. Persist and reload a receipt using the supplied format, then verify current target content before the next step or a compensating action.

**Skip it when appropriate.** Use a direct copy for a single disposable value if there is no existing destination state to reconcile.

**First test.** Place a different amount at one destination address, then try a rollback after an independent edit. Stop at a conflict and preserve the outside edit.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
