# rulebear agent plugin

A plugin for Claude Code and Codex. When the agent stops, it reviews the agent's changes against your project's rules and blocks on errors until they're fixed. It also ships the `writing-rules` skill, which writes rules for you.

Full documentation is hosted at <https://DOCS-URL-PLACEHOLDER>. This README covers only how to install and use the plugin.

## What's in the plugin

- Stop and SubagentStop hooks that run `codeguard review` on the agent's changes.
- The `writing-rules` skill. Ask the agent for a rule and the skill writes it, with its tests.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/). The hooks run the codeguard CLI through it, and the first review takes longer while uv fetches it.
- A project with a `.codeguard/` directory. See the [hosted docs](https://DOCS-URL-PLACEHOLDER) for how to set one up.

## Install

### Claude Code

```sh
claude plugin marketplace add Merge-Freeze/rulebear-agent-plugin
claude plugin install codeguard@codeguard --scope project
```

### Codex

```sh
codex plugin marketplace add Merge-Freeze/rulebear-agent-plugin
codex plugin add codeguard@codeguard
```

Then trust the plugin's hooks in `/hooks`. Codex skips a plugin's hooks until you do.

## Use

- Let the agent work. When it stops, the hook reviews its changes. Errors go back to the agent as required fixes, and warnings show to you.
- To add or change a rule, ask the agent for it. The `writing-rules` skill handles the request.
  [Checking your rules](docs/checking-your-rules.md) shows how to find mistakes in a rule.
- To run the CLI yourself, set `CODEGUARD=<path>` to its binary before starting the agent.

## Update

```sh
claude plugin marketplace update codeguard
claude plugin update codeguard@codeguard --scope project
```

## More

Rules, configuration, CI setup and troubleshooting are in the [hosted docs](https://DOCS-URL-PLACEHOLDER).

To work on the plugin, see [Contributing](docs/CONTRIBUTING.md).
