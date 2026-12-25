# Using fjell-logging 0.1.0-alpha.1 with an agent

A useful operational record describes what happened at a boundary without carrying the Item itself.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Operation`, `Outcome`, `emit`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Pass only the typed operation and outcome labels. Capture the host logger in the test harness and inspect the final rendered event. Keep the application's error context separate.

**Skip it when appropriate.** An existing application logger with an enforced field allowlist and adequate tests may already satisfy the requirement.

**First test.** Search the serialized events for the synthetic value, nested exception text and a raw key. All three must be absent, including on the failure path.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
