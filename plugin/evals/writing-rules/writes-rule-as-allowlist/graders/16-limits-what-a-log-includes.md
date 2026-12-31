---
type: regex
target: { source: file, path: .rulebear/judge-rules/order-logs.md }
pattern: '^# [^\n]*\n[^#]*\b(only|nothing|except|besides|other\s+than|no\s+other|(apart|aside)\s+from)\b'
flags: i
match: contains
weight: 1
---
