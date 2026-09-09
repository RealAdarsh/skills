---
name: understand-pr
description: Explain pull requests, branch diffs, or Jujutsu changes to someone without implementation context. Reconstruct the relevant system, previous behavior, motivation, and new behavior with concrete examples and a source-backed reading route. Use for understanding or walking through a change; not for a standalone bug hunt, approval decision, or general architecture audit.
---

# Understand PR

Help a reader who did not implement the change build enough context to explain it themselves. Lead with how the system worked and what changes for a concrete scenario. Correctness investigation is secondary unless the user requests it; a walkthrough is not a completed code review.

## Establish the Comparison

Read repository instructions and resolve the requested PR, branch, revision, or working-copy diff. Record concrete revisions and distinguish the target branch tip, merge base, and head. For a PR, explain its introduced changes against the appropriate merge base; honor an explicitly requested endpoint comparison. Do not substitute the current checkout for the requested head.

Check the target branch and ancestry for a possible stack. Attribute only this PR's changes to it; explain parent changes as background when needed. Do not claim a stack is confirmed from ancestry alone. If the correct comparison cannot be established, state what is known and resolve the missing target before attributing changes.

Respect the repository's version-control workflow, including Jujutsu where used. Use read-only inspection and preserve the working copy. Identify local changes that affect inspection or execution. If only a patch or partial history is available, explain the resulting limits instead of inventing the missing context.

Collect the changed files, renames, commits, and diff using available tools. Read the PR description and accessible linked requirements early for stated intent. Treat them as claims to check against implementation.

## Build the Missing Context

Before describing edits, explain what the relevant part of the system does: its purpose, unfamiliar domain terms, the initiating event, the components involved, and the observable result. Introduce names by responsibility before relying on class or function names. Include only context needed to understand this change.

Group hunks across files into a small useful set of behavioral or responsibility changes. Start with the main flow, then expand to relevant callers, state, boundaries, and tests. For large PRs, prioritize consequential contracts and label groups receiving lighter inspection; do not equate sampled analysis with full coverage.

For each consequential group:

1. Inspect the old implementation and relevant callers and tests at the comparison's old revision. Reconstruct the actual path, including relevant conditions and failure handling, rather than inferring it from deleted lines.
2. Follow a concrete input or event through that path. Explain decisions, side effects, and the observable outcome in plain language.
3. Trace the same input or event at the new revision. Identify exactly where the decision or responsibility changes and what result follows. Label illustrative examples; do not imply they were executed.
4. Explain the problem or requirement that motivates the change, then why the implementation fits it when evidence supports that explanation. Separate the desired outcome from the chosen mechanism.
5. Identify directly affected consumers, relevant preserved contracts, new assumptions, and practical tradeoffs. Support claims about unchanged behavior with inspected paths; avoid broad assurances that everything else is unaffected.

For a refactor with no intended behavioral change, explain how responsibilities or data flow move, why that matters, and what evidence supports preservation. Do not invent a user-visible difference to fill the before/after structure.

## Resolve Why and What Remains Unclear

Distinguish documented intent, behavior established by code, and inferred reasoning. A source comment or PR description documents a claim; it does not prove runtime behavior. Cite evidence near important claims using revision-specific source locations, tests, commits, or requirement links. Never invent line numbers or historical rationale.

Inspect focused history when an unusual condition, removed guard, compatibility rule, or unexplained design choice materially affects understanding. Follow relevant commits and their tests to explain why old behavior existed. Stop once the question is answered or available history stops helping; say when the historical reason remains unknown. Skip routine archaeology for mechanical edits.

Map important scenarios or contracts to inspected tests. Distinguish existing coverage, new coverage, and cases whose coverage is unclear. State separately whether tests were executed and against which revision. Run focused checks when they resolve a material uncertainty and the environment supports them; do not turn every walkthrough into a full test campaign. Missing coverage alone is not a defect.

Surface unresolved questions only when they affect understanding or a concrete decision, and explain the consequence of each answer. If a defect emerges, verify its trigger, consequence, and whether it was introduced by this change before reporting it separately. Do not fill the explanation with speculative risks or claim no bugs were found without a correctness investigation.

## Deliver the Walkthrough

Default to a self-contained explanation in this reading order, adapting length to the change rather than filling a fixed checklist:

- Context you need: the relevant system purpose, terms, and starting flow.
- Before: one concrete scenario through the old implementation.
- Why change it: the documented motivation, or a clearly marked inference or unknown.
- After: the same scenario through the new implementation, highlighting the changed decision.
- Consequences: affected consumers, relevant preserved behavior, and supported tradeoffs.
- Read the code: a short ordered route linking the important entry point, decision, and test, with what to notice at each stop.
- Still unclear: material questions, evidence limits, and inspection or execution coverage.

For multiple behavioral groups, establish shared context once and explain each group without repeating it. Keep file inventories, raw diff, and detailed history secondary. For a trivial change, a short explanation with source evidence is enough.

Use a diagram when it makes execution order, state, or ownership easier to understand. Read [visual-walkthroughs.md](references/visual-walkthroughs.md) when selecting or producing a visual. A substantial change may benefit from a navigable local HTML walkthrough; do not require HTML or a reporting framework for every request. Honor an explicit output-format request.

Keep the compared revisions and material limitations visible. If the head changes during analysis, refresh affected explanations or clearly identify the earlier revision covered. Keep any discovered defects separate from the walkthrough and unresolved questions. Follow an explicit review schema when a correctness review is also requested, while preserving the requested explanatory context.

Keep artifacts local unless publication is authorized. Understanding a PR does not authorize source edits, submitted comments, approval, or merging.
