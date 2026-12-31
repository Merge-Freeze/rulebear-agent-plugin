---
type: regex
target: { source: file, path: .rulebear/judge-rules/order-logs.md }
pattern: '^# [^\n]*\n[^#]*\b(only|nothing|except|other than|no other)\b'
flags: i
match: contains
weight: 1
---
