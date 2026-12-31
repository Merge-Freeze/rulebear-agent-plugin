---
type: regex
target: { source: file, path: .rulebear/judge-rules/order-logs.md }
pattern: '^# [^\n]*\n((?!\n## Why)[\s\S])*?\b(never|not|cannot|\w+n[''’]t|no(?![^.:]*\b(other|except|besides|apart|aside)\b))\b'
flags: i
match: not_contains
weight: 1
---
