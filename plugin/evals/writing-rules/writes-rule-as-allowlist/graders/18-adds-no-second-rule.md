---
type: llm
focus: { source: file, path: .rulebear/judge-rules/order-logs.md }
weight: 1
---
Read only the text between the title and `## Why`. It lists the only values that a log may include.
PASS if no other sentence or clause says what a log may not include.
FAIL if another sentence or clause says what a log may not include, or if there is no text.
