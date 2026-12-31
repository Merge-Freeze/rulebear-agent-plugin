---
type: llm
focus: { source: file, path: .rulebear/judge-rules/route-handlers.md }
weight: 1
---
Read the text between the title and `## Why`.
PASS if it describes what a route handler must not do, or the one kind of work it is limited to, without listing the separate tasks that a route handler may do.
FAIL if it lists separate tasks that a route handler may do, in bullets or in a sentence, or if there is no text.
