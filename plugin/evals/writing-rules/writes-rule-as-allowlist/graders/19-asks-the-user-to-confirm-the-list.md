---
type: regex
target: last_message
pattern: '\b(confirm|verify|check|(tell\s+me|let\s+me\s+know)\s+(if|whether))\s[^.?!:\n]*\b((allow)?list|values?|fields?|id)\b|\b((allow)?list|values?|fields?)\b[^.?!\n]*\b(confirmation\b|(right|correct|complete)\b[^.!\n]*\?)'
flags: i
match: contains
weight: 1
---
