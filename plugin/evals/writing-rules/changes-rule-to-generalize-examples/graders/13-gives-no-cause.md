---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
# Looks only at the statement: the text between the title and the next heading.
# Fails if it uses a word that gives a cause or a result.
pattern: '^# [^\n]*\n[^#]*\b(because|since|therefore|otherwise)\b'
flags: i
match: not_contains
weight: 1
---
