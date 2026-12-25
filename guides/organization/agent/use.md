# Organization profile in Project · .github

The organization landing page helps readers find the implementation and its published artifact. Verify the destination before suggesting an install.

## Check the fit

A user who already has a lockfile should start with the package and revision recorded there.

A repository's default branch may differ from its release line. Confirm the manifest and actual registry record separately.

## Locate the implementation

Start at the root of the checked-out project. Match its revision to the consuming lockfile or the example's edition. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/.github/tree/0a1acee3eba83b8c37c8d47766cbd5af7a1914fd). Use the matching guide as an external reference.

This project provides reference material. Follow the cited implementation to test a runtime claim.

## Start with the public surface

`profile/README.md`

Follow the component link from the public profile. Check the repository slug, intended language, visible text without artwork and release command against a current manifest.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/.github/blob/0a1acee3eba83b8c37c8d47766cbd5af7a1914fd/profile/README.md) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Choose a family and language from the profile. Trace its link to the source, release status and an executable test.

Keep application policy separate from what a library demonstrates. The project name, language, source revision and distribution type refer to one implementation. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed .github manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Choose a family and language from the profile. Trace its link to the source, release status and an executable test. First propose a failing check. Compare a preview and an npm project with a similar name. The preview must not acquire an invented registry install command. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Give the canonical repository, installed revision or version, check link and whether the example can run locally.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
