---
type: regex
target: last_message
# Passes if one sentence asks the user to confirm the list. Each named group is one way to ask, and any one is enough:
# - confirm_the_list: "Please confirm the list", "Tell me if these values are wrong"
# - list_needs_confirmation: "The list needs your confirmation"
# - is_the_list_right: "Is this list complete?"
pattern: '(?<confirm_the_list>\b(confirm|verify|check|(tell\s+me|let\s+me\s+know)\s+(if|whether))\s[^.?!:\n]*\b((allow)?list|values?|fields?|id)\b)|(?<list_needs_confirmation>\b((allow)?list|values?|fields?)\b[^.?!\n]*\bconfirmation\b)|(?<is_the_list_right>\b((allow)?list|values?|fields?)\b[^.?!\n]*\b(right|correct|complete)\b[^.!\n]*\?)'
flags: i
match: contains
weight: 1
---
