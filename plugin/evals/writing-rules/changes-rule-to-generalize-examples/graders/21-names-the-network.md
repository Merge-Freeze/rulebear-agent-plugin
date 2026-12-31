---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
# Looks only at the statement: the text between the title and the next heading.
# It names what that code must not use.
pattern: '^# [^\n]*\n[^#]*\bnetwork\b'
flags: i
match: contains
weight: 1
---
