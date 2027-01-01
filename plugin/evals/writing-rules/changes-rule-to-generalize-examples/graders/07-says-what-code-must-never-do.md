---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
# Looks only at the statement: the text between the title and the next heading.
# It says "must never", "must not" or "mustn't".
pattern: '^# [^\n]+\n[^#]*\bmust(\s+(never|not)|n\Wt)\b'
flags: i
match: contains
weight: 1
---
