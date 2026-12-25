# Using fjell-lib-mongodb 0.1.0 with an agent

A document-level conditional write can protect an Item while multiple clients race to edit it.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `MongoStore`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Initialize a disposable collection first. Import the matching store and collection traits. Use two independent writers and observe which guarded replacement commits before reading the ordered children.

**Skip it when appropriate.** Use the existing collection API if the data has no need for the Fjell envelope or address checks.

**First test.** Submit the stale delete from the losing client. It must not delete the winner. Exercise a malformed stored identity in a separate isolated fixture.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
