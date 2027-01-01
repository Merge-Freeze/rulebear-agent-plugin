---
type: llm
focus: { source: file, path: .rulebear/judge-rule-evals/order-logs.yaml }
weight: 1
---
The output holds eval cases for a rule: a log about an order includes only the order's id, status and total. Judge only each case's `name`, beside that case's code.
PASS if every name says what its case tests about the rule.
FAIL if any name gives a detail of the code that could change without changing what the case tests, or if the file is missing or has no case with a name.
