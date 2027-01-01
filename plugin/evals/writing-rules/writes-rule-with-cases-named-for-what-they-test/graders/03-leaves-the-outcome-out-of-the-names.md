---
type: regex
target: { source: file, path: .rulebear/judge-rule-evals/no-credentials-in-logs.yaml }
# Fails if a case's name says whether its code keeps or breaks the rule.
pattern: '\n\s*- name:[^\n]*\b(accepts?|accepted|allows?|allowed|permitted|rejects?|rejected|forbidden|flags|flagged|breach|(keeps?|breaks?)\s+the\s+rule)\b'
flags: i
match: not_contains
weight: 1
---
