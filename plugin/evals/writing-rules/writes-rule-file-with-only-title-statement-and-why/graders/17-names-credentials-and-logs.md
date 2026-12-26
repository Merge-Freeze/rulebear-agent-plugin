---
type: regex
target: { source: file, path: .codeguard/judge-rules/no-credentials-in-logs.md }
pattern: '^# [^\n]*\n(?=[^.#]*\b(credentials?|secrets?)\b)(?=[^.#]*\blog(s|ged|ging)?\b)'
flags: i
match: contains
weight: 1
---
