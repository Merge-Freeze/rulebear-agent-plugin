---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n[^#]*\bmust(\s+(never|not)|n[''’]t)\b[^.#]*\b(except|besides|other\s+than|(apart|aside)\s+from)\b'
flags: i
match: contains
weight: 1
---
