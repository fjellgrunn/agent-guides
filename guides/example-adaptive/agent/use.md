# Adaptive examples in TypeScript · fjell-adaptive-examples 0.1.0

Choose this Node.js lab to reproduce an exact owner read, a scoped PostgreSQL observation, a dry-run decision or a retained-copy rollback.

## Check the fit

Skip the storage exercise when a replay is sufficient or a local Docker engine is unavailable.

Browser results are synthetic replays. Costs are simulated for the planner and measured for the local object fixture.

## Locate the implementation

Start at README.md and the source checkout containing package-lock.json. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/example-adaptive/tree/241bad388b6db024bc3ecf3c546838d606039401). Use the matching guide as an external reference.

Use the project as a demonstration. Inspect its pinned dependencies before applying any example to an application.

## Start with the public surface

`programs/builds.mjs`, `programs/observe.mjs`, `programs/plan.mjs`, `programs/archive.mjs`

Run one pinned example, compare its original answer and its negative case, then inspect the matching standalone page.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/example-adaptive/blob/241bad388b6db024bc3ecf3c546838d606039401/tests/examples.test.mjs) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Run the short, repeat and wrong-order query scenarios on the locked consumer.

Keep application policy separate from what a library demonstrates. The short forecast abstains, the repeated forecast recommends a narrow index and all generations remain zero. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-adaptive-examples manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Run the short, repeat and wrong-order query scenarios on the locked consumer. First propose a failing check. The wrong order must trigger a parity abort before costs can select a candidate. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Give the Node.js version, command, scenario, action, evidence source and any missing driver.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
