# Killer-landing benchmark suite

Purpose: decide whether the killer-landing skills make landing pages measurably better, and catch regressions when rules change. Scores alone are not evidence: every run keeps its screenshots and review files.

## Scenarios (`briefs/`)

| ID | Scenario | Tests |
|---|---|---|
| BM-A | Premium AI SaaS ("Alder") | refined type, hierarchy, high-end product presentation, controlled richness |
| BM-B | Futuristic developer tool ("Kiln") | technical credibility, dark/experimental direction, product demonstration, precise hierarchy |
| BM-C | Colorful consumer app ("Fernly") | vibrant identity, playful-but-sophisticated composition, memorable assets, clear CTAs |
| BM-D | Minimal editorial product ("Margin") | exceptional typography, whitespace, restraint, rhythm; honesty when product photos don't exist |
| BM-E | Asset-heavy immersive ("Aurel") | 3D/visual asset strategy, motion, layering, performance, graceful degradation |

All products, names, quotes and numbers in the briefs are fictional benchmark fixtures.

## Fixed environment (identical for every variant)

- Static site only: `index.html` plus local `css/`, `js/`, `assets/`. No build step, no `npm install`.
- Libraries only as ES modules from a CDN (`https://esm.sh/...`, `https://cdn.jsdelivr.net/...`) and only if justified. Fonts from Google Fonts/Fontsource or self-hosted with a licence that allows it.
- No raster image generation tool exists in this environment. Photos only from licence-clear sources with provenance written down.
- Output folder: `evolution/benchmarks/runs/<BM>-<variant>/site/` · notes: `evolution/benchmarks/runs/<BM>-<variant>/NOTES.md`.

## Protocol

1. The brief file is the single source of the task text; variants receive it verbatim.
2. Variants: `baseline` (no killer-landing skill) and `skill` (killer-landing invoked). Same agent type and model for both.
3. Capture with `python scripts/capture.py <site>/index.html <run>/capture --viewports desktop,tablet,mobile` (fold, full page after scroll-through, entrance and scroll-reveal frame strips, report.md).
4. Review: an independent reviewer (fresh context, never the builder) applies review/reviewer-brief.md and review/rubric.md to the capture + code. Baseline and skill outputs of one scenario are also compared **blind** (labels X/Y assigned at random, mapping kept in `results.md`).
5. Skill runs follow the skill's own correction loop until approval or a documented stop; keep every `REVIEW-n.md`.
6. Record in `results.md`: rubric scores, critical/high findings, verdict, corrections made, blind-comparison winner and margin, screenshots path.
7. Adaptability check: put every skill run's desktop fold side by side (`python scripts/contact_sheet.py sheet.jpg A=<run>/desktop-fold.jpg C=<run>/desktop-fold.jpg …`). If two scenarios read as the same template, the suite fails adaptability regardless of scores.

## Regression rule

Re-run the affected scenarios whenever SKILL.md workflow, a MUST rule, the rubric or the reviewer protocol changes. A change that raises one scenario but drops another by ≥1 rubric point on any dimension, or loses a blind comparison it previously won, is a regression to resolve before release.

## Protocol lessons
- 2026-12-02 runs: builders were told not to open the factory research/ folder (to keep baselines unseen), which also hid the corpus images and tiles; they worked from records, observations and the shipped contact sheets only. Next runs: allow read-only access to the corpus images and tiles; block only other runs' folders.
