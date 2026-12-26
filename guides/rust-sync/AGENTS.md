# Using fjell-sync 0.2.0 with an agent

Reconcile an offline edit or ask which failures are confirmed across disjoint owner snapshots.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `start`, `checkout`, `edit`, `reconcile`, `read1::Provider::new`, `read1::Provider::accept`, `read1::Provider::merge`, `read1::Provider::read`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Use the updated authority returned by reconciliation. Test a valid replay, reused ID with changed intent and an unauthorized attempt. Keep persistence outside the deterministic state transition. Bind each reader to one grant, use exact owner revisions and invalidate dependent claims when support changes.

**Skip it when appropriate.** An always-online form with an atomic conditional write and no offline queue can use the store's native revision check.

**First test.** Revoke the grant before continuing a read or replaying an edit. Do not return protected metadata or apply a second change.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
