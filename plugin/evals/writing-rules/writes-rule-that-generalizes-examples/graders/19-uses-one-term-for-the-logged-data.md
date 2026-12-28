---
type: llm
focus: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
weight: 1
---
PASS if the only noun the file uses for what must not be logged is "credential" or "credentials".
FAIL if it uses any other noun for that, or if there is no text.
