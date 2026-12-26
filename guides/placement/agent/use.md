# Verified snapshot placement in TypeScript · @fjell/placement 0.1.0

Keep a versioned PostgreSQL snapshot available through selective S3 range reads with a verified SQL rollback.

## Check the fit

A small, frequently edited table can stay in PostgreSQL.

The trusted host authorizes each partition, Item and view. PostgreSQL remains the only write authority. Object versions must be retained.

## Locate the implementation

Match the immutable archive, lockfile and ESM declarations in the consuming installation. The expected entry in the distributed project is `AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/placement/tree/c2fd160f671718169098a72f0d89318432720d1e). Use the matching guide as an external reference.

Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

## Start with the public surface

`PostgresPlacement`, `S3Objects`, `install`, `PlacementError`

Start with a sealed, closed snapshot. Compare complete Items and named views before activating the cold route. Keep reclamation separate.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/placement/blob/c2fd160f671718169098a72f0d89318432720d1e/tests/integration.test.mjs) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Move a synthetic partition to a snapshot. Read the projection for record 0 twice, fetch the full record and roll back.

Keep application policy separate from what a library demonstrates. The projected bytes and revision match the SQL result. The second lookup uses the projection. A full read after rollback returns every original field. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed @fjell/placement manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Move a synthetic partition to a snapshot. Read the projection for record 0 twice, fetch the full record and roll back. First propose a failing check. Correct the snapshot during an object read. The stale controller must fail with CONFLICT and the new revision must remain in SQL. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Report revision, transfer and range byte counts, cache behavior and rollback equality. Omit credentials, private keys and complete records.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
