---
type: regex
target: { source: file, path: .codeguard/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n[^#]*\b(only|nothing|except|other than|no other)\b'
flags: i
match: contains
weight: 1
---
