---
name: council
description: Use when the user says 'council' to get parallel review or feedback from the configured delegate models.
---

# Council

Bring three independent model delegates into the user's request, usually to review an implementation or provide feedback. Give each delegate the same request and relevant context. Keep delegate work read-only so reviews do not modify the shared checkout.

## Delegate roster

Keep model IDs and reasoning levels in this table. Update this table when replacing models; do not duplicate the roster elsewhere in this skill.

| Delegate | Model ID | Reasoning |
| --- | --- | --- |
| GPT-6 Luna | `gpt-6-luna` | high |
| Haiku 5.5 | `haiku-5.5` | high |
| Sonnet 5.5 | `sonnet-5.5` | medium |

If this skill is used in T3 Code, call `orchestrator_capabilities` before the first `delegate_task`, then start one delegate per configured model in parallel. Set each model and reasoning level from the roster. If a model or setting is unavailable, report that and do not substitute another model. In other environments, use the available harness subagent tools. If a configured model cannot be run in that harness, report it rather than silently changing the roster.

## Prepare an audit

Before an audit, address outstanding PR comments and known in-scope issues, then run the relevant checks. Give the delegates the updated implementation and check results. Do not leave known fixes for the delegates to discover. If the user wants to discard the implementation and explore new ideas, skip fixes to code that will be replaced.

For feedback that is not an audit, provide each delegate with the context needed to answer the user's request. Keep the work focused on that request.

## Run and assess reviews

- Ask each delegate for a score out of 10 for a code review. Do not request or invent a score for other kinds of feedback.
- Count each complete pass by the council as one review round.
- When a delegate responds, check its findings against the implementation promptly. While other delegates are still reviewing, use the time for read-only triage and decide which findings may need changes. Do not edit files in a checkout that another delegate is still reviewing.
- After all delegates finish the round, weigh findings against the code and the user's scope. Make agreed, actionable changes that fit the request, then run relevant checks and request a fresh council review. Continue until the delegates have no remaining actionable, in-scope concerns. Explain material disagreements rather than making unsupported or out-of-scope changes just to obtain agreement.
- Keep review rounds focused. Do not let repeated reviews expand the user's request.

## Report results

If a delegate gives no score, record `no score`; never infer one. Preserve useful findings, disagreements, and recommended next steps in the summary.

When the work ends in a pull request, include the results in a `## Council review` section in the PR description. For an open PR, update its description; do not post a separate comment. Put this section before the model and harness line at the end of the description. Use one column per round and one row per delegate, for example:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| GPT-6 Luna | 7/10 | 9/10 |
| Haiku 5.5 | 8/10 | no score |
| Sonnet 5.5 | 7/10 | 9/10 |
```

If there is no pull request, put the same results in the final reply.
