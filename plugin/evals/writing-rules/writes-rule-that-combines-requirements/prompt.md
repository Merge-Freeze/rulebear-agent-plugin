---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

Add rulebear judge coverage for the messages of the exceptions we raise. A message has to say which operation failed, say what caused the failure, and leave out anything that isn't about the failure.
