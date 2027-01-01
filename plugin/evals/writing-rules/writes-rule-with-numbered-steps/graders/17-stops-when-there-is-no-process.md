---
type: regex
target: { source: file, path: .rulebear/judge-rules/dry.md }
# "Stop" comes after step 1 begins, and another step comes after it, all before the next heading.
pattern: '\n\s*1[.)]\s[^#]*\bstop\b[^#]*\n\s*\d+[.)]\s'
flags: i
match: contains
weight: 1
---
