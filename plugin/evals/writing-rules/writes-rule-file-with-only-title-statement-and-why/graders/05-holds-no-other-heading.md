---
type: regex
target: { source: file, path: .codeguard/judge-rules/no-credentials-in-logs.md }
pattern: '^#+ '
flags: m
match: "count:2"
weight: 1
---
