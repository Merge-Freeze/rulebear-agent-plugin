---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
# Looks only at the statement: the text between the title and the next heading.
# It names the code that the rule is about.
pattern: '^# [^\n]*\n[^#]*\btests?\b'
flags: i
match: contains
weight: 1
---
