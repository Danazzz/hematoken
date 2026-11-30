# Hematoken

Hematoken packages **`token-saver`**, an Agent Skill for developers who keep hitting coding-agent usage limits. It helps Claude Code and Codex decide how much context, exploration, and model effort a change needs. The unit of work is a change you can verify.

> Rename a CSV header? Find the writer, edit it, and run the export. Changing a shared access rule? Trace its callers and check the affected paths before editing.

## Install

From the project where you want to use the skill, run the following command with Node.js and npm available. The installer lets you choose the agent and installation scope.

```sh
npx skills add Danazzz/hematoken --skill token-saver
```

For a manual installation, download or clone this repository and copy the entire [token-saver folder](skills/token-saver/) into one of these locations. The final directory should contain `SKILL.md`.

| Client | This project | All your projects |
| --- | --- | --- |
| Claude Code | `.claude/skills/token-saver/` | `~/.claude/skills/token-saver/` |
| Codex CLI | `.agents/skills/token-saver/` | `~/.agents/skills/token-saver/` |

Open the target project in a fresh session. In Claude Code, type `/token-saver`. In Codex CLI, type `$token-saver` and select the skill. If discovery fails, check the final path for a duplicated folder name. For manual installs, refresh the same folder to update it or remove that copy to uninstall. [Skills CLI](https://github.com/vercel-labs/skills) · [Claude Code skills](https://code.claude.com/docs/en/skills) · [Codex skills](https://developers.openai.com/codex/skills)

## Try it in two minutes

The [CSV fixture](examples/export.py) uses only the Python 3 standard library. In a disposable checkout of this repository, make the skill available to your client, then get a baseline:

```sh
python3 examples/export.py 2 7
```

The two output lines should be `entries,total` and `2,9`. Give your agent this task:

```text
/token-saver Rename the first column in examples/export.py from entries to count.
Keep the totals and row order. Run the example and show the output.
```

For Codex, replace `/token-saver` with `$token-saver`. Success means the header reads `count,total` and the data row still reads `2,9`. The fixture in this repository intentionally starts with the original header so you can replay the exercise.

## How the skill makes decisions

| Situation | What to expect |
| --- | --- |
| Known file, symbol, or failing test | Inspect the relevant lines and use a deterministic command where practical. |
| Unknown callers or cross-module impact | Query a configured CodeGraph index if available, then check the source. Follow imports, routes, or targeted text matches when the index is missing or stale. |
| Repetitive, independently checkable subtask | Consider an available lower-cost model if handoff is worthwhile and delegation is permitted. |
| Conflicting evidence or a consequential design decision | Spend more reasoning on the decision, then run checks against affected behavior. |
| Switching sessions | Carry forward the goal, relevant paths, decision, last check, and next action. |

The skill ships as instructions and optional Codex display metadata. Model selection depends on the client, account, and configured agents. An existing session can still benefit from focused reads and shorter logs when model switching is unavailable. CodeGraph is optional. Installing the skill adds no provider, API key, agent, or billing configuration.

## Evaluate it on your own work

Compare the same task in fresh checkouts with the same starting files, model, and required checks. Use separate sessions with and without the skill. Record completion, test results, retries, and whichever usage counters the client actually exposes. Compare input, output, and cached tokens separately. A subscription quota percentage measures something different from a token count. This project has no published percentage-savings benchmark.

## Project information

Read the [skill instructions](skills/token-saver/SKILL.md), [privacy notice](PRIVACY.md), and [contribution guide](CONTRIBUTING.md). For an example of the format this project uses, see the [Agent Skills specification](https://agentskills.io/specification).

## License

The skill, documentation, and example are available under the [MIT License](LICENSE).
