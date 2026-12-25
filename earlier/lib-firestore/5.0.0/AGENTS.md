# Using @fjell/lib-firestore 5.0.0 with an agent

A document write needs a clear precondition. Creating an address and replacing an observed document protect against different failures.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `createCoordinate`, `stripReferenceItems`. Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

Keep the reference key when preparing the persisted form and avoid storing a resolved display record by accident. Test this transformation separately from document creation. Only an emulator write exercises the backend create precondition.

**Skip it when appropriate.** A local representation test needs no hosted Firestore project.

**First test.** Race creates with different payloads and then replay an obsolete change. Check that the loser cannot overwrite the winner. State which condition the adapter actually enforces.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
