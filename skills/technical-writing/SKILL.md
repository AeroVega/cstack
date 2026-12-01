---
name: technical-writing
disable-model-invocation: false
description: "Use when writing or revising prose artifacts such as documentation, instructions, reports, or written explanations, including requests to unslop or make writing clear and direct. For tracing and explaining how a codebase works, use technical-explanation."
---

# Technical Writing

Follow the always-on writing rules in `AGENTS.md`. Use this skill for document structure, evidence checks, and editing steps. Identify the reader's task and choose a structure suited to it: instructions, explanation, reference, or decision record. Lead with the outcome. Separate facts, assumptions, and unresolved decisions. Verify commands and claims where feasible.

Keep procedures ordered and actionable. Respect project style, accessibility, and documentation conventions.

## Choose the document's job

A tutorial helps someone learn by completing a task. A how-to helps a reader reach a specific result. Reference material describes facts for lookup. An explanation develops a concept or decision. Choose the main job before writing and put background in a separate section when it would interrupt a procedure.

Use the project's actual names for commands, flags, files, and domain concepts. For instructions, put the condition before the action and give the expected result where a reader needs confirmation. Describe a failure and recovery step when the reader can act on it. Do not invent command output or product behavior.

On the edit pass, remove repeated claims and vague modifiers. Replace abstract wording with a concrete action or result. Keep the author's voice and vary sentence length naturally; short sentences are not an excuse to omit conditions or articles.

## Unslop a draft

When the user asks to remove AI writing patterns, follow [unslop](../unslop/SKILL.md) for its detailed editing rules. This skill still governs document structure, evidence checks, audience, and preserving the author's meaning and voice.

## Edit without changing the claim

Check that every pronoun has a clear referent and that a condition appears before the instruction it limits. Replace long noun strings with the relationship between the things they name. Keep technical terms when they are the project's established vocabulary or are more precise than a simpler phrase.

For an unslop pass, compare the edited version with the original for lost qualifications, changed numbers, missing citations, and altered tone. Avoid replacing a source's uncertainty with confident wording or removing an important exception just to shorten a sentence.
