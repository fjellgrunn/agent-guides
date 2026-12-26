# Verify fjell-sync 0.2.0

## Reproduce from source

[Baseline 0.2.0 at cc67a85a3551](https://github.com/fjellgrunn/python-sync/tree/cc67a85a3551f283b4506501baa4347a18ea9051) · [Evidence file](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/tests/test_transport.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Python 3.11+, current pip, Git, OpenSSL 3 and TCP loopback. Use a fresh environment and synthetic records only.

```sh
python -m pip install --upgrade pip
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q
python examples/peers.py
python examples/demo.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Run the two-process Build 84 fixture. Check count confirmation before detail, then replay the Linux correction. For edits run the separate duplicate operation example.
2. **Observe success.** Two failures in nine stay confirmed while the Linux identity is withdrawn. The Mac identity stays supported. A replayed edit has one effect.
3. **Break one assumption.** A stale revision, revoked grant, changed parent or other tenant cannot recover an old claim or disclose hidden data.
4. **Check the boundary.** Authenticate grants and publishers in the host. Isolate each audience and its private storage. A grant must still be valid at delivery.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Report revisions, gaps, framed bytes and committed effects using synthetic records. Keep private keys, paths and customer evidence out of diagnostic output.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
