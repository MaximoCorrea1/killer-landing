# Layout rules (COMP, LAYOUT, SPACE, RESP)

Page composition, container and grid, spacing rhythm and responsive behaviour: one dominant element per slice and no run of three same-anatomy sections (COMP), one container, gutter and card geometry (LAYOUT), section gaps (SPACE), and the four capture viewports with the no-overflow gate (RESP). Numbers carry their kind (`baseline`, `contextual`, `observed`, `exception`); pixel values measured on 1920 px captures are `observed` and are scaled with `clamp()`. The corpus is a curated, survivorship-biased sample of premium English software pages: counts describe that sample, not the web, and text-led, editorial and narrative pages are exempt where marked. Values for WorkOS, Cap, Cluely, Tripsy, Raycast, Dockset and Artec were read from live CSS (VERIFIED as declared). Evidence paths such as `layout.md section 2.2` are under references-db/research/. Validation fields use the fields of scripts/capture.py; the capture set is desktop 1440x900, laptop 1280x720, tablet 834x1194, mobile 390x844.

Retired: COMP-007 → COMP-006 (re-entry moments are part of the density schedule)
Retired: LAYOUT-002 → TYPO-008 (the measure of prose and sub-lines sits with body type)
Retired: LAYOUT-006 → HERO-014 (inset panel merged into the hero rule)
Retired: SPACE-003 → SECT-003 (one section-count rule; the px-per-section check is dropped, WEAK)
Retired: SPACE-004 → MOTION-001 (visible by default; blank-run detection moved to QA-004)
Retired: RESP-002 → TYPO-018 (verbatim duplicate of the responsive clamp rule)

---

### COMP-001 · One dominant element per viewport slice
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Make every 1080 px screen of the page have exactly one visually heaviest object (product render, framed UI, big statement, slab, scene); everything else on that screen is visibly subordinate in size and contrast.
- **When to apply:** Planning each section; reviewing any screenshot slice.
- **Why:** Attention goes to the largest, highest-contrast mass first; two competing heavies split the first fixation and make the eye path ambiguous. Pages that hold attention mid-page (REF-013 cards, REF-012 slabs, REF-018 scenes) change the heavy object every screen rather than adding more small things.
- **Implementation:** Give the dominant object 1.5-2x the visual area of the next biggest; keep supporting text at one size step; avoid placing two framed media of similar size side by side unless they are a deliberate pair.
- **Constraints:** Pairs and trios of equal cards (feature grids) are one object as a group; apply the rule to the group.
- **Anti-pattern:** A hero stacking about 17 distinct elements (REF-006 hero, A3 OBS-006-010); a mid-page row of five similar tiles with no focal card.
- **Validation:** The report lists the dominant element of each 1080 px slice of the full capture (`desktop-full.jpg`); a slice with two or none is a finding. The blur test (Gaussian about 20 px, one blob clearly largest) is a reviewer aid, not a gate. NOT VERIFIED if the full capture did not run.
- **Evidence:** REF-013 (OBS-013-LA-1) · REF-012 (OBS-012-LA-1) · REF-018 (OBS-018-LA-1) · A4 principle 2 · A3 OBS-006-010
- **Confidence:** STRONG INFERENCE
- **Relations:** supports HERO-003 · related COMP-006

### COMP-002 · Consider marking a chapter change by flipping the field colour, not the template
- **Priority:** CONSIDER
- **Scope:** context: long product or feature pages (8 or more sections) that would otherwise sit on one field; not needed for text-led, editorial or narrative pages, single-field brands (REF-010 dark flat) or pages of 6 sections or fewer
- **Instruction:** On a long page that would otherwise stay on one field, consider marking one mid-page chapter change (one to three flips in total; the ceiling of three is observed) by changing the section background field (dark, saturated slab, tint, scene) while keeping the inner template and components unchanged. Reserve the dark or saturated field for the trust, security or finale story and make the closing block differ from the body. A scale or density change (stat row, statement, full-bleed scene: COMP-006) is an equally valid chapter device.
- **When to apply:** A page with 8 or more sections, or any run of 4 sections on the same field, where no other chapter device is planned.
- **Why:** A field change is a large, cheap, readable "new chapter" signal that costs no new layout work and preserves the component system. Observed on 5 of 18 pages mid-page (002, 005, 006, 012, 013) and at the end on 4 more (003, 004, 008, 014); the other 9 are not recorded as flipping (001, 007, 009, 010, 011, 015-018; analyst records may miss tints). So it is an option used by half the sample, not a requirement. More than three flips fragments the page; the ceiling of three is observed, not derived. Dark-throughout pages (REF-006, REF-010) and pages with no flip (REF-004, 008, 011, 016, 018) are valid.
- **Implementation:** Chapter sections only change `--bg` / `--fg` / card tint custom properties; give the dark or saturated field its own tokens (`--field-dark`, `--field-brand`); keep container, gutters, radius. A dark chapter on a light page carries the densest or most valuable content (REF-013 from y4956, REF-002 security).
- **Constraints:** One or two flips; a third dilutes. Contrast must hold on both fields (white on pastel skies fail, see A6 section 4). Not needed for text-led or editorial pages, single-field brands, or pages of 6 sections or fewer.
- **Anti-pattern:** A new card style, heading style and spacing for every section; four alternating tones with no content logic; an all-white page with one dark band only at the footer (REF-014 until its CTA), or a dark footer that is plain black link columns.
- **Validation:** If the plan declares a field flip: from the full capture, mean luminance per 1080 px slice; between 1 and 3 adjacent slice pairs differ by 0.35 (of 1.0) or more and the change persists for a full section, and the next section's heading/card geometry matches the previous one within 8 px (observed: 1-3 on 10 light pages, max 3 on REF-012). If no flip is declared, the plan names the other chapter device used (COMP-006). NOT VERIFIED if the full capture did not run.
- **Evidence:** REF-013 (OBS-013-LA-1) · REF-006 · REF-012 · REF-005 · A3 P4 · A1 candidate 10 · study T1 / 3.4 · REF-002 (OBS-002-018, -030), REF-007, REF-014, REF-015, REF-017, REF-005 (OBS-005-034) · A1 principle 10
- **Confidence:** STRONG INFERENCE
- **Relations:** supports COMP-006 · related COLOR-005, SECT-008

### COMP-003 · No run of three sections in one anatomy
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Classify each section by anatomy (centred heading + sub + one panel; split text|visual; card grid; bento; strip; full-bleed scene; statement; stat row; text-only; list). A mirrored pair counts as the same anatomy. Never ship three in a row with the same label; a page of 8 or more sections shows at least 4 distinct labels. Sections that are themselves lists (FAQ rows, pricing tiers, logo wall) are one section each and exempt from the label test, and a deliberate scene sequence is exempt.
- **When to apply:** Outline stage and final review of any landing page over 6 sections.
- **Why:** Repetition makes each section read as a template and makes the page scan as one long block. The two longest flat runs in the corpus (REF-004 and REF-014, 7 adjacent screens without a density swing) are the two pages the analysts flagged for "9 / 7 near-identical modules"; the unguided baselines repeat one eyebrow-H2-body-block anatomy in every section (RED R3).
- **Implementation:** Vary form, not just alignment: alternate centred heading with split (text left, visual right, then mirrored); insert a bento after two card rows; insert a full-bleed scene or statement after two product panels.
- **Constraints:** A repeated anatomy is acceptable when the content is itself a list (FAQ rows, pricing tiers). REF-018 keeps its gap regular and survives because scenes interrupt every about 1500 px.
- **Anti-pattern:** "Eyebrow, serif H2, paragraph, card, 160 px gap" nine times (REF-014, REF-004, RED baselines).
- **Validation:** List the section labels in order from the full capture: the longest identical run is 2 or fewer; distinct labels are at least 4 on pages of 8 or more sections. Pass/fail by counting; NOT VERIFIED if the full capture did not run.
- **Evidence:** REF-014 (OBS-014-LA-2) · REF-004 (OBS-004-LA-1, OBS-004-LA-2) · RED-baseline R3-R6 · A2 principle 3 · A4 principle 5
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on SPACE-002 · related SECT-002, COMP-006, TYPO-012, IMPL-001, ANTI-001, ANTI-002 · conflicts-with LAYOUT-005 (resolution: LAYOUT-005 allows two mirrored rows, not three)

### COMP-004 · One deliberate grid break, on a calm base
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Choose one (at most two) deliberate breaks of the page grid. Break types: the fold (stage cut), the container (a bleed or an overflowing device), the lane edge (an object overlapping the copy lane), the nav (an object behind it), a rotated band, an oversized glyph or word, an inline component in a headline. Place it between two calm sections that sit on the one container (in a hero, on a calm copy lane). Never overlap a text line (HERO-012); keep nav links clickable and at 4.5:1 (NAV-004).
- **When to apply:** When the base layout is regular (single container, one gutter) and the page needs a memory point.
- **Why:** A break is only visible against an order; in both unguided baselines everything sits inside a 1160 px container and inside the fold, and heroes in the corpus break the frame (11 of 18 cut the stage at the fold; REF-015's keychain passes behind the nav; REF-021's aircraft crosses the panel edge; curated sample, no failed heroes); the unguided baseline never breaks its own grid (RED). dusk bot's rotated tape and 316 px pixel "free" read as events because everything around them sits on one 1160 px column; Artec's overflowing device lands once, at the CTA.
- **Implementation:** Rotated tape: full-bleed, `transform: rotate(-2deg)`, height 56-80 px, `overflow:clip` on the containing section, never on `body`. Oversized word: `font-size: clamp(8rem, 17vw, 20rem)`. Overflow device: negative margin on the media (`margin-right: calc(-1 * var(--gutter))`), container unchanged. Nav overlap: `z-index`.
- **Constraints:** Never more than two breaks per page; in the first 1080 px only when the break is the hero's own (fold, lane edge, nav); must not trigger horizontal page scroll at any width (RESP-006); dense editorial pages treat it as CONSIDER.
- **Anti-pattern:** Rotated cards and offset shapes on every section; breaks used as ornament with no content meaning; a hero whose elements all end 40 px short of the container edge and 70 px above the fold.
- **Validation:** DOM at 1440x900 and 390x844: count elements whose `getBoundingClientRect()` crosses the fold line (`innerHeight`), the container edge or the copy-lane edge, or that carry a rotation: 1 or 2. `horizontalOverflow` is false in `report.json` at all four capture viewports. NOT VERIFIED if the DOM check did not run.
- **Evidence:** REF-018 (OBS-018-LA-2, A1 OBS-018-021, -023) · REF-007 (OBS-007-LA-1) · A1 candidate 7 · also (retired HERO-011): OBS-015-HE-1, OBS-021-HE-1, OBS-005-HE-1, OBS-BM-A-HE-1
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on LAYOUT-001 · related HERO-006, HERO-015, RESP-006 · conflicts-with RESP-006 (resolution: clip the section, never the body)

### COMP-005 · Consider cropping device or UI media at an edge to imply scale and continuation
- **Priority:** CONSIDER
- **Scope:** context: product- or UI-led strips, devices and mid-page media where the visual is scale or atmosphere rather than the proof; not for text-led, editorial or document pages, or when the whole product shot must be legible; the hero fold crop is HERO-006's decision
- **Instruction:** Where a mid-page media element is a device, UI wall or strip, consider letting it be cut by an edge (a card edge, or both sides of the viewport for a strip) instead of every object sitting whole inside padding. Keep whole any element that carries the proof (price, key number, CTA, readable UI text).
- **When to apply:** Mid-page strips, carousels and device renders (a fold-cropped hero stage follows HERO-006).
- **Why:** A cut object says 'more exists' and avoids a hard, accidental bottom edge. 10 of 18 pages crop at an edge and 8 do not (curated sample); the 'fold slices through the product' observation comes from the product-led heroes in the A2 and A6 batches, not from text-led pages. Whether the crop improves a page is WEAK.
- **Implementation:** Strips: `margin-inline: calc(50% - 50vw)` with children wider than the viewport (clip the section, RESP-006); or an `overflow:hidden` card with the device bottom clipped.
- **Constraints:** Do not crop the one proof element (price, key number, CTA); on mobile keep the crop but the claim, CTA and one proof element stay visible (RESP-004).
- **Anti-pattern:** Every phone a complete, centred floating render with padding all round; a hero image that stops in a straight cut at the fold.
- **Validation:** If the plan uses it: in the 1440x900 and 390x844 captures at least one mid-page media object's rect intersects the viewport edge or a clipping container edge; the proof element is whole; the claim, CTA and one proof element are visible at 390x844. NOT VERIFIED if not run.
- **Evidence:** REF-015 · REF-012 · REF-006 · REF-013 · A2 principle 1 · A4 principle 10 · A5 candidate 2
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on RESP-004 · related HERO-006, COMP-004 · conflicts-with COMP-001 (resolution: crop only elements that do not carry the proof)

### COMP-006 · Schedule a dense/airy swing at least every fourth screen
- **Priority:** SHOULD
- **Scope:** universal (pages longer than 5 screens)
- **Instruction:** Plan the density curve: after at most 4 consecutive screens of similar ink density, insert a screen that is at least twice as dense or half as dense (a stat row, bento or UI wall after airy panels; a statement or scene after dense grids). In the middle of long pages plan a re-entry event about every 3-4 screens (a heuristic, not an observed frequency): a field flip (COMP-002), an oversized statement, a full-bleed scene, a stat row with attached proof, or an edge-bleeding strip. An event must carry meaning (the number, the security claim), not decoration; never put two events back to back.
- **When to apply:** Outline stage; verify with the capture.
- **Why:** The corpus swings 2x or more between adjacent 1080 px slices 44 % of the time (67 of 153 pairs); the longest flat run has a median of 3 pairs (about 4 screens) and the two pages the analysts flagged as repetitive (REF-004, REF-014) reach 7. Heroes carry more ink than the middle on 13 of 18 pages (median 18 % against 10 %). The re-entry interval is a design heuristic derived from the median (12 sections of about 880 px); events were NOT counted per page. Example events: dark chapter (REF-013, REF-002), colour slabs (REF-012), 316 px 'free' (REF-018), stat row (REF-008, REF-025 with proof chips), bleeding strips (REF-006, 010, 012, 013). Density alone does not separate good pages from templates (the unguided baselines swing within the corpus range, BM-A 3/4 and BM-C 2/5; references-db/research/layout.md section 2.6), so this is a necessary check against long flat runs, not a sufficient test of quality.
- **Implementation:** Mark each section `dense` (grid, bento, UI wall, stats) or `airy` (statement, single object, scene) and add the re-entry type in a table in the brief (section number, density, event); at least one event in each 3-screen window of the middle; prefer an event that carries content over decoration.
- **Constraints:** Observed baselines also swing (BM-A 3/4, BM-C 2/5), so density alone does not prove quality; this rule is a necessary check, not a sufficient one. Dark pages undercount low-contrast UI. Skip re-entry events for single-narrative pages under 6 screens, text-led or narrative pages.
- **Anti-pattern:** Nine heading + paragraph + phone modules at 5-12 % ink with no swing (REF-014, REF-004); six or seven screens of the same panel type (REF-004, REF-014 and REF-015's grey-card middle).
- **Validation:** Label every section `dense` or `airy` from the full capture; fail if 5 or more consecutive sections carry the same label and none of the events (field flip, statement, full-bleed scene, stat row with proof, bleeding strip) occurs between them, unless the plan records why the content is uniform. Observed: corpus median longest run 3, max 7. NOT VERIFIED if the full capture did not run.
- **Evidence:** references-db/research/layout.md table 1 (rows 004, 014, 015, 017) · OBS-004-LA-2 · OBS-014-LA-2 · A3 P12 · A2 principle 3 · also (retired COMP-007): REF-013, REF-012, REF-018, REF-008
- **Confidence:** STRONG INFERENCE
- **Relations:** supports COMP-003, SPACE-002 · related COMP-002

### LAYOUT-001 · One content container, reused
- **Priority:** MUST
- **Scope:** universal; width is contextual
- **Instruction:** Define one container width and use it for every section's content; only walls (testimonials, footer), demo frames and edge-bleeding strips may differ, and each exception is declared.
- **When to apply:** Always.
- **Why:** A single reused container and gutter is what lets the eye compare sections; every A1-A5 batch names it. Corpus median 1,165 px at 1920 (61 %); 12 of 18 pages sit at 1,000-1,216.
- **Implementation:** `--wrap: min(1160px, 100% - 2*var(--gutter-page))`; observed values (not laws): 1,000 (Tripsy), 1,120 (Cap), 1,160 (dusk bot, Artec), 1,200 (Calendly), 1,216 (Cluely). Card-led frame: 1,376-1,440 (REF-012, REF-013). Editorial mosaic: 1,760-1,906 (REF-015, REF-001).
- **Constraints:** Wider containers belong to a stated archetype (card-led or editorial mosaic); do not stretch to the viewport on 1920.
- **Anti-pattern:** Each section choosing its own width (1080, 1280, 960...); a 1,920 px stretched grid with 7 px margins on a product page.
- **Validation:** DOM at 1440x900: the left/right bounding edges of the content of at least 6 sections are within 8 px of the declared container, except declared exceptions. NOT VERIFIED if the DOM check did not run.
- **Evidence:** references-db/research/layout.md table 1 · source CSS (VERIFIED as declared): WorkOS `--container-width:1200px`, Raycast `--container-width:1204px`, Cluely max-w-7xl 1280 minus 2 x 32 = 1216, Artec 1240 minus 2 x 40 = 1160, Dockset `.page-shell` 1080, Tripsy 1000 · REF-014 (OBS-014-LA-1) · REF-008 (OBS-008-LA-1) · REF-012 (OBS-012-LA-1) · A2 principle 2 · A3 P5
- **Confidence:** STRONG INFERENCE
- **Relations:** supports LAYOUT-003, TYPO-008

### LAYOUT-003 · One gutter and one column unit per page
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Pick one card gutter and use it in every card grid; make bentos by recombining one column unit (1/3 and 2/3), not by inventing new column counts. Radii are SURF-001's.
- **When to apply:** Any grid of cards, panels or tiles.
- **Why:** Equal gutters make the grid read as one system; in 14 of 18 pages every measured band carried the same gutter. Observed values: 11-17 px on 370-390 px cards, 24-25 px on 340-420 px cards, 28-34 px on wide 3-up; relative gutter 4-7 % of card width.
- **Implementation:** `gap: var(--gap-in)` where `--gap-in: clamp(12px, 1.25vw, 24px)`; bento `grid-template-columns: repeat(3, 1fr)` with spans 2/1 per row (REF-011: 383+781, 782+383, 383 x 3, 721+388 at 16 px).
- **Constraints:** Phone-led or masonry rows may need a smaller gutter; keep it consistent within the page.
- **Anti-pattern:** 16 px between hero cards, 32 px between feature cards, 8 px between logo tiles with no relationship.
- **Validation:** DOM at 1440x900: measure gutters in at least 4 card bands; the spread is 2 px or less; radii per SURF-001.
- **Evidence:** REF-011 (OBS-011-LA-1) · REF-003, 007, 012, 014, 016, 018 (grid.py bands) · A3 P5 · A5 candidate 3
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on LAYOUT-001

### LAYOUT-004 · Feature cards are portrait-to-square; landscape is for demo frames
- **Priority:** CONSIDER
- **Scope:** context: feature cards that contain UI or product imagery
- **Instruction:** Start feature cards at w/h of about 0.6-1.1 (taller than wide to square) and reserve landscape (w/h above 1.3) for the hero demo frame, a text-only card or a banner.
- **When to apply:** Designing a 2-4 up card row with imagery.
- **Why:** Portrait cards hold a phone or UI crop plus a short caption without squashing the media; of 19 measured groups the median is 0.88, 14 sit at or below 1.03 and only 2 are above 1.3 (REF-016 text cards 344 x 200, REF-018 572 x 432).
- **Implementation:** `aspect-ratio: 4 / 5` for 3-up, `1 / 1` for 2-up with a clipped UI crop; use `object-position` to crop the bottom or right.
- **Constraints:** WEAK evidence: the detector favours text-heavy rows; treat as default, not law. Wide hero/demo frames are 1,152-1,200 px by about 600-700 px.
- **Anti-pattern:** Four 16:9 cards each containing a tiny screenshot with 60 % empty space.
- **Validation:** DOM at 1440x900: feature-card w/h between 0.6 and 1.3 unless justified (8 or more cards counted).
- **Evidence:** references-db/research/layout.md section 2.3 (grid.json: REF-002, 003, 007, 008, 011, 012, 013, 017, 018) · observed
- **Confidence:** WEAK INFERENCE
- **Relations:** related LAYOUT-003, RESP-003

### LAYOUT-005 · Text|visual splits: one observed recipe is unequal, spaced and mirrored (REF-017, REF-003); equal splits are also valid
- **Priority:** CONSIDER
- **Scope:** archetype: feature-led product pages using the REF-017 / REF-003 split (2 of the 4 measured splits are unequal); 12 of 18 pages have at least one text|visual split of any kind
- **Instruction:** If you use the REF-017 recipe for a text|visual feature row, give the visual about 52-62 % of the column pair and the text 38-48 %, a gap of about 80 px at 1920, and mirror the row on the next feature with a consistent row height. An equal 50/50 split with a 24-25 px gap (REF-015, REF-012) is a different, equally valid pattern: it reads as two paired panels, not as text beside a visual.
- **When to apply:** Features that need a paragraph or list and an image.
- **Why:** Mirrored rows give rhythm from one template (A3 P9). Measured splits: REF-017 580 + 80 + 540 (visual 52 % of the column pair, 580 px tall, three rows) and REF-003 572 + 82 + 358 (62 %) are unequal; REF-015 868 + 25 + 867 and REF-012 416/415 at 24 px are 50/50 and are also cited as good examples elsewhere in the corpus. With n = 2 for the unequal recipe, "visual dominant" is a judgement (COMP-001), not a measured effect.
- **Implementation:** `grid-template-columns: 1.2fr 1fr; gap: clamp(32px, 4vw, 80px)` with `:nth-child(even){ direction: rtl }` or explicit order; collapse per RESP-003.
- **Constraints:** Two identical rows is the maximum before COMP-003 applies; REF-017's metronome is the warning.
- **Anti-pattern:** The same row repeated three times in a row (REF-017's metronome, COMP-003); mixing the two recipes in adjacent rows with no reason.
- **Validation:** DOM at 1440x900: for the unequal recipe the visual's width is 52-62 % of the column pair and the gap is at least `clamp(32px, 4vw, 80px)` (about 80 px observed at 1920) with the next row mirrored; for the paired-panel variant equal widths and a 24-25 px gap.
- **Evidence:** REF-017 (OBS-017-LA-1) · REF-003 · REF-012 · REF-015 · A3 P9, P12
- **Confidence:** WEAK INFERENCE
- **Relations:** depends-on LAYOUT-001 · conflicts-with COMP-003 (resolution: two mirrored rows at most, a third row changes anatomy)

### SPACE-001 · Section spacing: a px token of about 96-128 at desktop (measured ink gap about 175-270), scaled by density
- **Priority:** SHOULD
- **Scope:** context: product or feature landing pages with media-led sections; text-led, editorial and narrative pages are exempt (REF-009 median gap 132, REF-005 177, REF-015 331 are set by reading rhythm, not by this value)
- **Instruction:** Set one section-spacing token and scale it with content density. Source tokens are 96-128 px per section boundary at desktop (Cap 128 px padding each side, Cluely 128, Artec 128, Dockset 80-120) and they produce measured ink-to-ink gaps of about 175-270 px at 1920 (corpus median 183, IQR 148-271). Use less for image-heavy sections (ink gaps 115-200), more for sparse or luxury sections (240-380). Cap the token in px at about 1100-1300 px viewport; do not let it keep growing with vw at 1920.
- **When to apply:** Between content blocks of different sections.
- **Why:** The pooled corpus median ink gap is 183 px (IQR 148-271, 205 gaps; per-page medians 132-331); observed bands: Tripsy 115-200, Vovy about 190, Cap 120-275, Calendly 224-237, Cluely 269-385. The CSS of 4 sites shows the designed token is smaller than the measured gap (Cap 80 to 128 per side, Cluely 48/96/128, Artec 68/96/128, Dockset `clamp(80px,9.4vw,120px)`) because the ink gap adds padding on both sides and inner spacing. More media per section pairs with tighter gaps; sparser sections pair with larger.
- **Implementation:** `--gap-section: clamp(72px, 9.4vw, 128px)` (Dockset's 9.4vw slope capped at the 128 px of Cap, Cluely and Artec; INFERENCE); `--gap-chapter: calc(var(--gap-section) * 1.6)`.
- **Constraints:** baseline number for media-led pages; adjust for density and drop it for text-led pages. Do not push over 300 px of ink gap unless the pace is the point (REF-008, REF-015).
- **Anti-pattern:** 96 px everywhere on a 1920 canvas (reads cramped against 1160 px content); 400 px empty gaps between thin sections.
- **Validation:** DOM at 1440x900: list each section's gap (top of section n+1 minus bottom of section n, plus paddings); `--gap-section` is present in `:root`; on a media-led page the median gap is 140-270 px and no gap exceeds 400 px without a stated pace reason. Declared text-led pages are exempt.
- **Evidence:** references-db/research/layout.md table 1 and section 2.2 (source tokens, VERIFIED as declared) · A2 principle 12 · A3 batch numbers · observed
- **Confidence:** STRONG INFERENCE
- **Relations:** supports SPACE-002 · related RESP-005

### SPACE-002 · Vary the gaps: tie spacing to relationship, with a chapter beat
- **Priority:** SHOULD
- **Scope:** universal (exception: pages with strong scene breaks, e.g. REF-018)
- **Instruction:** Use three spacing tiers: within a section (about 1/4 of the section gap or less), between sections (1x), before a chapter flip or proof beat (about 1.5-2x). Do not use one spacing value everywhere.
- **When to apply:** Whole-page spacing pass.
- **Why:** Corpus pages vary section spacing by a median of 2.6x (max/min, CV 0.32). The two unguided baselines sit at 1.4x/CV 0.10 and 1.15x/CV 0.04, one constant gap that makes every section equally weighted. REF-018 (CV 0.11) shows the exception: regular spacing survives when saturated scenes interrupt it.
- **Implementation:** the three tokens in SPACE-001; apply `--gap-chapter` to the first section after a field flip.
- **Constraints:** Not a mandate to randomize; tie each larger gap to a content reason.
- **Anti-pattern:** `section{padding:120px 0}` on every section (baseline signature).
- **Validation:** DOM: list consecutive section gaps; among gaps of 140 px or more, max/min is at least 1.5 (corpus median 2.6; baselines 1.15-1.4), or the page has at least 3 field flips or full-bleed scenes (REF-018 exception).
- **Evidence:** references-db/research/layout.md section 2.2 (OBS-018-LA-1, OBS-010-LA-1) · RED-baseline R3 · base.py gaps · A2 principle 12
- **Confidence:** STRONG INFERENCE
- **Relations:** supports COMP-003, COMP-006

### RESP-001 · Design three explicit layout states and verify the four capture viewports
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Define desktop, tablet and mobile layouts as separate states, with the first breakpoint above the mobile layout near 1024 px. Verify the capture set before sign-off: desktop 1440x900, laptop 1280x720, tablet 834x1194, mobile 390x844. 1920, 1366 and 1024 are manual DevTools checks, stated NOT VERIFIED when not done.
- **When to apply:** Every page.
- **Why:** VERIFIED for one site: Tripsy (Framer f0b0ee4) publishes variants for `(min-width:1200px)`, `(min-width:1024px) and (max-width:1199.98px)` and `(max-width:1023.98px)` (live-site-forensics). Corpus evidence for any other responsive behavior is absent (all references are desktop captures or concepts).
- **Implementation:** CSS: `@media (min-width:1200px)`, `(min-width:1024px)`, container queries on card grids; avoid only-two-state design.
- **Constraints:** One site's breakpoints are a data point, not a law; choose breakpoints by content failure points.
- **Anti-pattern:** Desktop zoom-out as mobile (REF-025 is exactly a 0.42x scaled desktop crop, no reflow); one breakpoint at 768 only.
- **Validation:** `python scripts/capture.py <url> out --viewports desktop,laptop,tablet,mobile`: inspect the 390 and 834 images; `horizontalOverflow` false at all four; every section checked against RESP-003 to RESP-005. NOT VERIFIED if a viewport was not run.
- **Evidence:** live-site:tripsy (Framer breakpoints) · source CSS shows no shared breakpoint (Raycast 420/720, Cap 640/1024, Artec 768/1100, Cluely 768/1024, Dockset 759, Tripsy 1199) · OBS-025-LA-1 (REF-025 not mobile) · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** supports RESP-003, RESP-004, RESP-005, RESP-006

### RESP-003 · Collapse splits and grids in reading order, text above visual
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** At the mobile state, stack 2-up splits as one column in DOM order (heading, copy, CTA, then visual); remove left/right alternation; turn 3-up into a stack or snap strip and 4-up into 2 x 2; keep the large card first in bento rows.
- **When to apply:** Below the tablet breakpoint.
- **Why:** Single-column order is the reading order; mirrored rows exist only to give desktop rhythm, and on mobile the alternation has no counterpart. INFERENCE: no corpus mobile capture exists; REF-009 and REF-005 (600-760 px columns at 1920) show the single-axis reading order already works as a layout.
- **Implementation:** `grid-template-columns: 1fr` below the breakpoint; for strips `display:grid; grid-auto-flow:column; grid-auto-columns: 85%; overflow-x:auto; scroll-snap-type:x mandatory`.
- **Constraints:** Keep the visual first when it is the only content (a hero render) or the claim itself is the image.
- **Anti-pattern:** Visual above text in odd rows and below in even rows on mobile; four tiny columns at 390 px.
- **Validation:** At 390x844 (DOM): each split is a single column; DOM and visual order match; no section shows a card narrower than 140 px.
- **Evidence:** REF-009 · REF-005 · REF-011 (bento) · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on LAYOUT-005

### RESP-004 · Declare what survives, reflows and is removed per section
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** For every section write one line: survives (the claim, the primary CTA, one proof element, one product visual), reflows (grids, splits), removed or reduced (floating decoration, orbit discs, extra tiles, pinned scroll). Hero media may be swapped, not only scaled. The signature move of the direction survives at 390 px or is replaced by a named mobile equivalent.
- **When to apply:** Before building the mobile state.
- **Why:** Rayon ships a separate `hero-video-mobile.mp4` (live-site-forensics, VERIFIED present in HTML), which shows that media is swapped on at least one site (VERIFIED for that site; the rule itself is a general recommendation). Decorative floaters (Tripsy hero cards and discs, Dockset's widget wall) cannot fit 390 px at readable size.
- **Implementation:** `<picture>` with `media` or `srcset` for hero; `display:none` below the breakpoint only on decorative items marked `aria-hidden`.
- **Constraints:** Never remove the element that carries the proof or the key claim; never remove the CTA.
- **Anti-pattern:** Scaling a 1920 hero composition to 390 px so cards become illegible; hiding the proof strip.
- **Validation:** At 390x844 the hero H1, primary CTA and one proof element are visible in the first 844 px; every floating decoration is either removed or at 40 % or more of its desktop scale with text at 12 px or more.
- **Evidence:** live-site:rayon (hero-video-mobile.mp4) · REF-014 hero · REF-016 · general
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** supports COMP-005, HERO-018 · related QA-001

### RESP-005 · Mobile margins and gaps
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** At 390 px use 12-20 px side padding, a section-spacing token of 48-80 px (about half the desktop token) and a card gutter of 10-16 px. Tap targets and button heights follow A11Y-007 and HERO-019; body and hero sub are at least 16 px (A11Y-009).
- **When to apply:** Mobile state.
- **Why:** Source CSS: side padding 12 (Artec), 18 (Dockset), 20 (WorkOS, Cap, Cluely); section tokens 48 (Cluely), 68 (Artec), 80 (Cap, Dockset); Artec card `--gap` 10 px. Desktop numbers do not shrink linearly: the container goes from 61 % of the viewport to about 90-95 %; a 183 px ink gap would be a half screen at 390.
- **Implementation:** the clamp tokens in references-db/research/layout.md section 4.
- **Constraints:** Padding and token values are declared CSS on 5 sites (curated sample), STRONG INFERENCE; rendered result not checked.
- **Anti-pattern:** 120 px section padding at 390; 32 px side padding on a 390 px screen.
- **Validation:** At 390x844 (DOM): content width at least 342 px; gaps between sections 48-96 px; `smallTargetCount` is 0 in `report.json` (A11Y-007).
- **Evidence:** references-db/research/layout.md section 5 (source table) · general
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on SPACE-001, A11Y-007

### RESP-006 · No horizontal overflow at any width; catch it in QA
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** The page must not scroll horizontally at any capture viewport (1440x900, 1280x720, 834x1194, 390x844); 1920, 1366 and 1024 are manual checks. Clip decorative overflow (rotated bands, bleeding strips, oversized glyphs, offset devices) with `overflow-x: clip` on the band or section that contains it, never on `body`. Do not combine negative side margins with a rotated element, and do not rely on `body{overflow-x:hidden}`.
- **When to apply:** Every build; run the capture before delivery.
- **Why:** The unguided baseline shipped desktop overflow (`.ticker{transform:rotate(-1deg);margin:0 -2%}` with `body{overflow-x:hidden}`: scrollWidth 1469 at 1440, RED R11) and FLAGS read none at 390, so a mobile-only check passes (OBS-BM-EN-1, reproduced); the same ticker inside `.band{overflow-x:clip}` without the negative margin is clean at both widths. Corpus grid breaks (REF-018 tape, REF-007 device, strips) are exactly the elements that cause it. Limit: reproduced as `scrollWidth` and the FLAG only, not as a visible scrollbar in an interactive browser.
- **Implementation:** `.band{overflow-x:clip}` around the tape (`clip` creates no scroll container, unlike `hidden`); tape `width:100%` plus `transform:rotate(-1.5deg) scale(1.04)` instead of negative margin (this variant was not run); `grid > *{min-width:0}`; `img,video{max-width:100%}`; avoid `100vw` inside scrollbar layouts.
- **Constraints:** Intentional horizontal scrollers (snap strips) scroll inside their own container only. Bleeds meant to reach the viewport edge use the full-bleed band, not `100vw`.
- **Anti-pattern:** `body{overflow-x:hidden}` used to hide a broken layout; `margin:0 -2%` on a rotated band; `width:100vw` inside a page with a scrollbar.
- **Validation:** Capture each viewport in its own run (`--viewports desktop`, `laptop`, `tablet`, `mobile`): `horizontalOverflow` is false and `scrollWidth <= innerWidth` in `report.json` for each; `overflowOffenders` is empty or each offender is explained (off-canvas drawers can be listed while the boolean is false: the boolean is the gate). A 1440 pass with a 390 fail, or the reverse, is a fail. NOT VERIFIED if a viewport did not run.
- **Evidence:** RED-baseline R11 · OBS-BM-EN-1 (t1 fail, t2 pass) · BM-C-baseline capture/report.md line 7 · REF-018 (OBS-018-LA-2) · REF-007 (OBS-007-LA-1) · general
- **Confidence:** VERIFIED
- **Relations:** depends-on QA-001 · related COMP-004
