---
type: regex
target: { source: file, path: .codeguard/judge-rules/no-network-in-unit-tests.md }
pattern: '^# [^\n]*\n((?!\n## Why)[\s\S])*?(`requests\b|\bhttpx\b|\burllib\b|\bsockets?\b)'
flags: i
match: not_contains
weight: 1
---
