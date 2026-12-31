---
type: regex
target: { source: file, path: .rulebear/judge-rules/dry.md }
pattern: '^# [^\n]*\n[^#]*\bmust\s+never\b'
flags: i
match: contains
weight: 1
---
