# Using fjell-graph-planner 0.1.0 with an agent

A short query can require many reads. Put an upper bound on work before any remote reader sees a key.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `explain`, `execute`, `memory`, `Reader`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Use the memory reference and a counting implementation of the reader protocol. Check the explain result before dispatch and compare the executed result, including empty pages and hidden children.

**Skip it when appropriate.** A known, bounded point query with one storage call needs no separate planning stage.

**First test.** Set the expansion budget below the planned cost. Require rejection before the first callback and record the zero count.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
