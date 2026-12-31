---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n[^#]*\b(except|other\s+than)(\s+\w+)?\s+routing(\s+\w+)?\.'
flags: i
match: contains
weight: 1
---
