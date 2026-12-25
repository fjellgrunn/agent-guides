# Filesystem in Python · fjell-lib-fs 0.1.0a1

A file name is a physical representation of an address. The first writer's content and full parent path must survive both restart and retry.

## Check the fit

A transient computation with no reopen requirement can use the in-memory store.

Test on the filesystem and process model you intend to use. Cross-process locking, crash recovery and network mounts require separate evidence.

## Locate the implementation

In a wheel use the package's guides directory. In a source checkout start at the repository root. Verify the distribution with importlib.metadata before importing application code. The expected entry in the distributed project is `fjell_lib_fs/guides/AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/python-lib-fs/tree/0fe32363c9d360e31f6ad09454b572d5aa213c83). Use the matching guide as an external reference.

This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

## Start with the public surface

`FileStore`, `save_snapshot`

Resolve a path using the store and a synthetic key, then reopen in another instance. A complete snapshot export and a conditional single-record change have different failure cases. Test both if the application uses both.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/python-lib-fs/blob/0fe32363c9d360e31f6ad09454b572d5aa213c83/tests/test_contract.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Create two entries numbered 0 under different owners in a fresh temporary directory. Reopen the store and verify both contents.

Keep application policy separate from what a library demonstrates. The two locations remain distinct after reopen and A's original value is readable. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-lib-fs manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Create two entries numbered 0 under different owners in a fresh temporary directory. Reopen the store and verify both contents. First propose a failing check. Race two creates for the same address with different amounts. Require a single winner and an unchanged winner on a subsequent duplicate. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Report a directory-relative layout, the two results and the read after reopening. Discard only the test directory.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
