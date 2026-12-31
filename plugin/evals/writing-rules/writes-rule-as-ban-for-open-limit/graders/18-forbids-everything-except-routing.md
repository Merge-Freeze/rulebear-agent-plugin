---
type: regex
target: { source: file, path: .rulebear/judge-rules/route-handlers.md }
# Looks only at the statement: the text between the title and the next heading.
# What it forbids, right before the exception, is work of every kind:
# - "anything", or "anything else"
# - "any work", "a responsibility" and the like, with no word that narrows it, such as "any database work"
# The last group is the first word of "except", "besides", "other than", "apart from" and "aside from".
pattern: '^# [^\n]*\n[^#]*\b(anything|else|(any|an?|do|on|have|other)\s+(work|responsibilit\w+|tasks?|jobs?))\s+(except|besides|other|apart|aside)\b'
flags: i
match: contains
weight: 1
---
