---
name: token-saver
description: Use on coding tasks when the user asks to conserve tokens or quota, route work by model, limit codebase exploration, or resume work with less context.
---

# Token Saver

Optimize usage per **verified change**. Honor the user's model choice, requested checks, and repository instructions. Use the user's language. Apply these decisions quietly unless a choice affects cost, scope, or the result.

## Choose how much model work to use

| Work in front of you | First choice |
| --- | --- |
| Known path, literal lookup, rename, formatting, or test run | Use a local command or existing tool. Keep a small edit in the current session. |
| Bounded, repetitive work with a clear expected result | Use a lower-cost model if the host offers it and switching or handing off costs less than finishing here. |
| Ordinary feature with a known pattern | Use the current general-purpose coding model and follow one existing implementation. |
| Cross-module contract, permissions, migration, or conflicting evidence | Give the consequential decision more reasoning or a stronger available model. Return routine implementation to the normal tier when practical. |

Check what the current client and account actually expose. In Claude Code, use a configured Haiku subagent for a self-contained lookup when worthwhile. A user-selected `opusplan` pairs Opus planning with Sonnet implementation on supported accounts. In Codex, select an available model and effort through the client when possible, or use a configured agent with its own `model` and `model_reasoning_effort`. Delegate only when permitted and useful. Give a worker one question, relevant paths, and a return format. Keep one owner for edits.

If the host gives you no model control, continue on the current model with focused tools. Suggest a user-operated switch only when it would materially help. Report a switch only if the runtime confirms it. Preserve billing settings and provider boundaries unless the user requests a change.

## Find just enough code

1. Identify the behavior to change and the smallest observation that proves success. Start at a known route, label, failing test, or symbol.
2. Use a targeted text search for literals and exact names. Use an available, indexed CodeGraph for relationships such as callers, implementations, or affected modules. Request a small result for the current project. Confirm likely edits in source. If the index is missing, stale, or misses dynamic wiring, follow imports, route registration, or targeted text matches. Expand only to answer a specific open question.
3. Read relevant ranges and the working diff. Filter noisy output locally before it enters context. Preserve the command's actual exit status and the first actionable failure. When a retry reproduces the same failure, change the hypothesis or gather new evidence.
4. Run the focused check, then any required checks and checks warranted by the affected callers. Report the result and remaining uncertainty once. On a session change, hand over the goal, relevant paths, decision, last check, and next action. Reuse an existing task note if available.

For a savings comparison, use the host's reported usage for comparable completed tasks with the same model and checks. Keep token counts, cache reads, and subscription quota in their own units. If telemetry is unavailable, label retries or repeated reads as proxies and leave the savings figure unknown.
