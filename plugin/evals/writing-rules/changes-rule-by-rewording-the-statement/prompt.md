---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

codeguard reports the test in the no-network-in-unit-tests rule's eval case 'a test that compares a URL'. Fix the rule.

Input files: .codeguard/judge-rules/no-network-in-unit-tests.md, .codeguard/rule-settings/no-network-in-unit-tests.yaml, .codeguard/judge-rule-evals/no-network-in-unit-tests.yaml, src/shop/__init__.py, src/shop/shipping.py, tests/unit/test_shipping.py
