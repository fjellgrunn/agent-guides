# Using @fjell/client-api 5.1.0 with an agent

A caller can construct a valid-looking but wrong URL when a parent contains punctuation or a local ID is zero. Centralize that translation.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `createCItemApi`. Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

Use the contained client with an injected HTTP API at a local origin. Observe the actual path and query. Confirm that a reversed parent chain is rejected before the HTTP boundary.

**Skip it when appropriate.** An existing generated client which already enforces the same rules may need just a regression test.

**First test.** Make the response carry the key of a different account. Require rejection at the client boundary before state or cache changes.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
