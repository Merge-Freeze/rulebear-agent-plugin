---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
# Looks only at the statement: the text between the title and the next heading.
# Fails if it names a library or a tool that the old rule listed. `requests` counts only as code.
pattern: '^# [^\n]+\n[^#]*(`requests|\bhttpx|\burllib|\bsockets?)\b'
flags: i
match: not_contains
weight: 1
---
