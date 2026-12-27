# rulebear agent plugin

A plugin for Claude Code and Codex. It ships the `writing-rules` skill, which writes your project's rules for you. It also holds `plugin/hooks/stop.py`, which reviews the agent's changes against those rules when a project's own hooks run it.

Full documentation is hosted at <https://DOCS-URL-PLACEHOLDER>. This README covers only how to install and use the plugin.

## What's in the plugin

- The `writing-rules` skill. Ask the agent for a rule and the skill writes it, with its tests.
- `plugin/hooks/stop.py`, which runs `codeguard review`. The plugin registers no hooks, so a project registers this script as its own Stop and SubagentStop hooks.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/). `stop.py` and the codeguard CLI run through it, and the first run takes longer while uv fetches it.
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

## Use

- With the script registered in your project, let the agent work. When it stops, the hook reviews its changes. Errors go back to the agent as required fixes, and warnings show to you.
- To add or change a rule, ask the agent for it. The `writing-rules` skill handles the request.
- To run another build of the CLI, set `CODEGUARD=<path>` to its binary before starting the agent.

## Update

```sh
claude plugin marketplace update codeguard
claude plugin update codeguard@codeguard --scope project
```

## More

Rules, configuration, CI setup and troubleshooting are in the [hosted docs](https://DOCS-URL-PLACEHOLDER).

To work on the plugin, see [Contributing](docs/CONTRIBUTING.md).
