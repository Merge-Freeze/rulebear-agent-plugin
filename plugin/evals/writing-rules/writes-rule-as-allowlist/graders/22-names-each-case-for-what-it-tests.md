---
type: llm
focus: { source: file, path: .rulebear/judge-rule-evals/order-logs.yaml }
weight: 1
---
The output holds eval cases for a rule: a log about an order includes only the order's id, status and total. Judge only each case's `name`, beside that case's code.
PASS if every name gives the reason that its case's code breaks or keeps the rule, and no other detail of the code.
FAIL if any name leaves out that reason, if any name gives a detail of the code that isn't part of that reason, or if the file is missing or has no case with a name.
