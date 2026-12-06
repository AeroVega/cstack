---
name: tribal-knowledge
disable-model-invocation: false
description: "Use when an agent encounters a project-specific lesson, workaround, or warning that would help the next agent avoid a problem. Capture the useful guidance in the project's AGENTS.md."
---

# Tribal Knowledge

Identify the concrete problem or near miss, why it happened, and the conditions that matter. Confirm the lesson is useful to future agents in this project, then add a concise note to the project's `AGENTS.md` in the appropriate section. Preserve existing guidance and follow the repository's conventions. Do not add a note based on a hypothetical issue or unrelated preference.

If the issue is better prevented by a code change, type, validation, lint, or test, address that mechanism when authorized. `AGENTS.md` guidance is for lessons that require agent judgment or project context; do not use prose as a substitute for an appropriate automated safeguard.

## Write a useful lesson

State what happened, the reliable fix or workaround, and when the guidance applies. Keep the note actionable and as narrow as possible. A one-off correction may not need lasting guidance; avoid turning an unusual case into a broad rule.

Place the lesson where the next agent will look for it, using an existing section when possible. Add a section only when the repository structure calls for one. Keep implementation details current and avoid duplicating instructions already present elsewhere.

Review the final guidance in context. Remove outdated or duplicated advice when the new lesson replaces it, and report the file and reason for the change.

## Keep the lesson grounded

Tie the guidance to an observed problem or correction in this project. Include enough context to recognize when it applies, and identify the reliable fix, workaround, or warning. If the lesson cannot be supported by an observed case, do not add it to `AGENTS.md`.
