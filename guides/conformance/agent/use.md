# Cross-language checks in Project · conformance

Independent implementations can agree on happy-path output while disagreeing on a stale change or a typed key. Compare their full answers.

## Check the fit

A change to one local renderer can start with its own tests until it affects a wire contract.

A passing vector covers the named case, revisions and features. Additional data types and backend isolation need additional cases.

## Locate the implementation

Start at the root of the checked-out project. Match its revision to the consuming lockfile or the example's edition. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/conformance/tree/9e24c47ca3addb82b6298b2a47f1940ba3d426b6). Use the matching guide as an external reference.

Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

## Start with the public surface

`check.py`, `relay.py`, `revisions.json`

Read the three revision sets and compare the entire harness output across implementations. The relay separately tests reading another implementation's output, which local round trips can miss.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/conformance/blob/9e24c47ca3addb82b6298b2a47f1940ba3d426b6/check.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Run the shared cases in the three pinned checkouts. Choose one small fixture to compare using native outputs, including arrays and nulls.

Keep application policy separate from what a library demonstrates. All three agree on the complete output of the selected case under the checked revisions. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed conformance manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Run the shared cases in the three pinned checkouts. Choose one small fixture to compare using native outputs, including arrays and nulls. First propose a failing check. Change the expected owner in a disposable fixture while preserving the row count. The comparison must fail on that distinction. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Report the runtime versions, source pins and first differing field or an explicit statement that the results matched.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
