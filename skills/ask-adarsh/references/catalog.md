# RealAdarsh skill catalog

## ask-adarsh

- Purpose: Route a task to the smallest useful skill set.
- Use for: Skill discovery, workflow selection, and invocation guidance.
- Avoid for: Performing a specialized task when the correct skill is already clear.

## cpp-to-rust-port

- Purpose: Migrate C and C++ systems to production-grade Rust while preserving behavior, safety, and performance.
- Use for: Incremental ports, FFI seams, parity harnesses, ownership redesign, concurrency migration, and mixed build systems.
- Avoid for: Greenfield Rust code that has no migration or compatibility requirement.

## jj

- Purpose: Perform safe, non-interactive Jujutsu version-control workflows.
- Use for: Status, history editing, bookmarks, remote synchronization, conflicts, recovery, workspaces, and colocated Git repositories.
- Avoid for: Git-only repositories unless the user is evaluating or adopting Jujutsu.

## pr-review

- Purpose: Explain code changes, guide the reviewer through consequential code, and investigate actionable regressions with source-backed findings.
- Use for: Pull requests, branch or Jujutsu diffs, visual change walkthroughs, and behavioral parity reviews.
- Avoid for: General architecture audits or implementation tasks without a review request.

## reuse-first

- Purpose: Reuse appropriate code and repository conventions before introducing new implementations, abstractions, or comments.
- Use for: Feature work, bug fixes, refactors, migrations, and review-driven edits in an existing repository.
- Avoid for: Greenfield work without an existing codebase or requests that only inspect or explain code without changing it.

## technical-blog-writing

- Purpose: Plan, draft, and verify developer-focused technical content.
- Use for: Tutorials, deep dives, architecture articles, benchmarks, comparisons, and postmortems.
- Avoid for: Marketing copy, unsupported claims, or general prose without a technical audience.
