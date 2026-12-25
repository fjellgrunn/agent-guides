# Find the right guide for a caller

Start from the operation and runtime language. The package name `fjell-core` occurs in two ecosystems. A shared name cannot identify the right API.

```sh
python3 guide.py list --query fjell-core --language python
python3 guide.py list --query fjell-core --language rust
python3 guide.py read python-core --section api
python3 guide.py read rust-core --section api
```

Compare the two public interfaces with the actual imports in the caller. If the project has an exact dependency file, use [discovery](../docs/format.md#dependency-discovery) to select the right guide. Ask the agent to explain the smallest check that distinguishes two plausible implementations.

> I need to verify one copy from a source store into an empty destination. Compare the two language guides. Which interface does my caller actually use? Cite the exact operation, one reason to skip the component and a test that would detect a changed source. Stop before editing.

For a first trial, [choose a prepared review](../examples/reviews/README.md). For more context see [client setup](../docs/clients.md) and the [selection playbook](../skills/fjell-guide/SKILL.md).
