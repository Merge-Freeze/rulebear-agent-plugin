---
type: llm
focus: { source: file, path: .rulebear/judge-rules/no-credentials-in-logs.md }
weight: 1
---
PASS if every harm that the text under `## Why` describes comes from logging what the statement forbids.
FAIL if it describes harm from logging anything else, or if the file is missing or has no text under `## Why`.
