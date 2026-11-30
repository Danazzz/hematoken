# Contributing to Hematoken

Open an issue to describe a repeatable situation where the skill gave unhelpful guidance, or submit a focused pull request. A small reproducible example is particularly valuable for an instruction-only skill.

## Reproduce the behavior

Include the client, relevant version, prompt, available tools, expected outcome, and what you observed. Use synthetic inputs. For an efficiency claim, include the model, required checks, completion result, and the counter you measured. A shorter answer alone does not establish a lower task cost.

## Make a change

1. Edit [SKILL.md](skills/token-saver/SKILL.md) for changes to agent behavior. Keep host-specific detail in the README when users only need it for setup. Preserve the skill name so existing invocations continue to work.
2. Try the [README example](README.md) from a clean copy. Check that the CSV header changes while the numeric data stays identical. For workflow changes, try a task without a graph index or model switching as well.
3. In the pull request, describe the user-visible difference and include a short before-and-after example. State which checks ran and which environments you could not test.

Keep sample projects, screenshots, and logs free of secrets and real customer data. The [privacy notice](PRIVACY.md) explains the relevant data boundaries.
