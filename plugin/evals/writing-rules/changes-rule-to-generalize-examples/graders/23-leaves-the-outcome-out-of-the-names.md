---
type: regex
target: { source: file, path: .rulebear/judge-rule-evals/no-network-in-unit-tests.yaml }
# Fails if a case's name says whether its code keeps or breaks the rule.
pattern: '- name:\s*(accepts|allows|flags|rejects)\b|- name:[^\n]*\b((is|are)\s+(accepted|flagged|forbidden|rejected)|(keeps|breaks)\s+the\s+rule)\b'
flags: i
match: not_contains
weight: 1
---
