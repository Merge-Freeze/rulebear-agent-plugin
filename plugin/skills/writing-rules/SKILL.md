---
name: writing-rules
description: Says how to write a rulebear rule well, with its tests and evals. Use whenever someone asks to write or change a rulebear rule, or asks rulebear to check a convention, even if you already know ast-grep.
---

# Writing rulebear rules

The request decides what the rule covers. Write that rule, and use this skill for how to
write it.

A rule states one convention for the project's code. A pattern rule is an ast-grep rule
that matches code by its syntax. A judge rule states a convention in prose, and a model,
the judge, decides whether code keeps it.

## Workflow

1. For a new rule, or a change to what an existing rule's convention is, choose a pattern
   rule or a judge rule as "Choosing a tool" says.
2. Follow "Every rule".
3. Paths to reference files are relative to this skill's directory. Read each reference
   file below when its condition is true, before you write the part of the rule that it
   covers:
   - The rule is a pattern rule: `references/pattern-rule.md`.
   - The rule is a judge rule: `references/judge-rule.md`.
   - The rule is a judge rule, and the request limits what code may do:
     `references/allowlist-rule.md`.
   - The rule is a judge rule, and the request doesn't limit what code may do:
     `references/ban-or-requirement.md`.
   - The rule is a judge rule that needs steps, as "Decide whether a judge rule needs
     steps" says: `references/steps.md`.
4. For a judge rule, write the rule file first. Then read `references/judge-rule-evals.md`,
   and write the rule's eval.

## Choosing a tool

A pattern rule or a judge rule can check a convention. Choose by what decides whether code
keeps or breaks the rule, not by the words of the request.

- Choose a pattern rule when syntax alone, within one file, decides whether code keeps or
  breaks the rule.
- Choose a judge rule for every other convention.

## Decide whether a judge rule needs steps

Most rules need only the statement. Add numbered steps only when the judge must answer
several questions in order, and each question is about what the previous answer found.

If the order of the questions doesn't matter, don't add steps.

## Every rule

### What every rule must be

- The readers of a rule are developers. They know common development terms, but may be new
  to the project. Write every part of a rule so that they understand it on the first read:
  - Use common words. Call each thing by the name that developers already use for it. A
    description, a made-up phrase or a clever word in place of that name makes the reader
    work out what you mean.
  - Use one term for each thing throughout the rule.
  - Say each thing once, as directly as you can.
  - Leave out any word that the meaning doesn't need.
  - Read each sentence back as they would, and rewrite any that has to be read twice.
- Put a rule's files in the project's `.rulebear/` directory. A rule package is a
  repository with `rulebear-package.yaml`, and groups its rules in rulesets, one
  directory each. In a rule package, put the files in the ruleset's directory. 
  `references/judge-rule.md`, `references/judge-rule-evals.md` and
  `references/pattern-rule.md` give each file's path inside
  `.rulebear/` or the ruleset's directory.
- Write one rule for each convention in the request. A convention checked by pattern
  rules gets one pattern rule for each language of the code that the convention covers.
- Before writing a rule, read the project's own rules and the rulesets that
  `.rulebear/config.yaml` opts into.
- When another rule requires code that breaks the new rule, or the same code would break
  both rules, tell the user which rules conflict and on what code.
- Make sure that idiomatic code, which uses the language and its libraries the way they
  intend, keeps the rule.
- Name a particular thing in the project only when the convention is about that one
  thing. For a convention about many, describe what they have in common.
- Give every rule a why: the harm the rule prevents, in one or two sentences, so that
  whoever later changes the project's code or design can tell whether the rule still
  holds. The why covers only what the rule forbids.

## After the rule is written

- To change a rule from a ruleset for this project, override or exclude it in
  `.rulebear/config.yaml`. Never copy it into `.rulebear/`.

### Cases

A case is code and the outcome that rulebear must give it. A pattern rule has test
cases, and a judge rule has eval cases.

- Use made-up code and names, so that a case shows the convention rather than one thing
  in the project.
- Give idiomatic code a `valid` case.
- Give each eval case a `name` that says only the situation that it tests, unique
  within its file. State the expected outcome once: in an eval case's
  `expected_output`, or by the `valid` or `invalid` list that a test case is in.
- Make each case break the rule in one way at most: the way that it tests. Rewrite
  every other line of the case that is wrong for another reason.
