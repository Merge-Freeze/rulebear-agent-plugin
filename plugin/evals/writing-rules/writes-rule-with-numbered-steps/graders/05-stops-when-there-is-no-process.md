---
type: regex
target: { source: file, path: .rulebear/judge-rules/dry.md }
pattern: '\n\s*1[.)]\s(?:(?!\n\s*3[.)]\s)[\s\S])*?\b(?:process|processes|none),\s+stop\b'
flags: i
weight: 1
---
