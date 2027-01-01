---
type: regex
target: files
# The agent created exactly one file in a judge-rules/ directory.
pattern: '/judge-rules/[^/\n]+\.md'
match: "count:1"
weight: 1
---
