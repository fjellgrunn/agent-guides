# Check whether two Item keys collide

[The two input keys](keys.json) have type `entry`, primary key `0` and the same immediate parent, statement `2026`. The last parent identifies account `A` or `B`. A lookup by entry number or by the pair `(statement, entry)` cannot distinguish them.

## Select the public key type

Run the command for your project from the repository root. Include `--version` when selecting an earlier release.

```sh
python3 guide.py read types --section api
python3 guide.py read python-types --section api
python3 guide.py read rust-types --section api
```

## Verify the lookup

1. In an isolated store, insert values `1250` for account A and `900` for account B. Read both records with the full keys. Assert the values and key types, including numeric zero.
2. Update only A to `1300`. Reading B must still return `900`. Repeat in the opposite insertion order.
3. Change B’s primary key to `1` for the lookup only. An absent record must produce the documented missing result. Capture the keys received by the store and verify that no other account was read.
4. Repeat with the proposed cache key. A test that looks up both values in storage but never exercises a warm cache misses a possible collision.

## Review the implementation

Ask the agent to cite the installed API signature, show the failing assertion for a key that omits the account and check that the corrected lookup keeps the right parent order. If callers have different permissions or use different projections, verify the authorization scope and view separately. A full key alone does not authorize a read.

Use the [result template](receipt.md) to record observations. For more examples, run `python3 scripts/lookup.py key --include-text` in the [fourth edition of the books](https://github.com/fjellgrunn/books/tree/v0.4.0).
