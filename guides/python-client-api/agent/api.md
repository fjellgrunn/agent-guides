# Source map · fjell-client-api 0.1.0a1

Inspect `fjell_client_api`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`Client`](https://github.com/fjellgrunn/python-client-api/blob/62aed8f16879e490c31690ef43a61b5baca04846/src/fjell_client_api/__init__.py#L10) · declaration

Inject a function that records the outgoing path and returns a controlled response. Test absence, a mismatched key and a transport failure before using a real HTTP client.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_path_and_response`](https://github.com/fjellgrunn/python-client-api/blob/62aed8f16879e490c31690ef43a61b5baca04846/tests/test_contract.py#L22)
- [`test_http_errors`](https://github.com/fjellgrunn/python-client-api/blob/62aed8f16879e490c31690ef43a61b5baca04846/tests/test_contract.py#L36)
- [`test_wrong_scope_or_shape`](https://github.com/fjellgrunn/python-client-api/blob/62aed8f16879e490c31690ef43a61b5baca04846/tests/test_contract.py#L44)

The [reference file](https://github.com/fjellgrunn/python-client-api/blob/62aed8f16879e490c31690ef43a61b5baca04846/tests/test_contract.py) comes from `62aed8f16879e490c31690ef43a61b5baca04846`. Its SHA-256 is `d443b2dfde09c4922da1ece497c02bcae0dcf7d38d2ee697c73c408316a746b2`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Make the response carry the key of a different account. Require rejection at the client boundary before state or cache changes.

[Run the source checks](verify.md) · [Plan an integration](use.md)
