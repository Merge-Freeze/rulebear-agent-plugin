---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
# Looks only at the statement: the text between the title and the next heading.
# Fails if it uses "so" to give a result. "Do so", "does so", "doing so" and "if so" are fine.
pattern: '^# [^\n]+\n[^#]*(?<!\b(do|does|doing|if)\s)\bso\b'
flags: i
match: not_contains
weight: 1
---
