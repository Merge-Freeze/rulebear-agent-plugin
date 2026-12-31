---
type: llm
focus: { source: file, path: .rulebear/judge-rules/order-logs.md }
weight: 1
---
Read the text between the title and `## Why`.
PASS if it says only what a log may include.
FAIL if any part of it says what a log may not include, or if there is no text.
