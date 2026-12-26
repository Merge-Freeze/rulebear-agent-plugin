# Skipped skill eval cases

`claude plugin eval` runs every case under `evals/`, and has no option to skip one, so a
skipped case lives here until the change that restores it moves it back to
`plugin/evals/writing-rules/`.

- `writing-rules/writes-rule-created-flag-tuples`: its grader that checked case names against a list
  of verbs failed names the skill allows, and is removed. Its
  other graders check an older version of the skill's text, and need rewriting first.
