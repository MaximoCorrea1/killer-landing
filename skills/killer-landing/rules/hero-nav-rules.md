# Hero and navigation rules (HERO, NAV)

The first screen and the nav: structure choice and alignment, one focal mass, CTA reach and hierarchy, copy-lane clearance, stage peek, mobile re-authoring, CTA geometry (HERO) and nav pattern, CTA mirror, size bands, contrast and mobile form (NAV). Pattern letters (A1 framed screen, A2 device-led, A3 panel/grid/card, B orbit, C mood field, D split with object, E type-as-image, F centred hero-object) are defined in references-db/research/hero.md Section 3. Counts are over 28 independent heroes (18 live full pages + 10 single-viewport designs) unless stated. The corpus is a curated, survivorship-biased sample of premium English software pages with no failed heroes and two unguided baselines: count-based rules (button counts, alignment shares, nav shapes) are SHOULD or lower unless a general principle carries them, and each rule says which. Nothing is verified for a rendered mobile hero (no mobile captures exist; the only mobile evidence is source CSS). Numbers carry their kind (`baseline`, `contextual`, `observed`, `exception`). Evidence paths such as `hero.md Table 3` are under references-db/research/. Validation fields use the fields of scripts/capture.py; the capture set is desktop 1440x900, laptop 1280x720, tablet 834x1194, mobile 390x844.

Retired: HERO-004 → TYPO-003 and TYPO-018 (one H1 size family)
Retired: HERO-009 → COPY-005 (one line of proof or risk by the CTA)
Retired: HERO-010 → ART-002 (signature asset)
Retired: HERO-011 → COMP-004 (breaking the frame is one rule)
Retired: HERO-013 → ART-004 (sky and atmosphere default, gated)
Retired: HERO-016 → INTERACT-004 (interactive stage and tabs)
Retired: HERO-017 → MOTION-011 (pre-reveal and still state of heavy hero media)
Retired: NAV-006 → SURF-004 (glass on a sticky nav is the glass rule)

---

### HERO-001 · Choose the hero structure from the brief, and name the alternative you rejected
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Before layout, pick one structure (A1, A2, A3, B, C, D, E or F) from three inputs: headline length, the strongest visual asset you can really supply, and how much the audience reads before acting. Record the pick and one rejected alternative in the build notes. A centred stack needs a recorded reason.
- **When to apply:** Every new hero or hero redesign.
- **Why:** 24 of 28 corpus heroes are centred and 16 of 28 are stack-over-stage, a genre and era result (wide-UI software, 2024-2026 launch pages), not evidence that it is best. Both unguided baselines chose a split with a rebuilt UI card and were competent but forgettable; the structure has to follow the content. Corpus counts come from a curated sample with no failed heroes (survivorship; references-db/research/hero.md Section 0).
- **Implementation:** Decision table. Headline up to about 7 words and a legible wide UI: A. Copy over 2 short lines, bullets or a definition: D. One owned object or a photograph with direction: D or F. Voice is the product (campaign, agency, editorial): E. Product is a kit of small parts: B. Known audience, brand feeling first: C.
- **Constraints:** A and C are valid defaults only after the table has been read; B and E need assets that the brief must supply (see `killer-visuals`). No structure is forbidden: the rule asks for the recorded choice.
- **Anti-pattern:** Centred eyebrow, headline, sub, two buttons and a screenshot because "that is what SaaS heroes look like"; or a split with a UI card for every brief.
- **Validation:** The notes name the structure, the three inputs and one rejected alternative. If the structure is A, the headline is 7 words or fewer. If two briefs with different audiences produce the same structure, the notes justify it (judgement, not a gate).
- **Evidence:** REF corpus counts (references-db/research/hero.md Section 3, Table 3) · OBS-BM-A-HE-1, OBS-BM-C-HE-1 · RED-baseline R1-R3 · A6 section 4 (trend)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-004, BRAND-006 · related ANTI-001 · overrides any "centre the hero" default in other skills

### HERO-002 · Align the copy to the content, not to symmetry
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Centre the stack only when the headline is 2 balanced lines (25-40 % of the viewport width) and the sub is at most 2 lines. Left-align when the headline needs 3 or more lines, the sub is longer than 2 lines, a list or definition follows, or the visual is an object or photograph with its own direction.
- **When to apply:** When fixing alignment in step HERO-001.
- **Why:** Centred multi-line copy has ragged left and right edges that slow reading; the corpus centred stacks keep headlines at 2 lines (21 of 28) and 480-700 px wide. The 4 non-centred heroes (001, 005, 006, 021) each hang the layout on an object or oversized type that fills more than half the width. Corpus counts come from a curated sample with no failed heroes (survivorship; references-db/research/hero.md Section 0).
- **Implementation:** `.copy{max-width:clamp(480px,32vw,700px);margin-inline:auto;text-align:center}` for centred; `.copy{max-width:min(46ch,100%);text-align:left}` for split. `h1{text-wrap:balance}`.
- **Constraints:** For languages with long words or user-generated headlines, left-align regardless.
- **Anti-pattern:** A centred 4-line headline plus a 4-line centred paragraph (Portal's 4-line sub at 556 px is the corpus's borderline case).
- **Validation:** H1 lines per TYPO-005 (DOM at 1440 and 390); no centred paragraph exceeds 3 lines.
- **Evidence:** Table 1 (lines: 1 line x4, 2 lines x21, 3 lines x3) · REF-009 (OBS-009-HE-1) · REF-006, REF-021 · A1 principle 3 · general (reading measure)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on HERO-001, TYPO-005

### HERO-003 · Give the hero one dominant focal mass
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Make one element visibly the heaviest in the first viewport (the stage, the object, or the headline in an E hero). Everything else is at least one size or tone step quieter. The primary CTA is the highest-contrast small element, not a second focal mass.
- **When to apply:** Every hero.
- **Why:** The corpus heroes that read as expensive have a single dominant non-text visual or a single dominant type mass (A4 principle 2). In baseline A the card (565x605), the text block (540x506) and two equal 49 px buttons carry similar weight, so the eye has no entry point.
- **Implementation:** Decide the ratio on paper: visual-to-text bounding-box ratio about 1.3-3.5 for A, D (observed live median 1.95), or 0.4-0.9 only when the text is the mass (E) or the visual is intentionally airy (B, F).
- **Constraints:** B (orbit) has no single mass by design; the headline is then the focal point.
- **Anti-pattern:** Equal-width two-column split with an equally heavy text block and card; three equal-weight buttons.
- **Validation:** DOM at 1440x900: among the hero's direct visual blocks (stage or object, text stack; nav excluded) the largest `getBoundingClientRect()` area is at least 1.5x the second largest (for E the H1 box is the largest); state the visual-to-text ratio (1.3-3.5 is a sanity band, not a gate: the corpus ratios in references-db/research/hero.md Table 4 are image estimates at +-15 %). The blur test (8-12 px, one region dominant) is a reviewer aid, not the gate.
- **Evidence:** OBS-BM-A-HE-1 · A4 candidate principle 2 · Table 4 (ratio median 1.95, range 0.4-4.8) · REF-006, REF-008, REF-015
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on HERO-001 · supports COMP-001

### HERO-005 · Keep the primary CTA above the fold at the real viewports; in a stack-over-stage hero start the headline high
- **Priority:** MUST
- **Scope:** universal for "primary CTA visible without scrolling" (editorial or experimental pages with no conversion goal are exempt, SECT-009); archetype:A for the numeric bands
- **Instruction:** In any archetype the primary CTA is fully visible without scrolling at each capture viewport (1440x900, 1280x720, 834x1194, 390x844); 1920x1080 and 1366x768 are manual checks. For stack-over-stage (A) heroes the observed baseline is a headline top at 0.11-0.30 of the viewport height and the CTA bottom at or above about 0.62; C, D, E and F set their own bands and may place the headline lower (REF-005 sits at 0.52 on purpose and ends exactly at y 899).
- **When to apply:** Whenever the fold is evaluated.
- **Why:** The CTA-visible requirement is general (an action below the fold costs the first view). The A bands are curated-sample observations: in the 12 stack-over-stage pages the headline top is 114-309 px (median 206, 0.19), the CTA bottom is 435-685 px (median about 490, 0.45) and all 12 CTAs sit above y 900; REF-001 loses its only paragraph at 900 (y 940-1035). The sample has no failed heroes, so these bands describe what survives, not a threshold below which a hero fails.
- **Implementation:** `.hero{padding-top:clamp(88px,13svh,150px)}`; keep the nav out of the flow height (absolute or sticky); cap copy height with the sub at 2 lines.
- **Constraints:** E, C (centred about 0.35-0.45), D and F are exempt from the A numeric bands; editorial pages with no conversion goal are exempt from the gate (SECT-009). The A bands were measured on 1920 px captures. The 940-970 px figure for a 1080p monitor is general knowledge, not measured here.
- **Anti-pattern:** Long eyebrow, 3-line headline, 3-line sub and a 70 px gap pushing the CTA below 70 % of the viewport.
- **Validation:** At each capture viewport (1440x900, 1280x720, 834x1194, 390x844) the primary CTA `getBoundingClientRect().bottom <= innerHeight` (hard gate, all archetypes except pages with no conversion goal). For A only: headline top between 80 px and 0.30 of `innerHeight` and CTA bottom at or below 0.62 are warnings that need a written reason, not failures. NOT VERIFIED if a viewport did not run.
- **Evidence:** Table 4 stack statistics · OBS-001-HE-1 · OBS-013-HE-1 · A2 candidate principle 7
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on TYPO-018, A11Y-007 · related NAV-003, QA-001

### HERO-006 · Peek the stage at the fold by a guaranteed amount
- **Priority:** SHOULD
- **Scope:** archetype:A (stack-over-stage) and context: the stage is legible product UI that carries the proof
- **Instruction:** Start the stage so that about 30-45 % of the viewport height of it is visible at each capture viewport (a design target; the gate is in Validation), and cut it through repeating structure or a device edge, not through its only title. Use a CSS variable for the peek, not a fixed margin. The claim, the CTA and one proof element stay visible at 390x844: the crop never removes them.
- **When to apply:** A hero with a stage that has legible content.
- **Why:** 11 of 18 live pages cut a product visual at 1080. Median visible stage is 494 px at 1080 (46 % of vh) but 314 px at a literal 900 (35 %); three pages drop to a rim only at 900 (004 120 px, 011 113 px, 007 170 px). A cut implies continuation and puts claim and proof in the same glance. The 11-of-18 count is a curated-sample prevalence (no failed heroes), so the guaranteed-peek numbers are a design target, not a corpus threshold.
- **Implementation:** `.copy{min-height:calc(100svh - var(--peek))} :root{--peek:clamp(200px,34svh,420px)}` and a stage with `margin-top:0`; soften the cut with `mask-image:linear-gradient(#000 70%,transparent)` or a mist/gradient overlap where the stage is a photograph (013, 009 do this).
- **Constraints:** Not for B, C, D, E or F (they set their own fold behaviour), and dropped when the stage has no content at the crop. This rule must not be used to force a fold-cropped stage on every page; a brief whose archetype is not A never inherits it. Not source-checked for mobile.
- **Anti-pattern:** A 3-line headline, sub and 2 buttons that push the stage to 0.85 of the viewport; a stage cropped through the headline of its own UI.
- **Validation:** At each capture viewport (1440x900, 1280x720, 834x1194, 390x844): visible stage height is at least max(180 px, 22 % of `innerHeight`) and its first readable element (title, key number or prompt) is above the fold. NOT VERIFIED if a viewport did not run.
- **Evidence:** Table 4, OBS-004-HE-1, OBS-011-HE-1, OBS-018-HE-1 · A2 candidate principle 1 · A5 principle 2 · REF-013 and REF-009 (soft cut)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on HERO-005 · conflicts-with HERO-007 (resolution: HERO-006 when a legible stage exists, HERO-007 when the hero fits one screen)

### HERO-007 · If the hero fits in one screen, add a continuation cue and cap the dead space
- **Priority:** CONSIDER
- **Scope:** archetype:B (static), C, E, F
- **Instruction:** When nothing crosses the fold, either let the next section peek by at least 60 px or add an explicit cue (an arrow button of at least 44 px), and keep any empty band under the last hero element to 12 % of the viewport height or less.
- **When to apply:** B, C, E and F heroes and any hero that ends before the fold.
- **Why:** The closed-rectangle hero reads as finished (reasoning, not tested). Observed dead space: REF-015 leaves 379 px (35 % of the fold) of empty gradient under the CTA, REF-010 126 px, REF-005 180 px; whether it hurts conversion is not measured. REF-016's 44 px arrow was first read as a continuation cue and is withdrawn as evidence: source shows it is `a.hero-skip` (aria-label "Explore the Dock demo"), a skip link past a pinned 260svh scroll stage that exists only in motion mode (OBS-016-HE-1, review 2 G3).
- **Implementation:** `.hero{min-height:min(100svh,1000px)}` plus `.hero .cue{position:absolute;bottom:24px;inline-size:48px;aspect-ratio:1}` or reduce `min-height` to `88svh` so the next section starts inside the fold.
- **Constraints:** Not needed when the stage is cut (HERO-006).
- **Anti-pattern:** A 100svh hero with the CTA at 0.45 and 500 px of blank gradient beneath.
- **Validation:** Capture at 1440x900 and 1280x720: no empty band of field taller than 12 % of `innerHeight` below the last hero element unless a cue or the next-section edge is visible.
- **Evidence:** OBS-015-HE-1, OBS-005-HE-1, OBS-010-HE-1 (dead space) · OBS-016-HE-1 (counter-evidence: the arrow is a skip link) · A5 principle 2
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** related HERO-006, HERO-005

### HERO-008 · One dominant primary action; any second button is visibly lighter
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Show exactly one visually dominant primary CTA in the hero body (the highest-contrast small element, HERO-003). A second action, if present, is a lighter variant (outline, ghost, text link) and never the same fill. Where the first action is typing, use an input with the submit inside it; where it lives in a store, use the store badge.
- **When to apply:** Every hero.
- **Why:** This rests on a general UX principle (one primary action per view; visual hierarchy), not on a corpus count. The corpus is consistent with it (0 of 28 heroes have 3 or more buttons) but cannot confirm it: the set is curated and contains no failed heroes, so the count is survivorship-limited (references-db/research/hero.md Section 0). Corpus sizes, fills and shapes are in HERO-019, nav mirroring in NAV-002.
- **Implementation:** Primary: one filled button; secondary: `border:1px solid` or a text link. Input CTA: `<form>` with a `<label>` and the submit inside the field; store CTA: the platform badge.
- **Constraints:** An OAuth pair (REF-017) counts as one primary action offered in two providers; keep an email fallback link small. A two-sided product (buy or sell) may show two equal actions if the brief says why.
- **Anti-pattern:** Three equal buttons; a primary button below the fold.
- **Validation:** DOM at 1440x900: exactly one hero-body `a,button` has a computed non-transparent background (alpha above 0.5 or a gradient); every other action has none or a different fill; the primary label contrast against its fill is at least 4.5:1 (flat fills, computed from CSS colours).
- **Evidence:** A2 principle 7 · A4 principle 13 · Table 3 (consistent with, not proof of, the principle) · OBS-014-HE-1 · OBS-011-HE-1
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** related HERO-003, HERO-019, COPY-003

### HERO-012 · Keep a clear copy lane: nothing overlaps a text line and atmosphere stays at the edges
- **Priority:** MUST
- **Scope:** context: text over a sky, gradient, photograph, video or mesh, or a hero object, card, cloud or texture near a text line
- **Instruction:** Design the copy lane before the atmosphere: no non-text hero element (card, cloud, object, texture layer) overlaps any H1, sub, nav or CTA text line box; atmosphere and imagery load at the edges with the lane calm; the contrast of every line in the lane passes A11Y-002.
- **When to apply:** Any hero with text over a non-flat field, or with an object, card, cloud or texture near a text line.
- **Why:** Overlap and atmosphere under the text were where the measured heroes failed. Measured medians of light text: Gabrun 1.75, Monopol 2.43, Cluely H1 2.5-3.05 and sub 2.1, Windows XP 2.97, flowpay 3.33, Paywize 3.75, Portal 3.95, Artec 4.3 (sub 3.4), Capsule line 3 at 3.2 (worst 1.35): 9 of 11 fall below 4.5 and 4 below 3 at the median. The median understates failures (the gate, A11Y-002, is the worst decile of the same pixels), and the sub measures lower than its own H1 in all 6 measured pairs. Dark-ink heroes reach 12.9-18.9:1. Curated sample; concept pages are WEAK.
- **Implementation:** Place the atmosphere (sky, cloud, texture, object) at the edges and keep the lane calm; fix order for a failing lane is A11Y-002's. White text on a flat or gradient lane: contrast = 1.05 / (L_bg + 0.05), so L_bg at most 0.30 for 3:1 and at most 0.183 for 4.5:1 (about #767676 grey; for blues at hue 215 and saturation 0.8, HSL lightness at most about 0.52, e.g. #2173e6 = 4.51). Scrim example: `.hero::after{background:radial-gradient(60% 45% at 50% 42%,rgb(10 31 77/.4),transparent)}` (navy at 40 % takes #5aaaed from 2.5 to 5.0:1); #b4d7f5 needs dark ink (ink #0b1b33 = 11.5:1), not a scrim.
- **Constraints:** A decorative, non-informational word is exempt from the overlap test only if it is not the headline. Text-shadow and glow never count towards contrast (A11Y-002).
- **Anti-pattern:** Card stacks rising into line 3 of the headline; a cloud covering a letter; a white 80 px headline on #5aaaed (2.5:1); a white sub-headline on the lightest part of the sky.
- **Validation:** DOM at 1440x900 and 390x844: no non-text hero element's `getBoundingClientRect()` intersects any text line box (script-checkable); A11Y-002 passes for the lane (no `contrast[]` fail). NOT VERIFIED if the DOM check did not run.
- **Evidence:** OBS-007-HE-1, OBS-008-HE-1, OBS-009-HE-1, OBS-019-HE-1, OBS-027-HE-1, OBS-028-HE-1, OBS-029-HE-1, OBS-031-HE-1, OBS-033-HE-1 · OBS-019-004, OBS-027-005, OBS-028-013, OBS-033-003 · REF-021, 022, 023, 024 (ink) · A6 candidate principle 1 · references-db/research/hero.md Section 8
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on A11Y-002, COLOR-007 · related NAV-004, ART-004, HERO-003

### HERO-014 · Inset the hero as a rounded panel only when the field is a slab
- **Priority:** CONSIDER
- **Scope:** context:hero field is a colour, gradient or image slab on a neutral page
- **Instruction:** Use an inset rounded hero panel when the hero field is a distinct slab: inset 16-24 px from the viewport edges (8-32 px is observed), radius 24-40 px, `overflow: clip`, so its lower edge is a deliberate, hard designed shape rather than a straight bleed. Keep the page colour visible on all four sides and put the nav above or over the panel top. Otherwise use a full-bleed field.
- **When to apply:** Fields with sky, gradient, colour or photograph.
- **Why:** 8 of 28 heroes are inset (004 at 32 px, 013 at 8 px, 017 at 24 px, 019, 021, 028, 031, 032); it frames the atmosphere, keeps the page's rhythm and lets the panel end with a real edge. REF-004's panel is 1520 px tall (1.41 viewports) with the stage in its second half. Corpus counts come from a curated sample with no failed heroes (survivorship; references-db/research/hero.md Section 0).
- **Implementation:** `.hero{margin:16px;border-radius:32px;overflow:clip}` with the nav outside or `position:absolute` inside; inner stage radius equals panel radius minus the gap.
- **Constraints:** `design-review` states "Hero: full-bleed, edge-to-edge, no inset/tiled/rounded variants" and "No cards in hero". The corpus contradicts it for 8 of 28; this rule overrides it when the condition above holds and says so in the notes. Avoid on dark edge-to-edge scenes (REF-006, REF-010); fine for light neutral pages.
- **Anti-pattern:** A rounded panel on a white page with a white field inside it (no reason for the container); a full-bleed gradient hero that ends in an arbitrary straight line, then a hard cut to white.
- **Validation:** DOM at 1440x900: the hero panel's margin is 8-32 px with the page colour visible on all four sides, its computed `border-radius` is 24-40 px, and the reason is in the notes.
- **Evidence:** REF-004, 013, 017, 019, 021, 028, 031, 032 · OBS-004-HE-1 · skill:design-review (installed-skills-survey L144) · also (retired LAYOUT-006): REF-013, REF-017, REF-024, OBS-024-001
- **Confidence:** STRONG INFERENCE
- **Relations:** related NAV-001, HERO-012 · conflicts-with skill:design-review "full-bleed, no inset, no cards in hero" (resolution: corpus has 8 insets in 28; applies when the field is a slab)

### HERO-015 · In a split hero the object out-weighs the copy and crosses the lane edge
- **Priority:** SHOULD
- **Scope:** archetype:D
- **Instruction:** In a left-aligned split hero make the object at least as heavy as the text block, 29-45 % of the viewport width, with at least 1 element overlapping or bleeding past the lane or container edge. Keep the headline lane at 28-32 % of the viewport width.
- **When to apply:** Structure D.
- **Why:** The three corpus splits hold the object at 555-750 px wide with a headline of 530-592 px (28-31 %): REF-006's hand and phone, REF-001's pinned 3D scene, REF-021's aircraft breaking the panel. Both baselines have an object smaller than the text block and no overlap.
- **Implementation:** `.hero{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);align-items:center}` `.object{margin-right:calc(-1*var(--gutter));scale:1.08}`; leave 80 px or more between the sub and the object (REF-006's 30 px gap is a defect).
- **Constraints:** Archetype D only; use HERO-006 when the visual is a stage.
- **Anti-pattern:** Two equal-width cells inside a 1160 px container, a 560x600 UI card on the right, nothing bleeding.
- **Validation:** DOM at 1440x900: the object's rect is at least as large as the text-stack rect; at least one object edge lies outside the container or overlaps the headline lane (never a text line, HERO-012); the gap between lane and object is at least 80 px.
- **Evidence:** OBS-006-HE-1, OBS-001-HE-1, OBS-021-HE-1, OBS-BM-A-HE-1, OBS-BM-C-HE-1
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on HERO-001, COMP-004

### HERO-018 · Re-author the hero for mobile; do not scale the desktop composition
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Specify the 390 px hero as its own composition: a centred or left stack, an H1 sized per TYPO-018 and broken per TYPO-005, a CTA that is full width or at least 44 px tall with a 44 px hit area and whose bottom edge is above y 844 at 390x844, and the stage cropped to the one interaction that proves the claim. B becomes a 3-4 card strip (or is dropped), D stacks text first, E sizes by the TYPO-018 clamp, F scales the object to 55-65 % width.
- **When to apply:** Every hero.
- **Why:** The corpus has no mobile hero captures, so this is a design requirement, not an observation. What exists is source CSS: the four sites read set mobile H1 sizes of 34-56 px (references-db/research/hero.md Section 1b); an earlier "34-44 px" band was unsupported (Cluely 56, Dockset up to 53) and is removed. Evidence of per-breakpoint re-authoring: REF-012 ships a separate mobile hero video file, Tripsy has three Framer breakpoints (1200, 1024, 1023.98), Dockset shortens its pinned stage to 190svh and resizes the H1 at 759 px. Baseline C had desktop overflow at 1440 (scrollWidth 1469, RED R11), the failure this prevents.
- **Implementation:** Container queries or breakpoint-specific markup for the stage. H1 at 390: WorkOS pattern `font-size:clamp(28px,9.2vw,44px)` or Cluely pattern `font-size:56px;max-width:360px` for a two-line serif display; `padding-inline:max(16px,env(safe-area-inset-left))`.
- **Constraints:** Desktop-only landing pages (tools) may stop at 1024 with a stated reason. The 3-line limit is not observed in a rendered mobile hero; it is a reading-measure recommendation. Not verified: how any of the four source sites wraps its H1 at 390 px.
- **Anti-pattern:** A 1200 px stage scaled to 350 px so that its text is 5 px; a 6-line headline; a ring of 9 absolute cards on 390.
- **Validation:** At 390x844 (`report.json` and DOM): `horizontalOverflow` false and `scrollWidth <= innerWidth`; H1 `size` 32-60 px and H1 lines per TYPO-005; the primary CTA `rect.bottom` at most 844 and height at least 44 px; every text node in the stage computes to at least 11 px; nothing clipped at 200 % zoom (manual; NOT VERIFIED when not done).
- **Evidence:** references-db/research/hero.md Section 1b (source mobile sizes) · live-site:rayon, live-site:tripsy · dockset.css `@media (max-width:759px)` · RED R11 · general (mobile heroes)
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on TYPO-018, TYPO-005, A11Y-007, RESP-004, HERO-005, HERO-006 · related NAV-007

### HERO-019 · CTA geometry baseline: 44-56 px tall, a radius from the brand's family, fill chosen by the field
- **Priority:** SHOULD
- **Scope:** archetype:A, C, D (heroes with a body CTA)
- **Instruction:** Size the primary CTA 44-56 px tall (36-70 px is the observed range), give it a radius from the page's own radius family (a pill, a 10-12 px rounded rectangle or a square corner are all valid), and pick the fill from the field (a high-contrast fill on neutral fields, the brand hue, white only on saturated or atmospheric fields). Show at most two body buttons.
- **When to apply:** Sizing the hero CTA, after HERO-008 has fixed the hierarchy.
- **Why:** A curated-sample baseline, not a law. Live button height (15 buttons): median 48 px, quartiles 44-52, range 36-70 (REF-006's 70 px is a one-CTA left-aligned hero). Counts over 28: no body CTA x3, one x14, two x11, three or more x0. Primary fill over 25 heroes with a CTA: near-black 11, brand hue 8, white 5 (all on atmospheric or saturated fields), light grey 1. Shape is mixed: Table 3 lists r 14 (003), r 10 (004, 017), r 8 (008) and pills; source radii are Dockset `.site-button` 11 px, Cluely `rounded-xl` 12 px, Cap `rounded-[10px]` 10 px. The pill is one option, not the norm of the three source-checked sites. Survivorship: the sample has no failed heroes.
- **Implementation:** `.btn{min-block-size:48px;padding-inline:20px;border-radius:var(--radius-btn)}` with `--radius-btn` defined once in the token file (IMPL-002) as `999px`, `11px` or another family value. Give the CTA a visible focus ring of at least 3:1 (A11Y-003): WorkOS's `.g68_qq_connectButton:focus-visible{outline:2px solid #0003}` is about 1.6:1 on white and is the corpus counter-example.
- **Constraints:** Two buttons is a ceiling seen in the corpus, not a requirement; one is fine. Primary height at 390 px is at least 44 px (A11Y-007). White CTAs need a field dark enough for the button to remain the focal element (HERO-003).
- **Anti-pattern:** A pill radius copied from other SaaS heroes onto a brand whose cards and inputs have 8 px corners; a 36 px button beside a 56 px CTA.
- **Validation:** DOM at 1440x900: the primary `getBoundingClientRect().height` is 44-56 px (36-70 with a written reason); at most 2 body buttons; computed `border-radius` equals the token value; label contrast at least 4.5:1; `focus_pass` has no stop without outline or shadow and `ring_contrast` is at least 3 (A11Y-003).
- **Evidence:** Table 3 · OBS-006-HE-1 (70 px CTA) · references-db/research/hero.md Section 4 (CTA shape bullet, source radii) · engineering.md Section 4.9 (focus-ring values)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on HERO-008, A11Y-003, A11Y-007 · related NAV-002, IMPL-002

### NAV-001 · Pick the nav pattern from the hero field and the number of destinations
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Choose one: transparent bar over a light or flat field; floating pill over an atmospheric or image field or beside an inset hero; full-width bar when the product has 7 or more destinations or an inset hero panel sits below it. Do not choose the pill because most corpus designs have one.
- **When to apply:** Nav design.
- **Why:** Live: transparent bar 8 of 17, floating pill 7, full-width bar 2, none 1; concepts: pill 7 of 10. The pill is a trend (A6) with no conversion evidence. Items: 3-5 in 12 of 17 navs; 7-12 only for multi-surface products (Cap 12, Raycast 10, Rayon 7, Butter 7).
- **Implementation:** Transparent: `header{position:absolute;inset:0 0 auto}` over a field that passes NAV-004. Pill: centred `width:fit-content` or split into logo pill and action pill (REF-015, REF-001). Bar: 64-88 px.
- **Constraints:** Pill only with a field that makes it useful (glass over image) or a strong brand reason.
- **Anti-pattern:** A glass pill with 8 text links over a pale sky; a 12-item mega bar on a 3-section page.
- **Validation:** The notes state the pattern and the reason; the item count is 3-5 unless the product has more than 5 real destinations (DOM, 1440x900).
- **Evidence:** Table 3, nav table in references-db/research/hero.md Section 4 · A6 candidate principle 14 (trend) · A4 contrasts
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on HERO-001

### NAV-002 · The nav CTA is the persistent copy of the hero's primary action
- **Priority:** SHOULD
- **Scope:** context: the nav carries a conversion action
- **Instruction:** Put a filled CTA with the hero's primary action at the right end of the nav (30-48 px tall observed; the visible height may be 36-44 px when the hit area is 44 px, A11Y-007), in the hero primary's own fill and radius family: a contrasting fill on light fields, white or light on dark or atmospheric fields, or the brand hue. The shape is a pill or a 10-12 px rounded rectangle, whichever the brand's buttons use (Cap 10 px, Dockset 11 px, Cluely 12 px are not pills). Keep the login a text link or outline.
- **When to apply:** Nav with a conversion action.
- **Why:** 14 of 17 live navs carry a filled pill at the right end (018's is a login); it repeats the hero action in 11 and is the only action where the hero has none (001, 014). Fill: near-black 9, light 3, blue 1, text lockup 1. Shape and colour are not part of the finding: three source-checked sites use 10-12 px rounded rectangles, and near-black is an observed share, not a requirement. The sample is curated (no failed heroes).
- **Implementation:** `nav .cta{block-size:40px;padding-inline:16px;border-radius:var(--radius-btn);background:var(--btn-primary-bg);color:var(--btn-primary-fg)}`; label identical to the hero button's verb.
- **Constraints:** Event or concept pages may use an accent (023 orange pill nested in a dark pill).
- **Anti-pattern:** A nav CTA with a different label from the hero; two filled pills side by side in the nav (REF-001 has HELP DESK and LET'S TALK).
- **Validation:** DOM at 1440x900: the nav shows one filled CTA; its label matches the hero's primary action (COPY-003 owns the label); its computed fill and radius equal the hero primary's tokens; its label contrast against its fill is at least 4.5:1.
- **Evidence:** Table 3 · OBS-023-HE-1 · OBS-024-HE-1 · OBS-014-HE-1
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-003, HERO-019 · related NAV-007

### NAV-003 · Size bands for bars and pills
- **Priority:** CONSIDER
- **Scope:** universal for bar sizes; context: NAV-001 chose a floating pill for the pill bands
- **Instruction:** Bar: 64-88 px tall (observed 64-120, median about 85 at 1920), content width equal to the page container (1060-1340 px in 7 of 8 transparent bars). Floating pill: 52-64 px tall (observed 52-74), 12-24 px below the top edge, 25-63 % of the viewport wide, with at most 5 links.
- **When to apply:** Nav sizing.
- **Why:** Pill heights 003 52, 013 54, 012 58, 014 60, 015 64, 010 74; top offsets 15-26 px; widths 013 25 %, 003 45 %, 012 47 %, 014 48 %, 010 63 %. Bars 004 76, 017 68, 002 84, 007 72, 008 64, 009 100, 006 120.
- **Implementation:** `nav{block-size:64px;margin-top:16px;inline-size:min(100% - 32px,var(--container))}`; text 14-15 px.
- **Constraints:** These are observed bands from a curated sample, not a reason to choose a pill (NAV-001 decides the pattern). 120 px (REF-006) is a left-aligned hero with a logo pill; exception, not baseline. These are 1920 px measurements; test at 1440. Not source-checked for Tripsy, Artec, Cap or Raycast nav dimensions.
- **Anti-pattern:** A 120 px nav that pushes the headline below 0.20 of the viewport; a pill narrower than its content.
- **Validation:** DOM at 1440x900: the computed nav height is in the band above and the nav does not push the headline top past 0.30 of `innerHeight`.
- **Evidence:** Nav table (references-db/research/hero.md Section 4) · OBS-003-HE-1 · OBS-015-HE-1 · OBS-013-HE-1
- **Confidence:** STRONG INFERENCE
- **Relations:** related NAV-001, HERO-005

### NAV-004 · Nav links over atmosphere need 4.5:1 too
- **Priority:** MUST
- **Scope:** context:nav sits over a sky, gradient or image
- **Instruction:** Over a non-flat field, give nav links 4.5:1 (A11Y-002) against the worst decile of their background patch: darken the nav lane, switch the links to dark ink, or place the links on a glass pill with 60 % or more white opacity and dark text (glass per SURF-004).
- **When to apply:** Transparent navs over atmospheric heroes.
- **Why:** All three transparent navs measured over a sky are below 4.5:1: Artec 3.1, Portal 3.3 (pale #bcdeff on #4265fd), Cluely 4.4. Over white or near-black (Raycast, Dockset, Appdeck, REF-006's navy 15:1) they pass.
- **Implementation:** `.nav-glass{background:rgb(255 255 255/.6);backdrop-filter:blur(20px) saturate(180%);color:#0b1b33}` (values from `emil:apple-design` L193-195); fallback `@media (prefers-reduced-transparency){.nav-glass{background:#fff;backdrop-filter:none}}`.
- **Constraints:** Blur is costly on mobile and Safari; the performance budget wins (reference-skill-audit).
- **Anti-pattern:** White 15 px links on mid-blue sky; pale-blue links on blue-violet.
- **Validation:** Top-of-page and scrolled states, desktop and mobile: nav-link `contrast[]` entries (or the QA-006 snippet for text the tool does not sample) have `worst` at least 4.5. NOT VERIFIED if neither ran.
- **Evidence:** OBS-007-HE-1, OBS-008-HE-1, OBS-009-HE-1 · skill:emil:apple-design L179-197, L207-224 · reference-skill-audit
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on A11Y-002 · related HERO-012

### NAV-005 · Let a pill separate from its field by an edge, not by its fill
- **Priority:** SHOULD
- **Scope:** archetype:floating pill on a light field
- **Instruction:** Assume the pill fill matches the field and give it a 1 px border at 6-10 % black or a two-layer soft shadow; carry the contrast in the nested CTA. Use a dark pill only if you want it to be an object (at least 7:1 against the field).
- **When to apply:** Pill navs on white, cream or pale-sky fields.
- **Why:** All 7 live pills measured (001, 003, 010, 012, 013, 014, 015) differ from their field by 1.00-1.26:1 (REF-014: #fff pill on #fff, edge a single #f4f4f4 row; REF-013: #f4f8ff on #f2f7ff); only the dark pills of 023 (17.6:1) and 033 (about 7:1) are visible objects.
- **Implementation:** `nav{border:1px solid rgb(0 0 0/.08);box-shadow:0 1px 2px rgb(0 0 0/.06),0 8px 24px rgb(0 0 0/.06)}`.
- **Constraints:** On black fields a 1 px border alone is enough (REF-010: 1.03:1 plus border).
- **Anti-pattern:** A white pill on a white field with no edge: the pill has no visible bounds, so its padding reads as stray space.
- **Validation:** DOM at 1440x900: the pill has a computed `border-width` of at least 1 px or a `box-shadow` other than `none`, and the fold crop shows its bounds; the fill-to-field ratio is stated.
- **Evidence:** OBS-003-HE-1, OBS-010-HE-1, OBS-012-HE-1, OBS-013-HE-1, OBS-014-HE-1, OBS-015-HE-1, OBS-023-HE-1, OBS-024-HE-1
- **Confidence:** STRONG INFERENCE
- **Relations:** related NAV-001, SURF-003

### NAV-007 · Mobile nav: logo, one CTA, one menu button
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** At 390 px show the logo, the primary CTA (still 36-44 px tall) and a menu button of at least 44x44 px; move the other links into a sheet; never let the nav wrap onto two rows.
- **When to apply:** Every nav.
- **Why:** Not in the corpus (no mobile captures); a general requirement derived from tap-target guidance and from the 14 of 17 navs that already carry a CTA.
- **Implementation:** `@media (max-width:760px){.nav-links{display:none}.nav .cta{block-size:40px}.menu{inline-size:44px;block-size:44px}}`.
- **Constraints:** Single-link pages may keep the link inline.
- **Anti-pattern:** A 7-link nav squeezed into 390 px; a hamburger as the only control with the CTA hidden inside it.
- **Validation:** At 390x844: the nav is one row at most 64 px tall; the CTA is visible without opening the menu; `smallTargetCount` is 0 and the menu button and CTA hit areas are at least 44 px (A11Y-007).
- **Evidence:** Table 3 (14 of 17 carry a CTA) · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on A11Y-007, HERO-018 · related NAV-002
