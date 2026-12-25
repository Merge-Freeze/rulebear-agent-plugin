---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

Add a codeguard judge rule, route-handlers, that ensures route handlers only include routing responsibilities.

Input files: pyproject.toml, src/shop/__init__.py, src/shop/routes/__init__.py, src/shop/routes/orders.py, src/shop/routes/refunds.py, src/shop/services/__init__.py, src/shop/services/orders.py, src/shop/services/refunds.py
