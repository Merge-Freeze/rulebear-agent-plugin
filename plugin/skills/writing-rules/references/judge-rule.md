# Writing a judge rule

- The rule file, `judge-rules/<id>.md`. The rule's id is the file's name without `.md`.

## Write the rule file

The rule file is plain Markdown with no frontmatter. It holds only these, in this order:

1. A `#` title.
2. The statement, directly under the title, with no heading of its own.
3. Numbered steps, only when "Decide whether a judge rule needs steps" in `SKILL.md`
   calls for them.
4. `## Why`, which holds only the harm that the rule prevents. The judge reads it with the
   statement.

## Check the statement and the steps

Check the statement and any steps against each of these, and against the reference file
that you read for the statement. Rewrite them until they meet it all:

- They say nothing about why the convention exists or what happens when code breaks the
  rule. They have no clause that gives a cause or a purpose, and none that says what
  follows from code breaking the rule, such as what the program then does or what it
  causes. Those go in `## Why`.
- They write every relative pronoun that a phrase needs.
- Where a pronoun could mean more than one noun, they write the noun.

When idiomatic code breaks the rule, or the rule decides a case wrongly or for the wrong
reason, reword the statement or the steps until they decide that case rightly, without
adding a limit that the request doesn't have. Never add a clause that lets the case's code
keep the rule, or an example or the case's code to the rule file: either fits the rule to
that one case, and the rule still decides other code like it wrongly.
