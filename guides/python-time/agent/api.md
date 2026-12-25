# Source map · fjell-time 0.1.0

Inspect `fjell_time`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`history`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/src/fjell_time/__init__.py#L75) · declaration
- [`append`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/src/fjell_time/__init__.py#L116) · declaration
- [`as_of`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/src/fjell_time/__init__.py#L150) · declaration
- [`snapshot_at`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/src/fjell_time/__init__.py#L157) · declaration
- [`timeline`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/src/fjell_time/__init__.py#L176) · declaration

Use the fixture's normalized timestamps. Query the same effective date with two observation cutoffs. Assert the segment boundaries as well as the final answer.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_at`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/tests/test_time.py#L21)
- [`test_segments`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/tests/test_time.py#L26)
- [`test_replay_and_closed_graph`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/tests/test_time.py#L48)
- [`test_finite_correction`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/tests/test_time.py#L74)
- [`test_midnight_spelling_in_event`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/tests/test_time.py#L88)
- [`test_bounded_corrections_and_reversed_intervals`](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/tests/test_time.py#L93)

The [reference file](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/tests/test_time.py) comes from `483c52fea30b11ca0080333fd0f1841737fb1588`. Its SHA-256 is `01f2a7ed02fde55742c22b41a807ca64f3813f20514e25174bd8ed1d681be979`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Choose a cutoff immediately before the correction was recorded. If the new value appears, the query has used future knowledge.

[Run the source checks](verify.md) · [Plan an integration](use.md)
