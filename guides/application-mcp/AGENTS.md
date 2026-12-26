# Using @fjell/application-mcp 0.1.0 with an agent

An authorized Build 84 client needs a confirmed count, supported failure identities or a redacted excerpt.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `application`, `Session`, `Journal`, `ask`, `refine`, `excerpt`, `propose`, `poll`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Create a separate session per client and bind the grant on the host. Register a count watch and an identity watch. Resume with the last applied cursor.

**Skip it when appropriate.** Use Doctor for diagnostics. An application with no trusted resolver or evidence feed should skip this server.

**First test.** Replaying Linux 2 must never restore a withdrawn diagnosis. Revoking the grant must remove access.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
