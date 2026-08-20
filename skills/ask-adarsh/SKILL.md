---
name: ask-adarsh
description: Recommend the best skill or sequence from the RealAdarsh skills collection. Use when the user asks which Adarsh skill fits a task, wants help choosing between available workflows, needs an invocation example, or describes a task that may span existing-code reuse, C++ to Rust migration, Jujutsu version control, and technical blog writing.
---

# Ask Adarsh

Route a task to the smallest useful skill set. Do not invent a skill merely to make the collection appear comprehensive.

## Identify the Task

1. Restate the desired outcome in one sentence.
2. Identify the task's dominant workflow, required tools, and meaningful constraints.
3. Load [references/catalog.md](references/catalog.md).
4. When the repository is available, inspect sibling `skills/*/SKILL.md` descriptions to detect newer skills not yet listed in the catalog.

## Choose the Route

1. Select one primary skill that owns the main outcome.
2. Add a supporting skill only when it contributes a distinct second workflow.
3. Put supporting skills in execution order.
4. If no skill fits, say so and recommend the missing capability without pretending it exists.

Use these routing defaults:

- Route feature work, bug fixes, refactors, migrations, and review-driven edits in an existing repository to `reuse-first` when finding and evaluating reusable code is the main need.
- Route codebase migration, FFI transition, parity testing, and idiomatic Rust redesign to `cpp-to-rust-port`.
- Route Jujutsu repositories, colocated Git/Jujutsu work, change graph edits, bookmarks, and recovery to `jj`.
- Route engineering articles, tutorials, benchmarks, postmortems, and architecture writing to `technical-blog-writing`.
- Combine skills only when the user genuinely needs both activities. For example, apply `reuse-first` while migrating with `cpp-to-rust-port`, manage the changes with `jj`, then publish the lessons with `technical-blog-writing`.

## Respond Compactly

Return:

1. **Primary skill** — name and one-sentence reason.
2. **Supporting skills** — only when needed, in execution order.
3. **Invocation** — use `$skill-name` for Codex and `/skill-name` for Claude Code when installed.
4. **First step** — the concrete next action or input required.

If the user asked to execute the task rather than only choose a skill, continue with the selected workflow when the host can load it. Otherwise provide the exact invocation and do not claim execution.

## Guardrails

- Prefer one focused skill over a broad stack.
- Do not route based only on keywords; match the intended outcome.
- Do not claim that a skill supplies external tools, credentials, or permissions.
- Distinguish a reusable workflow from repository-wide instructions, a connector, a plugin, or a one-off prompt.
- Call out platform-specific behavior instead of embedding it into the host-neutral workflow.
