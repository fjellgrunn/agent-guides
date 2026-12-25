# Input validation in Python · fjell-validation 0.1.0a1

A well-formed object can still name the wrong record. Validate the requested coordinate, returned identity and allowed shape at the boundary you own.

## Check the fit

A service that never accepts external data and has equivalent checks at this exact boundary may reuse those checks.

A structurally valid key may still be outside the principal's scope. A separate authorization decision is required.

## Locate the implementation

In a wheel use the package's guides directory. In a source checkout start at the repository root. Verify the distribution with importlib.metadata before importing application code. The expected entry in the distributed project is `fjell_validation/guides/AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/python-validation/tree/f35f435b939695f5b3b4d2dd4ee6f919e76302f2). Use the matching guide as an external reference.

This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

## Start with the public surface

`validate_coordinate`, `validate_result`, `same_identity`, `validate_snapshot`

Validate the result against the requested key. Before a closed export, validate the whole snapshot as well. Test a missing owner and an independent reference cycle separately.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/tests/test_contract.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Add validation before the adapter is called. Include a child of a statement inside an account, with two different kinds of parent.

Keep application policy separate from what a library demonstrates. A key whose nearest location is the statement and whose next location is the account reaches the reader once. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-validation manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Add validation before the adapter is called. Include a child of a statement inside an account, with two different kinds of parent. First propose a failing check. Reverse the two locations while retaining all values. Check that the reader call count stays zero for the rejected input. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Return the malformed fixture, the rejection category and counts from the fake reader.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
