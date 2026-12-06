# cstack

cstack is my personal collection of agent skills and project guidance. I use it to carry the working habits I value across my own projects, so I do not have to restate them every time I start somewhere new.

The stack reflects my tools, preferences, and ways of working. It is not a ready-made set of defaults for every developer or team. If you found this repository and want to use it, treat it as a starting point: review the guidance, keep what fits, and customize the rest for your projects.

## What is included

- [`AGENTS.md`](AGENTS.md) contains always-on guidance for working with me and my projects.
- [`CLAUDE.md`](CLAUDE.md) is a small Claude Code entry point that refers to the shared guidance.
- [`plugins/cstack/skills/`](plugins/cstack/skills/) contains focused workflows. Each skill lives in a directory with a `SKILL.md` file and is intended to be used when its description matches the task.
- [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) registers the cstack plugin for Claude Code.
- [`plugins/cstack/.antigravity-plugin/plugin.json`](plugins/cstack/.antigravity-plugin/plugin.json) and [`plugins/cstack/rules/AGENTS.md`](plugins/cstack/rules/AGENTS.md) make the same plugin directory an Antigravity plugin that ships the always-on guidance. The rules file is a copy of the root `AGENTS.md`; a test fails if they differ.
- [`ROADMAP.md`](ROADMAP.md) records the long-term direction for cstack.

### Skill catalog

#### Planning and design

- [`grill-the-plan`](plugins/cstack/skills/grill-the-plan/SKILL.md) — clarify goals and challenge a plan through focused questions.
- [`prepare-handoff`](plugins/cstack/skills/prepare-handoff/SKILL.md) — summarize in-progress work so another person or agent can continue.
- [`planning-and-execution`](plugins/cstack/skills/planning-and-execution/SKILL.md) — organize substantial work into outcomes, dependencies, execution, and verification.
- [`prototype-the-options`](plugins/cstack/skills/prototype-the-options/SKILL.md) — compare product and interaction choices with sketches or prototypes.
- [`design-the-architecture`](plugins/cstack/skills/design-the-architecture/SKILL.md) — shape software boundaries, interfaces, state, and data flow.

#### Building, debugging, and verification

- [`debugging`](plugins/cstack/skills/debugging/SKILL.md) — diagnose failures, regressions, and unexpected behavior.
- [`safe-execution-and-migrations`](plugins/cstack/skills/safe-execution-and-migrations/SKILL.md) — handle changes where compatibility, retries, interruptions, or recovery matter.
- [`tribal-knowledge`](plugins/cstack/skills/tribal-knowledge/SKILL.md) — capture project lessons in `AGENTS.md` for future agents.
- [`simplification`](plugins/cstack/skills/simplification/SKILL.md) — simplify existing code while preserving behavior and contracts.
- [`verification-and-testing`](plugins/cstack/skills/verification-and-testing/SKILL.md) — choose and run checks for behavior changes, fixes, and regressions.
- [`user-journey-verification`](plugins/cstack/skills/user-journey-verification/SKILL.md) — make repeatable checks for real user journeys through an application.
- [`prove-it-works`](plugins/cstack/skills/prove-it-works/SKILL.md) — model or prove important state, protocol, or concurrency properties.
- [`performance-speed-up`](plugins/cstack/skills/performance-speed-up/SKILL.md) — find bottlenecks and measure whether performance changes help.
- [`adversarial-review`](plugins/cstack/skills/adversarial-review/SKILL.md) — inspect changes and designs for bugs, security issues, and weak assumptions.
- [`resume-inherited-work`](plugins/cstack/skills/resume-inherited-work/SKILL.md) — continue inherited work or reassess and update an aging PR.

#### Review and collaboration

- [`council`](plugins/cstack/skills/council/SKILL.md) — request parallel review or feedback from delegated models.

#### Workflow improvement

- [`skill-opportunities`](plugins/cstack/skills/skill-opportunities/SKILL.md) — spot recurring prompts or workflows that may merit a reusable skill.

#### Writing and explanation

- [`technical-writing`](plugins/cstack/skills/technical-writing/SKILL.md) — write and revise documentation and other technical prose.
- [`technical-explanation`](plugins/cstack/skills/technical-explanation/SKILL.md) — explain how or why a codebase, subsystem, or change works.
- [`unslop`](plugins/cstack/skills/unslop/SKILL.md) — remove canned or AI-sounding phrasing while preserving the original meaning.

#### Pull request work

- [`pull-request-workflow`](plugins/cstack/skills/pull-request-workflow/SKILL.md) — file, monitor, or finish a PR using the requested endpoint.
- [`leaving-pr-comments`](plugins/cstack/skills/leaving-pr-comments/SKILL.md) — post or reply to a GitHub comment.

## Install

### Claude Code plugin

In Claude Code, run:

```
/plugin marketplace add AeroVega/cstack
/plugin install cstack@cstack
```

The skills then load in every project as `cstack:<name>`. To pick up changes later, run `/plugin marketplace update cstack`. To try a local checkout instead, use `/plugin marketplace add .` from the repository root.

If you already have personal or project skills with the same names, remove one copy so both do not load.

A plugin cannot deliver `AGENTS.md`, and some skills refer to its always-on rules. The plugin is usable without it; to also get the guidance, use the installer below.

### Codex plugin

Codex reads the same marketplace file, so no separate Codex manifest is needed:

```
codex plugin marketplace add AeroVega/cstack
codex plugin add cstack@cstack
```

To try a local checkout, pass its path to `marketplace add` instead. The skills load as `cstack:<name>`. Like Claude Code, Codex plugins do not deliver `AGENTS.md`; use the project installer for the guidance.

### Antigravity plugin

Antigravity loads the plugin's skills and its `rules/AGENTS.md` guidance. Install it from a local checkout:

```powershell
agy plugin install C:\path\to\cstack\plugins\cstack
agy plugin list
```

The plugin directory also carries the Claude Code manifest; the two manifests share the same skills. To update, pull the checkout and install again. If you already have the same skill names under `.agents/skills/` or `~/.gemini/config/`, remove one copy so both do not load.

Installing the plugin and also running the project installer with guidance would load `AGENTS.md` twice in a project that has its own copy. Use the plugin for the guidance everywhere, or the installer per project, not both.

### Project installer (guidance, Codex, Antigravity, or copied skills)

Use this only if you want the always-on guidance in a project, or you use Codex. The installer adds cstack's `AGENTS.md` guidance as a marked section, copies the selected skill directories, and records ownership in `.cstack/manifest.json`. Existing text in project instruction files stays outside the managed section.

The shared skill format is `SKILL.md` with `name` and `description` frontmatter. Codex and Antigravity discover project skills under `.agents/skills/`; Claude Code discovers them under `.claude/skills/`. Claude Code can also read `AGENTS.md`, but cstack adds a `CLAUDE.md` import for the shared guidance.

Files under a skill's `agents/` directory, such as `openai.yaml`, provide Codex-specific metadata. Keep the workflow itself in `SKILL.md` when both tools should use it.

```powershell
py C:\path\to\cstack\scripts\cstack.py list
py C:\path\to\cstack\scripts\cstack.py install C:\path\to\project --agent codex --skills design-the-architecture,verification-and-testing
py C:\path\to\cstack\scripts\cstack.py check C:\path\to\project
```

Use `--agent claude` to copy skills into `.claude/skills/` and add a managed `@AGENTS.md` reference to `CLAUDE.md`. The default `codex` target and the `antigravity` target both use `.agents/skills/`; Antigravity reads `AGENTS.md` natively. `check` verifies the selected skill files are present in the target agent's skill directory and still match the installation manifest. It does not start an agent session, so use the target tool to confirm it discovers a newly installed skill.

Omit `--skills` to install guidance only, or use `--guidance none` to install skills without shared guidance. Skill names can be comma separated or supplied as separate arguments.

Update the managed guidance and skills from the current cstack checkout, optionally changing the skill selection:

```powershell
py C:\path\to\cstack\scripts\cstack.py update C:\path\to\project
py C:\path\to\cstack\scripts\cstack.py update C:\path\to\project --skills planning-and-execution,safe-execution-and-migrations
py C:\path\to\cstack\scripts\cstack.py update C:\path\to\project --guidance none
```

When updating an existing installation, the installer maps renamed and consolidated skill selections to the current catalog automatically. For example, an old `task-framing` selection becomes both `grill-the-plan` and `prepare-handoff`.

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
