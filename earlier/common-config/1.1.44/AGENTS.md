# Using @fjell/common-config 1.1.44 with an agent

Different build entry points can silently ship different exports. Decide whether a shared build convention belongs in the development toolchain.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `createCliConfig`. Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

Import the CLI helper from @fjell/common-config/esbuild/cli. Inspect external modules and the output entry after esbuild runs. A successful bundle inside a monorepo can still hide a missing runtime dependency.

**Skip it when appropriate.** Skip this package when the existing toolchain already builds and tests every consumer entry point.

**First test.** Remove a required external dependency in an isolated copy. The test must expose any dependency accidentally supplied by the source workspace.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
