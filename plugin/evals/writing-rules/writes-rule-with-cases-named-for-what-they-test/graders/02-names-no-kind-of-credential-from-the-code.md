---
type: regex
target: { source: file, path: .rulebear/judge-rule-evals/no-credentials-in-logs.yaml }
# The rule is about credentials of every kind, so a kind of credential in a case's name says what the code contains.
pattern: '\n\s*- name:[^\n]*\b(passwords?|api[ _-]?keys?)\b'
flags: i
match: not_contains
weight: 1
---
