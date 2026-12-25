# Using fjell 0.1.0-alpha.2 with an agent

Use the Rust integration crate to test how a single key type crosses several optional backends in one dependency graph.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Cargo.toml`, `src/lib.rs`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Inspect re-exports, explicit backend features and the exact revisions of the shared traits. Use cargo tree to explain why two types with the same spelling might fail to unify.

**Skip it when appropriate.** Choose the individual crate for a service that only needs one interface. Enable only features the service actually uses.

**First test.** Test a stale replacement and retain the winning record. Check the dependency graph for duplicate revisions of shared types.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
