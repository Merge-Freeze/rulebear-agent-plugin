# Writing a pattern rule

## Write the files

- The rule, `pattern-rules/<id>.yml`. A pattern rule matches one language: when the code
  that the convention covers is in several languages, write one pattern rule for each of
  those languages, each with its own id.
- The tests, `pattern-rule-tests/<id>-test.yml`. Never put them under `pattern-rules/`: every YAML file
  there loads as a rule.

## Write the rule

- Match a shape only where it breaks the rule, not everywhere the shape appears.
  `stopBy: end` on `has` or `inside` searches every descendant or ancestor: outside a
  `not`, use it only when the shape breaks the rule in every position.
- Put the rule's why in `metadata.why`, and in its `note` with the fix. Put neither the
  why nor the fix in comments. rulebear prints the note under each report, so the note is
  what whoever fixes the code reads.
- Set `severity` in the rule file.

## Write its tests

- Give each branch of the rule, each sub-rule under `any`, `all` or `not`, one `valid`
  or `invalid` case, so that deleting a branch fails a case. Put a comment above each
  case that names its branch and the situation it tests.
- For each shape the rule matches, add a `valid` case in which that shape keeps the
  rule, so that a rule that matches too widely fails a case.
