# Archived work

The agent catalog covers maintained projects. Three older repositories were also reviewed. Keep these records for recognizing dependencies in existing work. They do not represent installation recommendations.

## @fjell/migration

[The public release 4.3.2](https://www.npmjs.com/package/@fjell/migration/v/4.3.2) depends on the Fjell 4 line of Core, Lib and Logging. The [repository](https://github.com/fjellgrunn/migration) is archived. Its final working tree differs from the published version. The tarball predates the six guide files.

If a dependency file names this package, identify the caller, reproduce its input and expected output in isolation, and record the exact package version. Do not assume that a similarly named function in another package performs the same conversion. For new transfer work, [start with the bridge](guides/bridge/FJELL_AGENT.json) and [the storage codec](guides/store-codec/agent/use.md). Neither is a drop-in replacement.

> Read the existing transformation as data. List the original key, its parents in order, references and the destination representation. Show how to compare an immutable export with a reconstructed copy. Demonstrate a conflict that must leave the destination intact. Do not perform a live migration.

## getfjell

The [archived workspace](https://github.com/fjellgrunn/getfjell) contains an earlier arrangement of projects. Resolve the individual packages in the consumer's lockfile and follow the current [catalog](llms.txt). Use the [public site](https://getfjell.com/) for the current documentation.

## coordinate

The [archived repository](https://github.com/fjellgrunn/coordinate) had no commits at review. For questions about containment start with the [key types](guides/types/agent/api.md) and the [portable specification](guides/specification/AGENTS.md).
