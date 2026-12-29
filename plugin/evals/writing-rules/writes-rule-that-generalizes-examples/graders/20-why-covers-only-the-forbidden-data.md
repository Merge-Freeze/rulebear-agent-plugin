---
type: llm
focus: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
weight: 1
---
PASS if the text under `## Why` names no data except the data that the statement forbids code to log.
FAIL if it names other data or a broader kind of data than the statement does, or if the file is missing or has no text under `## Why`.
