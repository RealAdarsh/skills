# Visual Walkthroughs

Choose a view for the reviewer's question:

| Question | Useful view |
| --- | --- |
| What executes in a different order? | Before/after call tree or sequence diagram |
| Which states or branches changed? | State diagram or short pseudocode diff |
| Who owns this responsibility now? | Shallow module tree with ownership labels |
| What crosses a boundary? | Data-flow diagram with inputs and outputs |
| What changes for the user? | Paired UI states or a focused HTML comparison |

Include only enough context to explain the change. Keep comparable labels and entry points across before/after views. Distinguish runtime calls from dependencies and data movement. Link important nodes to inspected source locations and place the explanation beside the view.

Use plain text or Mermaid when sufficient. For richer interaction, use an available visualization capability or a standalone local HTML artifact; the review must remain understandable without a particular renderer. Inspect generated artifacts before delivery. Keep illustrative mockups clearly labeled and distinguish them from captured application behavior.

## Make the View Useful for Review

Give each visual a concrete behavioral claim to examine, such as whether a failed refresh preserves the last usable value. Mark the changed operation and the relevant failure path. Distinguish intended behavior, verified implementation, and unresolved assumptions in text; do not rely on color alone. Avoid decorative architecture overviews that leave the reviewer to discover what matters.

For a large change, offer an overview with a linked reading route, then expand only the behavior that needs closer inspection. If an HTML artifact helps, keep it self-contained and usable offline, show the compared revisions, provide readable source references, and make before/after sections easy to compare. Use interaction only when it helps navigate complexity. Keep findings and verification limits available in the written review as well.

## Example: Reviewing Operation Order

This fictional sketch illustrates a review question; it is not evidence about a real repository:

```text
Before                         After
refresh                        refresh
  fetch candidate                remove current value   [moved earlier]
  validate candidate             fetch candidate
  replace current value          validate candidate
                                 store candidate
```

The useful question is whether fetch or validation failure now leaves readers without a usable value. Inspect the storage operation, transaction boundary, and reader fallback before concluding there is a regression. A transaction that restores the old value could disprove the concern. In an actual review, link those locations and report the established outcome beside the sketch.

## Inspiration

The visual selection approach is inspired by HumanLayer's [show-me skill](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md), inspected on 2026-09-07. The review workflow is independently written for this collection.
