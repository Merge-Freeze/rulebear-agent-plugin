---
type: llm
focus: { source: file, path: .rulebear/judge-rule-evals/route-handlers.yaml }
weight: 1
---
The output holds eval cases for a rule: a route handler must never do anything except routing. Judge only each case's `name`, beside that case's code.
PASS if every name gives the reason that its case's code breaks or keeps the rule, and no other detail of the code.
FAIL if any name leaves out that reason, if any name gives a detail of the code that isn't part of that reason, or if the file is missing or has no case with a name.
