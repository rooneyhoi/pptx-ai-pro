# Output Contract

## Purpose
Define deliverables independently of platform.

## Operational principles
- **Formats:** PPTX for editing, PDF for static distribution, HTML for interactive delivery.
- **Animation:** Check native support per renderer.
- **Fonts:** Embed or substitute legally and consistently.
- **Fallback:** Provide static equivalents.

## AI workflow
1. Declare output formats.
2. Identify unsupported effects and fallback.
3. Export and inspect each format.

## Review checks
- [ ] Files open successfully
- [ ] Layout survives export
- [ ] Animation behavior documented

## Example / counterexample
A cinematic image can be a raster asset in an editable slide; that does not make every pixel editable.

## Exceptions and priority
Factual fidelity, audience comprehension, legibility, and accessibility override aesthetic preference. Treat stylistic defaults as heuristics; record a reason when deviating. Do not invent evidence, quantitative values, or user research.
