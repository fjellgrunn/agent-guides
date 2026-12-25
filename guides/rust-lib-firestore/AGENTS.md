# Using fjell-lib-firestore 0.1.0-alpha.1 with an agent

A document write needs a clear precondition. Creating an address and replacing an observed document protect against different failures.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Firestore`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Supply a route and a test transport closure. Inspect the document name and HTTP preconditions on the request. Return a changed update time from the fixture and exercise the conflict path before trying an emulator.

**Skip it when appropriate.** A local representation test needs no hosted Firestore project.

**First test.** Race creates with different payloads and then replay an obsolete change. Check that the loser cannot overwrite the winner. State which condition the adapter actually enforces.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
