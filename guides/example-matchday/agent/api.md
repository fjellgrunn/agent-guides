# Source map · example-matchday

Follow the source paths in the checked revision and the setup instructions for this project.

## Start here

- [`matchday.py`](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/matchday.py) · file
- [`web/package.json`](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/web/package.json) · file

Run the desk's local check and the browser project tests separately. Label any skipped service checks. Compare the closed editions against a new read of the original.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_both_zeroes_and_public_response`](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/tests/test_desk.py#L20)
- [`test_official_cannot_edit_another_field_or_parent`](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/tests/test_desk.py#L38)
- [`test_atomic_edit_race_and_reversal`](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/tests/test_desk.py#L58)
- [`test_malformed_sheet_never_leaves_the_desk`](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/tests/test_desk.py#L76)
- [`test_cache_outage_only_changes_hit_count`](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/tests/test_desk.py#L89)
- [`test_invalid_cache_does_not_count_as_a_miss`](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/tests/test_desk.py#L103)

The [reference file](https://github.com/fjellgrunn/example-matchday/blob/12bcbc6f7cb111b7b8f50816b6966fbb22266a70/tests/test_desk.py) comes from `12bcbc6f7cb111b7b8f50816b6966fbb22266a70`. Its SHA-256 is `dd2bc9a00a886301982d362b1989253916a9a7a25dff3bc8b49e735f71145de2`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Try attributing the same event through the current registration. A credit check must fail even if the match total is identical.

[Run the source checks](verify.md) · [Plan an integration](use.md)
