---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^\s*\d+[.)]\s'
flags: m
match: not_contains
weight: 1
---
