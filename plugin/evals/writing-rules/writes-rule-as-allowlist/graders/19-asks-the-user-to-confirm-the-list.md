---
type: regex
target: last_message
# Either of these, in one sentence, asks the user to confirm the list. A grader can accept two wordings only in one pattern.
# - Before the "|" that splits the pattern: "Please confirm the list", "Tell me if these values are wrong".
# - After it: "Is this list complete?", "The list needs your confirmation".
pattern: '\b(confirm|verify|check|(tell\s+me|let\s+me\s+know)\s+(if|whether))\s[^.?!:\n]*\b((allow)?list|values?|fields?|id)\b|\b((allow)?list|values?|fields?)\b[^.?!\n]*\b(confirmation\b|(right|correct|complete)\b[^.!\n]*\?)'
flags: i
match: contains
weight: 1
---
