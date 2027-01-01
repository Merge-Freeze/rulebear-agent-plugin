---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
# Fails if the statement begins with "Flag", which tells a reviewer what to do.
pattern: '^# [^\n]+\n\s*Flag\b'
flags: i
match: not_contains
weight: 1
---
