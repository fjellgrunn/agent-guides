# Guide reader interfaces

The [index](../index.json) describes the available packages. The [reader's own contract](../FJELL_AGENT.json) stays outside that index. This lets an application search 102 Fjell components without selecting the search tool as an application dependency.

| Input | Interface | Output |
| --- | --- | --- |
| A stack and optional prediction | `python3 guide.py practice rust`, then `python3 guide.py practice rust --check < prediction.json` | The Markdown exercise, then a field comparison with the recorded example |
| Words and an optional language | `python3 guide.py list --query core --language python --json` | Matching IDs and public names |
| One ID and optional exact version | `python3 guide.py read types --version 5.0.0` | One verified component contract |
| One lockfile or set of requirements | `python3 guide.py discover npm /path/to/package-lock.json` | Individual dependency matches, ambiguity counts and warnings |
| Selected IDs and one dependency file | `python3 guide.py brief npm /path/to/package-lock.json types lib-fs` | A scoped Markdown review request, or an error if an ID cannot be selected |
| Local standard input and output | `python3 guide.py mcp` | The read-only MCP tools `find_fjell` and `read_fjell` |

Use the [format reference](../docs/format.md) for package locations and evidence. For a matching source example, open the [reader and MCP tests](https://github.com/fjellgrunn/agent-guides/blob/b902186b3be741827c570ed31419692151ee1577/tests/test_guides.py). The command line also exposes [single-file packets and portable skills](../docs/clients.md) and [local archive verification](../docs/maintenance.md). No service credentials are needed.
