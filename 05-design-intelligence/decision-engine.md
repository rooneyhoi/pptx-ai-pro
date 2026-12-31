# Design Decision Engine

## Purpose
Make explicit, testable design choices.

## Operational principles
- **Audience:** Determine knowledge, venue and desired action.
- **Representation:** Choose chart, diagram, text or image based on task.
- **Style:** Choose aesthetic after semantics.
- **Trade-off:** Explain editability versus visual fidelity.
- **Traceability:** Record rationale and uncertainty.

## AI workflow
1. Parse brief and sources.
2. Draft slide narrative and evidence map.
3. For each slide compare two representation options.
4. Choose layout, style and motion.
5. Produce, render, review and revise.

## Review checks
- [ ] Decisions justified
- [ ] Unknowns labeled
- [ ] QA completed

## Example / counterexample
Decision record: slide_id, audience_task, message, evidence, candidate_visuals, chosen_visual, reason, style, motion_purpose, editability, QA findings.

## Exceptions and priority
Factual fidelity, audience comprehension, legibility, and accessibility override aesthetic preference. Treat stylistic defaults as heuristics; record a reason when deviating. Do not invent evidence, quantitative values, or user research.
