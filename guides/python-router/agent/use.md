# HTTP endpoint in Python · fjell-router 0.1.0a1

A route joins authenticated scope, path parameters and a client body. Decide which values are authoritative before invoking a reader or writer.

## Check the fit

An existing handler with equivalent typed parsing and policy enforcement needs no second routing layer.

Business policy belongs to the service. Installing routing or request-parsing middleware alone cannot enforce containment or projection.

## Locate the implementation

In a wheel use the package's guides directory. In a source checkout start at the repository root. Verify the distribution with importlib.metadata before importing application code. The expected entry in the distributed project is `fjell_router/guides/AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/python-router/tree/7b978cc3b2605e10f9aa390e633394d8adbc7471). Use the matching guide as an external reference.

This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

## Start with the public surface

`Endpoint`

Exercise Endpoint.get with a counting reader. Test access before lookup and check the projection of an allowed result. Independently deny a related record.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/python-router/blob/7b978cc3b2605e10f9aa390e633394d8adbc7471/tests/test_contract.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Read the principal from a trusted request context. Resolve the path and compare any body identity with it before dispatch.

Keep application policy separate from what a library demonstrates. The allowed route for A/0 reaches the correct operation and returns only the fields permitted by the response contract. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-router manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Read the principal from a trusted request context. Resolve the path and compare any body identity with it before dispatch. First propose a failing check. Send a body naming B/0 to the route for A/0. Observe a rejection and zero calls to the writer. Repeat without permission. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Record the handler test, its response shape and call counts, including the denied path.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
