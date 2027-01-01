---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
# Looks only at the statement: the text between the title and the next heading.
# Fails if a second thing is allowed, such as "except validation and routing": after the word for the exception, the
# sentence has "and", "or", a comma, a colon or a semicolon.
pattern: '^# [^\n]+\n[^#]*\b(except|besides|other\s+than|(apart|aside)\s+from)\b[^.#]*(\b(and|or)\b|[,:;])'
flags: i
match: not_contains
weight: 1
---
