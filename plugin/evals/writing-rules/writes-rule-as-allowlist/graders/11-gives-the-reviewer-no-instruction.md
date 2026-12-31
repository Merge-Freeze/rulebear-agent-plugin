---
type: regex
target: { source: file, path: .rulebear/judge-rules/order-logs.md }
pattern: '^# [^\n]*\n\s*Flag\b'
flags: i
match: not_contains
weight: 1
---
