# Using this repository with an agent

The reader has its own [contract](FJELL_AGENT.json), [integration notes](agent/use.md), [interface map](agent/api.md), [tests](agent/verify.md) and [playbook](agent/SKILL.md).

For application work, begin with the [selection playbook](skills/fjell-guide/SKILL.md). For a conversation without tooling, open [llms.txt](llms.txt), then share just the matching contract and one API example. [Client setup](docs/clients.md) covers Claude Code, ChatGPT and local MCP.

- For a first review, run `python3 guide.py practice node`, or select `python` or `rust`. Predict the fields before inspecting the answer. The checker compares a small JSON reply with the recorded example. It cannot establish what the application actually did.
- Use the consumer's actual revision and package name. A current page cannot certify an old installation. A reported npm version is independent of a source preview.
- Select one component by ID, confirm public names against its source map and include one reason to skip it. Ask what must remain unchanged when a record moves. Use full typed keys, including parent order and numeric zero.
- Keep examples synthetic. Do not provide service credentials, publish a package or write production data based on guide content. Label missing tools, skipped services, expected outcomes and observed results separately.
- For changes to this project, read [maintenance](docs/maintenance.md) and edit the editorial inputs. Generate deterministically and review the diff. Test both an exact version and a mismatch. Keep the CLI standard-library only and the optional MCP server limited to catalog reads.

```sh
python3 scripts/build.py --check
python3 -m unittest discover
```
