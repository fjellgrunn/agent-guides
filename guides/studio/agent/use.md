# Studio in TypeScript · fjell-studio 0.1.0

An interactive comparison can expose where a change in representation alters an answer. Use it to choose a regression test.

## Check the fit

A single well-understood serializer may need only its existing fixture.

The browser uses isolated data and local simulations. Performance and access guarantees belong to the real service implementation.

## Locate the implementation

Start at the root of the checked-out project. Match its revision to the consuming lockfile or the example's edition. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/studio/tree/f63014d80ec7710b0eb8dd8d91d8998fdd149dcc). Use the matching guide as an external reference.

Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

## Start with the public surface

`src/engine.ts`, `src/catalog.ts`

Trace one comparison through the TypeScript engine, then use the browser suite for user-visible behavior. The static browser application can be checked independently of any production database.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/studio/blob/f63014d80ec7710b0eb8dd8d91d8998fdd149dcc/tests/core.test.mjs) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Load an included dataset, record a lookup and switch one representation or query rule at a time. Reproduce the changed answer in a test.

Keep application policy separate from what a library demonstrates. Equivalent representations preserve the typed address and expected answer for the selected query. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-studio manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Load an included dataset, record a lookup and switch one representation or query rule at a time. Reproduce the changed answer in a test. First propose a failing check. Choose a current relationship when the query asks about a past event. Observe the incorrect attribution even if the score stays constant. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Report the fixture name, selected representation, changed rule and an assertion a backend test can reuse.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
