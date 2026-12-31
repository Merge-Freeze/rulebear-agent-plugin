---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
pattern: '^# [^\n]*\n[^#]*\bmust(\s+(never|not)|n[''’]t)\b'
flags: i
match: contains
weight: 1
---
