---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
# The two headings are the title and "## Why".
pattern: '^#+ '
flags: m
match: "count:2"
weight: 1
---
