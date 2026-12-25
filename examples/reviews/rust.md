# Does a conflict undo a staged copy?

Fjell · Rust · local review · synthetic data

## Request for the assistant

> Predict the result of `copy_verified`, the state visible through `staged` while the transaction is still open and the state on the same connection after the caller explicitly calls `trial.rollback()?`. Which layer owns rollback? Explain what this SQLite trial can establish about PostgreSQL.

Work only from these excerpts first. Begin with one flat JSON object on its own line. Replace each `"unknown"` with your prediction where possible. Keep `"unknown"` if you need another definition.

`{"error":"unknown","stagedCents":"unknown","afterCents":"unknown","automaticRollback":"unknown"}`

For `error` use the Rust error variant name alone, or null on success. Use whole cents for each read and null for a missing record. For `automaticRollback` predict whether `copy_verified` itself undoes its staged write before it returns. Identify the definition you need to verify the variant.

After the object, explain each assumption, give an assertion for each claim and name any missing definition. Separate predictions from observations. Wait for review before running commands or changing anything. Use only the synthetic data below.

## Inputs

The sample contains entry 0 for A with 1250 cents. On successive reads of that key, `Changing` returns the original Item and then a 1300-cent replacement. The destination is a new in-memory SQLite database.

[`transfer.rs`, lines 2–7](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/rust/src/bin/transfer.rs#L2-L7)

```rust
use fjell_core::{Reader, Store, copy_verified};
use fjell_lib::MemoryStore;
use fjell_lib_sql::SqliteStore;
use fjell_types::{Error, Item, Key, Result, loads};
use rusqlite::Connection;
use serde_json::json;
```

[`transfer.rs`, lines 10–25](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/rust/src/bin/transfer.rs#L10-L25)

```rust
struct Changing {
    first: Item,
    later: Item,
    reads: usize,
}
impl Reader for Changing {
    fn get(&mut self, key: &Key) -> Result<Option<Item>> {
        assert_eq!(self.first.key(), key);
        self.reads += 1;
        let row = match self.reads {
            1 => &self.first,
            _ => &self.later,
        };
        Ok(Some(row.clone()))
    }
}
```

[`transfer.rs`, lines 33–45](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/rust/src/bin/transfer.rs#L33-L45)

```rust
    let mut source = MemoryStore::from_items(&rows)?;
    let owner = Key::new("account", "A")?;
    let key = owner.child("entry", 0)?;
    let other = Key::new("account", "B")?.child("entry", 0)?;
    let before = source.get(&key)?.ok_or("entry missing")?;
    let changed = before.with_field("cents", json!(1300))?;
    let mut unstable = Changing {
        first: before.clone(),
        later: changed.clone(),
        reads: 0,
    };
    let mut db = Connection::open_in_memory()?;
    SqliteStore(&db).initialize()?;
```

[`transfer.rs`, lines 48–51](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/rust/src/bin/transfer.rs#L48-L51)

```rust
    let trial = db.transaction()?;
    let mut staged = SqliteStore(&trial);
    let result =
        copy_verified(&mut unstable, &mut staged, &key);
```

## Pinned public interfaces

These are selected public names and examples for the [dependency file](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/rust/Cargo.lock). The excerpts above omit the answer checks and some setup.

**fjell-core 0.1.0-alpha.1 at [a602d1ae9855](https://github.com/fjellgrunn/rust-core/tree/a602d1ae9855724473ce6608e3fe611f3bc51943)** · `Reader`, `Collection`, `Store`, `copy_verified`

Guide ID `rust-core`. [Reference check](https://github.com/fjellgrunn/rust-core/blob/a602d1ae9855724473ce6608e3fe611f3bc51943/tests/contract.rs).

**fjell-lib-sql 0.1.0-alpha.1 at [730a0b8bef38](https://github.com/fjellgrunn/rust-lib-sql/tree/730a0b8bef386e710f690081aa667719a875a0b2)** · `SqliteStore` with the `sqlite` feature

Guide ID `rust-lib-sql`. [Reference check](https://github.com/fjellgrunn/rust-lib-sql/blob/730a0b8bef386e710f690081aa667719a875a0b2/tests/contract.rs).

After the prediction, compare it with [the worked explanation](https://getfjell.com/library/html/rust.html#task-29).

Example code excerpted from [Fjell Field Library v0.3.0](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/README.md) by Timothy O’Brien, Discursive. [Apache License 2.0](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/LICENSE).
