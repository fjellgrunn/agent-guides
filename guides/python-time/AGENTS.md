# Using fjell-time 0.1.0 with an agent

A correction can become known after the day it affects. Reports need both the effective date and the observation cutoff.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `history`, `append`, `as_of`, `snapshot_at`, `timeline`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Use the fixture's normalized timestamps. Query the same effective date with two observation cutoffs. Assert the segment boundaries as well as the final answer.

**Skip it when appropriate.** Use a current-value lookup if a later correction is always meant to change the answer for every viewer.

**First test.** Choose a cutoff immediately before the correction was recorded. If the new value appears, the query has used future knowledge.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
