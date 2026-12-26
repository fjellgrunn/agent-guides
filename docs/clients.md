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

## Review two components together

Suppose a Node.js application writes entry `0` to disk and reads it through a different process. You want to check whether the file lookup preserves the key built by the caller. Start in this checkout with the [books example](https://github.com/fjellgrunn/books/tree/v0.4.0/examples/node) beside it.

```sh
python3 guide.py discover npm ../books/examples/node/package-lock.json
python3 guide.py brief npm ../books/examples/node/package-lock.json types lib-fs
```

Find the two versions in the output. The example uses `@fjell/types` 5.0.0. Its guide lives under `earlier/types/5.0.0/`. An agent reading the default guide for the most recent version could make a claim about an API this project cannot call. The brief selects an exact guide for each package using [dependency discovery](format.md#dependency-discovery).

Give the output and a concrete request to your assistant.

> Account A and account B each have an entry numbered 0. Read the code that builds the key and the path that opens the file. Identify what must be unique, propose a test that restarts the reader and show how to check that replacing A keeps B unchanged. Stop after the proposal.

A useful reply names the caller, preserves the parent as well as the local identifier and checks the stored results after a fresh open. A passing test against a process-local map alone would miss path collisions on disk. If the assistant only has the brief, it should ask for the caller or describe the proposed check as a prediction.

**When selection stops.** If the lock contains two copies of `@fjell/types`, the command refuses to choose one. Inspect which copy the caller resolves. Read the matching guide with `--version` and compare it with the actual declaration. A missing ID, an integrity mismatch or a source revision outside the catalog also stops the entire brief.

For Python, the book's `requirements.txt` includes `first.txt`. Check that file separately. For Rust, the book's own application appears as an unrecognized local package. A partial-input notice counts parser warnings and other unmatched records. It does not copy their contents. Only selected public guide data and the matching evidence enter the brief. Before sharing, review the output for relevance and follow the application's policy on source disclosure.

## Take one skill into a project

For a repeated task, export only the component the application uses. A skill packages a short set of instructions and a few local references that a compatible client can load when the task matches. Use Python 3.11 or later from this checkout. Choose a new output filename.

```sh
python3 guide.py read rust-lib-sql --section skill
python3 guide.py export-skill rust-lib-sql ./fjell-rust-lib-sql.zip
python3 -m zipfile -l ./fjell-rust-lib-sql.zip
```

The first command shows the shipped workflow. The second writes a ZIP and prints its SHA-256. It cannot overwrite an existing file. Use `--version` for an earlier documented version. The ZIP contains only a folder named `fjell-rust-lib-sql` with `SKILL.md` and five files in `references/`. No scripts, credentials, hooks or automatic installation are included. The description helps a client select the right skill. Markdown links work inside the folder. The JSON contract retains its original package paths.

1. Inspect all six files in a fresh directory. Compare the name, version or Git revision to the project's resolved dependency. Check what this client and project allow an agent to run.
2. For Claude Code, copy the reviewed `fjell-rust-lib-sql` folder to the project's `.claude/skills/` directory. For Codex, use `.agents/skills/`. Keep one version per skill name. If a folder already exists, review the differences first. Start a fresh session where necessary.
3. Try the prompt below. Ensure the agent finds the correct trait, cites a real method and proposes a way to observe a rollback. Inspect every proposed write. Keep the fixture local.
4. Remove the copied folder to retire the skill. If a client cannot load a local skill, attach the Markdown brief to a conversation instead. No local service is necessary.

> Use the fjell-rust-lib-sql skill. Identify the checked-out Store implementation and its revision. Show how to test whether a rolled-back transaction leaves entry 0 unchanged under both accounts. Cite a public method and name the database engine that would actually run. Stop before writing any files.

The same steps work for `cache`, `python-core` and other component IDs. An exported skill is a snapshot. After changing a dependency, repeat discovery and review the new skill before replacing the old one.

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
