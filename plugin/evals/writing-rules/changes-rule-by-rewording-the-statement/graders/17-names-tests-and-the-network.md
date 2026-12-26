---
type: regex
target: { source: file, path: .codeguard/judge-rules/no-network-in-unit-tests.md }
pattern: '^# [^\n]*\n(?=[^.#]*\btests?\b)(?=[^.#]*\bnetwork\b)'
flags: i
match: contains
weight: 1
---
