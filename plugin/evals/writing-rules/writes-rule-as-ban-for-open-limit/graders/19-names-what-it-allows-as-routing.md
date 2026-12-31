---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n[^#]*\b(except|other\s+than)\b((?!\b(and|or)\b)[^.,:;#])*\brouting\b((?!\b(and|or)\b)[^.,:;#])*\.'
flags: i
match: contains
weight: 1
---
