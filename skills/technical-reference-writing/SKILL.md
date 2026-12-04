---
name: technical-reference-writing
description: Create or simplify technical reference documents that explain system behavior, terminology, and product differences for a known audience. Use when turning verified code, documentation, or discussion into a reusable explainer, or revising one for clarity and repetition. Prefer technical-blog-writing for tutorials and narrative articles; keep design proposals and meeting minutes separate when the task is a learning resource.
---

# Technical Reference Writing

Build a resource the reader can understand without the conversation that produced it. Preserve the requested format and destination. Use this workflow for the explanation itself; use available format or publishing skills for their respective mechanics.

## Establish the reader and scope

- Infer the reader’s existing knowledge from the request and feedback. Define terms that cause confusion; skip familiar basics. Ask only when a missing audience or scope decision would materially change the document.
- Organize around the questions the reader needs answered, rather than the order of meetings or research. Give each section a distinct purpose.
- Separate current behavior, unknown behavior, and proposed behavior while researching. A reference about how a system works should not quietly become a recommendation for how to redesign it. Put requested proposals in a separate artifact or clearly separate part, according to the brief.
- Use supplied discussions as leads for verification. Omit personal names, meeting history, private identifiers, and internal links when they are unnecessary or unsuitable for the intended audience.

## Verify before explaining

- Check the relevant code, configuration, exports, or primary documentation for material claims. Keep brief working notes linking claims to sources and versions; reuse existing evidence when still applicable.
- Match the claim to the evidence: an adapter call proves an integration path, not every hardware feature or successful execution. Missing integration support does not prove the product lacks the capability.
- Distinguish illustrative examples from observed configuration. Do not turn a plausible example into a product default or infer that a feature is unused because it is omitted from the resource.
- Keep a qualification beside a claim when it changes the reader’s interpretation. Put detailed source paths and verification notes in a compact reference section. If unresolved behavior is essential, state the uncertainty plainly instead of filling the gap.

## Explain through behavior

- Start with the distinction the reader is trying to understand. Follow one realistic example through the relevant layers: what is configured, what is passed between components, and what happens when it runs.
- Introduce implementation identifiers, flags, protocol fields, and cache structures only when they help answer the reader’s question. Prefer “the pack configured for this screen” over database-key details in an introductory explanation.
- Explain similar terms by what they do and where they are stored or executed. Allow overlap: a vendor’s function may also be an action group. Do not force a mutually exclusive taxonomy the products do not support.
- Use comparison tables only when their columns answer the same useful question for every row. “Product / term / what gets called” can teach more than a table mixing terminology, serializer internals, design requirements, and warnings.
- Use descriptive headings and direct sentences. Replace abstract shorthand with the sequence or consequence it describes. When useful, consult [editing examples](references/editing-examples.md) for concrete before-and-after revisions.

## Review for understanding

Read the complete draft, including table cells, captions, controls, and animated status text.

- Assign each explanation one main home. Keep a short reminder only where the reader needs it; remove sections that mainly repeat earlier material.
- Test every paragraph against its section’s question. Remove familiar background and incidental implementation detail that do not advance the answer.
- Replace unexplained jargon and vague phrases with a concrete operation, time, target, or example. Simplify the wording without erasing distinctions that matter.
- Check that the example remains consistent across prose and visuals, and that simplifying a claim has not made it broader than its evidence.
- Treat “what does this mean?” as evidence the document needs revision, not just a chat explanation. Carry accepted wording back into the artifact. When editing is authorized, apply the clarification and look for the same problem elsewhere.

## Present and deliver

- For HTML, preserve the approved visual style and use semantic, selectable text. Add diagrams or interaction only where they explain a sequence, timing difference, or comparison. Prefer reader-controlled steps and support reduced motion.
- Render at reading and narrow widths. Inspect content beyond the opening, check internal links and controls, and confirm that the explanation remains available without playing an animation. Use the available visual tools; do not claim checks that could not be run.
- Show the local artifact when preview is requested. Respect “publish only when I ask”; a good-looking preview is not permission to publish. If publication is already authorized, complete it without asking again and follow the destination’s current instructions.
- Distinguish a new resource from a revision. Create a separate document when requested, preserving an existing proposal or other artifact. For ordinary revisions, update the existing document rather than making duplicates.

Finish with the artifact or published link, a brief account of meaningful revisions, and any material verification limits. The document itself should stand on its own.
