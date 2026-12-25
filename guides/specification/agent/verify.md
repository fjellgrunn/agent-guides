# Verify specification

## Reproduce from source

[Baseline 4931cc1cf4cb](https://github.com/fjellgrunn/specification/tree/4931cc1cf4cb42e805f864cba996c14c080fec74) · [Evidence file](https://github.com/fjellgrunn/specification/blob/4931cc1cf4cb42e805f864cba996c14c080fec74/check.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Run in a source checkout using Python 3.11 or later.

```sh
python3 check.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Write a valid contained key and a failing key with the same fields but a different parent order. Identify the rule each exercises.
2. **Observe success.** The defined type, local identifier and ordered location path survive a complete encode and decode.
3. **Break one assumption.** Change the declared identifier type or use an unknown view name. The consuming implementation must detect the disagreement.
4. **Check the boundary.** The portable profile covers a defined subset of representations. Never attribute an implementation extension to all consumers.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Give the exact rule, fixture path and observed difference before requesting a change to the shared profile.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
