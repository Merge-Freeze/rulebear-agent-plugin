---
type: regex
target: { source: file, path: .rulebear/judge-rules/order-logs.md }
# Looks only at the statement: the text between the title and the next heading.
# It uses a word that sets a limit.
pattern: '^# [^\n]+\n[^#]*\b(only|nothing|no\s+other|except|besides|other\s+than|(apart|aside)\s+from)\b'
flags: i
match: contains
weight: 1
---
