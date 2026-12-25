# Using example-team with an agent

A player, a season registration and a past appearance have different identities. A transfer changes membership without changing historical credit.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `tests/team.test.mjs`, `tests/team.rs`, `tests/test_team.py`. Use the project as a demonstration. Inspect its pinned dependencies before applying any example to an application.

Keep the same fixture for all three implementations. Exercise the transfer in both directions across language boundaries before extending one representation.

**Skip it when appropriate.** A roster that never needs history can often use a simpler current-membership query.

**First test.** Use the current club to compute old credit. The attribution comparison must catch the wrong owner even though total goals agree.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
