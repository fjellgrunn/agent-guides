# Portable specification in Project · specification

Use a written, executable profile to settle disagreements about a key, an Item or a named view across language implementations.

## Check the fit

A model confined to one module can stay local until another consumer needs an independent definition.

The portable profile covers a defined subset of representations. Never attribute an implementation extension to all consumers.

## Locate the implementation

Start at the root of the checked-out project. Match its revision to the consuming lockfile or the example's edition. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/specification/tree/4931cc1cf4cb42e805f864cba996c14c080fec74). Use the matching guide as an external reference.

This project provides reference material. Follow the cited implementation to test a runtime claim.

## Start with the public surface

`domain.schema.json`, `check.py`

Read the schema beside the valid and rejected examples. Use the repository checker to distinguish structural acceptance from agreement on the query results.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/specification/blob/4931cc1cf4cb42e805f864cba996c14c080fec74/check.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Write a valid contained key and a failing key with the same fields but a different parent order. Identify the rule each exercises.

Keep application policy separate from what a library demonstrates. The defined type, local identifier and ordered location path survive a complete encode and decode. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed specification manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Write a valid contained key and a failing key with the same fields but a different parent order. Identify the rule each exercises. First propose a failing check. Change the declared identifier type or use an unknown view name. The consuming implementation must detect the disagreement. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Give the exact rule, fixture path and observed difference before requesting a change to the shared profile.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
