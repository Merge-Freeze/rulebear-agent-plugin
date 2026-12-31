---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
pattern: '^# [^\n]*\n[^#]*\bmust(\s+(never|not)|n[''’]t)\b'
flags: i
match: contains
weight: 1
---
