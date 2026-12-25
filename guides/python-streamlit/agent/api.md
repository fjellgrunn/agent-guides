# Source map · fjell-streamlit 0.1.0

Inspect `fjell_streamlit`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`ItemPanel`](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/src/fjell_streamlit/__init__.py#L79) · declaration
- [`Access`](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/src/fjell_streamlit/__init__.py#L35) · declaration
- [`Status`](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/src/fjell_streamlit/__init__.py#L23) · declaration

Bind the panel to an authorized projection and explicit save callback. Use the Streamlit application tests to distinguish rerender, changed scope, rejected patch and successful submit.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_read_boundary`](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/tests/test_panel.py#L34)
- [`test_writes_are_explicit_and_patch_only_the_view`](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/tests/test_panel.py#L45)
- [`test_losing_edit_is_not_retried`](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/tests/test_panel.py#L67)
- [`test_change_of_hidden_field_still_invalidates_a_form`](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/tests/test_panel.py#L79)
- [`test_new_scope_or_actor_cannot_inherit_a_submit`](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/tests/test_panel.py#L90)
- [`test_bad_configuration_refuses_before_fetch`](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/tests/test_panel.py#L102)

The [reference file](https://github.com/fjellgrunn/python-streamlit/blob/a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9/tests/test_panel.py) comes from `a6a1ef28022ed985bed86a4cab02f9c3bfcc9fe9`. Its SHA-256 is `0d887a590f761575b75d4d583211615f474ecbf617879bf77b287464a13d3998`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Switch owners or revoke access while an edit is pending. Clear the old form and suppress its submission. Simulate a stale save and show recovery.

[Run the source checks](verify.md) · [Plan an integration](use.md)
