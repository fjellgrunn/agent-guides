# Input validation in Rust · fjell-validation 0.1.0-alpha.1

A well-formed object can still name the wrong record. Validate the requested coordinate, returned identity and allowed shape at the boundary you own.

## Check the fit

A service that never accepts external data and has equivalent checks at this exact boundary may reuse those checks.

A structurally valid key may still be outside the principal's scope. A separate authorization decision is required.

## Locate the implementation

Use Cargo.lock and cargo metadata to locate the selected crate source. Check the Git revision and active features, including transitive features. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/rust-validation/tree/3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f). Use the matching guide as an external reference.

This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

## Start with the public surface

`validate_coordinate`, `validate_result`, `validate_snapshot`, `same_identity`

Validate shape and scope at the edge. Use same_identity for a conditional edit and validate_snapshot for an export with complete parent records. Pass errors back rather than dropping a failed row.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/rust-validation/blob/3a6840a1b4d2cd8f3fe49d2b20e1df134fb1c66f/tests/contract.rs) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Add validation before the adapter is called. Include a child of a statement inside an account, with two different kinds of parent.

Keep application policy separate from what a library demonstrates. A key whose nearest location is the statement and whose next location is the account reaches the reader once. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-validation manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Add validation before the adapter is called. Include a child of a statement inside an account, with two different kinds of parent. First propose a failing check. Reverse the two locations while retaining all values. Check that the reader call count stays zero for the rejected input. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Return the malformed fixture, the rejection category and counts from the fake reader.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
