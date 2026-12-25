# Source map · @fjell/mcp 0.1.0

Resolve `@fjell/mcp` in the consuming workspace. Check the exact export map, declarations and ESM entry point before generating an import.

## Start here

- [`service`](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/src/index.ts#L92) · declaration
- [`MAX_FRAME`](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/src/index.ts#L169) · declaration

Use the server's stdio conversation to list tools and exercise the argument schema before returning a result. Keep the startup input fixed and standard output reserved for protocol messages.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`official MCP client handshake and read-only tools`](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/tests/mcp.test.mjs#L26)
- [`fixed project, negotiation, readiness and exact argument checks`](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/tests/mcp.test.mjs#L62)
- [`bounded framing recovers on next line, even at split UTF-8 boundaries`](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/tests/mcp.test.mjs#L112)
- [`no paths or project data in startup error`](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/tests/mcp.test.mjs#L132)
- [`server version follows the package and malformed notifications do not advance the handshake`](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/tests/mcp.test.mjs#L143)
- [`the 64 KiB payload limit excludes the entire line ending`](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/tests/mcp.test.mjs#L165)

The [reference file](https://github.com/fjellgrunn/mcp/blob/d4eedc414e31592d69abdc8205fca03e82329894/tests/mcp.test.mjs) comes from `d4eedc414e31592d69abdc8205fca03e82329894`. Its SHA-256 is `1933d3532cac1cba5d9ba5577b50117311458224d6ca33da21d08553d75b5ae6`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Supply an unknown tool name or a path argument outside its schema. Check the protocol error and verify that no file selection changed.

[Run the source checks](verify.md) · [Plan an integration](use.md)
