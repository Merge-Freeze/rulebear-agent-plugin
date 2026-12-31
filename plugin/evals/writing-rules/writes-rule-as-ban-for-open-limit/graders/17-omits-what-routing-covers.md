---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
# Looks only at the statement: the text between the title and the next heading.
# Fails if it explains routing, such as "Routing is passing a request to …".
pattern: '^# [^\n]*\n[^#]*\brouting\s+(is|means|covers|includes)\b'
flags: i
match: not_contains
weight: 1
---
