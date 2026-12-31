---
type: regex
target: { source: file, path: .rulebear/judge-rules/no-network-in-unit-tests.md }
# The file has two headings: one "#", the title, and then one "##", "## Why".
# This grader only counts them. Grader 01 checks that the "#" title is first, and grader 03 that the "##" is "## Why".
pattern: '^#+ '
flags: m
match: "count:2"
weight: 1
---
