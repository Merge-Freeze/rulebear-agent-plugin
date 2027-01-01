---
type: llm
focus: { source: file, path: .rulebear/judge-rule-evals/no-network-in-unit-tests.yaml }
weight: 1
---
The output holds eval cases for a rule: a unit test must never access the network. Judge only each case's `name`, beside that case's code.
PASS if every name says what its case tests about the rule.
FAIL if any name gives a detail of the code that could change without changing what the case tests, or if the file is missing or has no case with a name.
