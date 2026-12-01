# cstack

cstack is my personal collection of agent skills and project guidance. I use it to carry the working habits I value across my own projects, so I do not have to restate them every time I start somewhere new.

The stack reflects my tools, preferences, and ways of working. It is not a ready-made set of defaults for every developer or team. If you found this repository and want to use it, treat it as a starting point: review the guidance, keep what fits, and customize the rest for your projects.

## What is included

- [`AGENTS.md`](AGENTS.md) contains always-on guidance for working with me and my projects.
- [`CLAUDE.md`](CLAUDE.md) is a small Claude Code entry point that refers to the shared guidance.
- [`skills/`](skills/) contains focused workflows. Each skill lives in a directory with a `SKILL.md` file and is intended to be used when its description matches the task.
- [`ROADMAP.md`](ROADMAP.md) records the long-term direction for cstack.

### Skill catalog

#### Planning and design

- [`task-framing`](skills/task-framing/SKILL.md) — clarify, challenge, or stress-test a plan or design.
- [`planning-and-execution`](skills/planning-and-execution/SKILL.md) — organize substantial work into outcomes, dependencies, execution, and verification.
- [`design-exploration`](skills/design-exploration/SKILL.md) — compare options when a product or technical direction is uncertain.
- [`engineering-design`](skills/engineering-design/SKILL.md) — shape module boundaries, interfaces, data structures, and types.

#### Building, debugging, and verification

- [`debugging-and-change-impact`](skills/debugging-and-change-impact/SKILL.md) — diagnose unexpected behavior and assess the reach of a change.
- [`safe-execution-and-migrations`](skills/safe-execution-and-migrations/SKILL.md) — handle changes where compatibility, retries, interruptions, or recovery matter.
- [`durable-learning`](skills/durable-learning/SKILL.md) — prevent a demonstrated recurring mistake with a lasting correction.
- [`simplification`](skills/simplification/SKILL.md) — simplify existing code while preserving behavior and contracts.
- [`verification-and-testing`](skills/verification-and-testing/SKILL.md) — choose and run checks for behavior changes, fixes, and regressions.
- [`project-verification`](skills/project-verification/SKILL.md) — make repeatable checks for real user-visible application behavior.
- [`formal-verification`](skills/formal-verification/SKILL.md) — model or prove important state, protocol, or concurrency properties.
- [`measurement-and-benchmarks`](skills/measurement-and-benchmarks/SKILL.md) — measure and compare performance.
- [`adversarial-review`](skills/adversarial-review/SKILL.md) — inspect changes and designs for bugs, security issues, and weak assumptions.
- [`modernize`](skills/modernize/SKILL.md) — bring an older pull request up to date.

#### Writing and explanation

- [`technical-writing`](skills/technical-writing/SKILL.md) — write and revise documentation and other technical prose.
- [`technical-explanation`](skills/technical-explanation/SKILL.md) — explain how or why a codebase, subsystem, or change works.
- [`unslop`](skills/unslop/SKILL.md) — remove canned or AI-sounding phrasing while preserving the original meaning.

#### Pull request work

- [`file-pr`](skills/file-pr/SKILL.md) — create or submit a pull request.
- [`leaving-pr-comments`](skills/leaving-pr-comments/SKILL.md) — post or reply to a GitHub comment.
- [`takeover`](skills/takeover/SKILL.md) — take over existing work on a pull request, branch, or agent thread.
- [`babysit-pr`](skills/babysit-pr/SKILL.md) — monitor a pull request and its checks.
- [`full-stop`](skills/full-stop/SKILL.md) — finish work and leave a pull request ready for me to merge.
- [`full-send`](skills/full-send/SKILL.md) — take work through a pull request merge when I have asked for that.

## Using cstack in my projects

There is no installer yet. For now, I choose the guidance and skills that fit a project and add them to that project's agent setup.

1. Review [`AGENTS.md`](AGENTS.md) and select the always-on guidance that makes sense for the project. Merge it with any existing project instructions; do not replace project-specific rules wholesale.
2. Copy only the skill directories you want to use into the skill location supported by your agent. For Codex, repository skills are commonly stored in `.agents/skills/`. For Claude Code, project skills are stored in `.claude/skills/`. See the [Codex skills guide](https://developers.openai.com/blog/skills-agents-sdk) and [Claude Code skills guide](https://code.claude.com/docs/en/skills) for current details.
3. If you use Claude Code, review [`CLAUDE.md`](CLAUDE.md) and adapt its shared-guidance reference to the files in your project. Keep any existing Claude Code instructions that the project still needs.
4. Check that your agent can discover the skills you copied and that their instructions make sense in the target project.

The source skills are under `skills/<skill-name>/`; the directory contains the skill's `SKILL.md` and any supporting files. Keep the skill directory together when copying it.

## Customizing cstack

This repository is tuned to my work. To adapt it for your own projects:

- Rewrite always-on guidance to reflect your preferences and the rules that should apply everywhere.
- Keep project-specific requirements in the project rather than making them global defaults.
- Review skill descriptions and instructions for references to my tools, review habits, and pull request workflow.
- Start with a small set of skills, then add or revise them when repeated work shows a clear need.
- Check for conflicting instructions when combining cstack with guidance you already use.

## Contributing

This is primarily a personal stack, so changes should serve how I work across my projects. If you have a suggestion, explain the situation it addresses and how it would fit this stack. Changes should preserve the personal nature of the guidance and make any assumptions or customization needs clear.

## License

See [`LICENSE`](LICENSE) for license terms.
