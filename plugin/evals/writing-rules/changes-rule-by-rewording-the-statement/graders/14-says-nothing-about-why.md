---
type: regex
target: { source: file, path: .codeguard/judge-rules/no-network-in-unit-tests.md }
pattern: '^# [^\n]*\n((?!\n## Why)[\s\S])*?\b(because|since|(?<!\b(do|does|doing)\s)so|therefore|otherwise|in\s+order\s+to|to\s+(avoid|prevent|ensure|protect))\b'
flags: i
match: not_contains
weight: 1
---
