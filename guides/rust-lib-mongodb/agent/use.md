# MongoDB in Rust · fjell-lib-mongodb 0.1.0

A document-level conditional write can protect an Item while multiple clients race to edit it.

## Check the fit

Use the existing collection API if the data has no need for the Fjell envelope or address checks.

Document-level atomicity does not freeze a multi-page export. Measure access paths and choose an appropriate snapshot outside the adapter.

## Locate the implementation

Use Cargo.lock and cargo metadata to locate the selected crate source. Check the Git revision and active features, including transitive features. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/rust-lib-mongodb/tree/b254b20370e0614f7366bd2e2b98f822489117bc). Use the matching guide as an external reference.

Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

## Start with the public surface

`MongoStore`

Initialize a disposable collection first. Import the matching store and collection traits. Use two independent writers and observe which guarded replacement commits before reading the ordered children.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/rust-lib-mongodb/blob/b254b20370e0614f7366bd2e2b98f822489117bc/tests/store.rs) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Use a disposable database. Capture one document in two clients, then race different replacements against the same observed content.

Keep application policy separate from what a library demonstrates. One replacement wins and readback agrees with that result. List children under a second parent and verify no overlap. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-lib-mongodb manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Use a disposable database. Capture one document in two clients, then race different replacements against the same observed content. First propose a failing check. Submit the stale delete from the losing client. It must not delete the winner. Exercise a malformed stored identity in a separate isolated fixture. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Report driver and server versions, matched counts and a post-race read. Never publish a connection string.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
