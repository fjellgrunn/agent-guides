# HTTP endpoint in Rust · fjell-router 0.1.0-alpha.1

A route joins authenticated scope, path parameters and a client body. Decide which values are authoritative before invoking a reader or writer.

## Check the fit

An existing handler with equivalent typed parsing and policy enforcement needs no second routing layer.

Business policy belongs to the service. Installing routing or request-parsing middleware alone cannot enforce containment or projection.

## Locate the implementation

Use Cargo.lock and cargo metadata to locate the selected crate source. Check the Git revision and active features, including transitive features. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/rust-router/tree/6f4b3e274ac1b4edabcd86568efbf7112e12c906). Use the matching guide as an external reference.

This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

## Start with the public surface

`Endpoint`

Configure a reader and request-specific policy. Exercise get with a denied parent and an allowed record with a hidden reference. Confirm the policy runs before the denied lookup.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/rust-router/blob/6f4b3e274ac1b4edabcd86568efbf7112e12c906/tests/contract.rs) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Read the principal from a trusted request context. Resolve the path and compare any body identity with it before dispatch.

Keep application policy separate from what a library demonstrates. The allowed route for A/0 reaches the correct operation and returns only the fields permitted by the response contract. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-router manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Read the principal from a trusted request context. Resolve the path and compare any body identity with it before dispatch. First propose a failing check. Send a body naming B/0 to the route for A/0. Observe a rejection and zero calls to the writer. Repeat without permission. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Record the handler test, its response shape and call counts, including the denied path.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
