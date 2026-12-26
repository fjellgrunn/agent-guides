# Source map · fjell-sync 0.2.0

Inspect `fjell_sync`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`start`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/src/fjell_sync/__init__.py#L41) · declaration
- [`checkout`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/src/fjell_sync/__init__.py#L174) · declaration
- [`edit`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/src/fjell_sync/__init__.py#L185) · declaration
- [`reconcile`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/src/fjell_sync/__init__.py#L213) · declaration
- [`fjell_sync.peer.Replica`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/src/fjell_sync/peer.py#L174) · declaration
- [`fjell_sync.transport.Channel`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/src/fjell_sync/transport.py#L249) · declaration
- [`fjell_sync.transport.Offer`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/src/fjell_sync/transport.py#L62) · declaration
- [`fjell_sync.transport.Source`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/src/fjell_sync/transport.py#L38) · declaration

Keep edit receipts in the authority. For peer reads bind one live grant per replica, pin committed revisions, exchange bounded snapshots and read the exact required cut.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_two_process_fixture_feed`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/tests/test_transport.py#L93)
- [`test_backpressure_resume_retry_and_backfill`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/tests/test_transport.py#L115)
- [`test_switch_sources_after_write_and_reconcile_with_older_peer`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/tests/test_transport.py#L140)
- [`test_conflict_forwarding_dispute_absorption_owner_deletion`](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/tests/test_transport.py#L160)

The [reference file](https://github.com/fjellgrunn/python-sync/blob/cc67a85a3551f283b4506501baa4347a18ea9051/tests/test_transport.py) comes from `cc67a85a3551f283b4506501baa4347a18ea9051`. Its SHA-256 is `875700e5da1f8bdb8468c9f670cb8565daea6a1bf06f61aaf1a56240c0ce0921`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

A stale revision, revoked grant, changed parent or other tenant cannot recover an old claim or disclose hidden data.

[Run the source checks](verify.md) · [Plan an integration](use.md)
