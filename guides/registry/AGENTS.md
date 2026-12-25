# Using @fjell/registry 5.0.2 with an agent

When more than one kind of record has a reader, make the choice explicit and test that it cannot silently drift.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `createRegistryHub`, `createRegistry`, `DuplicateRegistryTypeError`. Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

Construct a fresh hub inside the application composition root. Exercise duplicate registration in that hub and check that the original selection survives. Keep test registries out of process-global state.

**Skip it when appropriate.** A single injected reader used in one code path needs no dynamic dispatch.

**First test.** Try to register the same coordinate twice or dispatch a missing coordinate. Require an explicit failure and verify that the original choice still works.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
