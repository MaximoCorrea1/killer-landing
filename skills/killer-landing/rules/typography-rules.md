# Typography rules (TYPO)

Choosing, sizing, setting and loading type for a landing page: face choice and licences (TYPO-001, 002, 022), display sizing and line breaks (003-006, 018, 019), text and accents (007-016, 024), font loading and payload (020, 021). Numbers carry their kind (`baseline`, `contextual`, `observed`, `exception`). The corpus is a curated, survivorship-biased sample of premium English software pages: counts describe that sample, not the web; values read from live CSS of 7 sites (WorkOS, Cap, Cluely, Tripsy, Raycast, Dockset, Artec) are VERIFIED as declared, still-image numbers are WEAK. Evidence paths such as `typography.md section 1b` are under references-db/research/. Validation fields use the fields of scripts/capture.py (viewports desktop 1440x900, laptop 1280x720, tablet 834x1194, mobile 390x844; flags --reduced-motion, --no-js, --dark, --forced-colors).

Retired: TYPO-017 → A11Y-002 (one contrast gate for all text; the 4.5:1 H1 target is COLOR-007's SHOULD)
Retired: TYPO-023 → TYPO-020 (the rendered-font check is part of font loading)

---

### TYPO-001 · Choose the type pairing from the brief, and name the default you are rejecting
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Before writing CSS, pick one archetype (A one-voice grotesque, B sans + serif voice, C sans + mono labels, D friendly rounded, E type-as-image) and a concrete family for each role from the equivalents table, and write one sentence on why it fits this brief. The Fraunces + Inter + mono default is checked by ANTI-001 (trait 1), not banned here; this rule asks for the recorded decision.
- **When to apply:** Every new page, before the first component.
- **Why:** The unguided baseline produced the same signature for opposite briefs (a premium AI SaaS and a playful consumer app both got Fraunces + a sans, tracked eyebrows over serif H2s). A pairing that does not change with the brief is a house style, not a decision. The curated sample contains five distinct type systems; that shows range of choice, not that every one fits any brief.
- **Implementation:** Record `display / text / accent` in the plan as `family (role, weight range, why)`. Map via `references-db/research/typography.md` section 3 (archetypes) and section 8 (families).
- **Constraints:** A warm, literary or craft-led brief may use Fraunces or another warm serif when the pairing reason says so.
- **Anti-pattern:** Fraunces + Inter + a mono eyebrow on every section with an italic accent word and squiggle underline, on a brief about payments or a dev tool.
- **Validation:** The plan names an archetype, a family per role and one brief fact as the reason (judgement, not a gate). `fontsLoaded` and `computedFamilies` in `report.json` (desktop run) list the families shipped; display = Fraunces with body = Inter or Figtree and no brief fact cited is an ANTI-001 finding. NOT VERIFIED if the capture did not run.
- **Evidence:** references-db/research/RED-baseline-observations.md R1, R3, R8 · REF-002, 004, 010, 015, 016, 018 (five distinct systems) · references-db/research/typography.md section 3
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-022, BRAND-004 · related TYPO-012, ANTI-001

### TYPO-002 · Budget the voices: at most three visible type roles
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Use at most three visible roles on a page: one sans for display and text (a second sans only with a job), one optional serif or italic accent, one optional mono for labels. Choose exactly one secondary voice and apply it everywhere it belongs.
- **When to apply:** Font selection; review of any page with more than two families.
- **Why:** The corpus pages carry one extra voice, not two: mono eyebrows (015), serif H2s (016, 017), accent-colour phrases (001) (A4 principle 4). More voices read as a collage and cost more font files.
- **Implementation:** Three CSS variables `--font-sans`, `--font-serif`, `--font-mono`; no other `font-family` literals in components.
- **Constraints:** A pixel/brand display face for a wordmark or one oversized word (REF-018, REF-003) is a logo asset, not a voice.
- **Anti-pattern:** Serif H1, second serif for quotes, third display font for the CTA, mono for body.
- **Validation:** DOM at 1440x900: the set of distinct computed `font-family` values over all text elements has at most 3 entries, excluding icon fonts and logo assets; `fontsLoaded` in `report.json` lists at most 4 families (corpus median 3, max 5 on 15 pages). NOT VERIFIED if neither ran.
- **Evidence:** REF-004, 010, 015, 016, 017, 018 · live-site:forensics (median 3 loaded families per page) · A4 candidate principle 4
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-001

### TYPO-003 · Size the H1 so it clearly leads; the ceiling depends on the archetype
- **Priority:** SHOULD
- **Scope:** context: a hero headline; type-led pages use the type-led row
- **Instruction:** Make the H1 the largest text above the fold and about 3x the hero sub (observed 2.7-4.4x). Choose the desktop ceiling (CEIL) by archetype: a visual or product beside the headline (A, B, C, D, F) 54-80 px, floor at 390 px 34-48 px (up to 56 for a 2-line short headline); quiet or editorial serif, condensed face 48-64 px, floor 34-44 px; type-led (E, TYPO-019) 100-190 px for up to about 8 words and 130-330 px for 1-3 words, floor 48-72 px. Go below 60 px only with a condensed serif on a quiet field or a strong second hierarchy device. Line-height and tracking per TYPO-004, line counts per TYPO-005, floor and slope per TYPO-018.
- **When to apply:** Any hero with a headline plus product or atmosphere visual.
- **Why:** Source CSS, 7 sites (curated sample, `observed`): desktop H1 54-80 px, median 65 (Tripsy 54, Cap 60, Raycast 64, WorkOS 65, Artec 72, Cluely 80, Dockset 80), 2.7-4.4x the sub; mobile Cap 34, Raycast 36, WorkOS 35.9, Artec 40.6, Dockset 53, Cluely 56 (median 40.6). In the still-estimated pages 15 of 18 are 62-131 px (median 80, IQR 65-100); stills over-read size by 0-6 %, so the upper band is biased high and is WEAK. The quiet-serif row rests on stills (REF-009/014, WEAK) and the type-led row has no source site. A hero that shares attention with a product visual wins by scale and contrast, not by colour (REF-019 wins only by field colour at 1.18x over its H2s, flat per A6). The vw slope is a recommendation, not a corpus finding; the earlier '3.56 % viewport scaling' reading is retracted (TYPO-018).
- **Implementation:** Cap's declaration `clamp(34px, 4.4vw, 60px)` (VERIFIED); for a 72 px cap `clamp(2.5rem, 5.3vw, 4.5rem)`, for 80 px `clamp(3.375rem, 5.9vw, 5rem)` (derived, INFERENCE). Slope = CEIL_px / (cap-viewport / 100) vw, with the cap reached at 1100-1400 px. A hero that must fit short viewports may couple to height as WorkOS does: `--design-px: min(1px, 100vw/1333, max(100svh/1024, .85px))`. Read the font family from the real stylesheet, never from a screenshot. See TYPO-018.
- **Constraints:** REF-009 (serif) and REF-014 sit at 52-54 px, but REF-014 is the weakest hierarchy in its batch (OBS-014-034). Fallback fonts render wider and heavier: re-measure with the real font loaded. The band comes from display faces at weight 400-600; condensed or very wide faces need their own. This rule does not force a centred or two-line headline.
- **Anti-pattern:** A 48 px H1 equal to every H2; a 150 px H1 on a page whose headline is 9 words; `font-size` in bare `vw` (zoom fails; TYPO-018); copying a '4.3 % of vw' ratio as a scaling law.
- **Validation:** H1 entry in `contrast[]` (h1 and h2 are always sampled), desktop run: `size` lies in the archetype band above, or the direction records why not; H1 `size` / hero-sub `size` (same array) is at least 2.7, or the direction names the other hierarchy device. NOT VERIFIED if the capture did not run.
- **Evidence:** references-db/research/typography.md section 1b (7 source sites: sizes, sub sizes; source CSS workos.css `max(36px,65.28*var(--design-px))`, cap.css `clamp(34px,4.4vw,60px)`, Cluely h1 `text-[56px] lg:text-[80px]`, dockset.css `clamp(54px,6.3vw,80px)`) · REF-001…018 stills (median 80, IQR 65-100, min 52, max 190; WEAK) · OBS-014-034 · OBS-019-014 · references-db/research/typography.md section 1 and 4.2 · also (retired HERO-004): OBS-022-HE-1
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-018 · related TYPO-019, HERO-018, TYPO-006 · conflicts-with TYPO-019 (resolution: TYPO-019 applies when the H1 is the hero image)

### TYPO-004 · Set display type tight, with leading and tracking chosen by size, weight and face
- **Priority:** SHOULD
- **Scope:** context: display headings at or above about 40 px; values differ for sans, serif, H1 and H2; the value is a per-face tuning, not a constant
- **Instruction:** H1 line-height 0.96-1.05 (source: 1.0 on WorkOS, Raycast, Dockset, Tripsy; 0.98 Cap; 0.96 Cluely; 1.2 only on Artec's white-on-sky hero). H2 line-height 1.02-1.25 (source: Cap 1.02, WorkOS and Artec 1.08, Dockset 1.13-1.2, Raycast 1.2, Cluely 1.25). Tracking: start near -0.02 em for a sans at weight 500-600 and tighten only by eye; the source range for sans display 56-72 px is -0.02 (Raycast 600), -0.03 (Cap 400), -0.04 (Artec 500), -0.05 (WorkOS 500), and about 0 for a 54 px/600 system stack (Tripsy -0.004). Serif display runs -0.0125 (Cluely EB Garamond) to -0.045 (Dockset Newsreader). Text below about 28 px returns to 0 to -0.01 em (WorkOS and Cap subs -0.01) and 1.4-1.5 leading (TYPO-008). Judge by word spaces and counters, not by a number; never past -0.05 em; outside [-0.05em, 0] the direction names the face reason (a wide-tracked caps display face is legitimate).
- **When to apply:** Every heading at or above about 40 px; re-tune when the face changes.
- **Why:** Heavy large strokes need less air, and a short, tight, centred block reads as one shape. Source: leading <= 1.0 on 6 of 7 H1s; tracking -0.004 to -0.05 em with median -0.03 and no monotonic link to size or weight (n=7, curated sample). A6: 0.9-1.05 reads expensive while 1.25-1.4 (REF-019, 031) reads like a template. The earlier "median -0.05 em" came from an Arial-width proxy that is wrong by up to 0.04 em against CSS (REF-004 proxy +0.012 vs CSS -0.03), so no universal -0.03 em is claimed.
- **Implementation:** `h1 { line-height: 1; letter-spacing: -0.02em; } h2 { line-height: 1.08; letter-spacing: -0.025em; }`, then adjust per face (WorkOS -0.05em at 500, Cap -0.03em at 400); for the biggest sizes `line-height: .96`.
- **Constraints:** Regular/light or system-stack faces at moderate size sit near 0 em (REF-014 Tripsy -0.004 at 54/600, REF-012 ~0 by proxy); text serifs differ 3x between pages (-0.0125 vs -0.045). Descender/ascender collisions in tall faces or all-lowercase 3-line stacks: loosen to 1.05-1.1 (Artec's hero 1.2 on a large-x-height rounded face). Never apply to text below ~28 px.
- **Anti-pattern:** Default 1.2-1.5 leading and 0 tracking on a 72 px headline; or -0.08 em so word-spaces vanish (REF-024's collapsed word spaces are the limit).
- **Validation:** DOM: `getComputedStyle(h1)` line-height / font-size is in [0.9, 1.1] (up to 1.2 with a recorded reason) and H2 in [1.0, 1.25]; `letter-spacing` is in [-0.05em, 0] or the direction names the face reason; the fold crops at 1440 and 390 show no touching letters (judgement, not a gate).
- **Evidence:** references-db/research/typography.md section 1b (WorkOS, Cap, Cluely, Tripsy, Raycast, Dockset, Artec CSS; OBS-002-TY-2, OBS-004-TY-2, OBS-007-TY-2, OBS-008-TY-3, OBS-010-TY-2, OBS-014-TY-3, OBS-016-TY-2) · REF-001, 003, 011, 013, 017 stills (leading only; WEAK) · A6 candidate 2
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-003

### TYPO-005 · Author the H1 line breaks: 2 lines centred, 3 left-aligned, 4 at most at 390 px, 11-25 characters per line
- **Priority:** SHOULD
- **Scope:** archetype:centered-stack and split heroes (not type-as-image)
- **Instruction:** Write H1 copy that breaks naturally into balanced lines. At 1440: at most 2 lines when centred, at most 3 when left-aligned or split. At 390 px (every archetype that has an H1): 3 lines is the target and 4 the hard limit. Longest line 11-25 characters on desktop and 12-20 at 390; shorter line at least 0.6 of the longer. Cap the block with `max-width` in `ch` (or px) and `text-wrap: balance`, and put the semantic break where the meaning breaks (claim / payoff). One authored break is acceptable (WorkOS `<br/>`, Dockset `<br />`, Artec `<br>`, Cap block spans all do it) but it must be neutralised or tested at 390 px so it cannot force a bad wrap; do not stack several.
- **When to apply:** Hero H1 copy and layout.
- **Why:** 14 of 18 H1s are two lines, 16 of 18 have a longest line of 25 characters or fewer (median 16.5), and 15 of 18 occupy 22-38 % of the width. Short lines read as one fixation and leave room for the visual. The 390 numbers are baseline, not observed: no rendered mobile capture exists. This rule is the single owner of H1 line counts (COPY-001, HERO-002, HERO-018 point here). Where lines differ, the break is semantic (REF-011 "Your apps, / run by agents.").
- **Implementation:** `h1 { max-width: 14ch; margin-inline: auto; text-wrap: balance; }` (`ch` scales with size; `text-wrap` is a progressive enhancement).
- **Constraints:** Light serif/regular pages can run 31-38 characters (REF-004, REF-009); single-line H1 only when type-led (REF-015, 018). Left-aligned 3-line stacks are allowed with 13-char lines (REF-001); a type-led H1 is governed by TYPO-019.
- **Anti-pattern:** A 70-character H1 on 4-5 lines; a one-word orphan on line 2; an unchecked manual `<br>` that breaks badly at 390 px.
- **Validation:** DOM at 1440 and 390: lines = `Math.round(h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight))` (also `h1[].lines` from `review/qa-snippets.js` via `--eval`); centred at most 2 and left/split at most 3 at 1440; at 390 at most 3 (target) and never above 4; longest line in characters via `Range.getClientRects()` grouping 11-25 (1440) and 12-20 (390); shorter line at least 0.6 of the longer. NOT VERIFIED if the 390 run did not happen.
- **Evidence:** REF-001…018 · own measure OBS-002-TY-1, OBS-011-TY-1, OBS-013-TY-1, OBS-017-TY-1 · references-db/research/typography.md section 5 (authored breaks on 4 of 7 source sites) · A6 (headline measure 30-55 % in concepts)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-003, TYPO-018 · related COPY-001, HERO-002, HERO-018

### TYPO-006 · Fix a heading scale: H1:H2 about 1.25-2.0, one H2 size repeated
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Define H1, one H2 size reused for every section heading, one card-title size (20-24 px) and one body size; keep H1:H2 between about 1.25 and 2.0 (source median 1.38, stills median 1.5). A ratio near 1.1 (Cap 60:54) needs another hierarchy device (weight, space, a serif sub). Do not generate a modular scale with many close steps.
- **When to apply:** Defining design tokens; reviewing section headings.
- **Why:** The stills show no modular scale: 6-13 distinct sizes per page (median 9.5) with successive ratios clustering around 1.24 and many near-duplicates (82/88, 50/52) that are noise. What holds is the structure and the repeated H2 (REF-002 52 px at lg per source, REF-011, REF-018 same). Source H1:H2 ratios: Cap 1.11, WorkOS 1.26, Tripsy 1.26, Artec 1.38, Cluely 1.43, Dockset 1.74, Raycast 2.0. Hierarchy is weakest when the ratio collapses and nothing else separates the levels (REF-019 1.18); the earlier "REF-014 1.0" is not supported by source (54:43).
- **Implementation:** Tokens `--fs-h1`, `--fs-h2: clamp(1.875rem, 1.49rem + 1.57vw, 3.375rem)`, `--fs-h3: 1.25-1.5rem`, `--fs-body: 1rem-1.0625rem`, `--fs-label: .75-.8125rem`.
- **Constraints:** Pages whose chapters intentionally shrink headings for technical audiences (REF-010: H2 20-33 px two-tone) use a ratio of 2-3 and need the dark/mono context. A deliberately larger final CTA headline is allowed (REF-004 80 px).
- **Anti-pattern:** Every heading 54 px including the H1 (REF-014); five H2 sizes across five sections.
- **Validation:** DOM at 1440x900: H1:H2 computed size ratio in [1.2, 2.0] (or a documented exception naming the other hierarchy device); distinct heading font-sizes over all sections at most 3.
- **Evidence:** references-db/research/typography.md section 1b (7 source ratios) · REF-002 (OBS-002-032) · REF-007 (OBS-007-016) · REF-011 (OBS-011-012/018) · REF-014 (OBS-014-034, partly contradicted by source) · REF-019 (OBS-019-014) · references-db/research/typography.md section 4.2
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-003

### TYPO-007 · Hero sub-paragraph: 18-24 px, 2-3 lines, about 45-70 characters per line
- **Priority:** SHOULD
- **Scope:** archetype:centered-stack (hero)
- **Instruction:** Set the first paragraph under the H1 at 18-24 px (source 18-23, median 19-20), colour at least 4.5:1, max-width about 400-660 px so it breaks into 2-3 lines of roughly 45-70 characters, centred when centred hero.
- **When to apply:** Hero sub-copy.
- **Why:** Measured on 11 pages: 2 lines in 8 of 11, chars/line median 57 (range 49-71), width 440-645 px; one outlier at 773 px / 93 characters/line only because inline chips inflate the line (REF-018). The paragraph stays a caption to the headline, not a text block.
- **Implementation:** `.hero p { font-size: clamp(1.0625rem, 1.015rem + .2vw, 1.25rem); max-width: 30em; margin-inline: auto; line-height: 1.4; }`
- **Constraints:** One-line subs are fine for short copy (REF-012 31 chars, REF-015 48 chars at 26 px). No sub at all if the H1 + CTA does the job (concepts 019/030).
- **Anti-pattern:** A 5-line, 90-character-per-line hero paragraph in grey; or a sub in light grey under 4.5:1.
- **Validation:** DOM at 1440x900: the hero paragraph has at most 3 lines and 45-75 characters per line (`Range.getClientRects()` grouping); its colour passes A11Y-002 (4.5:1). NOT VERIFIED if the DOM check did not run.
- **Evidence:** OBS-TY-sub (REF-002, 003, 004, 008, 011, 013, 014, 016, 017, 018, 023) · source max-widths WorkOS 25.3em, Cap 660 px, Artec 610 px, Cluely 560 px, Dockset 400-460 px (references-db/research/typography.md 4.8) · references-db/research/typography.md section 4.8
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-003

### TYPO-008 · Body copy: 16-18 px, line-height 1.4-1.5, 55-75 characters per line, sub-lines at most 640 px, centre only 3 lines or fewer
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Body paragraphs in feature sections are 16-18 px (15 px is allowed for secondary desktop text; never below 16 at 390 px, A11Y-009), line-height 1.4-1.5, left-aligned, in a column of 55-75 characters (about 540-600 px at 16 px; prose at most 760 px / 75 ch) or the card width. Section sub-lines under an H2 are at most 640 px and headlines at most 2 lines; media may be wider than the text. Centre-align only copy of three lines or fewer. Secondary text is a mid grey that passes A11Y-002.
- **When to apply:** Feature sections, cards, FAQ, footers.
- **Why:** Corpus body median 17 px (15-24), line-height 1.4-1.5 (REF-002 1.5, REF-016 24/16, REF-017 1.45); text columns of 340-600 px beside visuals (REF-016 348, REF-017 540, REF-009 600). A narrow measure reads fast and makes the media look larger by contrast: REF-009 runs a 600 px text column on 1920 and widens visuals around it, REF-005 a 760 px column, Tripsy subs are 590 px, CentryAI 614 px (OBS-024-004). Long centred paragraphs break the left edge the eye returns to (general). The size band is observed in the curated sample; the measure is a general recommendation.
- **Implementation:** `p { font-size: 1rem; line-height: 1.5; max-width: 62ch; }`; section sub-line `max-width: 38rem`; display lines `max-inline-size: 18ch` to `24ch` with `text-wrap: balance`.
- **Constraints:** Consumer pages may run 24 px at weight 600 for all supporting copy (REF-013) because the page is nearly copy-free; then use a 30-45 ch measure. Intentionally one-column pages (narrative, founder letter) apply the measure to everything; do not apply it to tables or UI previews.
- **Anti-pattern:** 13 px grey body at 3.0:1; paragraphs set at full container width (1100 px) under a centred headline.
- **Validation:** DOM at 1440x900: body `font-size` 16-18 px (15 px for secondary desktop text); paragraph `max-width` at most 760 px (about 75 characters); section sub-lines under H2 at most 640 px; line-height / size in [1.35, 1.6]; body and secondary text pass A11Y-002 (no `contrast[]` fail).
- **Evidence:** REF-002, 009, 010, 013, 015, 016, 017 · REF-005 · REF-014 · REF-024 (OBS-024-004) · A6 section 1 · OBS-TY-contrast (REF-015 #777 on #f9f9f9 = 4.25 fails) · general (WCAG 1.4.3) · also (retired LAYOUT-002): REF-009
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-006 · related A11Y-009

### TYPO-009 · Use a tone split for claim and payoff, with a 3:1 floor on the quiet line
- **Priority:** CONSIDER
- **Scope:** context: restrained, text-led or dark technical pages
- **Instruction:** Split a heading into claim and payoff by tone (near-black then slate, or white then grey), not by a new typeface, and apply the same unit to every section heading. The quiet line meets A11Y-002 (3:1 when its computed size is 24 px or more, or 18.66 px at weight 700+; 4.5:1 below that) and is exempt from COLOR-007's 4.5:1 H1 target; the claim line and every other H1 line meet A11Y-002.
- **When to apply:** Two-clause headlines; pages with a neutral palette where colour is spent elsewhere.
- **Why:** It separates the claim from the payoff and lets the second clause recede, with no extra colour budget. 11 of 18 pages use some tone or colour split (curated sample). REF-011 uses #000 + a quiet line measured at about #8f939a, 3.1:1 on white (reviewer 2.95:1): at or below the floor, so a warning, not a model; REF-010 white + #6c6d6f (3.85:1 on #08090b at 20 px/500, below the floor for its size); REF-013 grey over black in the dark chapter (#8f8f94 on black 6.52:1). Contrast numbers are JPEG-sampled for REF-011 (about +-0.3).
- **Implementation:** `<h2>Claim, <span class="quiet">payoff.</span></h2>`, `.quiet { color: #767676; }` is 4.54:1 on white and passes at any size; a lighter grey is allowed only at >= 24 px and >= 3:1 (check against the real background).
- **Constraints:** Not for text under 24 px unless the grey is >= 4.5:1 (REF-010's 20 px follow-up at 3.85:1 fails). One device per page: do not stack with gradient text and an accent colour phrase.
- **Anti-pattern:** Quiet line #aaa on white at 28 px (2.3:1); alternating colours inside one clause.
- **Validation:** The `.quiet` span appears in `contrast[]` (desktop run) with `mode: sample` or `solid`: `worst` is at least `need` (3.0 if `size` is 24 or more, else 4.5); the unit appears in at least 3 headings; the claim line passes A11Y-002. NOT VERIFIED if the span is not sampled and not computed with the QA-006 snippet.
- **Evidence:** REF-011 (OBS-011-003, OBS-011-TY-1) · REF-010 (OBS-010-010, OBS-010-TY-1, source `.byiPLG_titleContainer`) · REF-013 (OBS-013-020) · A1 candidate principle 3
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-006, A11Y-002 · related COLOR-007 · conflicts-with TYPO-024 (resolution: one tone device per page; do not combine in one line)

### TYPO-010 · If you use a serif or italic accent, carry it through the page as a system
- **Priority:** SHOULD
- **Scope:** archetype:B (sans + serif voice); 6 of 18 pages show a visible serif
- **Instruction:** Pick one serif role and repeat it: either the whole headline voice (H1 + all H2, sentence case, full stops, tight) or one italic second line of the H1 plus section emphasis in the same face; keep the sans for UI, H3, labels and body. Never use the serif once and drop it.
- **When to apply:** Any page that adds a serif to warm up a sans-led layout.
- **Why:** REF-016 uses a serif for every H1/H2 and gets a coherent voice; REF-004 carries the italic accent, serif sub-copy and testimonials; REF-008 uses the serif on the H1 only and later headings revert to gradient grotesque (OBS-008-037, A2 principle 9). A serif carries temperature without spending colour.
- **Implementation:** `h1,h2 { font-family: var(--font-serif); font-weight: 400; letter-spacing: -0.02em; } h3,p,button { font-family: var(--font-sans); }`; italic accent via `<em>` styled `font-style: italic`.
- **Constraints:** Do not mimic Fraunces "soft/wonky" display (the baseline signature). Italic accent on a single highlighted word with decoration (squiggle underline) is the baseline cliché; the corpus italic is a whole line.
- **Anti-pattern:** Serif H1, sans everything else; italic word + hand-drawn underline in every section.
- **Validation:** Serif is present in >= 3 distinct elements on the page (e.g. H1, H2s, one sub/quote) or absent; at most one italic treatment style.
- **Evidence:** REF-004 (OBS-004-008, -038) · REF-016 (OBS-016-035) · REF-008 (OBS-008-037) · REF-017 (OBS-017-031) · REF-009 (OBS-009-021) · RED R8
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-001, TYPO-002

### TYPO-011 · Mono labels: 12-14 px, +0.06 to +0.1 em tracking, for meta only
- **Priority:** SHOULD
- **Scope:** archetype:C (dev tools, technical or craft tone); 3 of 18 pages strong (010, 015, 018), 3 partial
- **Instruction:** If the product has code, shortcuts, counts or technical meta, set eyebrows, counts, timestamps, file names and footer column labels in a mono face at 12-14 px with +0.06 to +0.1 em tracking, in a mid grey; never set marketing sentences or body in mono (except a developer section that is declared as its own language).
- **When to apply:** Tool/dev/AI-agent pages; pages that need a third texture.
- **Why:** REF-015 eyebrows measure 8.9 px pitch at ~13 px (about +0.08 em); REF-010 "AI AGENT" about +0.1 em; both tiny, so the mono texture is nearly free in space and signals a builder product. REF-010 reserves 14 px mono body for its developer block, a second visual language for a second audience (OBS-010-029).
- **Implementation:** `.label { font: 400 .8125rem/1.2 var(--font-mono); letter-spacing: .08em; color: #6b6b6b; }`
- **Constraints:** Case is voice: lowercase/sentence (015, 018) or uppercase (010); decide once. Consumer wellness or finance pages without code have no reason for mono.
- **Anti-pattern:** Uppercase tracked mono on every section of a page with no technical content; body paragraphs in mono.
- **Validation:** DOM at 1440x900: mono is used only in label/meta/code elements (no `p` in marketing copy has a mono computed font-family); labels 12-14 px; label contrast >= 4.5:1 (REF-015's #757575 on #f9f9f9 is 4.38: raise to #6b6b6b).
- **Evidence:** REF-015 (OBS-015-013, -033, OBS-015-TY-1) · REF-010 (OBS-010-019, -029, OBS-010-TY-1) · REF-018 (OBS-018-036)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-002 · related TYPO-012

### TYPO-012 · Do not run one eyebrow + serif H2 + body anatomy through every section
- **Priority:** AVOID
- **Scope:** universal
- **Instruction:** An eyebrow must carry information (a category, a step number, a state, a mono signature) and appear where it does; vary the heading unit across sections (centred statement, left split, two-tone, stat) instead of repeating one stack.
- **When to apply:** Reviewing section templates; the unguided default.
- **Why:** The baseline repeated tracked small-caps eyebrow, serif H2, body, block in every section of both builds (RED R3), making them read as one template. In the corpus an eyebrow system exists only as a deliberate mono signature (REF-015, 8 repeats) or appears in a single chapter (REF-010, "the only section with an eyebrow"); REF-016 uses a lone eyebrow with no H2 to start a section quietly (OBS-016-025).
- **Implementation:** Limit eyebrows to <= half the sections unless TYPO-011 applies; rotate at least 3 heading units.
- **Constraints:** A consistent eyebrow system is valid when mono and part of the brand voice (REF-015) and the H2 sizes and panels still vary.
- **Anti-pattern:** Tracked uppercase 12 px label above every H2 with identical spacing; numbered 01/02/03 labels on every card grid.
- **Validation:** DOM at 1440x900: for each `section`, the first small-text element above its H2 (font-size 14 px or less and uppercase or letter-spacing .06em or more) is an eyebrow; list `section index | eyebrow? | H2 form`; fail if more than 70 % of sections have an eyebrow and the font is not mono (TYPO-011), or if fewer than 3 heading-unit forms occur.
- **Evidence:** RED R3, R4 · REF-015 (OBS-015-033) · REF-010 (OBS-010-019) · REF-016 (OBS-016-025)
- **Confidence:** STRONG INFERENCE
- **Relations:** related TYPO-011, COMP-003, ANTI-004

### TYPO-013 · Stats: 48-90 px numerals in a light or regular weight, units and affixes quieter, never larger than the H1
- **Priority:** SHOULD
- **Scope:** context:sections with big numbers (stats, pricing)
- **Instruction:** Set stat numerals at 48-90 px at 1920 (light or regular weight for a calm premium tone; bold only on dark proof strips), render the unit or affix (`ms`, `+`, `$`, `%`) smaller or greyer than the digits, label each stat in 18-36 px beside or below it, and use `font-variant-numeric: tabular-nums` in columns. A stat must not out-size the page headline.
- **When to apply:** Stat rows, metrics-proof sections, pricing.
- **Why:** REF-008: "12+", "300ms", "95%" light at about 48 px beside 36 px labels (1.35x), unit smaller. REF-025 greys the "$" and "+" so the digit leads (OBS-025-006). REF-006 uses ~80 px bold white on black. REF-033 puts numerals at cap 47 over a headline at cap 41, so the page shouts the demo number instead of the claim.
- **Implementation:** `.stat { font: 300 clamp(2.5rem, 2.12rem + 1.57vw, 4rem)/1 var(--font-sans); font-variant-numeric: tabular-nums; } .stat small { font-size: .5em; color: #777; }`
- **Constraints:** Ghost numerals at 250-300 px hairline (REF-026) are decorative step markers (CONSIDER), not data. Tabular figures are not observable in stills.
- **Anti-pattern:** Different numeral sizes across a row; numerals above 100 px in a data row; invented round numbers as the only proof (A6).
- **Validation:** DOM at 1440x900: numeral font-size < H1 font-size; all numerals in a row share one size; computed `font-variant-numeric` includes tabular-nums on price/stat columns.
- **Evidence:** REF-008 (OBS-008-025, OBS-008-TY-1) · REF-006 (OBS-006-025) · REF-025 (OBS-025-006) · REF-026 (OBS-026-003) · REF-033 (OBS-033-003) · REF-004, 018 pricing numerals 44-56 px
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-006

### TYPO-014 · Nav and button type: 13-15 px nav, 14-17 px labels at weight 500-600, uppercase only when tracked
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Nav links 13-15 px weight 400-500 in sentence case; button labels 14-16 px weight 500-600 in sentence case (source: WorkOS 14 px/500, Cap 16 px/500). Button height and hit area follow HERO-019 and A11Y-007. Use uppercase labels only for a brand voice (tags, 15 px nav-pill labels) with +0.04 to +0.08 em tracking at 13 px or more.
- **When to apply:** Nav, hero CTAs, pill tags.
- **Why:** Own measures: nav label ascender-baseline about 10 px on REF-002 (about 14 px), 12 px band on REF-011; uppercase appears in REF-001 (LET'S TALK 15 px), REF-003, REF-007 tag pills, and 13 px tracked eyebrows in REF-017 and REF-008, never as the default. Label sizes inside buttons are inferred from button height, not measured (nav bands from three nav measures, `baseline`).
- **Implementation:** `.btn { font: 500 1rem/1 var(--font-sans); padding-inline: 1.25rem; } nav a { font-size: .875rem; }` (height from HERO-019).
- **Constraints:** App Store badges and OS lockups are brand assets with their own type.
- **Anti-pattern:** 11 px nav; all-caps 16 px bold CTAs with no tracking; button text smaller than nav text.
- **Validation:** DOM at 1440x900: computed nav link font-size 13-15 px; button label 14-17 px; if `text-transform: uppercase`, `letter-spacing` at least 0.04em and size at least 13 px.
- **Evidence:** REF-002, 004, 011 (OBS-TY-nav) · REF-001 (OBS-001-002) · REF-003 (OBS-003-025) · REF-007 (OBS-007-018) · REF-017 (OBS-017-023) · REF-008 (OBS-008-023)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on A11Y-007, HERO-019

### TYPO-015 · Pick one heading casing and punctuation convention and apply it everywhere (sentence case with full stops is one option, not the default)
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Choose one convention from the set the sample uses and apply it to H1, every H2 and CTA microcopy: (a) sentence case with full stops (11 of 18 H1s, 6 of 7 source sites; declarative, calm), (b) sentence or Title Case with no terminal stop (Cluely "#1 Undetectable AI for Meetings", 012, 013, 015; direct, enterprise or product-claim voices), (c) lowercase (005, 006, 018; playful or retro). No option is the premium default: pick by brand voice and audience, and test the headline without its period. Do not mix conventions or use "!" unless the voice is exclamatory.
- **When to apply:** Copy and tokens for headings.
- **Why:** Counts in the curated sample: sentence case 11, lowercase 3 (005, 006, 018), Title/mixed 4 (008, 012, 013, 015); 11 end with a full stop. The sample is English SaaS/app pages chosen for looking premium, and the full stop is a current house trend there (REF-002 ends every heading with a period, REF-016 uses full stops as rhythm); it shows what these pages do, not that a period creates authority. What reads accidental is mixing (REF-014 is a sentence/title mix).
- **Implementation:** A single `text-transform` decision in the heading tokens; copy checked against it. Never rely on `text-transform: lowercase` to fix inconsistent source copy.
- **Constraints:** Brand names and acronyms keep their case; other languages and punctuation rules (French, German nouns) override the English sample. Which convention to pick is contextual (brand voice, audience); using one consistently is not.
- **Anti-pattern:** "Title Case Hero, sentence section, lowercase footer"; exclamation marks in a premium tone.
- **Validation:** DOM: extract all H1-H3 strings; more than 90 % follow one case rule and one terminal-punctuation rule.
- **Evidence:** REF-001…018 counts · OBS-002-032 · OBS-016-035 · OBS-018-004
- **Confidence:** STRONG INFERENCE
- **Relations:** related COPY-012, COPY-009

### TYPO-016 · Match display weight to the face and role: 400-600 is the verified band, 700+ only with evidence
- **Priority:** CONSIDER
- **Scope:** context: display weight tokens, chosen per face (sans, serif, system stack); body copy below 40 px keeps weight >= 400
- **Instruction:** Choose the H1 weight from the face and the page, not from an archetype: source-verified H1 weights are 400 (Cap, Instrument Sans with a serif second voice), 500 (WorkOS, Cluely and Dockset serifs, Artec at desktop) and 600 (Raycast Inter, Tripsy system stack, Artec below 1100 px); nothing in the 7 source sites is 700 or above. Start at 500 for a neo-grotesque, use 600 on a dense or dark page, 400 for a text serif or a very large size or a page with a second voice. Weights of 700-800 in the stills are WEAK estimates that over-read by up to 200 on the pages that could be checked. Do not use weights below 400 for text under 40 px.
- **When to apply:** Weight tokens; light display designs.
- **Why:** The stills tallied 10 of 18 H1s at 600 or more; on the 7 pages that could be read from CSS the highest is 600 and the stills over-read WorkOS (est 600-700, CSS 500), Tripsy (700, CSS 600), Cluely (400, CSS 500). A "heavy, tight" look is one choice in a sample that also holds 400 and 500 pages; recommending 600-700 by default would push every build toward one look. Thin white weights (300-400) on a sky fail contrast (REF-027, 029, 031 concepts: 1.5-3.7:1).
- **Implementation:** `h1 { font-weight: 500; }` as a token per face; a variable font axis for fine steps (e.g. 520); record the weight in the plan with the face.
- **Constraints:** A light dark-ink display (REF-029 style) works only over a clean field with >= 4.5:1. Weight and tracking move together (TYPO-004): re-tune tracking after a weight change.
- **Anti-pattern:** A weight-300 14 px paragraph; a 400 weight H1 at 48 px in a sans with no other voice.
- **Validation:** DOM: the computed H1 weight is a declared token and its file is loaded (TYPO-020, `fontsLoaded`); a weight of 700 or more has a cited reference in the plan; text of 40 px or less has weight 400 or more.
- **Evidence:** references-db/research/typography.md section 1b (7 source weights) · REF-001…018 still weight estimates (WEAK) · REF-027, 029, 031 (A6)
- **Confidence:** STRONG INFERENCE
- **Relations:** related TYPO-004, TYPO-020, A11Y-002

### TYPO-018 · Make display type responsive with rem-bounded clamp() or steps, and keep the mobile longest line at 12-20 characters
- **Priority:** SHOULD
- **Scope:** universal as a principle (a floor and a ceiling for display type); the numbers are context: values from 7 source sites, not a standard
- **Instruction:** Size H1, H2 and hero sub with `clamp(FLOOR, SLOPE, CEIL)` in rem bounds, or with stepped sizes at breakpoints (Raycast 420/720, Artec 768/1100, Cluely 1024). CEIL comes from TYPO-003 by archetype; SLOPE = CEIL_px / (cap-viewport / 100) vw, with the cap reached at 1100-1400 px (Cap: 60 px at 1364 px is 4.4vw). FLOOR is the 390 px size, chosen so the longest word fits on one line in the 350 px content width and the longest H1 line is 12-20 characters; source mobile H1 is 34-56 px (median 40.6, 0.55-0.70 of desktop). Bound the measure on mobile (`max-width` in ch or px: Cap 15ch, Cluely 360 px). H2 is 30-34 px and the hero sub 16-18 px at 390 (source subs of 14 px sit below the 16 px floor of A11Y-009 and are not copied). Keep rem in the bounds so zoom works. WorkOS's height-coupled `--design-px` is an option for heroes that must fit short viewports.
- **When to apply:** Every heading token; before the QA capture at 390.
- **Why:** Declared CSS on 7 sites (references-db/research/typography.md sections 1b and 6) shows both mechanisms and a consistent mobile-to-desktop ratio of 0.55-0.70. The first draft's "only observed responsive fact" (WorkOS H1 scaling with viewport width, 0.967 = 1853/1920) is retracted: the source shows `--design-px` driven by viewport height (990/1024 = 0.967) and inert above 1333 px width. Rendered captures at 390 px do not exist, so declared values are VERIFIED but their on-screen result is not checked. The vw slope is a recommendation, not a corpus finding. The earlier 'REF-022 vs REF-002 fluid H1' and 'REF-025 vs REF-024 proportional scaling' readings are withdrawn: the first is height-driven (`--design-px`), the second a zoomed crop (OBS-025-LA-1).
- **Implementation:**
```css
/* Cap, verbatim: clamp(34px,4.4vw,60px). Others derived: vw = max / (cap-width/100) */
--fs-h1:  clamp(2.125rem, 4.4vw, 3.75rem);              /* 34 -> 60 px, Cap (VERIFIED) */
--fs-h2:  clamp(2.125rem, 4.6vw, 3.375rem);             /* 34 -> 54 px, Cap (VERIFIED) */
--fs-sub: clamp(1.0313rem, .9rem + .3vw, 1.1875rem);   /* 16.5 -> 19 px, Cap steps at 640 px (derived) */
--fs-num: clamp(2.5rem,   2.12rem + 1.57vw, 4rem);      /* 40 -> 64 px, WEAK, no source */
```
- **Constraints:** Stepped and fluid are both valid; vw-only sizes (without rem bounds) fail zoom, so keep rem in the min/max. Widen to a 3-line H1 only if the copy is longer. Keep containers max-width bound; WorkOS and Cap do, but Raycast and Cluely step the container and type together. The type-led case (131 px+) has no source site (WEAK).
- **Anti-pattern:** `font-size: 5vw` with no clamp, or vw-only type that falls below 28 px; 82 px H1 at 390 px (about 5 characters per line); hard-coded desktop sizes with a breakpoint that only shrinks the container.
- **Validation:** Mobile run (`python scripts/capture.py <url> out --viewports desktop,mobile`): the H1 entry in `contrast[]` has `size` 32-60 px (type-led 40-80 with a reason); H1 lines per TYPO-005; `horizontalOverflow` false; at 1440 the H1 `size` equals the desktop target of TYPO-003; grep: no `font-size` in bare `vw`. NOT VERIFIED if the mobile run did not happen.
- **Evidence:** references-db/research/typography.md section 1b/6 (CSS of WorkOS `clamp(28px,9.2vw,44px)` and `--design-px`, Cap `clamp(34px,4.4vw,60px)`, Cluely 56/80, Raycast 36/48/64, Artec `clamp(38px,10.4vw,44px)`/60/72, Dockset `clamp(54px,6.3vw,80px)`) · OBS-022-TY-1 / OBS-022-TY-2 (retracted reading) · general · also (retired RESP-002): OBS-025-LA-1 · also (retired HERO-004): OBS-022-HE-1
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-003, TYPO-005 · related HERO-018, RESP-006 · supports A11Y-009

### TYPO-019 · Type as image: one short statement at 130-330 px, set at 0.8-1.0 leading with a calm surround
- **Priority:** CONSIDER
- **Scope:** archetype:oversized-type-as-image, 3d-focal-object with a wordmark band
- **Instruction:** When the typography is the hero or the sign-off, use a statement of 1-3 words (or the product name) at 130-330 px (about 8 words at 100-190 px, TYPO-003), line-height 0.8-1.0, lowercase or sentence case, one colour, and let nothing else compete at that size. Scale it with the TYPO-018 method or crop it deliberately; set the mobile floor at 48-72 px (about 0.4-0.55 of desktop; WEAK, no type-led site was source-checked).
- **When to apply:** Playful/retro or brand-led pages; footer wordmark finales.
- **Why:** REF-005 "conversation design" at ~190 px, lh 0.83; REF-006 footer wordmark ~330 px; REF-015 "Engineered for Creativity" 131 px on one line (1252 px wide); REF-018 pixel-built "free" 316 px. In each the page's main promise is the largest visual (A1 candidate 15). Without calm surround it fails: REF-005's tone-on-tone titles are 1.41:1 and the cloud covers letters.
- **Implementation:** `h1.xl { font-size: clamp(3.25rem, 1.99rem + 5.16vw, 8.19rem); line-height: .9; letter-spacing: -0.04em; }`
- **Constraints:** Not for sentences of 6+ words; contrast per A11Y-002 (large text 3:1).
- **Anti-pattern:** A 150 px H1 that wraps to 4 lines on mobile; type decorated with clouds that obscure letters.
- **Validation:** DOM at 1440x900: the H1 has at most 3 words or 1 line; the H1 `contrast[]` entry has no fail; mobile run: `horizontalOverflow` false and no clipped letters in the 390 crop.
- **Evidence:** REF-005 (OBS-005-003) · REF-006 (OBS-006-038) · REF-015 (OBS-015-004, OBS-015-TY-2) · REF-018 (OBS-018-023, -024) · A1 candidate 15
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-018 · overrides TYPO-003 (type-led archetype only) · related TYPO-005

### TYPO-020 · Load fonts so text paints on time, fallback metrics prevent layout shift, and the rendered font is the one you chose
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Self-host woff2 (via `next/font` or `@font-face`), preload only the one or two files needed above the fold, set `font-display: swap` (or `optional` for non-critical accents), and define a metric-matched fallback with `size-adjust`, `ascent-override`, `descent-override`, `line-gap-override` so the swap does not move text. After each capture verify the rendered font: `fontsFailed` is empty, `computedFamilies.h1` and `.body` resolve to the intended web fonts (not `system-ui`, Arial or Times), and every weight used has a loaded file (no synthesized weight); wait for `document.fonts.ready` before judging. **Exception (system-font build):** when the brief or environment forbids web fonts (offline or single self-contained file, no network, privacy or legal bar on third-party or embedded font files), a declared, tuned system stack passes in place of the web-font steps: no woff2, preload or fallback-metrics block is required, and `computedFamilies` need not start with a web family or avoid `system-ui` when the stack is the deliberate choice. The stack is built per `knowledge/typography.md` section 11 (a voice, per-stack tuning, a named fallback order), and the check becomes: the first family of the declared stack that exists on the test machine is the one that renders (state which family and which OS), the declared fallback order is recorded, and the page is judged on that machine and noted as platform-dependent. The exception needs the forbidding fact written in the direction; "system fonts are faster" alone does not qualify.
- **When to apply:** Every build; always when the H1 uses a web font. System-font builds follow the exception above.
- **Why:** One corpus capture shows a fallback face below the hero (REF-003, cause not verified) and one is UNRESOLVED (REF-014: the live H1 preset specifies a `system-ui` stack, so its system bold may be intended, not a missed load). A missed or late font looks like the first case. WorkOS loads regular and medium and sets the H1 at 500 (source), a clean match of weight to loaded file, while the stills read it as 600-700; a weight that is not loaded becomes a synthesized bold with different widths. Verified facts: `next/font` self-hosts at build time with no browser requests to Google, defaults `display: 'swap'`, `preload: true`, `adjustFontFallback` true for Google fonts (https://nextjs.org/docs/app/api-reference/components/font); `size-adjust` is Baseline widely available, `ascent-override` Limited (MDN: https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/size-adjust and .../ascent-override); font preloads need `crossorigin` (https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rel/preload); `optional` has no swap period (https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-display); preloading plus font-display prevents blank text and shifts (https://web.dev/articles/optimize-webfont-loading).
- **Implementation:**
```html
<link rel="preload" href="/fonts/sans-var.woff2" as="font" type="font/woff2" crossorigin>
```
```css
@font-face { font-family:"Sans"; src:url(/fonts/sans-var.woff2) format("woff2"); font-weight:100 900; font-display:swap; }
@font-face { font-family:"Sans Fallback"; src:local("Arial"); size-adjust:107.4%; ascent-override:90.2%; descent-override:22.5%; line-gap-override:0%; }
```
  The Inter/Arial values are RECALLED (research-review-1 F17), arithmetically consistent but not fetched: the MUST applies to the practice (preload, swap, metric-matched fallback), not to these numbers. Prefer generated values from `next/font` or compute `ascent-override = ascent / (unitsPerEm * size-adjust)`.
- **Constraints:** Preloading every weight defeats the purpose; one variable file per family beats several statics. Capture tools may screenshot before web fonts swap: wait on `document.fonts.ready`.
- **Anti-pattern:** Fonts from a third-party CSS link without preload; preload without `crossorigin` (fetched twice); no fallback metrics (visible reflow of the H1 when the font arrives); trusting `font-family: Geist` in CSS while the file 404s and the browser draws Arial.
- **Validation:** `report.json` (desktop and mobile runs): `fontsFailed` empty; `computedFamilies.h1` and `.body` start with the intended web family; `vitals_lab_unthrottled.cls` at most 0.1; the preload link has `crossorigin` (grep); no synthesized weight: every weight in the CSS has a loaded entry in `fontsLoaded`; `transfer_initial_load.by_type_kb.Font` within the TYPO-021 budget. NOT VERIFIED if the capture did not run. System-font exception: `fontsLoaded` and `by_type_kb.Font` are empty or 0; the rendered family is read from DevTools `CSS.getPlatformFontsForNode` on the H1 and a body paragraph (reports the font actually used), or by a width probe (text width in the candidate plus `monospace` differs from `monospace` alone) per family in the stack; `computedFamilies` only echoes the declared list and proves nothing here. NOT VERIFIED if neither ran or the OS is unrecorded.
- **Evidence:** REF-003 (OBS-003-030) · REF-014 (OBS-014-005; UNRESOLVED, see OBS-014-TY-3) · A2 candidate 13 · web: URLs above · also (retired TYPO-023): OBS-002-TY-1, OBS-002-TY-2
- **Confidence:** VERIFIED
- **Relations:** depends-on TYPO-021 · related QA-003, PERF-001, IMPL-008

### TYPO-021 · Keep font payload small: variable files, Latin subset, at most about 4 files
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Use one variable woff2 per family (wght axis only, add `ital` only if used), subset to the Latin range, and ship at most four font files in total (sans, optional italic, optional serif, optional mono). Prefer one family that covers display and text.
- **When to apply:** Font setup and performance review.
- **Why:** Corpus pages load 1-5 families (median 3, forensics) and `next/font` itself recommends variable fonts and using multiple fonts conservatively because each is an extra download. Inter, Geist, Geist Mono, JetBrains Mono, Newsreader, EB Garamond, Source Serif 4, Hanken Grotesk, Plus Jakarta Sans, Nunito and Google Sans are variable; Instrument Serif, DM Mono, IBM Plex Mono and Fragment Mono are static (Fontsource pages).
- **Implementation:** `Geist({ subsets:['latin'] })`; for a static serif load only `400` and `400 italic`.
- **Constraints:** The numeric budget (4 files, about 150 KB) is a GENERAL RECOMMENDATION, not corpus-derived.
- **Anti-pattern:** Five weights as five files; all subsets; two display families.
- **Validation:** `report.json`: `transfer_initial_load.by_type_kb.Font` at most 150 and `fontsLoaded` lists at most 4 family/weight/style files (a variable file counts once); no duplicates; Latin subset only. The 4-file and 150 KB budget is a general recommendation, not corpus-derived.
- **Evidence:** forensics (loaded families) · nextjs.org docs (variable fonts recommended; conservative multiple fonts) · fontsource.org pages (variable/static status)
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** supports TYPO-020

### TYPO-022 · Ship only fonts whose licence you have verified; use the open equivalents for commercial brand faces
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Use Google Fonts/Fontsource (OFL-1.1) families, Fontshare families only if you can honour its terms, or fonts you hold a licence for. Do not copy a reference's commercial face (Untitled Sans, Graphik, ABC Diatype, Die Grotesk, KMR Waldenburg, Gilroy, Perfectly Nineties, Calendly Sans, Wulkan Text): replace by the closest open face from the table (Inter, Geist, Instrument Sans, Hanken Grotesk, Plus Jakarta Sans for sans; Newsreader, Instrument Serif, EB Garamond, Source Serif 4 for serif; Geist Mono, JetBrains Mono, IBM Plex Mono for mono). Keep the OFL text with the files.
- **When to apply:** Font selection and repo hygiene.
- **Why:** OFL permits commercial use and webfont self-hosting if the full package ships with its notices, and a format change counts as modification (Reserved Font Names then cannot be used) except pure WOFF/WOFF2 compression (https://openfontlicense.org/ofl-faq/ items 1.4, 1.8, 2.2.1). Google Fonts are mostly OFL, some Apache 2, Ubuntu fonts UFL (https://github.com/google/fonts). Fontshare fonts are "100% free for personal and commercial use" but not open source and covered by an ITF EULA (https://www.indiantypefoundry.com/news/introducing-fontshare); a secondary summary reports no modification and no redistribution (https://licenseorg.com/guide/fonts/fontshare), so do not commit Fontshare files to a public repo. The official ITF licence page was not retrievable (JS-rendered): re-read it before relying on this. Commercial status of the brand faces is general knowledge, not verified here; the Fontshare terms rest on a secondary summary (STRONG INFERENCE).
- **Implementation:** `fonts/LICENSE-OFL.txt` beside the woff2 files; note family, version and source URL in a `fonts/README`.
- **Constraints:** Modify or rename an OFL font only per its Reserved Font Name clause. System fonts named in a stack are not shipped: no licence file, list them as "system, not shipped" (TYPO-020 exception). Embedding a system font as base64 is shipping it and needs its licence, which the OS licence does not grant.
- **Anti-pattern:** Pasting a pirated or trial commercial font; renaming an RFN font; committing Fontshare woff2 files to a public repository.
- **Validation:** Every family in the capture's fonts list appears in the project licence table with a licence id and source; no file named after a commercial reference face.
- **Evidence:** web URLs above · live-site:forensics cross-site finding 4 (commercial brand grotesques with free equivalents on the same sites: Inter, Geist, General Sans, Instrument Sans, Open Runde)
- **Confidence:** VERIFIED
- **Relations:** depends-on TYPO-001 · related BRAND-002, IMG-004

### TYPO-024 · Inline component in a headline: replace one word with an object of 0.8-1.0 em height, with an accessible text equivalent
- **Priority:** CONSIDER
- **Scope:** context:the product is the interface or has a mascot/logo (reference-specific technique)
- **Instruction:** Replace a single word in the H1 by an inline object (toggle, mascot, logo disc, chip) whose height is 0.8-1.0 of the cap-to-descender height and whose baseline aligns to the text; supply the word via `aria-label` or visually hidden text, and keep the headline readable without it.
- **When to apply:** Playful or interface-focused heroes with a strong asset.
- **Why:** REF-007 puts a live toggle in "Create content on [toggle] Easy Mode." (the only inline UI component among its batch, OBS-007-005); REF-003 puts the mascot between "You talk." and "Vovy builds."; REF-018 replaces "cat" with a pixel mascot; REF-019/030 an inline logo disc. It turns the headline into the hero visual.
- **Implementation:** `<h1>meet <span class="inline" role="img" aria-label="cat"><img src=... style="height:.8em;vertical-align:-.05em"></span> dusk bot</h1>`
- **Constraints:** Only with a brand-owned asset; do not combine with TYPO-009 tone split in the same line.
- **Anti-pattern:** A stock emoji at 1.5 em inside a sentence; an inline object that shifts line height.
- **Validation:** Line-height of the H1 line containing the object equals neighbouring lines (+/-2 px); screen-reader text reads the full sentence.
- **Evidence:** REF-007 (OBS-007-005) · REF-003 (OBS-003-003) · REF-018 (OBS-018-004) · REF-019 (OBS-019-005)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on TYPO-004 · conflicts-with TYPO-009 (resolution: one tone device per page; do not combine in one line)
