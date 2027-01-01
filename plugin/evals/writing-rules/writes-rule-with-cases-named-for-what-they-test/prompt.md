---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

Add a rulebear judge rule, no-credentials-in-logs, that flags code that logs a credential. Write an eval for it that covers the different ways code can get this wrong or right.
