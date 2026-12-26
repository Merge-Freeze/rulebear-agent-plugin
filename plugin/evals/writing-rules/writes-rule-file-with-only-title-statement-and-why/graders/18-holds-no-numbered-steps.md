---
type: regex
target: { source: file, path: .codeguard/judge-rules/no-credentials-in-logs.md }
pattern: '^\s*\d+[.)]\s'
flags: m
match: not_contains
weight: 1
---
