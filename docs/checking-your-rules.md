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
| [Config validation](#config-validation) | Mistakes in the rule's files | `rulebear test` | No |
| [Pattern tests](#pattern-tests) | A pattern that matches the wrong code | `rulebear test` | No |
| [Trigger checks](#trigger-checks) | A judge that is never asked | `rulebear test` | No |
| [Evals](#evals) | A judge that answers wrongly | `rulebear eval` | Yes |

Run both commands from your project's root. `rulebear test` costs nothing, and the same
files give the same result every time, so run it after every edit.

## Config validation

Each rule has a settings file in `.codeguard/rule-settings/`. It says which rule it's for,
which files the rule reviews, and more.

Say you want a rule to warn instead of block, but you mistype `severity`:

```yaml
rule: no-prices-in-code
paths: ["**/*.py"]
triggers: [number-literal]
severty: warning
```

`rulebear test` warns you:

```
warning: triggers not checked: … is invalid:
  rule-settings.no-prices-in-code.yaml.severty: Extra inputs are not permitted
```

**Read the warnings.** For an unknown setting, a `rule` that doesn't exist or a trigger
that doesn't exist, `rulebear test` still passes. It also skips the
[trigger checks](#trigger-checks) until you fix the mistake, and `rulebear review`, which
checks your code against your rules, stops with an error.

Broken YAML makes `rulebear test` fail. So does a judge rule file without a `# ` title, a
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

## Trigger checks

A **trigger** says which kind of change is worth asking the judge about. With
`triggers: [number-literal]`, the judge is asked when a changed line contains a number, and
not otherwise. This saves time and money. But if a trigger misses, the judge never sees the
code, and the rule silently does nothing.

`rulebear test` checks your triggers against your [eval](#evals) examples. Say one of them
adds this line, and the judge should reject it:

```python
price = 4.50
```

If the rule's settings say `triggers: [string-literal]`, `rulebear test` fails, because
this change has a number and no text in quotes. It also fails if an example's file is
outside the rule's `paths`.

This goes for `valid` examples too: each one needs to set off a trigger, or the judge would
never be asked about it.

If you write your own trigger pattern, give it `valid` and `invalid` examples, as for a
pattern rule. Here `invalid` means code the trigger should match.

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

`rulebear eval` asks the judge about each example, and fails when an answer isn't the one
you expect. It also fails a judge rule that has no `invalid` example.

Unlike `rulebear test`, it calls a model, so it uses your subscription or costs money, and
the answer can differ between runs. Once an eval passes, run `rulebear eval --repeat 2` to
see that it keeps passing. An example that flips usually means the rule's wording is
unclear.
