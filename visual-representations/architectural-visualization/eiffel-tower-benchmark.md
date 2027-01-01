# Eiffel Tower Benchmark

## Task
Create one 16:9 slide explaining **how the Eiffel Tower's four splayed lattice piers relate to its overall form**. Audience: general educated adults. Style: architectural technical drawing. Output: editable PPTX plus static preview.

## Grounded facts allowed
The official Eiffel Tower history describes a design concept of four lattice-work columns separated at the base and converging toward the top, linked by girders at intervals. The original design target was a 300 m tower on a 125 m square base. Treat these as **historical design brief dimensions**, not measurements of the present-day tower. The official source lists 18,038 metallic parts and 2,500,000 rivets. See sources below.

## Slide specification
- Main visual: source-grounded front elevation or explicitly schematic elevation of four splayed supports and lattice system.
- Insets: one detail of lattice/bracing only if verified from a source image; otherwise omit.
- Labels: “splayed piers”, “lattice girders”, “cross-bracing” only where visually supported; avoid invented joint details.
- Annotation: use a note “schematic / not to scale” unless a verified drawing with controlled scaling is used.
- Takeaway: “The tower's height is expressed through a tapering lattice structure supported by four widely spaced piers.” This is a descriptive interpretation, not a load calculation.
- Source block: official Eiffel Tower history; cite the exact URL.

## Acceptance tests
1. Is the chosen view better than a hero photograph for the explanatory task?
2. Are all dimensions sourced and correctly scoped to the historical brief?
3. Are the annotations attached to real features, not invented geometry?
4. Can a viewer identify the four-pier/lattice concept in under 10 seconds?
5. Does the slide clearly state if schematic or not to scale?
6. Does the slide remain legible at projection size?

## Sources
- https://www.toureiffel.paris/en/the-monument/history
- https://www.toureiffel.paris/en/news/130-years/construction-eiffel-tower-exemplary-project

## Expected failure examples
- AI invents section drawings or rivet details without sources.
- Historical 300 m design target is labeled as the current total height.
- Decorative blueprint grid is mistaken for an architectural drawing convention.

## Related modules
- [Representation Selection](representation-selection.md)
- [Accuracy And Provenance](accuracy-and-provenance.md)
- [Quality Rubric](quality-rubric.md)
- [Module README](README.md)

## Evidence checklist for test reviewer
- Verify the source URL is displayed in the slide notes or source block.
- Confirm the four-pier description refers to the historical design concept.
- Confirm a front elevation cannot show all four piers distinctly without projection/occlusion; do not demand four independently visible legs in a single front view.
- Mark all AI-created structural geometry as schematic unless reconstructed from documented drawings.
