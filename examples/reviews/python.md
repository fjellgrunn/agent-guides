# Which edits should reach storage?

Fjell · Python · local review · synthetic data

## Request for the assistant

> Consider three independent edits. Submit an A edit that also changes its memo, submit a B edit for one cent, then submit a valid change of A to zero cents. For each, predict whether `Observed.replace` runs and what the two reads should return. Name the extra assertion that distinguishes refusal before a write from a change undone afterwards. What would happen to a Boolean amount at the policy check?

Work from these excerpts first. Separate predictions, assumptions and observations. If you need more context, name the precise definition you would inspect. Stop after the proposal. No commands, source changes, service access or customer data are needed.

## Inputs

The sample contains entry 0 for A with 1250 cents and entry 0 for B with 900 cents. The library takes a store and a write policy. The test double records every attempted replacement before delegating.

[`policy.py`, lines 12–24](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/python/policy.py#L12-L24)

```python
ACCOUNT = Key("account", "A")
KEY = ACCOUNT.child("entry", 0)
OTHER = Key("account", "B").child("entry", 0)
LIMIT = 2**53 - 1


def candidate(row: Item, cents: int) -> Item:
    value = row.to_dict()
    value["cents"] = cents
    value["events"]["updated"]["at"] = (
        "2026-01-02T00:00:00.000Z"
    )
    return Item(value)
```

[`policy.py`, lines 28–38](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/python/policy.py#L28-L38)

```python
def may_replace(before, after):
    if before is None or after is None:
        return False
    if before.key.kt != "entry":
        return False
    if before.key.parent() != ACCOUNT:
        return False
    cents = after.to_dict().get("cents")
    if type(cents) is not int or abs(cents) > LIMIT:
        return False
    return candidate(before, cents) == after
```

[`policy.py`, lines 44–51](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/python/policy.py#L44-L51)

```python
class Observed(MemoryStore):
    def __init__(self):
        super().__init__(sample())
        self.changes = []

    def replace(self, expected, replacement):
        self.changes.append(expected.key)
        super().replace(expected, replacement)
```

[`policy.py`, lines 62–67](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/python/policy.py#L62-L67)

```python
def main():
    store = Observed()
    library = Library(store, may_replace)
    before = library.get(KEY)
    other = library.get(OTHER)
    assert before is not None and other is not None
```

## Pinned public interfaces

These are selected public names and examples for the [dependency file](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/examples/python/first.txt). The excerpts above omit the answer checks and some setup.

**fjell-types 0.1.0a1 at [deb16285d7f5](https://github.com/fjellgrunn/python-types/tree/deb16285d7f57ea5e4dc99bd98cae6e60ede4511)** · `Key`, `Location`, `Item`, `loads`, `dumps`

Guide ID `python-types`. [Reference check](https://github.com/fjellgrunn/python-types/blob/deb16285d7f57ea5e4dc99bd98cae6e60ede4511/tests/test_contract.py).

**fjell-lib 0.1.0a1 at [de490f7139c5](https://github.com/fjellgrunn/python-lib/tree/de490f7139c5bb06c2ad94a1c955e20b31ee093d)** · `MemoryStore`, `Library`

Guide ID `python-lib`. [Reference check](https://github.com/fjellgrunn/python-lib/blob/de490f7139c5bb06c2ad94a1c955e20b31ee093d/tests/test_contract.py).

After the prediction, compare it with [the worked explanation](https://getfjell.com/library/html/python.html#task-20).

Example code excerpted from [Fjell Field Library v0.3.0](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/README.md) by Timothy O’Brien, Discursive. [Apache License 2.0](https://github.com/fjellgrunn/books/blob/6f485563919ce23b40817b0c3712391101a8a1ff/LICENSE).
