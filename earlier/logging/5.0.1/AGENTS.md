# Using @fjell/logging 5.0.1 with an agent

A useful operational record describes what happened at a boundary without carrying the Item itself.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `maskLogEntry`, `defaultMaskingConfig`. Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

Start with an allowlist of operation fields. Apply masking to the structured entry before dispatch. Inspect the serialized sink too, since free text may contain data the field rules cannot identify.

**Skip it when appropriate.** An existing application logger with an enforced field allowlist and adequate tests may already satisfy the requirement.

**First test.** Search the serialized events for the synthetic value, nested exception text and a raw key. All three must be absent, including on the failure path.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
