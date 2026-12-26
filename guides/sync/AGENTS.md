# Using @fjell/sync 0.2.0 with an agent

A disconnected client edits what it saw. The authority must decide whether a grant and a base revision are still current.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `start`, `checkout`, `edit`, `reconcile`, `failedTests`, `frontier`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Keep authority state on the trusted side and give the device only its issued checkout. Submit one identified edit. Store the returned state and replay the operation against that state.

**Skip it when appropriate.** An always-online form with an atomic conditional write and no offline queue can use the store's native revision check.

**First test.** Revoke the grant before delivery or advance the authoritative revision. A stale or disallowed change must not overwrite the newer value.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
