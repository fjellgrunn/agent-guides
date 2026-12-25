# Two clocks in Python · fjell-time 0.1.0

A correction can become known after the day it affects. Reports need both the effective date and the observation cutoff.

## Check the fit

Use a current-value lookup if a later correction is always meant to change the answer for every viewer.

Document the time zone, exact boundary convention and tie rule. A last-updated timestamp alone cannot reconstruct a prior belief.

## Locate the implementation

In a wheel use the package's guides directory. In a source checkout start at the repository root. Verify the distribution with importlib.metadata before importing application code. The expected entry in the distributed project is `fjell_time/guides/AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/python-time/tree/483c52fea30b11ca0080333fd0f1841737fb1588). Use the matching guide as an external reference.

Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

## Start with the public surface

`history`, `append`, `as_of`, `snapshot_at`, `timeline`

Use the fixture's normalized timestamps. Query the same effective date with two observation cutoffs. Assert the segment boundaries as well as the final answer.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/python-time/blob/483c52fea30b11ca0080333fd0f1841737fb1588/tests/test_time.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Record a fact effective on Monday, then append a correction learned on Friday that also applies to Monday. Query Monday using two knowledge cutoffs.

Keep application policy separate from what a library demonstrates. An earlier cutoff preserves the original belief. A later cutoff includes the correction without erasing the earlier observation. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-time manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Record a fact effective on Monday, then append a correction learned on Friday that also applies to Monday. Query Monday using two knowledge cutoffs. First propose a failing check. Choose a cutoff immediately before the correction was recorded. If the new value appears, the query has used future knowledge. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Return the four instants and two answers, with a check immediately on each boundary.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
