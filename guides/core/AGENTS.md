# Using @fjell/core 5.0.2 with an agent

Several implementations need the same answer to the question of which Item was requested. Agree on identity before moving values.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `isPriKeyEqual`, `isPriKeyEqualNormalized`, `isComKeyEqual`, `extractKeyTypeArray`. Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

Use exact equality for stored identities. Compare the typed and normalized primary-key results explicitly when the transport supplies a string. On composite keys, inspect every parent with the kind path intact.

**Skip it when appropriate.** A single store with no conversion step already has a tested primary-key comparison.

**First test.** Substitute an otherwise identical record with a different parent. Stop before exposing it. A local-ID-only comparison would incorrectly accept it.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
