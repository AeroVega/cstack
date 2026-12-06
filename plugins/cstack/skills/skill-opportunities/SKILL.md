---
name: skill-opportunities
description: "Use when repeated user prompts, corrections, or task patterns during development may point to a reusable skill, or when assessing whether to create or extend a skill."
---

# Skill Opportunities

Notice recurring workflows and preferences in the user prompts available during development. When a pattern may be worth capturing as a skill, assess it and raise a focused proposal without interrupting the active task.

## Look for reusable patterns

- Require evidence from at least two distinct tasks or prompt instances. One prompt that explicitly asks to make a preference or workflow reusable is enough.
- Prefer patterns that involve a repeatable sequence, recurring judgment, or stable preference that could help in future work.
- Consider whether the pattern applies across projects or describes a stable workflow in one project. A one-off task detail is not a skill opportunity.
- Distinguish a recurring workflow from an isolated correction. For a project lesson another agent could have used, use `tribal-knowledge` to capture actionable guidance in `AGENTS.md`; choose a code change, check, or type when that is the better safeguard.
- Search the existing skill catalog and compare likely matches before proposing anything. Extend an existing skill when that would keep the guidance focused; do not create overlapping skills.

## Use evidence carefully

- Base the observation only on prompts, corrections, repository history, and other sources available and authorized in the current task.
- Do not claim to remember activity from other conversations or projects unless that evidence is available.
- Do not treat several turns refining one task as separate examples of a recurring pattern.
- If evidence is weak or a suitable existing skill covers the pattern, continue the task without raising a proposal.

## Raise a proposal

When the pattern is well supported, wait for a natural boundary such as a completed task or a pause in implementation. Briefly state:

1. The repeated workflow or preference, with two concrete examples when available.
2. Why the current skill catalog does not cover it well.
3. The proposed skill's purpose and likely scope.

Ask whether the user wants a draft. Do not create or modify a skill based only on the observation; wait for the user's direction. Keep the proposal short and return to the current task if the user declines or defers it.
