# cstack

My copy of [tstack](https://github.com/t3dotgg/tstack) by Theo Browne, packaged as a plugin for Claude Code, Codex, and Antigravity. The skills match tstack commit `b4260d8`, except for the changes listed below.

## Skills

Skills run only when I invoke them: `/cstack:<name>` in Claude Code, or `$` and the skill name in Codex.

| Skill | What it does |
|---|---|
| `full-send` | Takes a change to a merged PR unattended. |
| `full-stop` | Same, but stops when the PR is ready for me to merge. |
| `council` | Gets review from three models from different providers and loops until they are satisfied. |
| `sol-loop` | Reviews a change with GPT Sol in a loop. |
| `file-pr` | Files a short PR that leads with the problem. |
| `takeover` | Finishes an existing PR, branch, or agent thread and keeps its credit. |
| `babysit-pr` | Watches a PR through CI and review bots and fixes real findings. |
| `modernize` | Rebases an old PR and decides if it should still exist. |
| `catch-up` | Gets me back into an old thread, or closes it out. |
| `leaving-pr-comments` | Formats comments an agent posts on my behalf. |

## Changes from tstack

- Every skill sets `disable-model-invocation: true` (Claude Code) and `allow_implicit_invocation: false` in `agents/openai.yaml` (Codex).
- Skills that use other skills read their files directly, because the model cannot invoke them.
- `pr-wait` also runs on Windows.

## Install

Claude Code:

```
/plugin marketplace add AeroVega/cstack
/plugin install cstack@cstack
```

Codex:

```
codex plugin marketplace add AeroVega/cstack
codex plugin add cstack@cstack
```

Antigravity, from a local checkout:

```
agy plugin install C:\path\to\cstack\plugins\cstack
agy plugin install /path/to/cstack/plugins/cstack
```

The Antigravity plugin also loads [`rules/AGENTS.md`](plugins/cstack/rules/AGENTS.md), a copy of the root [`AGENTS.md`](AGENTS.md). Keep the two identical.

The skills need an authenticated [GitHub CLI](https://cli.github.com), and Python for `pr-wait`. `council` and `sol-loop` need access to other providers' models, which T3 Code provides.

## License

[MIT](LICENSE)
