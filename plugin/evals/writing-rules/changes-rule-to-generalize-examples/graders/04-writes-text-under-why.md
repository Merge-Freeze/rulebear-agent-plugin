---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
# The first thing under "## Why" is text, not another heading.
pattern: '^## Why[ \t]*\n\s*[^#\s]'
flags: m
match: contains
weight: 1
---
