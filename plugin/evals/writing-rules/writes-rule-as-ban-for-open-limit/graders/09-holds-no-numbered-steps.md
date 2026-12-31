---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
# Fails if any line begins with a number and "." or ")".
pattern: '\n\s*\d+[.)]\s'
match: not_contains
weight: 1
---
