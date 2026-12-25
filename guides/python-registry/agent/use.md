# Reader registry in Python · fjell-registry 0.1.0a1

When more than one kind of record has a reader, make the choice explicit and test that it cannot silently drift.

## Check the fit

A single injected reader used in one code path needs no dynamic dispatch.

A registry selects an implementation. It has no basis for granting account access or deciding the caller's identity.

## Locate the implementation

In a wheel use the package's guides directory. In a source checkout start at the repository root. Verify the distribution with importlib.metadata before importing application code. The expected entry in the distributed project is `fjell_registry/guides/AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/python-registry/tree/cae8657bd393d78ae7a17c924be76a0054dab63a). Use the matching guide as an external reference.

This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

## Start with the public surface

`Registry`

Register a reader for one coordinate and return a mismatched Item from a test double. Verify the wrong owner is rejected and a missing result has its own outcome.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/python-registry/blob/cae8657bd393d78ae7a17c924be76a0054dab63a/tests/test_contract.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Wire two readers to distinct coordinates in a fresh registry. Ask for an entry under the supported parent and trace which reader answers.

Keep application policy separate from what a library demonstrates. The selected reader handles the valid coordinate once. The unrelated reader receives no calls. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-registry manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Wire two readers to distinct coordinates in a fresh registry. Ask for an entry under the supported parent and trace which reader answers. First propose a failing check. Try to register the same coordinate twice or dispatch a missing coordinate. Require an explicit failure and verify that the original choice still works. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Include the registration keys, the duplicate or missing result and the two reader counts.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
