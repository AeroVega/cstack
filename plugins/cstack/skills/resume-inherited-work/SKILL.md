---
name: resume-inherited-work
disable-model-invocation: false
description: "Use when asked to resume work inherited from another person or agent, including taking over a PR, branch, worktree, or agent thread, or updating an aging PR."
---

# Resume Inherited Work

Take responsibility for the original goal while preserving intent, evidence, and contributor credit. The handoff is context, not proof. Read the source PR, branch, or thread, including review findings and the user's later corrections. Resolve the handoff to the actual code and current head, and account for uncommitted work. Treat existing worktree changes as user-owned; use a disposable worktree when the active one is dirty or in use.

## Establish the inherited work

Record the artifact, its state, the original goal, and the requested endpoint. For a PR, inspect its URL, state, base, head repository and branch, current head SHA, author, checks, review state, title, body, linked issues, commits, review threads, and complete diff. Fetch the latest relevant branches before acting.

For a replacement PR, import original commits onto a new branch and add fixes separately. Honor an explicitly requested in-place or stacked continuation. Do not overwrite unrelated work or change an original PR without authorization.

## Choose a path

First decide whether the existing work still serves its goal.

- **Continue:** The work is still current and coherent. Finish the same goal and verify it independently.
- **Modernize:** An old PR still has a useful goal and sound implementation, but needs updating against its current base. Rebase, resolve conflicts, inspect the new diff, verify, and push with `--force-with-lease` tied to the observed remote head.
- **Rework:** The goal remains useful, but a mechanical update would preserve the wrong implementation. Explain the smallest credible rewrite and stop before pushing unless that rework was requested.
- **Close recommendation:** The work is superseded, obsolete, directionally wrong, or no longer worth its cost. Cite concrete evidence and stop. Do not close without explicit permission.

Do not assume a PR is current because it has no conflicts. Inspect changes since it diverged and search for merged or open work that may replace or conflict with it. Check whether APIs, types, schemas, dependencies, architecture, or product behavior changed; whether ownership overlaps; and whether landing it would restore old behavior or duplicate existing behavior. Age alone is not evidence.

If a conflict reveals a product or architecture disagreement, stop and ask rather than guessing. For modernization, compare the old and new commit series with `git range-diff`, inspect the final diff, and confirm intended behavior remains without reintroducing already-landed behavior.

## Preserve credit and scope

Preserve Git authorship and existing co-author trailers. Credit original contributors in the PR description and link the source PR when available. For agent-authored work, follow [pull-request-workflow](../pull-request-workflow/SKILL.md)'s attribution rule and identify each actual contribution; never guess model identity or email addresses. If work will be squashed, preserve verified human author and co-author credit in the merge commit.

Rework only what is needed to finish the same goal. Simplify without dropping intended behavior or surfaces. Do not merge or close the original PR unless explicitly authorized. If the requested continuation includes a PR, use [pull-request-workflow](../pull-request-workflow/SKILL.md) in the mode that matches the user's requested endpoint. Do not post a PR comment unless asked; when a comment is requested, use [leaving-pr-comments](../leaving-pr-comments/SKILL.md).

## Verify and report

Independently verify the original failure and realistic workflows, following repository guidance and permissions. Green mocked tests do not prove user-visible behavior. For a modernized PR, run the focused checks for touched areas. Distinguish real failures from pre-existing or infrastructure failures, and state what remains unverified.

Lead with the selected path and reason. Summarize what was inherited, meaningful changes since the work began, what changed, how credit was preserved, checks and results, and remaining decisions or risks. Link to the PR or artifact.
