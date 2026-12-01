---
name: debugging-and-change-impact
disable-model-invocation: false
description: "Use when something fails, behaves unexpectedly, or regresses, or when assessing what a planned change could break beyond the edited code. Applies to diagnosing bugs, tracing causes, and investigating blast radius."
---

# Debugging And Change Impact

Establish the expected and observed behavior, the conditions that distinguish them, and a reproducible example when feasible. Trace the data and control flow to the earliest incorrect state; distinguish an actual cause from a correlated symptom.

Form competing hypotheses and choose a small observation that would distinguish them. If repeated fixes fail the same way, write down their shared assumption and test it directly. Check callers, contracts, persistence, configuration, and error paths that the change may affect.

Choose a reproduction or check that can distinguish the leading cause from competing explanations. Follow [verification-and-testing](../verification-and-testing/SKILL.md) for selecting checks and describing what their results establish and leave unverified. Keep this skill focused on diagnosis, cause, and impact.

## Investigate the failure

Write down a concrete example: the input, expected result, observed result, and environment. Follow one failing case backward to the first state that differs from the expected state. Do not add a guard at the final symptom until you know whether that state is valid.

For each leading hypothesis, name an observation that would disprove it. Prefer a small reproduction against the real boundary over a large mock that repeats the suspected implementation. If the same approach fails twice, examine the assumption shared by both attempts before trying another variation.

## Trace consequences of a change

Find the fact the safety of the change depends on. For example, a cache eviction may be safe only if callers can reload the removed entry. Trace serialization, persisted data, asynchronous cleanup, and callers in other languages where relevant; a symbol search alone may miss them.

Check the decisive fact with the real code when safe. Trace affected consumers and report the cause, impact, and assumptions that remain unresolved.

## Find the first divergence

For an intermittent problem, compare a failing case with a similar successful case. Note what differs in inputs, ordering, environment, and persisted state. Trace back from the observed symptom until the earliest state that violates the expected contract; explain how that state reaches the symptom. Check whether the suspected fix addresses that divergence rather than masking it.

For a change-impact question, name the assumption that clears the largest risk. If it cannot be checked, mark it unproven and propose a safe next check.
