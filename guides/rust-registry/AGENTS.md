# Using fjell-registry 0.1.0-alpha.1 with an agent

When more than one kind of record has a reader, make the choice explicit and test that it cannot silently drift.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Registry`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Register the coordinate and reader with an explicit scope lifetime. Bring the Reader trait into scope for dispatch. Verify that the selected implementation cannot substitute another parent's Item.

**Skip it when appropriate.** A single injected reader used in one code path needs no dynamic dispatch.

**First test.** Try to register the same coordinate twice or dispatch a missing coordinate. Require an explicit failure and verify that the original choice still works.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
