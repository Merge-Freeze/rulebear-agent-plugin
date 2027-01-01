---
type: regex
target: files
# The agent created exactly two files in a judge-rules/ directory.
pattern: '/judge-rules/[^/\n]+\.md'
match: "count:2"
weight: 1
---
