---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
# The first thing under "## Why" is text, not another heading.
pattern: '\n## Why\n\s*[^#\s]'
match: contains
weight: 1
---
