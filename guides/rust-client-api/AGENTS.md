# Using fjell-client-api 0.1.0-alpha.1 with an agent

A caller can construct a valid-looking but wrong URL when a parent contains punctuation or a local ID is zero. Centralize that translation.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Client`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Inject a recording send closure. Use the Reader trait to exercise decoding. Match Ok(None) separately from a failing transport or a mismatched key and test that distinction at the service edge.

**Skip it when appropriate.** An existing generated client which already enforces the same rules may need just a regression test.

**First test.** Make the response carry the key of a different account. Require rejection at the client boundary before state or cache changes.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
