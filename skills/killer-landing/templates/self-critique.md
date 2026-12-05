# CREATIVE-DIRECTOR SELF-CRITIQUE — before the independent review

The builder answers each question from the captured images (not from memory of the code), writes the evidence, and fixes the most important weaknesses before dispatching the reviewer. This checkpoint grants nothing: approval belongs to the independent reviewer.

| # | Question | Answer + evidence (capture file, region) | Action taken |
|---|---|---|---|
| 1 | Does this look distinctive — could a cropped section be attributed to this brand? | | |
| 2 | Does the hero create a memorable first impression within 5 seconds? | | |
| 3 | Is the typography excellent (tracking, leading, line breaks, scale) at desktop AND mobile? | | |
| 4 | Is the visual hierarchy obvious in every viewport-sized view? | | |
| 5 | Are the proportions right (headline width, visual-to-text ratio, section heights)? | | |
| 6 | Is the spacing intentional (scale respected, rhythm varied on purpose)? | | |
| 7 | Are the assets appropriate and high quality, with no placeholder or generic filler? | | |
| 8 | Does the page have one coherent identity (one type system, surface language, colour logic)? | | |
| 9 | Do the sections tell a story with escalation, each with a distinct job and form? | | |
| 10 | Do transitions between sections feel natural (field changes, overlaps, endings)? | | |
| 11 | Does every animation serve a purpose; is content visible without JS and with reduced motion? | | |
| 12 | Are interactions satisfying: hover, press, focus visible, no dead CTAs? | | |
| 13 | Which parts are generic? Name the template they resemble. | | |
| 14 | Which decorative details could be deleted without loss? Delete them. | | |
| 15 | Does the mobile experience preserve the identity (signature survives, not just stacked)? | | |
| 16 | Does it read as one designed product rather than a collection of components? | | |

Also confirm: capture.py FLAGS are none or each is justified; the design direction's default-signature check still holds; every MUST rule you know applies was checked.

## Measured checks (REQUIRED: a number or a file in every row)
Each row is a miss that an independent reviewer caught in a first-pass benchmark build (2026-12-02, `evolution/benchmarks/`). All four builds were rejected on rows like these, not on taste.

| # | Check | How to measure | Value / evidence |
|---|---|---|---|
| M1 | Every measurable promise in DESIGN-DIRECTION holds in the capture (hero crossing the fold, bleed, sizes, ratios, radii, speeds), or is a row in its Exceptions table | list each promise; read its value from the capture or a DOM rect | |
| M2 | Every auto-running animation comes to rest within 5 s, or has a visible pause control (MOTION-012) | time from the first frame to rest, from the `--frames` strip or the JS constants | |
| M3 | Section anatomy labels in order, with no run of three; a mirrored split is the same label (COMP-003) | write the sequence, e.g. split · stack · split · cards | |
| M4 | Every asset variant is graded on its own F-level (each finish, colour or state), not only the hero frame (ART-007, QA-005) | open one frame per variant at its display size | |
| M5 | With JS off, the nav and the content of every tabbed or collapsed panel are visible (MOTION-001, QA-004) | the `--no-js` fold and full capture | |
| M6 | At 390 px the sticky header shows the primary CTA (NAV-007) | the mobile fold | |
| M7 | The FLAGS lines you report come from a run made after your last edit (QA-003) | report.md is newer than the newest file in the site | |

Top three weaknesses fixed before review:
1.
2.
3.
