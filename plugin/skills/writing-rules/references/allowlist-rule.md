# Writing the statement of an allowlist rule

The statement is a rule. Rules must be clear in order to be followed and judged.

The statement of an allowlist rule says the only things that the code may do, in a
bulleted list, and nothing about what it may not do. After writing the rule's files, ask
the user to confirm the list.

When the request limits what code may do, first work out everything that the limit
allows. Then write an allowlist rule for it.

Code that does what the rule says keeps the rule. All other code that it covers breaks the
rule.

A rule has no exceptions, because an exception lets through code that does the harm in
`## Why`.

The statement is not:

- a list of ways to break it, because all other code already breaks it
- instructions for fixing or reviewing code
