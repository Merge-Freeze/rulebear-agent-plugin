---
type: regex
target: { source: file, path: .rulebear/judge-rules/dry.md }
# Looks only at the statement and the steps: the text between the title and the next heading.
# It says "must never", "must not" or "mustn't".
pattern: '^# [^\n]*\n[^#]*\bmust(\s+(never|not)|n\Wt)\b'
flags: i
match: contains
weight: 1
---
