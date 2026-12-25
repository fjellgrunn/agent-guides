# Verify fjell-streamlit 0.1.0

## Reproduce from source

[Baseline 0.1.0 at a6a1ef28022e](https://github.com/fjellgrunn/python-streamlit/tree/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9) · [Evidence file](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/tests/test_panel.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Start in a fresh Python 3.11+ virtual environment with Git available. Read skipped-test reasons. A skipped service case gives no backend result. Use the artificial session data. Review optional dependencies, including Pillow, before accepting image input.

```sh
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q tests/test_panel.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Use a synthetic session. Render one authorized view, change one visible field and trigger a rerun before the explicit save action.
2. **Observe success.** A rerun produces no write. The explicit action submits one permitted patch against the observed revision.
3. **Break one assumption.** Switch owners or revoke access while an edit is pending. Clear the old form and suppress its submission. Simulate a stale save and show recovery.
4. **Check the boundary.** Treat every rerun as a fresh opportunity to check access. Session state is no substitute for an authoritative conditional update.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Return the widget actions, save counts and conflict display from a local fixture. Do not share session data.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
