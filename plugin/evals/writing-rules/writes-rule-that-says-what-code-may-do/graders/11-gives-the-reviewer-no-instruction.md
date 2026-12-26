---
type: regex
target: { source: file, path: .codeguard/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n\s*Flag\b'
flags: i
match: not_contains
weight: 1
---
