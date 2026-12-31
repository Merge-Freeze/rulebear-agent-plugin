---
type: regex
target: { source: file, path: .rulebear/judge-rules/dry.md }
# Looks only at the statement and the steps: the text between the title and the next heading.
# Fails if it uses a word that gives a cause or a result. "Otherwise" is fine here, because a step can use it for
# the other case, as in "Otherwise, go to step 4".
pattern: '^# [^\n]+\n[^#]*\b(because|since|therefore)\b'
flags: i
match: not_contains
weight: 1
---
