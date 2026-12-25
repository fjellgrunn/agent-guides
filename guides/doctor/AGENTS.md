# Using @fjell/doctor 0.1.0 with an agent

A local project or dependency graph can violate the assumptions behind generated code. Map a symptom to a diagnostic before editing.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `inspect`, `inspectLock`, `render`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Use inspect on a prepared project and inspectLock for a dependency graph. Keep finding codes stable when rendering. Filter the report down to the category needed for the decision.

**Skip it when appropriate.** Skip project scanning when one small unit test already identifies the incorrect mapping.

**First test.** Repeat a failure with a synthetic private marker. Diagnostic output must not dump the input record. A missing report must never be described as clean.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
