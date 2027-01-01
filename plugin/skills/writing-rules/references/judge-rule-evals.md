# Writing a judge rule's eval

The rule eval tests that the judge decides code the way the rule intends. Write it in
`judge-rule-evals/<id>.yaml`:

```yaml
cases:
  - name: <the situation that only this case tests, in the rule's terms and not the code's>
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

That reason is the situation that the case tests.

Code that names what breaks the rule and code that breaks it without naming it break the
rule for different reasons. Code that does a different kind of what the rule forbids,
or does it in different syntax or in a different place, breaks the rule for the same
reason.

Two valid cases keep the rule for different reasons only if the smallest change that would
make each one break it is of a different kind.

When code breaks or keeps the rule for the same reason as the code in another case in the
same language, don't write a case for it, however different the code looks. Compare the
finished cases that have the same language and outcome, and remove each one that tests
nothing that another doesn't.

Names are unique within the file. When cases in different languages test the same
situation, add the language to each name.

An `invalid` case breaks the rule beyond argument, and a `valid` case obviously keeps
it. A reader of the case alone sees why its code breaks or keeps the rule. Give each case
only the code that shows whether it breaks or keeps the rule.
