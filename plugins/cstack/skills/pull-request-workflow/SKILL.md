---
name: pull-request-workflow
disable-model-invocation: false
description: "Use when the user asks to create or update a PR, monitor its checks or reviews, finish work and leave the PR ready to merge, or carry it through merge. Choose only the mode the user requested: file, monitor, full-stop, or full-send."
---

# Pull Request Workflow

Select the requested mode from the user's intent. The modes share PR preparation, proof, review, and monitoring guidance, but their permissions and endpoints differ. A request to open or file a PR means **file** only; it does not authorize monitoring, finishing unrelated work, or merging. A request to watch or babysit means **monitor** only. Use **full-stop** or **full-send** only when the user clearly requests that endpoint.

Use [planning-and-execution](../planning-and-execution/SKILL.md) for substantial implementation work. When posting any PR comment or reply, follow [leaving-pr-comments](../leaving-pr-comments/SKILL.md) automatically; the user does not need to invoke it by name.

## Select a mode

- **File:** Create or submit a PR, or update the current PR as requested. Do not monitor it unless the user also asks.
- **Monitor:** Watch an existing PR for checks, reviews, comments, and conflicts. Do not merge it.
- **Full-stop:** Complete the requested change and leave a PR ready for the user to merge. Never merge or enable automatic merging.
- **Full-send:** Complete the requested change through a merged PR. This is explicit authorization to merge when the merge gate passes.

Use the user's endpoint words as the mode signal: “open/file a PR” selects **file**; “watch/monitor this PR” selects **monitor**; “finish this and leave it ready for me to merge” selects **full-stop**; “full send” or “take this through merge” selects **full-send**. A request to “finish this” without a stated PR endpoint does not imply either full mode.

If a request clearly combines modes, perform those modes in order. Do not infer full-stop or full-send from ordinary requests to open a PR, finish a task, or review a change. Ask only if the requested endpoint remains ambiguous after considering the user's words and context.

## Shared PR preparation

Before filing, check whether a PR for the branch already exists. Review the complete diff against the actual base branch and confirm it matches the requested goal. Follow the repository's title conventions. Write a concise title and a description that starts with the problem and explains the solution without leading with an implementation inventory. Check the title, body, quotes, and attachments for secrets or private details.

Open a real PR rather than a draft so review checks can run. Attribute agent-authored work accurately: identify the model and harness when known, distinguish full authorship from a specific contribution, and include contributing subagents. If model identity is unavailable, name the harness without guessing. Do not credit work an agent did not author.

For GraphQL rate-limit failures creating a PR, use the GitHub REST endpoint rather than retrying GraphQL. Write the body to a temporary file and submit it with `gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`. Do not post a follow-up comment unless it serves the user's request.

## File mode

Create or update the PR after checking the branch and diff. Report the PR link and what remains. Do not start a watcher unless the user asked to monitor it too.

## Monitor mode

Handle the existing checks and comments first, then start exactly one watcher for the PR. In T3 Code, use `watch_pull_request` and end the turn. Elsewhere, use the `scripts/pr-wait` script in this skill directory:

```bash
pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]
```

If it is not executable, run it with `python` or `py`. The script prints one line per real event. It exits 0 when the selected condition is met or the PR merges, 1 when it needs attention, and 2 on bad input. `ready` waits for required checks, the configured review bot, and no unresolved threads; use `green` when the repository has no configured review bot; use `any-change` to wake on the first event.

Never write a polling loop or run two watchers on one PR. Only the thread owning the PR watches it; delegated children never watch. A wake is news, not a merge decision. Verify findings against the source, fix real issues, and explain false positives in a comment using `leaving-pr-comments`. Stop and unwatch when handing off or asking the user a question. Do not merge in this mode.

Act only on checks and comments newer than the latest push. If you push, handle an exit that needs action, or resume monitoring, start the watcher again; it remembers events already reported. If a Macroscope review cites `.macroscope/check-run-agents/*.md`, read those rules before replying. CodeRabbit is advisory: consider its findings, but never wait for it or hold a merge for it. Keep watching for a behind base as well as conflicts; if new base commits touch PR files, rebase, push, and wait for fresh checks before calling the PR ready. Stay quiet when nothing needs action; do not post “still waiting.” If an overlapping PR makes this one obsolete, stop monitoring and ask before closing unless closure was explicitly authorized.

For an apparent GraphQL rate-limit problem, use the GitHub REST API for reads and checks. Before starting another T3 watcher after an unreadable result, inspect the GraphQL rate limit; do not retry in a tight loop.

## Full-stop mode

This mode authorizes completion of the requested work, proof, PR creation or update, rebasing and pushing the task branch, and the test methods needed to prove the change. It does not authorize merging.

1. Complete the requested change. If on the default branch, create a branch first.
2. Prove each change with the most direct evidence available. Run focused checks; for user-visible behavior, run the application and inspect it when practical. State what could not be verified.
3. Rebase onto the latest default branch, resolve conflicts, inspect the final diff, and file or update the PR.
4. Monitor the PR. Fix genuine findings and CI failures, and prove each fix before pushing.
5. Check the readiness gate on the latest head, but leave the PR open and unmerged.

Before work, check whether auto-merge or a merge queue is enabled. Disable auto-merge and remove the PR from the queue if needed; check again before each push. If automatic merging cannot be prevented, report the blocker before proceeding.

Commit and push only to this task's branch. Never push to the default branch, bypass branch protection, or delegate a merge. Force-push only this branch with `--force-with-lease` after a rebase.

The readiness gate requires proof for the final diff, required checks green, review bots complete with findings addressed or dismissed for a written reason, no human review requesting changes, and a branch up to date with the default branch and reported mergeable. If only required human approval remains, confirm that is the actual blocker. In T3 Code, unwatch before handoff or a question.

If base commits touching PR files landed after the last green run, rebase and wait for checks on the new head before calling the PR ready.

Report the PR link, final head, whether it is open and unmerged, readiness verdict, proof, reviewer outcome, and remaining risks.

## Full-send mode

This mode means the user wants the work completed through a merged PR and may not be watching the thread. It authorizes merging after the gate passes, force-pushing this task's branch with `--force-with-lease` after a rebase, and using the test methods needed for proof. It does not authorize production changes, data deletion, changes outside the repository, or force-pushing another branch.

1. Complete the requested change. If on the default branch, create a branch first.
2. Prove each change with the most direct evidence available. Run focused checks; for user-visible behavior, run the application and inspect it when practical. State what could not be verified.
3. Rebase onto the latest default branch, inspect the final diff, and file or update the PR.
4. Monitor the PR. Fix genuine findings and CI failures, and prove each fix before pushing.
5. Merge only when the gate below passes.
6. Report the PR link, merge commit, proof, and decisions made for the user.

Full confidence requires proof covering the final diff, required checks green, review bots complete with findings addressed or dismissed for a written reason, no human review requesting changes, and a branch up to date with the default branch and reported mergeable. Check the repository's allowed merge method. Respect branch protection and merge queues; never use `--admin` or another bypass. Automated requests for human review may be ignored when confidence in the change is high.

Stay active while checks or reviews are pending and use the watcher. Before a merge, fetch and recheck the PR. Never merge when it is behind or dirty, or when newer base commits touching the PR files have not been covered by green checks. Rebase, push, and wait for green again.

Ask the user only when you cannot continue alone: you cannot prove the change, the merge gate cannot pass and you cannot fix it, the next step falls outside this authorization, the goal is ambiguous in a way that changes the result, or another PR makes this one obsolete. Use the harness's question tool and include the PR link, blocker, and recommended options. If no question tool is available or no answer arrives, leave the PR open and unmerged and lead the final message with the question.

## Proof expectations

Proof is evidence observed in this session, such as command output, a reproduction, or a screenshot. Prefer reproducing the original failure and showing it pass after the fix. Run repository CI checks for changed areas, add a focused regression test when appropriate, and inspect real user-visible behavior when practical. A mock does not prove a real integration. If no available check can prove a change, state the limitation and ask when the endpoint requires confidence.

When full-stop or full-send authorizes test methods that project instructions would otherwise gate, use the methods needed for this task and report them. That permission does not bypass harness or system approval prompts.

## GitHub rate limits and comments

If GraphQL is exhausted, use REST endpoints for PR reads and checks, such as `gh api repos/<owner>/<repo>/pulls/<n>` and `gh api repos/<owner>/<repo>/commits/<sha>/check-runs`. Verify every review finding against the source. For any comment posted on the user's behalf, including replies used to dismiss a finding, follow `leaving-pr-comments` and verify the returned comment or review URL. Resolve a review thread only after the reply posts successfully.
