# Verify .github

## Reproduce from source

[Baseline 0a1acee3eba8](https://github.com/fjellgrunn/.github/tree/0a1acee3eba83b8c37c8d47766cbd5af7a1914fd) · [Evidence file](https://github.com/fjellgrunn/.github/blob/0a1acee3eba83b8c37c8d47766cbd5af7a1914fd/profile/README.md)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Check the profile links, language labels and release status directly. No build is required.

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Choose a family and language from the profile. Trace its link to the source, release status and an executable test.
2. **Observe success.** The project name, language, source revision and distribution type refer to one implementation.
3. **Break one assumption.** Compare a preview and an npm project with a similar name. The preview must not acquire an invented registry install command.
4. **Check the boundary.** A repository's default branch may differ from its release line. Confirm the manifest and actual registry record separately.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Give the canonical repository, installed revision or version, check link and whether the example can run locally.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
