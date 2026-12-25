# Use Fjell with a coding assistant

## Claude Code

Open a trusted project. Put the guide checkout beside it or attach the selected files. Keep the first request read-only.

> Read the lockfile and the guide for this component. Identify the package revision, public type and actual caller. Quote one reason to skip the library. Give me the smallest fixture that exposes a mixed-up parent key. Stop after proposing the test.

If the scope makes sense in a disposable checkout, move on to the change.

> Add a regression in the named test file. Run it before editing the caller. Explain the failure and make the smallest change that fixes it. Run the test and the existing suite. Report commands, results and remaining assumptions. Leave manifests and remote systems alone.

The [selection skill](../skills/fjell-guide/SKILL.md) is a reusable starting point. Retain the checkout so relative links work.

## ChatGPT

Attach the contract, one public declaration and a small synthetic input. Use `python3 guide.py prompt rust-lib-sql` for a component-specific request. A chat without project access can still propose a meaningful test.

> Read the SQLite example and Store trait. Predict the final values after an accepted replacement and a stale write. What should I check on a fresh connection? Give a command and show what would count as a failure. Distinguish the predicted outcome from what you can verify here.

Supply the actual transcript and changed lines, omitting customer records, private paths and credentials. Ask for an independent counterexample.

## Local MCP

Use a client that supports a local MCP server over standard I/O. Replace the paths with a Python 3.11+ executable and the absolute path to the reviewed script. This example uses the configuration shape accepted by clients with an `mcpServers` section.

```json
{
  "mcpServers": {
    "fjell": {
      "command": "/absolute/path/to/python3",
      "args": ["/absolute/path/to/agent-guides/guide.py", "mcp"]
    }
  }
}
```

Start a new session and list the two tools. A hosted chat may have no connection to a local process. Use the file workflow above in that case.

| Tool | Example input | Response |
| --- | --- | --- |
| `find_fjell` | `{"language":"rust","query":"sql"}` | JSON text with up to eight components and `nextOffset`. Pass that offset with the same filters for the next page. |
| `read_fjell` | `{"id":"rust-lib-sql","section":"api"}` | One text section. The default is the JSON contract. |
| `read_fjell` | `{"id":"types","version":"5.0.0","section":"prompt"}` | A prompt for an exact earlier version. An unsupported version returns an error. |

Available sections are `contract`, `start`, `api`, `use`, `verify`, `skill` and `prompt`. Search requires all words and ignores case.

The tools read the bundled catalog only. There is no file path argument, dependency installation, telemetry or external HTTP listener. `discover` and `check` are separate CLI commands because they inspect a chosen project.
