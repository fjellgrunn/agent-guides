# Using fjell-lib-sql 0.1.0a1 with an agent

Relational uniqueness must match the Item's identity. Decide whether the adapter maps existing columns or owns a dedicated representation.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `SqlStore`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Use a fresh SQLite connection for the first test. Check schema initialization and reopen after rollback. For PostgreSQL use the dedicated factory and repeat under the actual driver. Treat the JSON Item schema as a distinct mapping.

**Skip it when appropriate.** A report over an existing view can use a query directly when it does not reconstruct or mutate Items.

**First test.** Insert the same complete identity twice. An explicit duplicate outcome must leave one row and preserve the original body.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
