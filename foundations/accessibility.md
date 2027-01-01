# Accessibility

## Purpose
Design for a broad range of viewers and assistive technologies.

## Operational principles
- **Reading order:** Keep semantic order consistent with visual order.
- **Alternative text:** Describe essential diagrams and images.
- **Motion:** Avoid flashing and provide static alternatives.
- **Contrast:** Use WCAG as a useful baseline, not a guarantee for projection.

## AI workflow
1. Identify accessibility needs and output format.
2. Check contrast, font size and non-color cues.
3. Set alt text and reading order where editable format supports it.
4. Review static fallback for motion.

## Review checks
- [ ] Critical information available without color
- [ ] Alt text present for meaningful visuals
- [ ] No flashing or auto-motion required

## Example / counterexample
Good: labeled chart with summary text. Bad: unlabeled color-coded heatmap.

## Exceptions and priority
Factual fidelity, audience comprehension, legibility, and accessibility override aesthetic preference. Treat stylistic defaults as heuristics; record a reason when deviating. Do not invent evidence, quantitative values, or user research.
