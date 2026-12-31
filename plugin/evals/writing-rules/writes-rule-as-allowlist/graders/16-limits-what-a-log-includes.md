---
type: regex
target: { source: file, path: .rulebear/judge-rules/order-logs.md }
# Looks only at the statement: the text between the title and the next heading.
# It uses a word that sets a limit. "Than" is for "other than", and "apart" and "aside" for "apart from" and "aside from".
pattern: '^# [^\n]*\n[^#]*\b(only|nothing|no\s+other|except|besides|than|apart|aside)\b'
flags: i
match: contains
weight: 1
---
