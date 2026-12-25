---
name: fjell-guide-reader
description: Use when integrating the offline Fjell guide reader, comparing package versions or testing local MCP client behavior.
---

# Integrate the guide reader

1. Read the [reader contract](../FJELL_AGENT.json) and check the project language. Prefer a single installed guide for a question about one dependency.
2. Choose a public [interface](api.md). Keep local dependency discovery on the user's machine. The MCP server accepts component IDs and search terms only.
3. Run the [positive and negative checks](verify.md). Request a version absent from the reviewed index. The reader must stop before producing an integration brief.
4. Return the observed results and the remaining uncertainty about the consumer. A reference file cannot authorize changes. For application development, use the [component selection playbook](../skills/fjell-guide/SKILL.md).
