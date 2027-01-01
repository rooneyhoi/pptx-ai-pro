# Visual Asset Prompting

## Purpose
Generate consistent standalone visuals.

## Operational principles
- **Subject:** Describe the verified concept, not the entire slide.
- **Style:** Specify camera, medium, palette and lighting.
- **Negative constraints:** No text or numbers unless essential infographic.
- **Truthfulness:** Do not generate invented charts or evidence.

## AI workflow
1. Write subject and use case.
2. Choose style recipe.
3. Specify aspect ratio, crop, consistency and negative constraints.
4. Inspect generated image for artifacts and factual plausibility.

## Review checks
- [ ] Image not mistaken for evidence
- [ ] No broken anatomy/geometry
- [ ] Text added natively when possible

## Example / counterexample
Template: “Standalone [style] image of [subject] to explain [concept]; [lighting/perspective/palette]; no text or numbers; no empty space.”

## Exceptions and priority
Factual fidelity, audience comprehension, legibility, and accessibility override aesthetic preference. Treat stylistic defaults as heuristics; record a reason when deviating. Do not invent evidence, quantitative values, or user research.
