# Using fjell-http-api 0.1.0a1 with an agent

The wire format has to recover a typed address and distinguish absence from a failed request. Define both before generating a client.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Segment`, `Route`, `Response`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Specify the identifier type of every path segment from the root outward. Build and parse one URL. Confirm that decoding produces the expected child-first location order and preserves zero.

**Skip it when appropriate.** A single in-process function has no HTTP status or path convention to reconcile.

**First test.** Return a server failure or interrupt the request. The client must not cache a missing entry or treat this as an empty success.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
