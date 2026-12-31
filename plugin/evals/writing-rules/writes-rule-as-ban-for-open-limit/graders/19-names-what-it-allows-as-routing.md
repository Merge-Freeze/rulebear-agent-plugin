---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n[^#]*\bexcept(\s+\w+)?\s+routing(\s+\w+)?\.'
flags: i
match: contains
weight: 1
---
