---
type: llm
focus: { source: file, path: .rulebear/judge-rules/route-handlers.md }
weight: 1
---
Read only the sentence between the title and `## Why`. It says what a route handler must never do, and may name an exception. Leave the exception out of the verdict.
PASS if what it forbids is unrestricted: anything at all that a route handler could do or be responsible for.
FAIL if what it forbids is restricted to one particular kind of work, or if there is no sentence.
