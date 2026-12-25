# Using fjell-node-examples 0.2.0 with an agent

A consumer needs to know what an installed package does at a particular version. A runnable isolated example is stronger evidence than a repository import.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `scripts/run.mjs`, `recipes.json`. Use the project as a demonstration. Inspect its pinned dependencies before applying any example to an application.

Read a case with --describe before running it. Use --json for its structured observation. Keep the package version, program digest and lock digest together when comparing reports.

**Skip it when appropriate.** Skip this lab when the application already has an equivalent reproducer on the same package and runtime.

**First test.** Use the report verifier on an altered copy of the digest. Require a mismatch. Never revise the stored observation to hide an unexpected output.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
