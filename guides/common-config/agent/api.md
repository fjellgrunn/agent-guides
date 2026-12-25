# Source map · @fjell/common-config 1.1.45

Resolve `@fjell/common-config/esbuild/cli` from the development workspace. Review package.json for the subpath exports.

## Start here

- [`createCliConfig`](https://github.com/fjellgrunn/common-config/blob/d8e34f8afc0e9742d25d619980f5ed47a62af6f0/esbuild-cli.js#L16) · declaration

Import the CLI helper from @fjell/common-config/esbuild/cli. Inspect external modules and the output entry after esbuild runs. A successful bundle inside a monorepo can still hide a missing runtime dependency.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`esbuild config factories`](https://github.com/fjellgrunn/common-config/blob/d8e34f8afc0e9742d25d619980f5ed47a62af6f0/tests/esbuild-config.test.js#L20)
- [`preserves nested paths when all entries share a subdirectory`](https://github.com/fjellgrunn/common-config/blob/d8e34f8afc0e9742d25d619980f5ed47a62af6f0/tests/esbuild-config.test.js#L21)
- [`createCliConfig strips builder-only options that esbuild rejects`](https://github.com/fjellgrunn/common-config/blob/d8e34f8afc0e9742d25d619980f5ed47a62af6f0/tests/esbuild-config.test.js#L34)
- [`createLibraryConfig strips builder-only options`](https://github.com/fjellgrunn/common-config/blob/d8e34f8afc0e9742d25d619980f5ed47a62af6f0/tests/esbuild-config.test.js#L52)
- [`createReactConfig strips builder-only options`](https://github.com/fjellgrunn/common-config/blob/d8e34f8afc0e9742d25d619980f5ed47a62af6f0/tests/esbuild-config.test.js#L66)

The [reference file](https://github.com/fjellgrunn/common-config/blob/d8e34f8afc0e9742d25d619980f5ed47a62af6f0/tests/esbuild-config.test.js) comes from `d8e34f8afc0e9742d25d619980f5ed47a62af6f0`. Its SHA-256 is `2ee3eda30d2243f74fb5e5c648356dff3fd13cd3957c1903973dc1f0d0649f4c`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Remove a required external dependency in an isolated copy. The test must expose any dependency accidentally supplied by the source workspace.

[Run the source checks](verify.md) · [Plan an integration](use.md)
