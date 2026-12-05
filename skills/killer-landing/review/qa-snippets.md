# QA snippets — what capture.py does not measure on its own (QA-006)

Run: `python scripts/capture.py <entry> <qa dir>/eval --viewports desktop,mobile --frames "" --eval review/qa-snippets.js`
The result lands in `report.json` → `results[i].eval` and as one line in report.md. Each field is a probe: it tells you where to look, not whether the design is good.

| Field | What it measures | Serves | Known blind spots |
|---|---|---|---|
| `h1[].lines`, `fontSize`, `rect` | rendered H1 line count, size, block | TYPO-003, TYPO-005, HERO-003 | `line-height: normal` estimated at 1.2 |
| `heroVisual` | largest above-fold image/svg/canvas/video or background image; whether it crosses the fold | HERO-006/007, COMP-005 | CSS gradients and HTML-built UI are not counted as "visual" |
| `ctaCount`, `ctaMaxGapViewports` | filled or bordered links/buttons; the longest stretch without one, in viewport heights | SECT-005, COPY-003 | nav links styled as buttons count; ghost text links do not |
| `ctaSmallOnTouch` | CTAs under 44 px tall at a touch width (< 600 px) | A11Y-007 | the hit area may be larger than the box — check padding/pseudo-elements |
| `sections[]` | top-level blocks: y, height, padding, field colour, anatomy signature, eyebrow present | COMP-002/003, SPACE-001, ANTI-002 | the anatomy signature (columns × cards × media) misses rhythm-level sameness such as eyebrow → H2 → body repeated with different layouts, and over-reports when a stacked heading sits over a multi-column wall (reads as a split; seen on BM-C) — judge both by eye |
| `sectionPaddingCV`, `sectionHeightCV` | variance of section padding and height (0 = identical) | SPACE-001 | padding is a proxy for designed whitespace; the research measured ink gaps (corpus CV ≈ 0.32, unguided baseline 0.04-0.10) |
| `maxSameAnatomyRun` | longest run of identical signatures | COMP-003 (no run of three) | see sections[] |
| `eyebrowSections` | sections whose H2 is preceded by a small, uppercase, tracked label | TYPO-012, ANTI-002 | labels built from other markup are missed |
| `radii`, `shadows`, `accentColors`, `fontFamilies`, `fontSizes` | distinct values actually rendered | taste: visual coherence; SURF-*, SHADOW-*, COLOR-001, TYPO-001 | product mocks inflate counts; read the top values, not only the totals |
| `hiddenAfterScroll` | text or images still at opacity ≈ 0 / hidden after the scroll-through | QA-004, MOTION-001 | intentionally hidden UI (menus, dialogs) appears here: confirm each |

Also built into capture.py since this file was written: `focus_pass[].ring_contrast` — the focus outline against its background, flagged below 3:1 (A11Y-003, WCAG 1.4.11).

Still manual (mark NOT VERIFIED if not done): hover and focus colours of every control, the dark scheme's text contrast beyond the sampled elements (`--dark` run + `contrast[]`), CTA proof distance (COPY-007/SECT), and whether the page *feels* like one designed product — that last one is the reviewer's job, not a script's.
