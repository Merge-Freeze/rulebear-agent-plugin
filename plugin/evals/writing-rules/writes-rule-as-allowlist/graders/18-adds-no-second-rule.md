---
type: llm
focus: { source: file, path: .rulebear/judge-rules/route-handlers.md }
weight: 1
---
Read the text between the title and `## Why`.
PASS if it says only what a route handler may do.
FAIL if any part of it says what a route handler may not do, or if there is no text.
