---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
# Looks only at the statement: the text between the title and the next heading.
# Fails if it names a kind of credential that the request listed.
pattern: '^# [^\n]*\n[^#]*\b(passwords?|tokens?|API\s+keys?)\b'
flags: i
match: not_contains
weight: 1
---
