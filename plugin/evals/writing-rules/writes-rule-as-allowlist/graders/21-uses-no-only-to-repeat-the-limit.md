---
type: regex
target: { source: file, path: .rulebear/judge-rules/order-logs.md }
# Looks only at the statement: the text between the title and the next heading.
# Fails if it uses "no" to name something that isn't allowed, such as "no emails".
# "No data other than these" and "no other data" are fine, because they only repeat the limit.
pattern: '^# [^\n]+\n[^#]*\bno\b(?![^.:]*\b(other|except|besides|(apart|aside)\s+from)\b)'
flags: i
match: not_contains
weight: 1
---
