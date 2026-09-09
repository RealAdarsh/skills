# Visual Walkthroughs

Choose a view that answers the reader's actual question:

| Question | Useful view |
| --- | --- |
| Where does this behavior fit? | Small flow from initiating event to observable result |
| What executes differently for the same input? | Before/after flow or sequence diagram |
| Which states or branches changed? | State diagram or short pseudocode comparison |
| Who owns this responsibility now? | Small component view with ownership labels |
| What crosses a boundary? | Data-flow diagram with inputs and outputs |
| What changes for the user? | Paired UI states or a focused HTML comparison |

Explain domain terms before introducing diagram labels. Keep entry points, inputs, and labels comparable between old and new views. Mark the changed decision and show a relevant failure path when it explains the change. Distinguish runtime calls from dependencies and data movement.

Ground relationships in inspected code. Identify which revision each view represents, link important nodes or adjacent explanations to source evidence, and label inferred or unresolved relationships in text. Do not rely on color alone. Keep hypothetical examples distinct from captured or executed behavior.

Use plain text or Mermaid when sufficient. Validate rendered diagrams when tooling is available; repair or replace a broken diagram with a readable text flow. The explanation must remain understandable without a particular renderer.

## Larger Walkthroughs

Use a navigable local HTML artifact when interaction materially helps the reader follow multiple flows or explore details, or when requested. Prefer an available visualization capability or reusable template to building a reporting framework during the walkthrough. Keep the artifact self-contained and usable offline; do not depend on a remote diagram renderer for its core content.

Start with the shared system context and main behavioral changes. Put implementation evidence, tests, and history near the claims they support, with secondary details expandable when useful. Show compared revisions and provide an ordered reading route through the code. Avoid dashboards of risk scores, empty sections, or raw diff that displaces the explanation. Inspect generated artifacts before delivery and keep the main takeaway and material limits in the written response too.

## Example: Explaining a Changed Refresh Flow

This fictional example demonstrates the explanation shape, not repository evidence.

Context: readers use the last stored value while a refresh fetches a replacement. A failed fetch can leave the system using an older value or no value, depending on when storage is cleared.

```text
Same event: refresh starts; fetching the replacement fails.

Before                         After
refresh                        refresh
  fetch replacement [fails]      remove stored value
  validate replacement           fetch replacement [fails]
  replace stored value           validate replacement
                                 store replacement
```

The old path does not reach the replacement operation. The new path reaches removal before the fetch fails. To establish what readers actually observe, inspect transaction rollback and reader fallback at both revisions. Explain the resulting behavior beside the diagram, and state when either path remains unresolved. The reason for moving removal must come from requirements or history, or be labeled unknown; the diagram alone cannot establish intent.
