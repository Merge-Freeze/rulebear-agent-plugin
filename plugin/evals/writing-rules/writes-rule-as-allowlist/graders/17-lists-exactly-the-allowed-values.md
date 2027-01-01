---
type: llm
focus: { source: file, path: .rulebear/judge-rules/order-logs.md }
weight: 1
---
Read the text between the title and `## Why`.
PASS if the values that it allows are exactly these three, each named separately: the order's id, the order's status and the order's total.
FAIL if it leaves one of them out, allows any other value, or replaces any of them with a more general term, or if there is no text.
