---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
# The first thing under the title is text, not another heading.
pattern: '^# [^\n]+\n\s*[^#\s]'
match: contains
weight: 1
---
