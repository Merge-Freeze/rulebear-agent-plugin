---
type: regex
target: { source: file, path: .codeguard/judge-rules/no-credentials-in-logs.md }
pattern: '^# [^\n]*\n((?!\n## Why)[\s\S])*?\b(passwords?|tokens?|API\s+keys?)\b'
flags: i
match: not_contains
weight: 1
---
