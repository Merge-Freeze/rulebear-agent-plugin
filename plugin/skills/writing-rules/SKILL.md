---
name: writing-rules
description: Says how to write a rulebear rule well, with its tests and evals. Use whenever someone asks to write or change a rulebear rule, or asks rulebear to check a convention, even if you already know ast-grep.
---

# Writing rulebear rules

The request gives the convention for a new rule, or the reason to change an existing one.
Write that rule, and use this skill for how to write it.

A rule states one convention for the project's code. A pattern rule is an ast-grep rule
that matches code by its syntax. A judge rule states a convention in prose, and a model,
the judge, decides whether code keeps it.

## Workflow

Follow this workflow both to write a new rule and to change an existing one.

1. For a new rule, or a change to what an existing rule's convention is, choose a pattern
   rule or a judge rule as "Choosing a tool" says.
2. For a judge rule, before you read any reference file:
   1. Tell the user which kind it is. The section "Kinds of judge rule" describes each kind.
   2. Decide whether it needs numbered steps. The section "When a judge rule needs steps"
      says when it does.
3. Follow "Every rule".
4. Paths to reference files are relative to this skill's base directory, not to the project. Read each reference
   file below when its condition is true, before you write the part of the rule that it
   covers:
   - The rule is a pattern rule: `references/pattern-rule.md`.
   - The rule is a judge rule: `references/judge-rule.md`.
   - The rule is an allowlist: `references/allowlist-rule.md`.
   - The rule is a ban or a requirement: `references/ban-or-requirement.md`.
   - The judge rule needs numbered steps: `references/steps.md`.
5. For a judge rule:
   1. Write the whole rule file, and make all of its text follow this skill, including the parts that the request doesn't mention.
   2. Read `references/judge-rule-evals.md`.
   3. Look at the project's files to find its language, and write the rule's eval in that
      language. If the rule already has an eval, update it to match the changed rule, and
      make all of its cases follow this skill, including their names.

## Choosing a tool

A pattern rule or a judge rule can check a convention. Choose by what decides whether code
keeps or breaks the rule, not by the words of the request.

- Choose a pattern rule when syntax alone, within one file, decides whether code keeps or
  breaks the rule.
- Choose a judge rule for every other convention.

## Kinds of judge rule

Every judge rule is exactly one of these:

- An **allowlist** is a finite list of values. The request or the project's files give
  every allowed value, and code that uses any other value breaks the rule. When you can't
  write out every allowed value from them, write a ban instead.
- A **ban** says what the code must not do.
- A **requirement** says what the code must do.

## When a judge rule needs steps

Most rules need only the statement. Add numbered steps only when the judge must answer
several questions in order, and each question is about what the previous answer found.

If the order of the questions doesn't matter, don't add steps.

## Every rule

### Principles

These apply to every part of a rule, including its title and its why, and to the names of
its cases. Write for developers who don't know the project.

- Name each thing by the term that covers all of it. Never list its parts or give
  examples, because the rule is then applied only to what it names. Only an allowlist
  names each of its values.
- Call each thing by the name that developers already use for it. A description, a made-up
  phrase or a clever word in place of that name makes the reader work out what you mean.
- Define a term only when the rule or the project gives it a meaning of its own.
- Use one term for each thing throughout the rule.
- Say each thing once, as directly as you can.
- Leave out any word that the meaning doesn't need.
- Read each sentence back as they would, and rewrite any that has to be read twice.

### What every rule must be

- Find the `.rulebear/` directory of the project that the request is about, and put the
  rule's files there. If the project has none, create it at the root of the project's
  repository. `references/judge-rule.md` and `references/pattern-rule.md` give each
  file's path inside `.rulebear/`.
- Write one rule for each convention in the request. A convention checked by pattern
  rules gets one pattern rule for each language of the code that the convention covers.
- Make sure that idiomatic code, which uses the language and its libraries the way they
  intend, keeps the rule.
- Name a particular thing in the project only when the convention is about that one
  thing. For a convention about many, describe what they have in common.
- Give every rule a why, which explains why the rule is important: the harm that code
  does when it breaks the rule. The why covers only what the rule forbids.

## After the rule is written

### Cases

A case is code and the outcome that rulebear must give it. A pattern rule has test
cases, and a judge rule has eval cases.

- Use made-up code and names, so that a case shows the convention rather than one thing
  in the project.
- Give idiomatic code a `valid` case.
- Name each eval case for the situation that only that case tests. Say plainly what the
  code does that matters to the rule, so that someone who reads only the name understands
  it. When the code uses one kind of the thing that the rule is about, call it by the
  rule's word for all kinds. Leave out any detail that could change without changing what
  the case tests, and any word that is there only to set the name apart from another
  case's.
- State each case's expected outcome once: in an eval case's `expected_output`, or by
  the `valid` or `invalid` list that a test case is in. An eval case's name never says
  whether the code keeps or breaks the rule.
- Make each case break the rule in one way at most: the way that it tests. Rewrite
  every other line of the case that is wrong for another reason.
