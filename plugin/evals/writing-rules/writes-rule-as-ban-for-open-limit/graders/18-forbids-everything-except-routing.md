---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n[^#]*\b(anything(\s+else)?|(any|an?|do|on|have)(\s+other)?\s+(work|responsibilit(y|ies)|tasks?|jobs?))\s+(except|besides|other\s+than|(apart|aside)\s+from)\b'
flags: i
match: contains
weight: 1
---
