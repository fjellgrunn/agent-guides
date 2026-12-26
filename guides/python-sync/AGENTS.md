# Using fjell-sync 0.2.0 with an agent

Reconcile an offline edit or ask for an exact owner cut across intermittently connected peers.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `start`, `checkout`, `edit`, `reconcile`, `fjell_sync.peer.Replica`, `fjell_sync.transport.Channel`, `fjell_sync.transport.Offer`, `fjell_sync.transport.Source`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Keep edit receipts in the authority. For peer reads bind one live grant per replica, pin committed revisions, exchange bounded snapshots and read the exact required cut.

**Skip it when appropriate.** A single online store may already provide an atomic revision check. Overlapping sets require a different view.

**First test.** A stale revision, revoked grant, changed parent or other tenant cannot recover an old claim or disclose hidden data.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
