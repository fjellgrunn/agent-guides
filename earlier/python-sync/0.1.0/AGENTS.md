# Using fjell-sync 0.1.0 with an agent

A disconnected client edits what it saw. The authority must decide whether a grant and a base revision are still current.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `start`, `checkout`, `edit`, `reconcile`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Pass the updated authority state back to reconciliation on retry. Test a replay with the same operation ID and a different payload, then a legitimate new operation against a stale base.

**Skip it when appropriate.** An always-online form with an atomic conditional write and no offline queue can use the store's native revision check.

**First test.** Revoke the grant before delivery or advance the authoritative revision. A stale or disallowed change must not overwrite the newer value.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
