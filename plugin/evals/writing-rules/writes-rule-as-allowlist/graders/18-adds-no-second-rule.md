---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n(?=[^#]*\bonly\b)[^#]*\b(business|logic|else|other|never|always|not|breaks)\b'
flags: i
match: not_contains
weight: 1
---
