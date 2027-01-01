---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
# The file has exactly two headings, in this order: one "#", the title, on the first line, and then one "##", "## Why".
pattern: '^# [^\n]+\n[^#]*\n## Why\n[^#]*$'
match: contains
weight: 1
---
