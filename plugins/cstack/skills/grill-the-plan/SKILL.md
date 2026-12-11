---
name: grill-the-plan
disable-model-invocation: false
description: "Use when the user asks to challenge or clarify a plan, decision, or approach, including 'grill me' requests. Investigate project facts first, then ask focused questions until the important choices are clear."
---

# Grill the Plan

Help the user make a plan or approach clear by testing its assumptions and resolving decisions that change the outcome. This skill is for collaborative questioning, not for handing completed work to another person. Use [planning-and-execution](../planning-and-execution/SKILL.md) when the user wants substantial work carried out.

## Prepare the discussion

Restate the problem, intended outcome, audience, constraints, and what should remain unchanged. Investigate facts in the authorized project context before asking the user for information. Separate established facts from assumptions and choices only the user can make.

When the user asks to grill against project documentation, inspect the relevant glossary, domain context, and decision records. Follow the repository's conventions, such as `GLOSSARY.md`, `CONTEXT.md`, context maps, or another documented structure. Check claims about current behavior against the code.

## Ask questions in decision order

Treat decisions as a tree: settle prerequisites before asking questions that depend on them. Ask one focused question at a time, offer a recommended answer with its reason, and wait for the user's response. Use concrete scenarios to expose unclear boundaries or conflicting requirements. Revisit later assumptions when an answer changes an earlier branch.

Continue until the important choices are resolved. Do not begin implementing a plan during an explicitly requested grilling session until the user confirms the shared understanding. Authorized documentation updates during a grill-with-docs session may proceed as decisions settle.

## Close the discussion

Summarize the agreed decisions, remaining uncertainty, and any documentation changes. Do not create a handoff unless asked; use [prepare-handoff](../prepare-handoff/SKILL.md) for a concise transfer of in-progress work.
