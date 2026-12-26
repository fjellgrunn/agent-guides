# Offline edits and exact owner cuts in Rust · fjell-sync 0.2.0

Reconcile an offline edit or ask which failures are confirmed across disjoint owner snapshots.

## Check the fit

An always-online form with an atomic conditional write and no offline queue can use the store's native revision check.

The host authenticates each issuer, rechecks live permissions, persists receipts and restores trusted snapshots after restart.

## Locate the implementation

Use Cargo.lock and cargo metadata to locate the selected crate source. Check the Git revision and active features, including transitive features. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/rust-sync/tree/a44bfa702567fe746c7b7b89f079ba32b4ea63e7). Use the matching guide as an external reference.

Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

## Start with the public surface

`start`, `checkout`, `edit`, `reconcile`, `read1::Provider::new`, `read1::Provider::accept`, `read1::Provider::merge`, `read1::Provider::read`

Use the updated authority returned by reconciliation. Test a valid replay, reused ID with changed intent and an unauthorized attempt. Keep persistence outside the deterministic state transition. Bind each reader to one grant, use exact owner revisions and invalidate dependent claims when support changes.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/rust-sync/blob/a44bfa702567fe746c7b7b89f079ba32b4ea63e7/tests/cut.rs) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Replay the seven synthetic Build 84 cuts. Also retry an identified offline edit.

Keep application policy separate from what a library demonstrates. Linux r3 withdraws Linux 1 while retaining Mac 2. The count stays two. A repeated edit preserves the first accepted outcome. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-sync manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Replay the seven synthetic Build 84 cuts. Also retry an identified offline edit. First propose a failing check. Revoke the grant before continuing a read or replaying an edit. Do not return protected metadata or apply a second change. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Report revisions, confirmed counts, gaps, withdrawals and the number of committed effects. Use synthetic data.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
