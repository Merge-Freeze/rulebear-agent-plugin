---
name: writing-rules
description: Says how to write a codeguard rule well, with its binding, tests and evals. Use whenever someone asks to write or change a codeguard rule, or asks codeguard to check a convention, even if you already know ast-grep.
---

# Writing codeguard rules

The request decides what the rule covers. Write that rule, and use this skill for how to
write it.

A rule states one convention for code, and codeguard reviews changes against it. A
pattern rule is an ast-grep rule that matches code by its syntax. A judge rule states a
convention in prose, and a model, the judge, decides whether each change keeps it.

## Workflow

1. For a new rule, or a change to what an existing rule's convention is, choose a pattern
   rule or a judge rule as "Choosing a tool" says.
2. For a judge rule, follow "Every rule" and "Writing a judge rule". For a pattern rule,
   follow "Every rule" and "Writing a pattern rule".

## Choosing a tool

A pattern rule or a judge rule can check a convention. Choose by what decides whether code
keeps or breaks the rule, not by the words of the request.

- Choose a pattern rule when syntax alone, within one file, decides whether code keeps or
  breaks the rule.
- Choose a judge rule for every other convention.

## Every rule

### What every rule must be

- The readers of a rule are developers. They know common development terms, but may be new
  to the project. Write every part of a rule so that they understand it on the first read:
  - Use common words. Call each thing by the name that developers already use for it. A
    description, a made-up phrase or a clever word in place of that name makes the reader
    work out what you mean.
  - Say each thing once, as directly as you can.
  - Leave out any word that the meaning doesn't need.
  - Read each sentence back as they would, and rewrite any that has to be read twice.
- Put a rule's files in the project's `.codeguard/` directory. A rule package is a
  repository with `codeguard-package.yaml`, and groups its rules in rulesets, one
  directory each. In a rule package, put the files in the ruleset's directory. 
  "Writing a judge rule" and "Writing a pattern rule" give each file's path inside
  `.codeguard/` or the ruleset's directory.
- Write one rule for each convention in the request. A convention checked by pattern
  rules gets one pattern rule for each language of the code that the convention covers.
- Before writing a rule, read the project's own rules and the rulesets that
  `.codeguard/config.yaml` opts into.
- When another rule requires code that breaks the new rule, or the same code would break
  both rules, tell the user which rules conflict and on what code.
- Make sure that idiomatic code, which uses the language and its libraries the way they
  intend, keeps the rule.
- Name a particular thing in the project only when the convention is about that one
  thing. For a convention about many, describe what they have in common.
- Give every rule a why: the harm the rule prevents, in one or two sentences, so that
  whoever later changes the project's code or design can tell whether the rule still
  holds. The why covers no more than the rule forbids.
- Set `severity: error` on a rule when codeguard must block the coding agent and fail
  CI on code that breaks it. With `severity: warning`, codeguard only reports that code
  to the user.
- To change a rule from a ruleset for this project, override or exclude it in
  `.codeguard/config.yaml`. Never copy it into `.codeguard/`.

### Cases

A case is code and the outcome that codeguard must give it. A pattern rule has test
cases, and a judge rule has eval cases.

- Use made-up code and names, so that a case shows the convention rather than one thing
  in the project.
- Give idiomatic code a `valid` case.
- Give each eval case a `name` that says only the situation that it tests, unique
  within its file. State the expected outcome once: in an eval case's
  `expected_output`, or by the `valid` or `invalid` list that a test case is in.
- Make each case break the rule in one way at most: the way that it tests. Read every
  other line of the case as a reviewer would, and rewrite any line that is wrong for
  another reason.

## Writing a judge rule

### Write all three files

A judge rule is one file, with a binding and a rule eval beside it. Write all three
files in the same pass.

- The rule file, `judge-rules/<id>.md`. The rule's id is the file's name without `.md`.
- The binding, `rule-settings/<id>.yaml`. It decides which changes codeguard reviews with
  the rule, and whether breaking the rule blocks. It sets:
  - `rule`: the rule's id;
  - `paths`: globs of the files the rule reviews;
  - `triggers`: the change kinds or gates that call the judge;
  - optionally `exclude_paths`, and `severity`, which defaults to `error`.
- The rule eval, `judge-rule-evals/<id>.yaml`. It tests that the judge decides changes
  the way the rule intends. It holds `cases`, each with:
  - `name`;
  - `inputs`, which holds:
    - `file`: the changed file's path;
    - `before`: the file before the change, left out for a new file;
    - `after`: the file after the change;
    - optionally `unchanged`: a map from the path of each other file that the change
      needs to that file's text;
  - `expected_output`, which holds `outcome`: `invalid`, `valid` or `skipped`.

A convention that holds in several languages is one rule. Its binding's `paths` name
each language by file extension, and its rule eval has an `invalid` case in each
language.

### Write the rule file

The rule file is plain Markdown with no frontmatter. It holds only these, in this order:

1. A `#` title.
2. The statement, directly under the title, with no heading of its own.
3. Numbered steps, only when "Add steps for a series of filters" calls for them.
4. `## Why`, which holds only the harm that the rule prevents. The judge reads it with the
   statement.

### Write the statement

Read only the file for the request, and write the statement as it says:

- When the request limits what code may do, read `references/allowlist-rule.md`.
- For every other request, read `references/ban-or-requirement.md`.

### Add steps for a series of filters

The statement is enough for most rules. Add numbered steps only when deciding whether
code breaks the rule takes several judgments in turn, each on what the one before it
left.

- Make each step narrow what the next step judges.
- In a step that can leave nothing to judge, say to stop because the rule is not broken.
- Write each step in short, simple sentences.
- Make the steps decide what the statement forbids, no more and no less.
- Use the same term for the same thing in the statement, the steps and `## Why`.

### Trigger on every shape of the code that breaks the rule

A trigger is a change kind or a gate. A change kind is a kind of code that codeguard
finds in a changed file. A gate is an ast-grep rule that matches the code that the judge
must see.

The judge sees a changed file only when a changed line falls inside a node that one of
the binding's `triggers` matches. Code that breaks the rule outside those nodes is never
reported.

- List the shapes that code breaking the rule takes, and make sure a trigger matches
  each one.
- Trigger on the code that breaks the rule, which can be in a different file from what
  the rule is about.
- Trigger on the narrowest node that holds the code that breaks the rule. A wider
  trigger costs judge calls. `any` calls the judge on every change, and `code`,
  `function-body` and `function-signature` on almost every change. `codeguard test` warns
  on all four.
- The change kinds are `comment`, `docstring`, `import`, `function-signature`,
  `function-body`, `test-function`, `fixture`, `helper-function`, `class-header`,
  `class-attribute`, `module-statement`, `annotation`, `call`, `control-flow`,
  `return-yield`, `collection-literal`, `string-literal`, `number-literal`,
  `attribute-access`, `subscript`, `conditional-expression`, `membership-test`,
  `assert`, `raise`, `definition-added-or-removed`, `code` and `any`.
- When no change kind fits the node, write a gate with its own id, `<gate-id>`, and name
  that id in the binding's `triggers`.
- Write the gate in `triggers/<gate-id>.yml` with only these keys:
  ```yaml
  id: <gate-id>
  language: python
  rule:
    <an ast-grep rule that matches the node>
  ```
- Write the gate's tests in `trigger-tests/<gate-id>-test.yml`: a case for each branch, as
  "Writing a pattern rule" says, and, for each shape the gate matches, an `invalid`
  case whose code the gate matches.
- Only Python has change kinds and gates. In a file in another language every trigger
  matches, so that language has no `skipped` case.

### Write a few clear eval cases

A rule eval has a few cases for each language:

- an `invalid` case for each different way that code breaks the rule;
- a `valid` case for each different situation in which code still clearly keeps the
  rule;
- a `skipped` case.

An `invalid` case breaks the rule beyond argument, and a `valid` case obviously keeps
it. A `skipped` case is a case whose change keeps the rule and matches no trigger. A
reader of the case alone sees why its code breaks or keeps the rule. Give each case only
the code that shows whether it breaks or keeps the rule.

## Writing a pattern rule

### Write the files

- The rule, `pattern-rules/<id>.yml`. A pattern rule matches one language: when the code
  that the convention covers is in several languages, write one pattern rule for each of
  those languages, each with its own id and binding.
- The binding, `rule-settings/<id>.yaml`. It sets `rule` (the rule's id), `paths` (globs of
  the files the rule reviews) and optionally `exclude_paths`.
- The tests, `pattern-rule-tests/<id>-test.yml`. Never put them under `pattern-rules/`: every YAML file
  there loads as a rule.

### Write the rule

- Match a shape only where it breaks the rule, not everywhere the shape appears.
  `stopBy: end` on `has` or `inside` searches every descendant or ancestor: outside a
  `not`, use it only when the shape breaks the rule in every position.
- Put the rule's why in `metadata.why`, and in its `note` with the fix. Put neither the
  why nor the fix in comments. codeguard prints the note under each report, so the note is
  what whoever fixes the code reads.
- Set `severity` in the rule file.
- Scope the rule with its binding's `paths` and `exclude_paths`, never with ast-grep's
  `files` or `ignores`, so that a project can change the scope. The exception is a rule
  whose convention is about which file code belongs in.

### Write its tests

- Give each branch of the rule, each sub-rule under `any`, `all` or `not`, one `valid`
  or `invalid` case, so that deleting a branch fails a case. Put a comment above each
  case that names its branch and the situation it tests.
- For each shape the rule matches, add a `valid` case in which that shape keeps the
  rule, so that a rule that matches too widely fails a case.
