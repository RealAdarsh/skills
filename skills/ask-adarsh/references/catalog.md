# RealAdarsh skill catalog

## ask-adarsh

- Purpose: Route a task to the smallest useful skill set.
- Use for: Skill discovery, workflow selection, and invocation guidance.
- Avoid for: Performing a specialized task when the correct skill is already clear.

## catch-up

- Purpose: Rebuild context on unfinished work from durable evidence, decide whether it is still needed, and summarize what is done, what is left, and the next step.
- Use for: Returning to a branch, change, pull request, or issue after time away or after switching agents.
- Avoid for: Explaining an unfamiliar pull request in depth (use `understand-pr`) or performing the remaining work.

## cpp-to-rust-port

- Purpose: Migrate C and C++ systems to production-grade Rust while preserving behavior, safety, and performance.
- Use for: Incremental ports, FFI seams, parity harnesses, ownership redesign, concurrency migration, and mixed build systems.
- Avoid for: Greenfield Rust code that has no migration or compatibility requirement.

## jj

- Purpose: Perform safe, non-interactive Jujutsu version-control workflows.
- Use for: Status, history editing, bookmarks, remote synchronization, conflicts, recovery, workspaces, and colocated Git repositories.
- Avoid for: Git-only repositories unless the user is evaluating or adopting Jujutsu.

## understand-pr

- Purpose: Build missing system context and explain motivation, previous behavior, new behavior, and consequences with source-backed examples and a reading route.
- Use for: Understanding unfamiliar pull requests, branch or Jujutsu diffs, and walking through behavior or responsibility changes.
- Avoid for: Standalone bug hunts, approval decisions, general architecture audits, or implementation tasks.

## reuse-first

- Purpose: Reuse appropriate code and repository conventions before introducing new implementations, abstractions, or comments.
- Use for: Feature work, bug fixes, refactors, migrations, and review-driven edits in an existing repository.
- Avoid for: Greenfield work without an existing codebase or requests that only inspect or explain code without changing it.

## technical-blog-writing

- Purpose: Plan, draft, and verify developer-focused technical content.
- Use for: Tutorials, deep dives, architecture articles, benchmarks, comparisons, and postmortems.
- Avoid for: Marketing copy, unsupported claims, or general prose without a technical audience.

## technical-reference-writing

- Purpose: Turn verified technical material into a reusable explanation for a known audience.
- Use for: System reference documents, terminology guides, product-behavior comparisons, and clarity or repetition reviews of existing explainers.
- Avoid for: Narrative articles, meeting minutes, design proposals, and format-only document conversions.
