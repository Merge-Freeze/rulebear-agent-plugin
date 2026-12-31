---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
# Looks only at the statement: the text between the title and the next heading.
# It names the general term for what the request listed.
pattern: '^# [^\n]*\n[^#]*\b(credentials?|secrets?)\b'
flags: i
match: contains
weight: 1
---
