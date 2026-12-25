# Verify conformance

## Reproduce from source

[Baseline 9e24c47ca3ad](https://github.com/fjellgrunn/conformance/tree/9e24c47ca3addb82b6298b2a47f1940ba3d426b6) · [Evidence file](https://github.com/fjellgrunn/conformance/blob/9e24c47ca3addb82b6298b2a47f1940ba3d426b6/check.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Use a clean Python environment with Node.js and Cargo. Keep the revisions in revisions.json.

```sh
python -m pip install -r requirements.txt
python -m pip check
npm ci --ignore-scripts
python check.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Run the shared cases in the three pinned checkouts. Choose one small fixture to compare using native outputs, including arrays and nulls.
2. **Observe success.** All three agree on the complete output of the selected case under the checked revisions.
3. **Break one assumption.** Change the expected owner in a disposable fixture while preserving the row count. The comparison must fail on that distinction.
4. **Check the boundary.** A passing vector covers the named case, revisions and features. Additional data types and backend isolation need additional cases.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Report the runtime versions, source pins and first differing field or an explicit statement that the results matched.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
