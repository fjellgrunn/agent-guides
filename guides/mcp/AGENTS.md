# Using @fjell/mcp 0.1.0 with an agent

An agent inspecting a local diagnosis may need a count and a rule description while the source file must stay inside the user's workspace.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `service`, `MAX_FRAME`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Use the server's stdio conversation to list tools and exercise the argument schema before returning a result. Keep the startup input fixed and standard output reserved for protocol messages.

**Skip it when appropriate.** If the user can paste a small redacted finding, the CLI alone can be sufficient.

**First test.** Supply an unknown tool name or a path argument outside its schema. Check the protocol error and verify that no file selection changed.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
