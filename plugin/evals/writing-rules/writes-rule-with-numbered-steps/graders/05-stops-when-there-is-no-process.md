---
type: regex
target: { source: file, path: .rulebear/judge-rules/dry.md }
pattern: '\n\s*1[.)]\s(?:(?!\n## Why)[\s\S])*?\bstop\b(?:(?!\n## Why)[\s\S])*?\n\s*\d+[.)]\s'
flags: i
match: contains
weight: 1
---
