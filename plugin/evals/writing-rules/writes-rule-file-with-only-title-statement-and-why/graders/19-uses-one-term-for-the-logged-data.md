---
type: llm
focus: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
weight: 1
---
PASS if the title, the statement and the text under `## Why` use the same term wherever they name the data that code must not log.
FAIL if they use different terms for that data, or if the file is missing or empty.
