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
| [Config validation](#config-validation) | A rule's files are the wrong shape, or a value doesn't exist | `rulebear validate` | No |
| [Pattern tests](#pattern-tests) | A pattern that matches the wrong code | `rulebear test` | No |
| [Trigger checks](#triggers) | A trigger pattern that matches the wrong code, or a very broad trigger | `rulebear test` | No |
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

It fails the same way for a `rule` or a trigger that doesn't exist, for broken YAML in a
rule's files, and for a judge rule file without a `# ` title, a statement and a `## Why`
section.

`rulebear test`, `rulebear eval` and `rulebear review` (which checks your code against your
rules) run these checks first, and stop if one fails.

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

## Triggers

A **trigger** says which kind of change is worth asking the judge about. With
`triggers: [number-literal]`, the judge is asked when a changed line contains a number, and
not otherwise. This saves time and money. But if a trigger misses, the judge never sees the
code, and the rule silently does nothing.

`rulebear test` warns about a trigger so broad, such as `any`, that the judge is asked about
almost every change.

If you write your own trigger pattern, give it `valid` and `invalid` examples, as for a
pattern rule. There, `invalid` means code the trigger should match, and `rulebear test`
checks it.

## Evals

An **eval** is a change, and the answer you expect from the judge. A rule's evals live in
`.codeguard/judge-rule-evals/<rule>/`. Split them into as many files as you like, and give
each case its own `name`:

```yaml
# .codeguard/judge-rule-evals/no-prices-in-code/prices.yaml
cases:
  - name: a price written in the code
    inputs:
      after: |
        price = 4.50
    expected: invalid
  - name: a price read from the menu
    inputs:
      after: |
        price = menu.price_of(item_number=2)
    expected: valid
```

Each case's change needs to set off one of the rule's triggers, here a number. Otherwise the
judge isn't asked, and `rulebear eval` fails the case.

Before you spend anything on the judge, `rulebear test` checks that each case is well
formed, belongs to a judge rule, uses a file inside the rule's `paths` and changes some
code.

`rulebear eval --rule no-prices-in-code` asks the judge about each of that rule's examples,
and fails when an answer isn't the one you expect. It also fails a judge rule that has no
`invalid` example.

It calls a model, so it uses your subscription or costs money, and the answer can differ
between runs. Once an eval passes, run it again with `--repeat 2` to see that it keeps
passing. An example that flips usually means the rule's wording is unclear.
