---
type: regex
target: { source: file, path: .codeguard/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n(?=[^#]*\brequests?\b)[^#]*\bresponses?\b'
flags: i
match: contains
weight: 1
---
