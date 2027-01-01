---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
# Looks only at the statement: the text between the title and the next heading.
# Routing comes after "except", "besides", "other than", "apart from" or "aside from", in the same sentence.
pattern: '^# [^\n]+\n[^#]*\b(except|besides|other\s+than|(apart|aside)\s+from)\b[^.#]*\brouting\b'
flags: i
match: contains
weight: 1
---
