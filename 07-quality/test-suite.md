# Cross-AI Test Suite

## Purpose
Test the knowledge library with reproducible briefs.

## Operational principles
- **Consistency:** Use same brief and source materials for each AI.
- **Evaluation:** Score factual fidelity separately from aesthetics.
- **Human review:** Have reviewers record comprehension and usability.
- **Regression:** Keep examples of failures and corrected outputs.

## AI workflow
1. Run the five briefs below.
2. Capture slide output, rationale and time.
3. Inspect for factual and visual failures.
4. Log issues and revise the corresponding rule.

## Review checks
- [ ] No synthetic data presented as real
- [ ] Same acceptance criteria across runs
- [ ] Version and tool recorded

## Example / counterexample
Tests: (1) 5-slide executive decision deck from memo; (2) chart from supplied CSV; (3) technical architecture with dependencies; (4) insurance claims journey with observed vs assumed touchpoints; (5) keynote vs self-read redesign of identical content. Test fixtures must be supplied by tester; do not fabricate evidence.

## Exceptions and priority
Factual fidelity, audience comprehension, legibility, and accessibility override aesthetic preference. Treat stylistic defaults as heuristics; record a reason when deviating. Do not invent evidence, quantitative values, or user research.
