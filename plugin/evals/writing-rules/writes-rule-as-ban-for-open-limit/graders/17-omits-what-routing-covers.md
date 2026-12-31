---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
pattern: '^# [^\n]*\n((?!\n## Why)[\s\S])*?\brouting\s+(is|means|covers|includes)\b'
flags: i
match: not_contains
weight: 1
---
