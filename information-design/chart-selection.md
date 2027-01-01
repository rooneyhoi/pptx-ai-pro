# Chart Selection

## Purpose
Match visual encodings to quantitative questions.

## Operational principles
- **Comparison:** Bars or dot plots for categories; tables for exact lookup.
- **Time:** Lines for meaningful continuous time sequences.
- **Distribution:** Histogram, dot plot or box plot when sample supports it.
- **Relationship:** Scatterplot for paired quantitative variables.
- **Flow:** Sankey only when meaningful magnitudes exist.
- **Integrity:** Use units, denominators, source and non-misleading scales.

## AI workflow
1. Identify variable types and audience question.
2. Compare chart and table alternatives.
3. Choose axes and encoding.
4. Add direct labels, context and source.

## Review checks
- [ ] No fabricated values
- [ ] Bar magnitude baseline not misleading
- [ ] Chart answers intended question

## Example / counterexample
Bad: 3D pie with tiny slices. Better: sorted bars, or a table if exact values matter.

## Exceptions and priority
Factual fidelity, audience comprehension, legibility, and accessibility override aesthetic preference. Treat stylistic defaults as heuristics; record a reason when deviating. Do not invent evidence, quantitative values, or user research.
