---
type: regex
target: { source: file, path: .rulebear/judge-rules/order-logs.md }
# Looks only at the statement: the text between the title and the next heading.
# Fails if it says what a log may not include, such as "never log emails".
pattern: '^# [^\n]+\n[^#]*\b(never|not|cannot|\w+n\Wt)\b'
flags: i
match: not_contains
weight: 1
---
