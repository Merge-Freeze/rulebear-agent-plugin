---
type: regex
target: { source: file, path: .rulebear/judge-rules/order-logs.md }
# The two headings are the title and "## Why".
pattern: '^#+ '
flags: m
match: "count:2"
weight: 1
---
