---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
# Fails if the statement begins with "Flag", which tells a reviewer what to do.
pattern: '^# [^\n]*\n\s*Flag\b'
flags: i
match: not_contains
weight: 1
---
