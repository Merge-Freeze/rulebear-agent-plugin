---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
# The first thing under "## Why" is text, not another heading.
pattern: '^## Why[ \t]*\n\s*[^#\s]'
flags: m
match: contains
weight: 1
---
