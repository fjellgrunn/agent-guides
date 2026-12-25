# Using fjell-lib-redis 0.1.0 with an agent

A shared, expiring copy needs atomic changes at one key and a clear rule for what happens to its lifetime.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `RedisStore`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Use a disposable client configured as in the store fixture. Check the result of a conditional change as well as the server TTL. A new client reading the winner is an independent check.

**Skip it when appropriate.** A single-process lookup with no shared expiry can use an in-memory cache. Child searches need a store that supports them.

**First test.** Race two creates or replay a stale remove. Check one winner and no unintended deletion. Expire the copy and verify that the authority still holds the Item.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
