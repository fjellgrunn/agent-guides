# Remote reader in Rust · fjell-client-api 0.1.0-alpha.1

A caller can construct a valid-looking but wrong URL when a parent contains punctuation or a local ID is zero. Centralize that translation.

## Check the fit

An existing generated client which already enforces the same rules may need just a regression test.

The application owns the allowed origin, authentication, deadlines and retry policy. A URL builder cannot decide whether a write can be replayed.

## Locate the implementation

Use Cargo.lock and cargo metadata to locate the selected crate source. Check the Git revision and active features, including transitive features. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/rust-client-api/tree/e580172809e3701b54402ae8a73379f7b63ae33b). Use the matching guide as an external reference.

This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

## Start with the public surface

`Client`

Inject a recording send closure. Use the Reader trait to exercise decoding. Match Ok(None) separately from a failing transport or a mismatched key and test that distinction at the service edge.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/rust-client-api/blob/e580172809e3701b54402ae8a73379f7b63ae33b/tests/contract.rs) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Use a recording transport. Issue a contained read where the account text includes a slash and the child number is 0. Verify the returned address.

Keep application policy separate from what a library demonstrates. The transport receives one request with the slash encoded within one segment and the final zero preserved. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-client-api manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Use a recording transport. Issue a contained read where the account text includes a slash and the child number is 0. Verify the returned address. First propose a failing check. Make the response carry the key of a different account. Require rejection at the client boundary before state or cache changes. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Return a sanitized method and path, transport count and the test for a conflicting response.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
