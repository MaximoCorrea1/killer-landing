# CHANGELOG — killer-landing suite

Format: `version · date · change · reason · evidence · benchmark result`. Rule-level changes list each rule ID with old → new.

## 1.0.0 · 2026-12-02
- Initial release of killer-landing (orchestrator), killer-visuals (assets & art direction) and killer-motion (motion & interaction).
- Built from a 33-image corpus (18 live full-page captures, 15 hero/concept shots), live-site source forensics of 15 sites, and audits of installed design skills. Build log: the factory workspace `research/` and `benchmarks/`.
- Gates passed: research reviews ×2 (31 findings fixed), functional validation (check_suite 0/0, independent verifier), skill reviews ×2 (23 findings) + re-review: APPROVED WITH DOCUMENTED LIMITATIONS.
- Documented limitation at release: benchmark validation (with-skill runs vs the unguided baselines, blind comparison, adaptability sheet) was in progress at tagging — see evolution/benchmarks/README.md; results are recorded below when complete.

## 1.1.0 · 2026-12-02 · benchmark round 1
- **Benchmark result (1.0.0):**
  - With-skill first passes: 4 of 4 REJECTED by independent review, on gates and on undelivered direction promises, not on taste (★ dimensions mostly 4).
  - After the correction loop: BM-A APPROVED WITH DOCUMENTED LIMITATIONS (1 round); BM-B APPROVED WITH DOCUMENTED LIMITATIONS (2 rounds); BM-C APPROVED (1 round); BM-E APPROVED WITH DOCUMENTED LIMITATIONS (2 rounds).
  - Blind comparison against the unguided baseline (first passes, stills only): the skill won BM-A (modest; mean 3.4 → 3.9) and BM-C (clear; 3.0 → 4.0).
  - Adaptability sheet: PASS (four distinct directions).
  - Evidence: the factory workspace `benchmarks/results.md`; sheet copy `evolution/benchmarks/adaptability-sheet-2026-12-02.jpg`.
- **templates/self-critique.md:** new REQUIRED "Measured checks" M1–M7. Each check is a miss that independent reviewers caught in the first passes: direction promises (REVIEW-007/HERO-015), auto-motion over 5 s (MOTION-012), mirrored-split runs (COMP-003), per-variant asset grades (ART-007/QA-005), no-JS hidden content (MOTION-001), mobile header CTA (NAV-007), stale FLAGS (QA-003). No rule text changed: every one of these rules already said it, and the builders skipped it in self-QA. The fix is structural, a slot they must fill.
- **scripts/capture.py** has three changes:
  - Chunked, stitched full-page capture beyond Chromium's texture limit.
  - Flags for duplicate ids and broken in-page anchors.
  - `scroll-behavior: auto` forced before measuring; smooth-scroll pages had been measured mid-scroll, which produced sticky-header contrast false positives.
- **workflow/6-visual-qa.md:** stitched-capture and sticky-header artifact note.
- **review/qa-snippets.md:** anatomy-signature over-report blind spot.
- **review/rubric.md + report-template.md:** new explicit verdict **REJECTED (fix first)**. It covers the state where no threshold trips but cheap MEDIUMs or a regression remain open. The BM-E review 2 reviewer reached that state and found no verdict for it. The next round fixes only the named items.
- **SKILL.md:** non-negotiable 7 now states the precedence order of `rules/precedence.md`: law and honesty first, then accessibility and function. It had listed accessibility above honesty, contradicting the tiers; the final audit caught it. The corpus observation count is corrected to 891 analyst + 126 specialist (it said ~1,100).
- **review/builder-brief.md:** turn budget. Full builds took 95–105 tool calls, and 3 of 4 builders hit an 80-call cap; resume such a builder, never restart it.
- **Regression status:** M1–M7, the capture changes and the REJECTED (fix first) verdict are untested on a fresh build. The next round re-runs BM-A and BM-C with 1.1.0 and lets builders read the corpus images (protocol lesson S:49).
