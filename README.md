# AI-Agnostic Presentation Design System v1.0

A Markdown-first, platform-independent library for planning, designing, producing and reviewing presentations. This is a **complete initial library**, not a guarantee of professional output without testing.

## Start here
1. Read `design-intelligence/presentation-brief.md` and `design-intelligence/decision-engine.md`.
2. Read the relevant foundation and information-design modules.
3. Choose a style from `visual-styles/` only after selecting a truthful representation.
4. Follow `production/production-workflow.md`.
5. Run `quality/qa-checklist.md` and `quality/test-suite.md`.

## Priorities
1. Truthful content and traceable evidence.
2. Audience comprehension and accessibility.
3. Appropriate representation and narrative.
4. Visual craft and motion.

## Usage prompt
“Read the Presentation Design System Markdown library. Build a presentation from my material. First identify audience, goal, evidence and viewing mode; plan the narrative and representation for each slide; choose visual style deliberately; create and render the slides using available tools; inspect every slide; report any unverified claims and limitations.”

## What is included
Foundations; information design; ten visual styles; animation; design intelligence; production contracts; QA and tests. No universal deployment adapter or executable PowerPoint renderer is included: use your AI app's available production tools.

## Rule types
**Constraint**: factual fidelity, legibility, accessibility and non-deceptive encoding. **Heuristic**: defaults that may be overridden with reasons. **Style choice**: context-sensitive aesthetics.

## Sources / reading
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Nielsen Norman Group, Gestalt Principles: https://www.nngroup.com/articles/gestalt-principles/
- Colin Ware, *Information Visualization: Perception for Design*.
- Stephen Few, *Show Me the Numbers*.
- Edward Tufte, *The Visual Display of Quantitative Information*.
- Nancy Duarte, *Resonate*.

These are recommended references, not a claim that every heuristic is experimentally validated. Review platform support and image licenses independently.


## Build the skill package

```bash
python scripts/validate-links.py --root .
python scripts/build-skill.py --root . --output dist/skill.zip
```

Each build deletes the existing `dist/skill.zip` and creates a fresh one. `dist/skill.zip` is tracked in git for easy sharing, so rebuild and commit it after changing any Markdown module.

## v1.1 module integration

See [Module Index](MODULE-INDEX.md) and [Architectural Visualization](visual-representations/architectural-visualization/README.md). Choose a representation before choosing a visual style.
