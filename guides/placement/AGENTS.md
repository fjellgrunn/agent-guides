# Using @fjell/placement 0.1.0 with an agent

Keep a versioned PostgreSQL snapshot available through selective S3 range reads with a verified SQL rollback.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `PostgresPlacement`, `S3Objects`, `install`, `PlacementError`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Start with a sealed, closed snapshot. Compare complete Items and named views before activating the cold route. Keep reclamation separate.

**Skip it when appropriate.** A small, frequently edited table can stay in PostgreSQL.

**First test.** Correct the snapshot during an object read. The stale controller must fail with CONFLICT and the new revision must remain in SQL.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
