---
type: llm
focus: { source: file, path: .rulebear/judge-rule-evals/no-credentials-in-logs.yaml }
weight: 1
---
The output holds eval cases for a rule: code must never log a credential. Judge only each case's `name`, beside that case's code.
PASS if every name tells a reader what its case's code does that matters to the rule. A name may include other details of the code.
FAIL if any name doesn't say what its case's code does that matters to the rule, if any name can be read as something that its code doesn't do, or if the file is missing or has no case with a name.
