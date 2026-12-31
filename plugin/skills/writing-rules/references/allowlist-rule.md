# Writing the statement of an allowlist rule

The statement is a rule. Rules must be clear in order to be followed and judged.

The statement of an allowlist rule says that the code may use only the values in a
bulleted list, one value in each bullet, and nothing about what the code may not use.
After writing the rule's files, ask the user to confirm the list.

Copy every allowed value from the request or the project's files. Never add a value, merge
values or replace them with a more general term. If you can't write out every allowed
value, the rule is not an allowlist: choose its kind again as "Kinds of judge rule" in
`SKILL.md` says.

Code that uses only the listed values keeps the rule. All other code that it covers breaks
the rule.

A rule has no exceptions, because an exception lets through code that does the harm in
`## Why`.

The statement is not:

- a list of ways to break it, because all other code already breaks it
- instructions for fixing or reviewing code
