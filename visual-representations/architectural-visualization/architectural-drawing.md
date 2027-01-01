# Architectural Drawing Conventions

## Purpose
Create readable architecture-focused representations.

## Rules
- **View identity:** Label elevation orientation, plan level, or section cut where known.
- **Hierarchy:** Use strong silhouette/cut edges, medium structural lines, light reference and hidden lines.
- **Context:** Include datum, north arrow or reference level only when relevant and verified.
- **Title block:** For presentation slides, use concise view name, status, source and scale statement.
- **Line semantics:** Define line types and avoid using dashed lines with ambiguous meaning.

## AI procedure
1. Create a view inventory.
2. Mark verified geometry and unknowns.
3. Lay out dominant view, annotation zone and detail inset.
4. Add clear legend and provenance.

## Failure conditions
- Fake north arrow or section markers
- Claims of exact scale from an unverified image

## Evidence boundary
An illustrative slide is not a construction drawing. Never invent dimensions, material grades, structural calculations, or details. Identify verified, inferred and illustrative content separately.

## Related modules
- [Representation Selection](representation-selection.md)
- [Annotation And Dimensions](annotation-and-dimensions.md)
- [Accuracy And Provenance](accuracy-and-provenance.md)
- [Module README](README.md)
