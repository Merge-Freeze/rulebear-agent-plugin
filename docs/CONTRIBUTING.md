# Contributing

CI ([`ci.yaml`](../.github/workflows/ci.yaml)) runs the tests on every pull request. It
runs the skill evals on a pull request that is out of draft and changes the skill or its
evals. The evals fail without running if whoever opened the pull request doesn't have write
access to this repository, or if it comes from a fork.

## The tests

The tests cover `plugin/hooks/stop.py`, and call neither codeguard nor a model:

```sh
uvx pytest tests
```

## Change the writing-rules skill

Before changing the `writing-rules` skill, in `plugin/skills/writing-rules/`, or its
evals, in `plugin/evals/writing-rules/`, load the
[authoring-writing-rules skill](../.claude/skills/authoring-writing-rules/SKILL.md).
It says what the skill must be and how to write its evals.
[The skill evals](#the-skill-evals) says how to run them.

The authoring-writing-rules skill and the
[writing-skills skill](../.claude/skills/writing-skills/SKILL.md) it loads draw on these
sources. Guidance none of them covers is codeguard's own decision.

- [The new rules of context engineering for Claude 5 generation models](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)
  (Jul 24, 2026):
  - writing only what the agent wouldn't know;
  - brevity;
  - progressive disclosure;
  - when examples constrain;
  - constraining a skill only in highly important areas.
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices):
  - plain, clear language;
  - when to give a reason;
  - examples that steer format;
  - telling the agent what to do rather than what not to do.
- [Extend Claude with skills](https://code.claude.com/docs/en/skills):
  - the `description`;
  - a concise body;
  - what goes in `SKILL.md` versus a reference file.
- [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals.md):
  - eval prompts;
  - graders on the result and on the steps (`tool_used`);
  - `regex` versus `llm` graders;
  - rubrics.

## The skill evals

The skill evals run the writing-rules skill's cases, in `plugin/evals/writing-rules/`:

```sh
claude plugin eval ./plugin --scaffold --allow-tools Write Edit \
  --runs 1 --threshold 1 --ablation none \
  --model <agent model> --judge-model claude-haiku-5-5 \
  --trust-plugin --no-publish
```

Then run it again with `--runs 2`. The graders run on Haiku 5.5, for speed and cost.
`--case <name>` runs only the case a change touches. The command runs on a signed-in
`claude` CLI; CI runs it on the `CLAUDE_CODE_OAUTH_TOKEN` secret
([`ci.yaml`](../.github/workflows/ci.yaml)).

While you change the skill or its evals, add `--keep-temp` and `--json <path>` to each run:

- `--json <path>` writes each run's scores, each grader's votes as `judgeVotes`, and the
  text each grader read as `evidence` to that file.
- `--keep-temp` keeps each run's directory. The JSON gives its trace as `tracePath`. The
  trace shows each file the agent read and each tool it called.
- When a run with the skill fails or a grader's votes split, read that run's trace and
  that grader's `evidence` before you decide on a fix. The grader's reasons for a vote
  aren't kept, so decide from the `evidence` whether the skill or the grader is unclear.
- Once every case passes, delete the kept directories. Each run's directory is the folder
  above `out/` in its `tracePath`, and takes about 200 MB.

When a change adds a case, adds or removes a grader, or changes what the skill tells the
agent to do, first run the command once with `--ablation with-without --runs 2`, before
the runs with `--runs 1` and `--runs 2`. In the runs without the skill, the whole plugin
is left out. When the agent there writes no new rule file, a grader that reads that file
fails; that isn't a finding. A grader that passes in both arms may check something the
agent does without the skill: read what the agent wrote without it to see why.

The [authoring-writing-rules skill](../.claude/skills/authoring-writing-rules/SKILL.md)
says how to write a case and its graders.

## Run your clone in a project

The plugin and the review hook run from a clone separately.

For the review hook, name the clone's `plugin/hooks/stop.py` in the project's own hook
command. Edits to it apply on the next hook run.

For the plugin:

- Claude Code: in the project's `.claude/settings.local.json`, declare the marketplace
  as a directory, which replaces the GitHub entry for you only
  ([Plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces)).
  ```json
  {
    "extraKnownMarketplaces": {
      "codeguard": {
        "source": { "source": "directory", "path": "/path/to/rulebear-agent-plugin" }
      }
    }
  }
  ```
  Edits to `plugin.json` need `/reload-plugins`.
- Codex:
  ```sh
  codex plugin marketplace add /path/to/rulebear-agent-plugin
  codex plugin add codeguard@codeguard
  ```
  Run `codex plugin add` again after each edit.

To choose the codeguard that `stop.py` runs, start the agent with `CODEGUARD=<path>`.
