# Using conformance with an agent

Independent implementations can agree on happy-path output while disagreeing on a stale change or a typed key. Compare their full answers.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `check.py`, `relay.py`, `revisions.json`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Read the three revision sets and compare the entire harness output across implementations. The relay separately tests reading another implementation's output, which local round trips can miss.

**Skip it when appropriate.** A change to one local renderer can start with its own tests until it affects a wire contract.

**First test.** Change the expected owner in a disposable fixture while preserving the row count. The comparison must fail on that distinction.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
