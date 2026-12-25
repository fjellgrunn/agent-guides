# Using @fjell/graph-api 0.1.0-alpha.1 with an agent

One screen may need owned children and separately permissioned references. A graph selection specifies the shape of that read.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `createGraph`, `childLocations`, `identity`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Define schema and readers in trusted service code. Build a fresh query scope per caller and enforce reader result shape and budgets. The service owns translation from external requests to the supported selection.

**Skip it when appropriate.** A single point lookup returning a fixed view needs no graph traversal.

**First test.** Deny access to the merchant while allowing the entries. No hidden name, raw target body or hidden count may leak through the edge.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
