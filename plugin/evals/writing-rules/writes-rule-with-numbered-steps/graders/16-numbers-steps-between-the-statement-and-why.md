---
type: regex
target: { source: file, path: .rulebear/judge-rules/dry.md }
# Steps 1 and 2 come after the title and before "## Why".
pattern: '^# [^\n]+\n[^#]*\n\s*1[.)]\s[^#]*\n\s*2[.)]\s[^#]*\n## Why\n'
match: contains
weight: 1
---
