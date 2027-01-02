# Writing the skill's evals

The evals are the cases in `plugin/evals/writing-rules/`, which run with
`claude plugin eval`.
[Contributing](../../../../docs/CONTRIBUTING.md#the-skill-evals) says how to run them.
Each case asks an agent with the skill for a rulebear rule, and grades what the
agent does against what the skill tells it to do.

Write cases and graders as
[Test plugins with evals](https://code.claude.com/docs/en/plugin-evals) says; this
guidance only narrows or extends it.

## Cases

Test only the skill, which covers only writing the rule. Never check whether a rule the
agent writes works, what rulebear would report on any code, or whether its rule
tests or rule evals pass.

- Write the prompt as a person would ask for a rule, a new one or a change to an existing
  one. Have it say what the rule covers, so that the agent decides only how to write it,
  and name the files the agent needs.
- Give each case one right answer that two reviewers reading the agent's output agree on.
- Write each case to test one instruction in the skill. Give the case a prompt that an
  agent who ignores that instruction would get wrong.
- Put a file the case gives the agent under `invalid/` instead of `files/` when it breaks
  one of the skill's instructions on purpose, so a reviewer can tell it from a mistake,
  and have `place-files.sh` copy in both.

## Graders

- Make each grader check one thing, in one file the agent wrote or in its closing
  message.
- Give each case a `tool_used: Skill` grader that passes when the agent loads the
  writing-rules skill.
- Check what the skill tells the agent to do. To decide whether to add an instruction,
  first write a grader for it alone, and run the case with `--ablation with-without`. If
  the grader fails in the runs without the skill, add the instruction and keep the
  grader. If the grader passes in those runs and the agent's output follows the
  instruction, remove the grader and leave the instruction out.
- Give each case graders for the mistake that its prompt tempts the agent to make. Find
  that mistake in the outputs of past runs.
- Use the same grader in every case when it checks something that the skill asks of every
  rule. Keep each case's own graders beside it, because a shared grader can't show whether
  the agent followed the instruction that only that case tests.
- Check structure with a `regex` grader, whose pattern is short enough to verify at a
  glance. Split a structure that needs a longer pattern into several `regex` graders, each
  checking one part of it.
- Check what prose says with an `llm` grader, since a pattern breaks on wording that does
  what the skill asks. Give it short text to read: its verdict varies between runs, and
  varies more the longer the text.
- Check prose with a `regex` grader instead when the outputs of past runs show that every
  output with the fault uses one of a few words, and that outputs without the fault don't
  use them. A pattern gives the same verdict every time. It misses the fault in any other
  words, so read the outputs that pass.
- Write an `llm` grader's rubric as concrete `PASS if` and `FAIL if` conditions that hold
  everything the grader needs to decide. Make a `FAIL if` cover a missing or empty output,
  and leave the output's formatting out of the verdict.
- Write an `llm` grader's rubric about its output alone: the grader sees only that output
  and the rubric, never the case's prompt, files or `expected_outcome`.
- Give an `llm` grader no examples and no lists of words to match: an example narrows the
  grader to what it shows, and a list decides only the words it names.
- Before a new or changed `llm` grader counts, read its verdicts and the output it read
  on a few runs. A small grader model can mark a correct answer wrong.
- Never change a grader because of its verdicts in runs without the skill, except to
  remove one as the bullet on deciding whether to add an instruction says.

## Names

Name cases and graders so the names alone say what each case tests:

- A case's directory is its expected outcome, then what only that case tests.
- Every case with the same outcome starts with the same outcome name.
- A grader's file is its number, then what the agent's output does.
