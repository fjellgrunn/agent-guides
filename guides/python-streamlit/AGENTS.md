# Using fjell-streamlit 0.1.0 with an agent

A Python UI reruns after interaction. A displayed view, an unsaved edit and a committed operation need separate state.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `ItemPanel`, `Access`, `Status`. Use a checked source revision and its lockfile. A version label alone does not establish registry availability.

Bind the panel to an authorized projection and explicit save callback. Use the Streamlit application tests to distinguish rerender, changed scope, rejected patch and successful submit.

**Skip it when appropriate.** A read-only table of aggregate facts can be rendered directly when it has no Item identity or editable fields.

**First test.** Switch owners or revoke access while an edit is pending. Clear the old form and suppress its submission. Simulate a stale save and show recovery.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.
