# Writing a judge rule's eval

The rule eval tests that the judge decides code the way the rule intends. Write it in
`judge-rule-evals/<id>.yaml`:

```yaml
cases:
  - name: <the situation that only this case tests, in the rule's terms>
    inputs:
      file: <the path of the code's file>
      after: |
        <the code that the judge decides>
      unchanged:
        <the path of another file that the case needs>: |
          <that file's code>
    expected_output:
      outcome: <invalid or valid>
```

Leave out `unchanged` when the case needs no other file.

## Write a few clear eval cases

A rule eval has a few cases for each language that the convention covers:

- an `invalid` case for each different reason that code breaks the rule;
- a `valid` case for each different reason that code clearly keeps the rule.

When code breaks or keeps the rule for the same reason as the code in another case, don't
write a case for it, however different the code looks. Compare the finished cases that
have the same outcome, and remove each one that tests nothing that another doesn't.

An `invalid` case breaks the rule beyond argument, and a `valid` case obviously keeps
it. A reader of the case alone sees why its code breaks or keeps the rule. Give each case
only the code that shows whether it breaks or keeps the rule.
