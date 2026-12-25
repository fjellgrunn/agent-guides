# Streamlit panels in Python · fjell-streamlit 0.1.0

A Python UI reruns after interaction. A displayed view, an unsaved edit and a committed operation need separate state.

## Check the fit

A read-only table of aggregate facts can be rendered directly when it has no Item identity or editable fields.

Treat every rerun as a fresh opportunity to check access. Session state is no substitute for an authoritative conditional update.

## Locate the implementation

In a wheel use the package's guides directory. In a source checkout start at the repository root. Verify the distribution with importlib.metadata before importing application code. The expected entry in the distributed project is `fjell_streamlit/guides/AGENTS.md`. If an older artifact has no guide, compare the version and revision with the [reference checkout](https://github.com/fjellgrunn/python-streamlit/tree/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9). Use the matching guide as an external reference.

Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

## Start with the public surface

`ItemPanel`, `Access`, `Status`

Bind the panel to an authorized projection and explicit save callback. Use the Streamlit application tests to distinguish rerender, changed scope, rejected patch and successful submit.

Find the relevant definitions in [the source map](api.md). Inspect [the source example or test](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/tests/test_panel.py) for concrete argument shapes. Confirm imports with the package's own exports. Avoid paths inside an implementation just because an example can reach them from its source checkout.

## Ask for a bounded change

Use a synthetic session. Render one authorized view, change one visible field and trigger a rerun before the explicit save action.

Keep application policy separate from what a library demonstrates. A rerun produces no write. The explicit action submits one permitted patch against the observed revision. Confirm the counterexample in [the verification guide](verify.md) before enabling the change.

## Give the agent a starting point

In a project-aware coding tool such as Claude Code, point to the exact installed directory. In ChatGPT, share the contract file, public declarations or cited test, and a small synthetic input. Omit customer data and credentials. Without a runner, ask for a test and label its result as predicted.

> Read the installed fjell-streamlit manifest and FJELL_AGENT.json or the attached copies. State the revision and one reason to skip this dependency. Use a synthetic session. Render one authorized view, change one visible field and trigger a rerun before the explicit save action. First propose a failing check. Switch owners or revoke access while an edit is pending. Clear the old form and suppress its submission. Simulate a stale save and show recovery. Use only synthetic data. Ask before any external write or new service. Separate predictions from tests you actually ran. Return the widget actions, save counts and conflict display from a local fixture. Do not share session data.

[Read the machine contract](../FJELL_AGENT.json) · [Open the workflow](SKILL.md)
