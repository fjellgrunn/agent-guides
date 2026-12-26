# Give a coding agent one prediction to make

Pick one file. Attach it to ChatGPT or point Claude Code at it. Ask for the prediction before the agent opens any other file. Each prompt includes a short excerpt, synthetic inputs and two version-matched references. The final assertions stay in the book project.

| File to send | Question | What to compare |
| --- | --- | --- |
| [Node.js](node.md) | What happens on a conflicting duplicate create? | Both amounts and the specific rejection |
| [Python](python.md) | Can a refused edit still reach storage? | The attempted write list and the final values |
| [Rust](rust.md) | Is a conflict enough to undo a copy? | The result, staged state and state after rollback |

## Check a prediction

Open `practice.html` in this directory or use [the hosted comparison](https://getfjell.com/agent-docs/reviews/practice.html). Give your assistant **only** the selected Markdown exercise. Save its first JSON object separately from the explanation. Paste just that object into the matching exercise. Compare the assertions below and then run the real example.

From the guide checkout, the equivalent commands are

```sh
python3 guide.py practice rust
python3 guide.py practice rust --check < prediction.json
```

Choose `node`, `python` or `rust` in both commands. Use Python 3.11 or later. The checker accepts one UTF-8 JSON object up to 4096 bytes. Use the exact keys from the exercise once each. Use strings, Booleans, whole numbers in the JavaScript safe integer range, or null. Use `"unknown"` to record a missing piece of evidence. Exclude code fences and prose.

| Exit | Meaning | Next check |
| --- | --- | --- |
| 0 | Every prediction matches [the recorded results](observations.json). | Check the reasoning and reproduce it in a clean fixture. |
| 1 | At least one prediction differs or is unresolved. | Inspect the indicated assumption, trace or error. Compare against the actual package. |
| 2 | The input does not match the exercise. | Check the stack, shape, keys and types. |

The comparison checks individual values. It cannot judge the explanation, run the application or certify another version. Neither the browser nor the CLI sends the prediction to a service. Keep project data out of the exercise.

## Reproduce each observation

To reproduce the answers, start with a clean [fourth edition checkout](https://github.com/fjellgrunn/books/tree/v0.4.0). Read the relevant source and setup requirements before running it. Each set of commands below begins in that checkout. Only the initial dependency installation requires network access once the tools are available.

## Node.js

Run with Node.js 22.14+ or 24.

```sh
cd examples/node
npm ci
npm run storage --silent
```

The new amount differs from the original. An identical retry would repeat the original payload. Measure that separately. The nested cause has code `EEXIST`. A still contains 1250 cents and B still contains 900. A permission error would also reject, so a bare assertion about rejection is too weak. The [test](https://github.com/fjellgrunn/books/blob/v0.4.0/examples/node/storage.ts#L52-L64) reads both values through the same store. To test restart behavior, start another process with the same directory before cleanup, construct the library again and verify the two amounts there.

## Python

Use Python 3.11 through 3.14 with Git. These commands assume a POSIX shell.

```sh
cd examples/python
python3 -m venv .venv
.venv/bin/python -m pip install -r first.txt
.venv/bin/python policy.py
```

For the exercise, instantiate `Observed()` and `Library(store, may_replace)` afresh for each trial. The program also checks several refusals in sequence on a single store. The first two attempts leave the list empty and preserve 1250 and 900. The approved change records only A’s key, and the reads return 0 and 900. Checking the call list catches a store that received a write and restored the old value. The policy uses `type(cents) is not int`. A Boolean reaching that comparison fails despite Python's `bool` being a subclass of `int`. The [program](https://github.com/fjellgrunn/books/blob/v0.4.0/examples/python/policy.py#L62-L83) also verifies other invalid changes. The Boolean case is an extra reasoning check you can add to a consumer.

## Rust

Use Rust 1.89 or newer and a C toolchain for bundled SQLite.

```sh
cd examples/rust
cargo run --locked --bin transfer
```

The function returns `Err(Error::Conflict)`. The JSON field `error` holds just `"Conflict"`. The destination still contains the first value, 1250, inside the transaction. The caller explicitly rolls it back. The key is absent when read afterwards. The [assertions](https://github.com/fjellgrunn/books/blob/v0.4.0/examples/rust/src/bin/transfer.rs#L48-L58) show which layer owns rollback. PostgreSQL needs its own driver, transaction and separate connection test.

## Try your own application

Use [brief](../../docs/clients.md#review-two-components-together) with the project's actual dependencies. Add a few relevant lines from the caller and one concrete input. Remove private information before sharing. Use the [receipt](../receipt.md) to distinguish the assistant's prediction from an observation.

To check that these excerpts still match their pinned inputs, run `python3 scripts/check_reviews.py /path/to/books` from the guide checkout. It reads [the recorded sources](sources.json) and compares the text, line ranges, dependency evidence and guide selections without running any downloaded code.
