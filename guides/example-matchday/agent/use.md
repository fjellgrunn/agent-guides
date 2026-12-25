# Match report and correction in Project · example-matchday

An event can have an original credit and a later correction. Compare published editions without rewriting a previously closed report.

## Check the fit

A screen displaying only current values does not require multiple editions.

A live UI, expiring data and a closed report have separate freshness policies. A rerender is not proof of a committed edition.

## Locate the implementation

Start at the root of the checked-out project. Match its revision to the consuming lockfile or the example's edition. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/example-matchday/tree/12bcbc6f7cb111b7b8f50816b6966fbb22266a70). Use the matching guide as an external reference.

Use the project as a demonstration. Inspect its pinned dependencies before applying any example to an application.

## Start with the public surface

`matchday.py`, `web/package.json`

Run the desk's local check and the browser project tests separately. Label any skipped service checks. Compare the closed editions against a new read of the original.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/tests/test_desk.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Use the synthetic desk to publish the two example states. Read the earlier edition again after the later one exists.

Keep application policy separate from what a library demonstrates. The corrected report shows the change and the old report is still reproducible. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed example-matchday manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Use the synthetic desk to publish the two example states. Read the earlier edition again after the later one exists. First propose a failing check. Try attributing the same event through the current registration. A credit check must fail even if the match total is identical. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Return the edition labels, per-owner credit and aggregate totals with the tests that compare them.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
