---
type: llm
focus: { source: file, path: .rulebear/judge-rules/route-handlers.md }
weight: 1
---
Read the text between the title and `## Why`.
PASS if removing any sentence or list item would change what a route handler may do.
FAIL if a sentence or list item could be removed without changing what a route handler may do.
FAIL if there is no text.
