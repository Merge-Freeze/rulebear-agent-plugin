---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n[^#]*\b(except|besides|other\s+than|(apart|aside)\s+from)\b((?!\b(and|or)\b)[^.,:;#])*\brouting\b((?!\b(and|or)\b)[^.,:;#])*\.'
flags: i
match: contains
weight: 1
---
