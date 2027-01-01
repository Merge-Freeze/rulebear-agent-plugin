---
type: llm
focus: { source: file, path: .rulebear/judge-rules/dry.md }
weight: 1
---
The output is a rule file. Judge only its numbered steps. They search the project for code that already does what the new code does.
PASS if a step after the search step says that the code breaks the rule when the search found such code, and the search step does not say so.
FAIL if the search step says that the code breaks the rule, or if no step after it does.
