# Writing the statement of an allowlist rule

The statement is a rule. Rules must be clear in order to be followed and judged.

Every rule is exactly one of these three kinds:

- A **requirement** says what the code must do.
- A **ban** says what the code must not do.
- The statement of an **allowlist rule** says the only things that the code may do, and
  nothing about what it may not do. After writing the rule's files, ask the user to
  confirm the list.

When the request limits what code may do, first work out everything that the limit allows.
Then write an allowlist rule for it.

Code that does what the rule says keeps the rule. All other code that it covers breaks the
rule.

A rule has no exceptions, because an exception lets through code that does the harm in
`## Why`.

A rule is not:

- a list of ways to break it, because all other code already breaks it
- a list of examples, because the rule would then cover only those
- the reason for it, which goes in `## Why`
- instructions for fixing or reviewing code

Use the words that developers already use.

When idiomatic code breaks the statement, or the statement decides a case wrongly or for
the wrong reason, reword the statement until it decides that case rightly. Never add a
clause that lets the case's code keep the rule, or an example or the case's code to the
rule file: either fits the rule to that one case, and the rule still decides other code
like it wrongly.
