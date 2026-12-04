# Editing examples

These examples illustrate writing decisions; they do not describe a particular product. Use the same approach with facts verified for the actual task.

## Replace internal structure with its consequence

**Before:** “The operation cache retains opaque identifiers but not a universal action tree.”

**After:** “The application can call a saved routine by its identifier without knowing every action configured inside it.”

The revision explains what the application can do and what information it lacks. The cache structure belongs in implementation documentation unless the reader is debugging it.

## Make timing concrete

**Before:** “Scheduling offsets and nested delays operate on different clocks.”

**After:** “If a routine starts at second 20 and waits two seconds before its next action, that action runs around second 22.”

If both scheduling and internal delay matter, show each in the same example. Keep uncertainty about actual execution time where appropriate.

## Explain overlapping names without inventing a taxonomy

**Before:** “The three operation types are commands, functions, and action groups.”

**After:** “A command sends an instruction. A saved function may recall settings or run several actions, depending on the product. Check what the function contains rather than relying on its name.”

A convenient list is not evidence that categories are mutually exclusive.

## Keep a limitation at the right scope

**Before:** “This device cannot run routines manually.”

**Evidence:** The application’s adapter has no immediate-execution method.

**After:** “This integration does not provide manual execution. The device’s own interface may offer it; that has not been verified.”

For a high-level reference, a shorter general note may suffice: “Manual execution can be available in the application, the device interface, or both.” Retain the specific qualification if the reader needs to choose a supported path.

## Remove a repeated section, preserve the useful fact

A chapter about prerequisites repeats configuration requirements already explained elsewhere, but adds that a referenced media file must be present on the target system.

Remove the repeated chapter. Put the unique prerequisite beside the example that uses the file: “The media must be available on the playback system; sending the playlist does not transfer it.”

## Separate reference from proposal

**Mixed draft:** Explains current behavior, then says a new gateway should select a fallback and introduces proposed schema fields.

**Reference:** Explain the existing representations and their verified differences.

**Proposal:** Compare fallback choices, ownership, validation, and unresolved decisions in a separate requested artifact.

Moving a proposal out does not imply that it was rejected. Removing an implementation detail does not imply that the feature is unused.

## A review sequence

For a request to turn research into an HTML learning resource:

1. Identify the reader’s questions and existing knowledge.
2. Verify the claims that answer those questions.
3. Explain the behavior through a connected example.
4. Review the full draft for duplicate explanations and unnecessary jargon.
5. Preview and inspect the HTML, including interactive text and narrow layouts.
6. Apply feedback to the document and recheck affected behavior.
7. Publish only within the user’s authorization, preserving separate artifacts.

This is an editorial workflow, not a mandatory set of document headings. A short explanation may need only a few paragraphs and one example.
