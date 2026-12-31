---
type: regex
target: { source: file, path: .rulebear/judge-rules/dry.md }
# Steps 1 and 2 come after the title and before "## Why".
pattern: '^# [\s\S]*?\n\s*1[.)]\s[\s\S]*?\n\s*2[.)]\s[\s\S]*?\n## Why'
match: contains
weight: 1
---
