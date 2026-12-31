---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
# The two headings are the title and "## Why".
pattern: '^#+ '
flags: m
match: "count:2"
weight: 1
---
