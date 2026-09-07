---
name: pr-review
description: Review pull requests, branch diffs, or Jujutsu changes for actionable regressions and explain behavior changes with focused visual walkthroughs. Use for PR reviews, refactor parity reviews, or requests to walk through a specific code change. Do not use for general architecture audits or implementation work without a review request.
---

# PR Review

Make the change understandable and the review findings verifiable. Match the requested depth: a walkthrough explains the change; a review investigates correctness as well. Do not imply a walkthrough is a completed correctness review.

## Establish the Comparison

1. Read repository instructions and identify the requested PR, branch, revision, or working-copy diff. Resolve the base and head to concrete revisions; distinguish a PR's merge-base comparison from an explicit endpoint comparison. Do not silently substitute the current checkout for the PR head.
2. Record the comparison and any uncommitted changes that affect inspection or execution. If the target is ambiguous, inspect available context before asking for the missing target.
3. Respect the repository's version-control workflow. In Jujutsu repositories, use the available `jj` skill for command details; otherwise consult local help. Keep review inspection separate from history editing, synchronization, and publication. Do not run a skill's mutation workflow merely to inspect a diff.
4. Read the description and linked requirements as statements of intent, then verify them against the implementation. If only a patch is available, state the limits of reviewing without surrounding source or executable tests.

## Trace the Behavior

Group changed code by behavior or responsibility, rather than listing files. For each consequential change, identify its entry point, affected callers, owned state, and externally visible result. Inspect both revisions and enough unchanged code to verify the path.

For a substantial PR, build a short reading route through the consequential changes: where to start, what contract to understand there, and which caller or test to inspect next. Prioritize changed contracts and their consumers over mechanical moves or generated churn, while checking that apparently mechanical edits preserve semantics. Track which behavior groups were examined and which remain uncovered; do not present sampled coverage as a complete review.

Explain a concrete input or event and its before/after result. For refactors or ports claiming parity, check the relevant outputs, error behavior, side-effect order, resource ownership, and compatibility. Treat intended behavior changes according to their requirements rather than flagging every difference as a regression.

Where parity is consequential and executable, compare both revisions with the same focused inputs and equivalent environments. Choose cases that distinguish the old and new implementations, including a relevant failure or boundary case. Separate intentional differences from unexpected ones. If direct comparison is impractical, identify which contracts were established by inspection and which remain unverified.

Use a small visual when it makes order, ownership, or state easier to understand. Read [visual-walkthroughs.md](references/visual-walkthroughs.md) when selecting a visual. Keep every depicted relationship grounded in inspected code; label unresolved or inferred edges. For a trivial change, a sentence may be enough.

## Investigate Findings

Follow changed assumptions across callers and boundaries. Select failure scenarios from the actual change: for example, a reordered write may affect rollback, a new background task may outlive its owner, or a changed representation may break persisted data. Avoid an unrelated repository-wide checklist.

For each candidate finding:

1. Establish a reachable trigger and the violated requirement or existing contract.
2. Trace the consequence through the affected code, including guards and recovery paths that could disprove it.
3. Check the base revision to distinguish newly introduced problems from pre-existing issues.
4. Use existing tests, fixtures, and focused checks where they can resolve uncertainty. Execute against the reviewed revision in an isolated checkout when necessary to preserve the user's work. Report what actually ran, which revision it covered, and any environmental limitations; a proposed test is not evidence of a passing test.

Report concrete, actionable defects. Keep architectural preferences and unverified hypotheses separate from findings. Missing tests alone do not establish a bug. Do not modify the reviewed implementation unless fixes are also requested.

## Deliver the Review

Follow any requested review schema. Otherwise lead with findings ordered by severity, then provide the concise behavior walkthrough and verification limits. For walkthrough-only requests, lead with the explanation and state the scope of any checks performed.

Make the walkthrough answer: what changes for a concrete scenario, where the important decision lives, and what the reviewer should inspect next. Include the reading route for a substantial PR. Surface unresolved product or compatibility decisions as specific questions with their consequences; do not bury them in a diagram or inflate them into confirmed defects.

Attach each finding to a tight, verified source location, preferably in the diff. Explain the trigger, impact, and supporting evidence in a short paragraph. Distinguish observed failures from conclusions established by code inspection; do not invent reproduction results or line numbers.

If no actionable defects were found, say so and name material coverage gaps without claiming the change is bug-free. Identify the reviewed revisions so the result remains interpretable after updates. If the head changes during review, inspect the delta and refresh affected findings or clearly state that the review covers the earlier head.

Keep the review local unless the user authorizes posting it. Review requests alone do not authorize submitting comments, approving, merging, or publishing artifacts.
