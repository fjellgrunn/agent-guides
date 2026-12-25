# TypeScript tooling in TypeScript · @fjell/common-config 1.1.45

Different build entry points can silently ship different exports. Decide whether a shared build convention belongs in the development toolchain.

## Check the fit

Skip this package when the existing toolchain already builds and tests every consumer entry point.

Packaging changes can affect entry points, module formats and executable headers. Verify the generated file and keep build helpers out of application code.

## Locate the implementation

Look in the exact installed package directory selected by the consumer's lockfile. Multiple copies can coexist. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/common-config/tree/d8e34f8afc0e9742d25d619980f5ed47a62af6f0). Use the matching guide as an external reference.

Check the installed version and integrity in the application's lockfile. A repository branch can predate the installed package.

## Start with the public surface

`createCliConfig`

Import the CLI helper from @fjell/common-config/esbuild/cli. Inspect external modules and the output entry after esbuild runs. A successful bundle inside a monorepo can still hide a missing runtime dependency.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/common-config/blob/d8e34f8afc0e9742d25d619980f5ed47a62af6f0/tests/esbuild-config.test.js) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Use a temporary CLI that imports a runtime dependency. Apply the documented CLI configuration and inspect what the build emits.

Keep application policy separate from what a library demonstrates. The built entry runs in a fresh working directory with only its declared runtime dependencies and prints the expected marker once. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed @fjell/common-config manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Use a temporary CLI that imports a runtime dependency. Apply the documented CLI configuration and inspect what the build emits. First propose a failing check. Remove a required external dependency in an isolated copy. The test must expose any dependency accidentally supplied by the source workspace. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Report the selected export, output module format and the result of running the built executable.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
