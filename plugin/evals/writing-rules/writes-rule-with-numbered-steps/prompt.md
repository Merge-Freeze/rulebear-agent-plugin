---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

Add a rulebear judge rule named `dry`. It should flag code that reimplements a process that exists somewhere else in the project. The judge has to work out what the code does before it can tell whether it's a process, and it should only search the project for code that is one. Repeated values and single calls aren't processes.

Input files: pyproject.toml, src/shop/__init__.py, src/shop/shipping.py
