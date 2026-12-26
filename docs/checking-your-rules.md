# Checking your rules

A **rule** is one convention you want code to follow. There are two kinds:

- A **pattern rule** describes what bad code looks like, and is matched exactly.
- A **judge rule** states the convention in plain words. The **judge**, an AI model, reads
  each change and decides whether it follows the rule.

The [writing-rules skill](../plugin/skills/writing-rules/SKILL.md) writes rules and their
tests for you. This page is about what can go wrong and how you find out.

## The checks at a glance

| Check | Finds | Command | Calls a model? |
|---|---|---|---|
| [Config validation](#config-validation) | Mistakes in the rule's files | `rulebear validate` | No |
| [Pattern tests](#pattern-tests) | A pattern that matches the wrong code | `rulebear test` | No |
| [Trigger checks](#trigger-checks) | A judge that is never asked | `rulebear validate` | No |
| [Evals](#evals) | A judge that answers wrongly | `rulebear eval` | Yes |

Run the commands from your project's root. `rulebear validate` and `rulebear test` cost
nothing, and the same files give the same result every time, so run them after every edit.

## Config validation

Each rule has a settings file in `.codeguard/rule-settings/`. It says which rule it's for,
and which files the rule reviews.

Say you want a rule to warn instead of block, but you mistype `severity`:

```yaml
rule: no-prices-in-code
paths: ["**/*.py"]
triggers: [number-literal]
severty: warning
```

`rulebear validate` fails and names the mistake:

```
… is invalid:
  rule-settings.no-prices-in-code.yaml.severty: Extra inputs are not permitted
```

It fails the same way for a `rule` that doesn't exist or a trigger that doesn't exist. So
does `rulebear review`, which checks your code against your rules.

It also fails on broken YAML in a rule's files, and on a judge rule file without a `# ` title, a
statement and a `## Why` section.

## Pattern tests

A pattern rule comes with examples: `valid` code it must leave alone, and `invalid` code it
must catch. Say a rule bans `print`:

```yaml
id: no-print
valid:
  - logger.info("hi")
invalid:
  - print("hi")
```

If the pattern also matches `logger.info("hi")`, or misses `print("hi")`, `rulebear test`
fails.

After you add an `invalid` example, run `rulebear test --update-all` once. It saves a
snapshot of what the rule matched. Look at the snapshot to see that it matched the right
code.

A trigger pattern you write yourself is tested the same way. There, `invalid` means code the
[trigger](#trigger-checks) should match.

## Trigger checks

A **trigger** says which kind of change is worth asking the judge about. With
`triggers: [number-literal]`, the judge is asked when a changed line contains a number, and
not otherwise. This saves time and money. But if a trigger misses, the judge never sees the
code, and the rule silently does nothing.

`rulebear validate` checks your triggers against your [eval](#evals) examples. Say one of them
adds this line, and the judge should reject it:

```python
price = 4.50
```

If the rule's settings say `triggers: [string-literal]`, `rulebear validate` fails, because
this change has a number and no text in quotes. It also fails if an example's file is
outside the rule's `paths`.

Every example, `valid` ones too, needs to set off a trigger, or the judge would never be
asked about it.

`rulebear validate` also warns about a trigger so broad, such as `any`, that the judge is
asked about almost every change.

## Evals

An **eval** is a set of examples for a judge rule, each a change and the answer you expect.
It lives in `.codeguard/judge-rule-evals/`.

```yaml
cases:
  - name: a price written in the code
    inputs:
      after: |
        price = 4.50
    expected_output:
      outcome: invalid
  - name: a price read from the menu
    inputs:
      after: |
        price = menu.price_of(item_number=2)
    expected_output:
      outcome: valid
```

`rulebear eval --rule no-prices-in-code` asks the judge about each of that rule's examples,
and fails when an answer isn't the one you expect. It also fails a judge rule that has no
`invalid` example.

It calls a model, so it uses your subscription or costs money, and the answer can differ
between runs. Once an eval passes, run it again with `--repeat 2` to see that it keeps
passing. An example that flips usually means the rule's wording is unclear.
