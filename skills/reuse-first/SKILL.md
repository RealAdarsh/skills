---
name: reuse-first
description: Implement changes in existing codebases by finding and evaluating reusable code, tests, dependencies, and conventions before adding new implementations or abstractions. Use for feature work, bug fixes, refactors, migrations, and review-driven edits. Do not use for greenfield work without an existing codebase.
---

# Reuse First

Make the smallest coherent change that fits the repository. Prefer informed reuse over invention, but do not force reuse when contracts or responsibilities differ.

## Learn the Codebase

Before designing new code, gather enough repository evidence to identify where the change belongs:

1. Read applicable repository instructions and inspect the relevant module, its callers, and its tests.
2. Search for the behavior and domain concepts involved, not only the identifier you expect to add.
3. Check existing types, utilities, dependencies, fixtures, configuration, and generated-code boundaries that may already provide the capability.
4. Identify the current conventions for naming, errors, logging, validation, testing, and module ownership.

Keep discovery proportional to the change. Do not turn a local edit into an unbounded repository audit.

## Choose Reuse Deliberately

Evaluate each plausible candidate against the required contract, including inputs, outputs, error behavior, side effects, lifecycle, concurrency, security, performance, and compatibility.

Prefer this order when it preserves clear ownership:

1. Reuse an existing capability unchanged.
2. Extend the owning implementation when the broader contract remains cohesive and existing callers remain valid.
3. Extract shared code when the duplication represents one stable concept rather than coincidentally similar logic.
4. Add a focused implementation when existing code has materially different semantics or ownership.

Do not distort an existing API, couple unrelated domains, or preserve a poor abstraction merely to claim reuse. When introducing a new implementation despite a close existing candidate, keep the distinction explicit in the code structure.

## Avoid Shallow Abstractions

- Do not add wrappers, helpers, managers, services, or forwarding methods that merely rename or pass through another call.
- Remove a proposed intermediate layer when its callers can use the underlying contract just as clearly and safely.
- Keep a thin boundary when it owns a real policy or seam, such as validation, authorization, translation, compatibility, observability, transactions, caching, retries, resource lifecycle, or dependency isolation.
- Prefer modules that hide meaningful complexity behind a small interface over chains of nearly identical methods.
- Do not create speculative extension points for hypothetical future requirements.

## Keep Comments Valuable

- Do not add comments or docstrings that narrate obvious control flow, repeat names, describe the edit, or divide short code into decorative sections.
- Comment rationale, invariants, non-obvious constraints, safety requirements, external quirks, and surprising trade-offs when the code cannot express them clearly.
- Document public contracts to the level required by the language and repository conventions.
- Update comments made stale by the change; preserve comments that still explain important intent.

## Keep the Change Native and Focused

- Follow the repository's established organization and use its existing dependencies, error types, test helpers, and patterns when they fit.
- Preserve public behavior and compatibility unless the task explicitly changes them.
- Avoid unrelated cleanup, new dependencies, duplicated constants, and style changes outside the requested work.
- Name new concepts in the repository's domain language rather than with generic terms such as `helper` or `manager` when a precise name exists.

## Verify the Result

1. Run focused tests and static checks appropriate to the changed area.
2. Inspect the final diff for duplicated behavior, unnecessary layers, comment noise, accidental API changes, and unrelated edits.
3. In the handoff, identify the important capability that was reused or briefly explain why a new implementation was warranted. Report the verification performed and any remaining uncertainty.
