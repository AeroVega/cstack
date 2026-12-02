# cstack

cstack is my personal collection of agent skills and project guidance. I use it to carry the working habits I value across my own projects, so I do not have to restate them every time I start somewhere new.

The stack reflects my tools, preferences, and ways of working. It is not a ready-made set of defaults for every developer or team. If you found this repository and want to use it, treat it as a starting point: review the guidance, keep what fits, and customize the rest for your projects.

## What is included

- [`AGENTS.md`](AGENTS.md) contains always-on guidance for working with me and my projects.
- [`CLAUDE.md`](CLAUDE.md) is a small Claude Code entry point that refers to the shared guidance.
- [`plugins/cstack/skills/`](plugins/cstack/skills/) contains focused workflows. Each skill lives in a directory with a `SKILL.md` file and is intended to be used when its description matches the task.
- [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) registers the cstack plugin for Claude Code.
- [`ROADMAP.md`](ROADMAP.md) records the long-term direction for cstack.

### Skill catalog

#### Planning and design

- [`task-framing`](plugins/cstack/skills/task-framing/SKILL.md) — clarify, challenge, or stress-test a plan or design.
- [`planning-and-execution`](plugins/cstack/skills/planning-and-execution/SKILL.md) — organize substantial work into outcomes, dependencies, execution, and verification.
- [`design-exploration`](plugins/cstack/skills/design-exploration/SKILL.md) — compare options when a product or technical direction is uncertain.
- [`engineering-design`](plugins/cstack/skills/engineering-design/SKILL.md) — shape module boundaries, interfaces, data structures, and types.

#### Building, debugging, and verification

- [`debugging-and-change-impact`](plugins/cstack/skills/debugging-and-change-impact/SKILL.md) — diagnose unexpected behavior and assess the reach of a change.
- [`safe-execution-and-migrations`](plugins/cstack/skills/safe-execution-and-migrations/SKILL.md) — handle changes where compatibility, retries, interruptions, or recovery matter.
- [`durable-learning`](plugins/cstack/skills/durable-learning/SKILL.md) — prevent a demonstrated recurring mistake with a lasting correction.
- [`simplification`](plugins/cstack/skills/simplification/SKILL.md) — simplify existing code while preserving behavior and contracts.
- [`verification-and-testing`](plugins/cstack/skills/verification-and-testing/SKILL.md) — choose and run checks for behavior changes, fixes, and regressions.
- [`project-verification`](plugins/cstack/skills/project-verification/SKILL.md) — make repeatable checks for real user-visible application behavior.
- [`formal-verification`](plugins/cstack/skills/formal-verification/SKILL.md) — model or prove important state, protocol, or concurrency properties.
- [`measurement-and-benchmarks`](plugins/cstack/skills/measurement-and-benchmarks/SKILL.md) — measure and compare performance.
- [`adversarial-review`](plugins/cstack/skills/adversarial-review/SKILL.md) — inspect changes and designs for bugs, security issues, and weak assumptions.
- [`modernize`](plugins/cstack/skills/modernize/SKILL.md) — bring an older pull request up to date.

#### Review and collaboration

- [`council`](plugins/cstack/skills/council/SKILL.md) — request parallel review or feedback from delegated models.

#### Workflow improvement

- [`skill-opportunities`](plugins/cstack/skills/skill-opportunities/SKILL.md) — spot recurring prompts or workflows that may merit a reusable skill.

#### Writing and explanation

- [`technical-writing`](plugins/cstack/skills/technical-writing/SKILL.md) — write and revise documentation and other technical prose.
- [`technical-explanation`](plugins/cstack/skills/technical-explanation/SKILL.md) — explain how or why a codebase, subsystem, or change works.
- [`unslop`](plugins/cstack/skills/unslop/SKILL.md) — remove canned or AI-sounding phrasing while preserving the original meaning.

#### Pull request work

- [`file-pr`](plugins/cstack/skills/file-pr/SKILL.md) — create or submit a pull request.
- [`leaving-pr-comments`](plugins/cstack/skills/leaving-pr-comments/SKILL.md) — post or reply to a GitHub comment.
- [`takeover`](plugins/cstack/skills/takeover/SKILL.md) — take over existing work on a pull request, branch, or agent thread.
- [`babysit-pr`](plugins/cstack/skills/babysit-pr/SKILL.md) — monitor a pull request and its checks.
- [`full-stop`](plugins/cstack/skills/full-stop/SKILL.md) — finish work and leave a pull request ready for me to merge.
- [`full-send`](plugins/cstack/skills/full-send/SKILL.md) — take work through a pull request merge when I have asked for that.

## Install in a project

For a local checkout, add the repository marketplace in Claude Code with `/plugin marketplace add .`, then install the `cstack` plugin from the marketplace. After publishing the repository, users can install it in one step with `/plugin install cstack --marketplace AeroVega/cstack`. The marketplace contains one plugin, `cstack`, with the skills listed below.

A plugin cannot deliver `AGENTS.md`, and some skills refer to its always-on rules. For those rules, also run the project installer below. If you already have personal or project skills with the same names, remove one copy so both do not load. Least covered by checks so far: the marketplace install itself (`claude plugin validate` and the installer tests do not exercise it), the directory safety scan and policy review, and the skills' behavior when installed as `cstack:<name>`.

The installer adds cstack's `AGENTS.md` guidance as a marked section, copies the selected skill directories, and records ownership in `.cstack/manifest.json`. Existing text in project instruction files stays outside the managed section.

The shared skill format is `SKILL.md` with `name` and `description` frontmatter. Codex discovers project skills under `.agents/skills/`; Claude Code discovers them under `.claude/skills/`. Claude Code can also read `AGENTS.md`, but cstack adds a `CLAUDE.md` import for the shared guidance.

Files under a skill's `agents/` directory, such as `openai.yaml`, provide Codex-specific metadata. Keep the workflow itself in `SKILL.md` when both tools should use it.

```powershell
py C:\path\to\cstack\scripts\cstack.py list
py C:\path\to\cstack\scripts\cstack.py install C:\path\to\project --agent codex --skills engineering-design,verification-and-testing
py C:\path\to\cstack\scripts\cstack.py check C:\path\to\project
```

Use `--agent claude` to copy skills into `.claude/skills/` and add a managed `@AGENTS.md` reference to `CLAUDE.md`. The default `codex` target uses `.agents/skills/`. `check` verifies the selected skill files are present in the target agent's skill directory and still match the installation manifest. It does not start an agent session, so use the target tool to confirm it discovers a newly installed skill.

Omit `--skills` to install guidance only, or use `--guidance none` to install skills without shared guidance. Skill names can be comma separated or supplied as separate arguments.

Update the managed guidance and skills from the current cstack checkout, optionally changing the skill selection:

```powershell
py C:\path\to\cstack\scripts\cstack.py update C:\path\to\project
py C:\path\to\cstack\scripts\cstack.py update C:\path\to\project --skills planning-and-execution,safe-execution-and-migrations
py C:\path\to\cstack\scripts\cstack.py update C:\path\to\project --guidance none
```

Remove cstack-managed content with:

```powershell
py C:\path\to\cstack\scripts\cstack.py remove C:\path\to\project
```

Update and removal stop before writing if a managed skill file or guidance section was edited or removed. Review and resolve that conflict first; the installer does not overwrite project changes. Each operation preflights its targets and uses a transaction journal to roll back interrupted writes on the next invocation. Review the copied skills in the project and check that the selected agent discovers them as expected.

The source skills are under `plugins/cstack/skills/<skill-name>/`; the directory contains the skill's `SKILL.md` and any supporting files. Keep the skill directory together when copying it.

## Run the checks

The installer tests use temporary project directories and the Python standard library. Run them locally with:

```powershell
py -m unittest discover -s tests -v
```

GitHub Actions runs the same suite on Windows and Linux with Python 3.10 and 3.12 for each pull request.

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
