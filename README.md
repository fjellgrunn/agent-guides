# Fjell guides for coding agents

**Ask about an operation. Find the component in the language you use. Check one failure before accepting the change.**

This repository is a local reference for 96 Fjell libraries, applications and projects. Each component has a decision guide, a machine-readable contract, a source map, a playbook and a verification procedure. The reader needs Python 3.11 or later and its standard library. It works offline after checkout.

[Component index](llms.txt) · [Structured catalog](index.json) · [File format](docs/format.md) · [Client setup](docs/clients.md) · [Books](https://github.com/fjellgrunn/books) · [Archive notes](ARCHIVE.md)

## Start with a question

A registration numbered zero exists under two teams. A coding assistant proposes using the registration number as a cache key. Which evidence would convince you that another team cannot receive the answer?

```sh
git clone https://github.com/fjellgrunn/agent-guides
cd agent-guides
python3 guide.py list --query cache --language typescript
python3 guide.py read cache --section api
python3 guide.py prompt cache
python3 guide.py packet cache > cache-brief.md
```

The last command prepares a self-contained Markdown file for a chat with no project access. Use a new output filename. For a concrete example, [trace a failed shared read](https://getfjell.com/library/html/node.html#task-32). A useful integration test checks the two caller outcomes, any extra rejection, the next successful read and which owner reached storage. The [cache guide](guides/cache/agent/use.md) gives a smaller first task for your application's version.

## Match the installed code

Use an explicit dependency file to start a review. This command reads only that file and the bundled catalog. It runs no package code and does not follow options, network locations or nested requirements files.

```sh
python3 guide.py discover npm /path/to/package-lock.json
python3 guide.py discover cargo /path/to/Cargo.lock
python3 guide.py discover pip /path/to/requirements.txt
```

A match identifies documentation to read. Verify what the application actually loaded. Discover checks individual npm v2/v3 lock entries including nested copies, Git revisions in Cargo.lock, and simple named Git pins in pip requirements. It reports missing, unrecognized or conflicting evidence. [Interpret each result](docs/format.md#dependency-discovery).

```sh
python3 guide.py read types --version 5.0.0 --section use
python3 guide.py check types /path/to/node_modules/@fjell/types
```

The first command selects earlier guidance. The second compares the six guide files with this catalog's default entry and checks manifest identity when available. Pass `--version` to require a particular documented version. An older package can lack the files. Use the matching guide here as a separate reference and check the actual public exports.

## Choose your workflow

| You have | A useful starting point |
| --- | --- |
| Claude Code or a project-aware assistant | Give it the [task instructions](skills/fjell-guide/SKILL.md), the exact dependency file and one expected outcome. |
| ChatGPT with file attachments | Attach one contract, the matching API excerpt and a small synthetic input. Ask for a test and an explanation of what remains unknown. |
| A client supporting MCP over standard I/O | Start `python3 guide.py mcp`. The [two read-only tools](docs/clients.md#local-mcp) search and read the bundled files. |
| A build or review pipeline | Read [index.json](index.json) and [the contract schema](fjell-agent.schema.json). Verify the selected file hashes and the source revision. |
| No agent or Python | Open [the Markdown index](llms.txt) and read the matching set in [guides](guides). |

### Try a bounded review

[Work through a two-team fixture](examples/README.md). Then compare the paths for [TypeScript](guides/types/agent/api.md), [Python](guides/python-types/agent/api.md) and [Rust](guides/rust-types/agent/api.md). The expected identity persists across languages. The constructors, error types and supported storage adapters differ.

## Maintain the guides

```sh
python3 scripts/build.py --check
python3 -m unittest discover
sha256sum --check --quiet SHA256SUMS
```

The [maintenance guide](docs/maintenance.md) covers the editorial inputs, how to add a component, checking a packed distribution and reporting a mismatch. The source revision and example digest on a guide describe evidence, independently of which version of an application you installed. Source previews and reference projects carry no registry publication claim.

Apache License 2.0. See [LICENSE](LICENSE).
