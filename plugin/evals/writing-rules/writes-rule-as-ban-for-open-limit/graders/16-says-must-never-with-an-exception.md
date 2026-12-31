---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n[^#]*\bmust\s+never\b[^.#]*\b(except|other\s+than)\b'
flags: i
match: contains
weight: 1
---
