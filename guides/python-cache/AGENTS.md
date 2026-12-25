# Using fjell-cache 0.1.0a1 with an agent

Repeated reads can share work only when they represent the same authorized view. Define the cache's lifetime and owner first.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Cache`, `CachedStore`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Choose Cache for a reader and CachedStore when writes must invalidate observations. Exercise the finally path for an ambiguous write, then require a fresh underlying read. Use a separate instance for each authorization scope.

**Skip it when appropriate.** A single read or a value that must always reflect the latest committed state can go directly to the authority.

**First test.** Warm the cache as A, start another read, then remove access before it returns and request the same address as B. The old value must not appear. Also force a failed load followed by a clean retry.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
