# Review a roster edit with an agent

Use [the two keys](keys.json). Both refer to a registration numbered zero in the 2026 season. The season names and numeric IDs agree, yet these are separate records.

1. Ask the agent to predict the collision before sharing a proposed implementation.
2. Pick a language and look up the type it should use. Copy the cited public signature from the exact consumer version.
3. Ask the agent to implement the smallest isolated test. Change the registration for Harbor, then read both teams again. Verify the other team keeps its original value.

```sh
python3 guide.py read types --section api
python3 guide.py read python-types --section api
python3 guide.py read rust-types --section api
```

> The application currently indexes registrations by the local number. In a disposable test, load these two keys. Which values collide? Show me the failing assertion. Propose a fix using the public key representation in my selected library and preserve numeric zero. Verify both insertion orders. Which additional assertion proves that a request for the other team never reached the reader?

### What a good review observes

The immediate parent is a season. A key built from only that season and local number still collides. The grandparent distinguishes the teams. The cache may also need a view name and authorization scope. A complete storage key alone cannot establish permission.

A strong test uses different stored values, makes an edit, changes teams and repeats the read. Require one observation of what the caller received and one of which keys the reader saw. Add a historical appearance pointing to the same registration and preserve its recorded shirt number during the edit.

### Try the worked examples

In the [Field Library](https://github.com/fjellgrunn/books) follow the setup for your stack. Use `python3 scripts/lookup.py roster --include-text` in the third edition to find the relevant chapters, or open the [Rust correction](https://getfjell.com/library/html/rust.html#task-20) and [Python policy](https://getfjell.com/library/html/python.html#task-21). The [answer template](receipt.md) separates the observed result from unresolved assumptions.
