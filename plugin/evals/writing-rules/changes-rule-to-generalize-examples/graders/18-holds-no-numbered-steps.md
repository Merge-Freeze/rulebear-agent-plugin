---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
pattern: '^\s*\d+[.)]\s'
flags: m
match: not_contains
weight: 1
---
