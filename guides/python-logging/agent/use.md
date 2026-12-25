# Operation logging in Python · fjell-logging 0.1.0a1

A useful operational record describes what happened at a boundary without carrying the Item itself.

## Check the fit

An existing application logger with an enforced field allowlist and adequate tests may already satisfy the requirement.

Treat logging transport, sampling, retention and access policy as host decisions. Scrubbing only the happy path is insufficient.

## Locate the implementation

In a wheel use the package's guides directory. In a source checkout start at the repository root. Verify the distribution with importlib.metadata before importing application code. The expected entry in the distributed project is `fjell_logging/guides/AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/python-logging/tree/e883770bd29160a8bf5370c15a8b6988415ddb27). Use the matching guide as an external reference.

This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

## Start with the public surface

`Operation`, `Outcome`, `emit`

Capture the fjell.operations logger with a test handler and submit the supported enum values. Keep exception formatting at the host boundary so raw exception text cannot enter a label.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/python-logging/blob/e883770bd29160a8bf5370c15a8b6988415ddb27/tests/test_contract.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Capture the final sink in a test. Emit one successful lookup and one rejected write. Use a conspicuous synthetic value in the request body.

Keep application policy separate from what a library demonstrates. The sink distinguishes the two operations and their results using a small, stable vocabulary. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-logging manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Capture the final sink in a test. Emit one successful lookup and one rejected write. Use a conspicuous synthetic value in the request body. First propose a failing check. Search the serialized events for the synthetic value, nested exception text and a raw key. All three must be absent, including on the failure path. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Return the permitted field names and the assertions over captured bytes, with no production logs.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
