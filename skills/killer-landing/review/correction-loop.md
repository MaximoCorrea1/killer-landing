# Correction loop (mandatory after any REJECTED or LIMITATIONS verdict with open findings)

## Severity

| Level | Definition | Before approval |
|---|---|---|
| CRITICAL | A major requirement broken; the direction not achieved; a major visual or functional failure (unexplained product, broken mobile layout, dead primary CTA, generic hero on a brief that demands distinction) | Must be fixed, or explicitly accepted by the user as an unavoidable limitation |
| HIGH | Significant visual or technical defect that materially compromises the page | Must be fixed |
| MEDIUM | Meaningful weakness in quality or polish | Fix unless the reviewer accepts a documented reason |
| LOW | Minor refinement | May remain if fixing costs disproportionately; document it |

## The loop

1. **Record.** Save `reviews/REVIEW-<n>.md` verbatim; add a row to `reviews/REVIEW-LOG.md`: `n | date | verdict | CRIT/HIGH/MED/LOW open | ★ scores | reviewer`.
2. **Convert.** Every actionable finding becomes one task keyed by its finding ID (F-<n>-xx), CRITICAL → HIGH → MEDIUM → LOW.
3. **Fix the artifact.** Change the page, the asset or the code — never answer a finding with an explanation alone. If a finding is wrong, write the counter-evidence in `reviews/CORRECTIONS-<n>.md` and let the next reviewer rule on it; the builder never closes its own findings.
4. **Document.** `reviews/CORRECTIONS-<n>.md`: `F-id | change (file:line or asset) | how the builder checked it | still uncertain`.
5. **Recapture** with capture.py (all viewports the finding touches).
6. **Re-review** by a reviewer with no implementation role (fresh context, or the same reviewer continued). It receives the previous review and CORRECTIONS-<n>.md as claims to verify, re-inspects the artifact, and fills "Verification of previous findings". A finding is RESOLVED only when the reviewer verified it.
7. **Repeat** until APPROVED, or APPROVED WITH DOCUMENTED LIMITATIONS.

## Discipline in later rounds

- New findings in round ≥ 2 must be regressions, items that were unverifiable before, or HIGH/CRITICAL. No new cosmetic LOWs that keep the loop alive.
- Each round must close findings. Two consecutive rounds with no improvement on the failing ★ dimensions = stop polishing and escalate.

## Escalation (default after round 3, or the no-improvement trigger)

1. Name the persistent blocker and its kind: technical, visual (the concept itself is weak), or resource (asset, tool, licence missing).
2. Reconsider the strategy, not the pixels: a different hero concept, a real asset instead of an approximation, a simpler motion approach, a different archetype.
3. Report to the user: the blocker, the unresolved findings with severities, the options and their cost.
4. Leave the work explicitly **unapproved** if it is unapproved. Never approve because the round limit was reached; never relabel a defect as a limitation.

## Approved with documented limitations — allowed only for

- A verification capability that does not exist here (no browser for a target engine, no device lab), stated as NOT VERIFIED.
- An asset or licence that cannot be obtained, where the best feasible alternative is built, the fidelity gap is stated plainly to the user, and the reviewer judges the alternative acceptable for the direction.
Never for: broken layouts, missing focus states, failed contrast, console errors, dead CTAs, generic design.
