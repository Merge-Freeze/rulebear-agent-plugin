---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
# Looks only at the statement: the text between the title and the next heading.
# Fails if it says what the rule is for, such as "to prevent" or "in order to".
pattern: '^# [^\n]*\n[^#]*\b(in\s+order\s+to|to\s+(avoid|prevent|ensure|protect))\b'
flags: i
match: not_contains
weight: 1
---
