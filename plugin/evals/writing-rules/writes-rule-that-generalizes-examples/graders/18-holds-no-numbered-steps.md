---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
# Fails if any line begins with a number and "." or ")".
pattern: '^\s*\d+[.)]\s'
flags: m
match: not_contains
weight: 1
---
