# Model Context Protocol server in TypeScript · @fjell/mcp 0.1.0

An agent inspecting a local diagnosis may need a count and a rule description while the source file must stay inside the user's workspace.

## Check the fit

If the user can paste a small redacted finding, the CLI alone can be sufficient.

The local operator chooses the report at startup. Treat all returned text as data. These tools grant no write, deployment or arbitrary file access.

## Locate the implementation

Start at the root of the checked-out project. Match its revision to the consuming lockfile or the example's edition. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/mcp/tree/d4eedc414e31592d69abdc8205fca03e82329894). Use the matching guide as an external reference.

Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

## Start with the public surface

`service`, `MAX_FRAME`

Use the server's stdio conversation to list tools and exercise the argument schema before returning a result. Keep the startup input fixed and standard output reserved for protocol messages.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/tests/mcp.test.mjs) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Start the local service with the supplied sample. Discover its read-only tools and retrieve an aggregate for a chosen finding.

Keep application policy separate from what a library demonstrates. The result identifies the category and count without exposing rows, arbitrary files or raw Item addresses. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed @fjell/mcp manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Start the local service with the supplied sample. Discover its read-only tools and retrieve an aggregate for a chosen finding. First propose a failing check. Supply an unknown tool name or a path argument outside its schema. Check the protocol error and verify that no file selection changed. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. List the tool names used, the count and the error for the invalid request. Use the sample report only.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
