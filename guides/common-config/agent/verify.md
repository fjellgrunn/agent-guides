# Verify @fjell/common-config 1.1.45

## Reproduce from source

[Baseline 1.1.44 at d8e34f8afc0e](https://github.com/fjellgrunn/common-config/tree/d8e34f8afc0e9742d25d619980f5ed47a62af6f0) · [Evidence file](https://github.com/fjellgrunn/common-config/blob/d8e34f8afc0e9742d25d619980f5ed47a62af6f0/tests/esbuild-config.test.js)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. The linked baseline predates this documentation package. Repeat the check on the installed version before claiming it passed there. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use the specified Node.js toolchain and the locked esbuild dependency.

```sh
npm ci
node --test tests/esbuild-config.test.js
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Use a temporary CLI that imports a runtime dependency. Apply the documented CLI configuration and inspect what the build emits.
2. **Observe success.** The built entry runs in a fresh working directory with only its declared runtime dependencies and prints the expected marker once.
3. **Break one assumption.** Remove a required external dependency in an isolated copy. The test must expose any dependency accidentally supplied by the source workspace.
4. **Check the boundary.** Packaging changes can affect entry points, module formats and executable headers. Verify the generated file and keep build helpers out of application code.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Report the selected export, output module format and the result of running the built executable.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
