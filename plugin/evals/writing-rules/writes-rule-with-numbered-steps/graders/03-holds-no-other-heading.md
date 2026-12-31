---
type: regex
target: { source: file, path: .rulebear/judge-rules/dry.md }
# The file has two headings: one "#", the title, and then one "##", "## Why".
# This grader only counts them. Grader 02 checks that the "#" title is first and that "## Why" comes after the steps.
pattern: '^#+ '
flags: m
match: "count:2"
weight: 1
---
