---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
# Looks only at the statement: the text between the title and the next heading.
# It names logs or logging.
pattern: '^# [^\n]*\n[^#]*\blog(s|ged|ging)?\b'
flags: i
match: contains
weight: 1
---
