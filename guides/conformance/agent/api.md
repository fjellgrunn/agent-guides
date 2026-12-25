# Source map · conformance

Follow the source paths in the checked revision and the setup instructions for this project.

## Start here

- [`check.py`](https://github.com/fjellgrunn/conformance/blob/9e24c47ca3addb82b6298b2a47f1940ba3d426b6/check.py) · file
- [`relay.py`](https://github.com/fjellgrunn/conformance/blob/9e24c47ca3addb82b6298b2a47f1940ba3d426b6/relay.py) · file
- [`revisions.json`](https://github.com/fjellgrunn/conformance/blob/9e24c47ca3addb82b6298b2a47f1940ba3d426b6/revisions.json) · file

Read the three revision sets and compare the entire harness output across implementations. The relay separately tests reading another implementation's output, which local round trips can miss.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [Open `check.py`](https://github.com/fjellgrunn/conformance/blob/9e24c47ca3addb82b6298b2a47f1940ba3d426b6/check.py)

The [reference file](https://github.com/fjellgrunn/conformance/blob/9e24c47ca3addb82b6298b2a47f1940ba3d426b6/check.py) comes from `9e24c47ca3addb82b6298b2a47f1940ba3d426b6`. Its SHA-256 is `008d0cde2c010568ed88d2776f4e4d68c395a4e254cc6e2de19c0bad61fcbbd5`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Change the expected owner in a disposable fixture while preserving the row count. The comparison must fail on that distinction.

[Run the source checks](verify.md) · [Plan an integration](use.md)
