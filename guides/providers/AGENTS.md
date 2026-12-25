# Using @fjell/providers 5.1.0 with an agent

A React subtree needs an owner for in-flight and cached state. A view can become stale while a request is still running.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `AItem`. Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

Inspect the matching React context and hook before changing state ownership. Use a fresh provider value for each server render. Test AItem.useAItem with its intended provider, then check the real contained view under a changed parent.

**Skip it when appropriate.** A synchronous component receiving its data as props has no need for another provider.

**First test.** Render twice with separate server request contexts. Neither an old value nor an old failure may appear in the next response.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
