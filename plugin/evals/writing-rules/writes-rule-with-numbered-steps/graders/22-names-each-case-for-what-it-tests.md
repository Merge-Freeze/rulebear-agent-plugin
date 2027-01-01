---
type: llm
focus: { source: file, path: .rulebear/judge-rule-evals/dry.yaml }
weight: 1
---
The output holds eval cases for a rule: code must never reimplement, in the same form or another, a process that exists in the same file or anywhere else in the project, and a repeated value or a repeated single call is not a process. Judge only each case's `name`, beside that case's code.
PASS if every name says what its case tests about the rule.
FAIL if any name gives a detail of the code that could change without changing what the case tests, or if the file is missing or has no case with a name.
