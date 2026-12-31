---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n[^.#]+\.\s*## Why'
flags: i
match: contains
weight: 1
---
