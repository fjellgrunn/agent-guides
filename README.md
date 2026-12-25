[![Fjell agent guides. A radio on a desk above the fjord.](docs/cover.jpg)](https://getfjell.com/agents.html#component-guides)

# Fjell guides for coding agents

**Ask about an operation. Find the component in the language you use. Check one failure before accepting the change.**

This repository is a local reference for 96 Fjell libraries, applications and projects. Each component has a decision guide, a machine-readable contract, a source map, a playbook and a verification procedure. The reader needs Python 3.11 or later and its standard library. It works offline after checkout.

[Reader guide](AGENTS.md) · [Component index](llms.txt) · [Structured catalog](index.json) · [File format](docs/format.md) · [Client setup](docs/clients.md) · [Books](https://github.com/fjellgrunn/books) · [Archive notes](ARCHIVE.md)

## Try one review without sharing your project

Open **[Practice with a coding agent](https://getfjell.com/agent-docs/reviews/practice.html)** or open `examples/reviews/practice.html` from the extracted download. Choose a language, copy the exercise, then paste just the predicted JSON into the page. The comparison runs locally without calling a model. Each field leads to an assertion to inspect.

For a chat without tools, give Claude Code or ChatGPT **one** small file. Each contains a request and code from the third edition books. Compare the prediction with [the answers and runnable checks](examples/reviews/README.md).

- [Node.js](examples/reviews/node.md) · Will a second create with a different amount change either account?
- [Python](examples/reviews/python.md) · Which edits will reach storage?
- [Rust](examples/reviews/rust.md) · What survives a conflict inside SQLite?

If you use a coding agent in the terminal, try the same review with the CLI. Save the agent’s JSON object alone in a new file named `prediction.json`. Choose `node`, `python` or `rust` in both commands.

```sh
python3 guide.py practice node
python3 guide.py practice node --check < prediction.json
```

Read [how to interpret a comparison](examples/reviews/README.md) before treating any prediction as evidence.

## Start with a question

A registration numbered zero exists under two teams. A coding assistant proposes using the registration number as a cache key. Which evidence would convince you that another team cannot receive the answer?

```sh
git clone https://github.com/fjellgrunn/agent-guides
cd agent-guides
python3 guide.py list --query cache --language typescript
python3 guide.py list --query PostgresStore --language rust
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

### Give a chat only the relevant context

Choose one to four IDs from discovery. These examples use the [third edition book examples](https://github.com/fjellgrunn/books/tree/v0.3.0/examples) in a sibling `books` folder. Pick the stack you want to try.

```sh
python3 guide.py brief npm ../books/examples/node/package-lock.json types lib-fs
python3 guide.py brief pip ../books/examples/python/requirements.txt python-schema python-store-codec
python3 guide.py brief cargo ../books/examples/rust/Cargo.lock rust-types rust-lib-sql
```

The result is a short, read-only review request with each matched guide's public names, boundaries and tests. Add your intended behavior and paste the result into ChatGPT or Claude Code. Keep the dependency file local. [See how a second copy can change the answer](docs/clients.md#review-two-components-together).

### Check an archive

Inspect a local package without installing or running it.

```sh
python3 guide.py artifact types /path/to/fjell-types-5.0.1.tgz --npm-integrity
```

For local builds and Python or Rust packages, [use the appropriate archive check](docs/maintenance.md#check-an-archive-without-installing-it). Report the artifact, version and whether the result includes registry integrity. Keep the consumer's own tests in the review.

The [documentation template 1.0.50](https://github.com/fjellgrunn/docs-template/releases/tag/v1.0.50) is a special case. Its package is available as a GitHub release asset. Check its [SHA-512](https://github.com/fjellgrunn/docs-template/releases/download/v1.0.50/fjell-docs-template-1.0.50.tgz.sha512) before installation. The reader checks this download with `python3 guide.py artifact docs-template /path/to/fjell-docs-template-1.0.50.tgz`. An existing project using npm 1.0.48 can request `python3 guide.py read docs-template --version 1.0.48`. Avoid running the 1.0.48 CLI in a working project that has a handwritten `docs.config.js`. The [fix and regression tests](https://github.com/fjellgrunn/docs-template/pull/51) protect that file.

### Export one skill

```sh
python3 guide.py export-skill rust-lib-sql ./fjell-rust-lib-sql.zip
```

This creates one portable folder with a task, supporting references and the exact component contract. [Review and use it in your project](docs/clients.md#take-one-skill-into-a-project). The command leaves client settings alone.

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
