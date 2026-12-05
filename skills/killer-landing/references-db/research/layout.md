# Layout, composition, spacing and responsive: domain study

Specialist: layout. Scope: COMP, LAYOUT, SPACE, RESP. Rules are in `layout-rules.md`.
Measured 2026-12-02 with PIL/numpy on the 18 full-page originals (REF-001..018, 1920 px wide = CSS px at DPR 1, STRONG). Scripts and raw arrays are in the scratchpad folder `layout\` (measure.py, stats.py, grid.py, cont.py, summ.py, base.py). All 33 records had landed when tables were finalized (`refq list` = 33).

**Sample bias (stated plainly).** The corpus is a curated, survivorship-biased sample of premium software/app landing pages: chosen because they look good, almost only English SaaS/app/consumer-tool pages, no ordinary or failed pages, no e-commerce or content sites. Medians and "n of 18" counts describe that sample; a pattern absent from it is not evidence against the pattern, and a shared pattern is not proof of cause.

**Correction pass 1 (research-review-1).** Container, section-spacing and responsive values for WorkOS, Cap, Cluely, Tripsy, Raycast, Dockset and Artec are now read from their live CSS (scratchpad `motion\h\`, Tripsy `h\`) and marked VERIFIED as declared; see section 2.2 and section 5. Everything else keeps its previous label.

## 0. Method and its limits

- **Foreground** = pixels differing by more than 28 (max channel, 0-255) from a background line interpolated between the row's left and right 24 px margins. Dark pages (REF-010, 013 dark block, 006) under-count low-contrast UI; pages with full-bleed photo/gradient art (REF-004, 008, 017 heroes) over-count. Density figures are therefore "ink + art", comparable within a page, only loosely across pages.
- **Voids** = runs of empty rows of 700 px or more between content blocks. Their cause is UNKNOWN: an unfired scroll reveal, a pinned scroll stage, or lazy media. REF-016's void sits where the live site pins a stage (motion OBS-016-MO-1), so at least that one is a capture/mechanism effect, not a measured design choice. Voids are excluded from the gap statistics as a measurement choice only. The earlier argument that design whitespace "tops out near 630 px" (REF-010 628) and anything longer is therefore an artifact was circular (the 700 px cut-off produced the ceiling) and is withdrawn: the ceiling of designed whitespace is UNKNOWN. REF-010 gaps of 410-628 px and REF-013's dim blocks are AMBIGUOUS, kept in.
- **Section gap** = empty vertical run between content blocks (blocks merged when separated by under 30 px), counted only between 100 and 699 px. This mixes true section padding with a few large intra-section gaps; per-page medians are the safer figure.
- **Grid detection** (second pass, threshold 7) finds bands of at least 200 px tall whose columns split into groups of 140 px or more; widths, gutters and card aspect (w/h) come from those groups. Biased toward text-heavy rows; card aspect statistics are WEAK.
- **Section counts** come from the analysts' `sections` lists (they read the images); my gap-derived counts were only a cross-check.
- Everything about motion and responsive behaviour is inference unless marked VERIFIED.

## 1. Cross-corpus table (live full-page captures)

| REF | H px | void px (%) | container W / side margin | sections (A) | effective px per section | gap median [min-max] | main grid (gutter) | mean ink % (hero / mid median) |
|---|---:|---|---|---:|---:|---|---|---|
| 001 | 11742 | 2815 (24) | 1906 / 7 mosaic | 10 | 893 | 153 [102-324] | card mosaic (7-8) | 8.8 (15.6 / 5.9) |
| 002 | 7627 | 0 | 1136 / 392 | 9 | 847 | 171 [102-377] | 2-up, 3-up (20) | 3.7 (5.7 / 2.6) |
| 003 | 7699 | 0 | 1152 / 384 | 8 | 962 | 174 [111-384] | 3x2 (17) | 11.0 (21.5 / 6.4) |
| 004 | 16851 | 0 | 1120 / 400 | 15 | 1123 | 239 [119-482] | 3-up, 4-up (15) | 9.3 (57.2 art / 3.0) |
| 005 | 17036 | 6514 (38) | text 760 / 576; cards 1190 | 15 | 701 | 177 [142-544] | 4-up (40) | 11.1 (14.6 / 9.2) |
| 006 | 8838 | 0 | 1170 / 375 | 12 | 736 | 203 [106-299] | 2-up (34), 4-up stats | 29.0 (51.1 / 19.3) |
| 007 | 7897 | 0 | 1160 / 380 | 10 | 790 | 179 [132-418] | 3-col bento (20) | 16.4 (23.1 / 12.5) |
| 008 | 6946 | 0 | 1216 / 352 | 8 | 868 | 271 [140-376] | 2-up (28), 3-up (32) | 20.8 (76.6 art / 11.5) |
| 009 | 9112 | 0 | text 600 / 660 | 10 | 911 | 132 [105-154] | 2-up overflow (28-54) | 9.4 (31.5 / 3.7) |
| 010 | 16028 | 0 | 1204 / 358 | 12 | 1336 | 272 [100-628] | 4-up (50), blueprint 4-col | 4.1 (5.0 / 2.7) low-contrast dark |
| 011 | 19185 | 9054 (47) | 1180 / 370 | 12 | 844 | 176 [149-398] | bento 2/3+1/3 (16) | 10.3 (9.1 / 10.8) |
| 012 | 12804 | 0 | 1376 / 272; cards 852 | 13 | 985 | 188 [121-443] | 2-up (24), 3-up (22) | 23.3 (33.5 / 24.6) |
| 013 | 13964 | 0 | 1440 / 240 | 12 | 1164 | 164 [103-378] | 3-up (30), 5-up | 35.0 (20.9 / 42.7) dark block |
| 014 | 13635 | 0 | 1000 / 460 | 14 | 974 | 179 [125-303] | 2-up (24), 3-up (13-18) | 7.4 (10.0 / 6.5) |
| 015 | 17474 | 2325 (13) | 1760 / 80 | 15 | 1010 | 331 [155-489] | 50/50 (25), 4-up (25) | 24.4 (6.8 / 26.5) |
| 016 | 7072 | 2003 (28) | 1080 / 420 | 10 | 507 | 174 [149-242] | 3-up (24) | 2.8 (3.8 / 2.4) |
| 017 | 11314 | 3825 (34) | 1200 / 360; hero inset 24 | 12 | 624 | 174 [101-604] | 580 + 80 + 540 splits (24 cards) | 47.1 (78.5 art / 17.8) |
| 018 | 11487 | 0 | 1160 / 380 | 16 | 718 | 158 [103-220] | 2x2 (16), 3-up (16), 4-up (16) | 13.6 (10.8 / 11.9) |

"Effective px per section" = (page height minus voids) / analyst section count. For pages with voids the sections hiding inside the voids are still counted, so the figure is understated (REF-005, 011, 016, 017).

### Medians and ranges (n = 18 unless stated)

| Quantity | Median | Range / spread | Note |
|---|---|---|---|
| Page height | 11,615 px | 6,946 (REF-008) to 19,185 (REF-011) | raw |
| Effective height (void removed) | 9,620 px | 5,069 (016) to 16,851 (004) | 6 pages carry voids |
| Pages with voids of 700 px or more | 6 of 18 | 13 % to 47 % of page (001, 005, 011, 015, 016, 017) | cause UNKNOWN (unfired reveal, pinned stage or lazy media); excluded from gap statistics |
| Sections (analyst count, incl. hero and footer) | 12 | 8 to 16; Q1 10, Q3 14 | |
| Effective px per section | 880 | 507 to 1,336 | about 0.8 viewport per section |
| Main container width | 1,165 px (61 % of 1920) | 600 to 1,906; 12 of 18 sit at 1,000-1,216; 11 of 18 at 1,080-1,216 | side margin at median = 378 px |
| Outlier containers | 001 (1906 mosaic), 015 (1760 editorial), 009 (600 column), 005 (760 column), 013 (1440), 012 (1376) | | each tied to an archetype, see 3.1 |
| Section gap (pooled, 205 gaps) | 183 px | IQR 148-271; per-page medians 132-331 (median 176) | about 9.5 % of viewport width at 1920 (no source site grows spacing with vw beyond about 1300 px, see 2.2) |
| Gap spread per page (max/min, gaps of 140 px or more) | 2.6x | 1.5x (018) to 4.2x (010, 017) | CV median 0.32 (0.11-0.58) |
| Card gutter | 20-24 px | 11-17 tight group (003, 008 2-up, 011, 018, 007) and 24-25 group (012, 014 2-up, 015, 016, 017); wide 28-34 (006, 008 3-up, 013) | one gutter per page in 14 of 18 |
| Feature card aspect (w/h, n = 19 groups) | 0.88 | 0.44-1.72; 14 of 19 at or under 1.03; only 2 above 1.3 | WEAK (detection bias) |
| Mean ink density | 11 % | 2.8 (016) to 47 (017) | caveats in section 0 |
| Hero slice denser than middle median | 13 of 18 | exceptions 011, 013, 015, 018 (dark or pinned or tiled middles) | |
| Adjacent 1080 slices that swing 2x or more | 67 of 153 pairs (44 %) | per page 0 of 4 (016) to 8 of 11 (012) | rhythm |
| Longest run of adjacent slices without a 2x swing | 3 pairs (about 4 screens) | 0 (017) to 7 (004 and 014) | the two pages analysts called repetitive hold the maximum |
| Centred share of mid-width text/media bands | 66 % | 6 % (001 mosaic) to 96 % (016) | heuristic |
| Left-axis share | 17 % | 0 to 50 % | heuristic |
| Pages with at least one measured text-then-visual split (2 groups, gutter 80 px or more) | 12 of 18 | missing from 002, 006, 009, 012, 014, 018 | 012 mirrors cards instead |
| Pages citing edge-bleeding media or strips | 10 of 18 | 001, 005, 006, 007, 009, 010, 012, 013, 015, 017 | from OBS in analyst logs |

## 2. Findings with evidence

### 2.1 Container: one column, narrower than instinct

OBS-014-LA-1 | global | measured | VERIFIED | Tripsy runs a 1000 px column on 1920 (460 px each side, 52 % of the viewport); cards 488 + 24 + 488, reviews 3 x 322 + 2 x 18. Everything else is air. | W=1000
OBS-008-LA-1 | global | measured | VERIFIED | Cluely holds 1216 px (352 margins): hero demo 1152, 2-up cards 607/594 at 16-28, 3-up 384 + 32. Widest of the "premium" light pages, and also the slowest (gap median 271). | W=1216
OBS-012-LA-1 | global | measured | VERIFIED | Rayon uses two widths on purpose: a 1376 container for blocks and an 852 px inner grid (x 532-1387) for the 2-up feature cards, 416 + 24 + 415, 624 px tall, three times mirrored. Narrowing the cards inside a wide frame makes them read as objects, not columns. | 1376 / 852

Universal: a single, reused container; the corpus median is about 1,165 px at a 1920 viewport (about 60 % of the width) and the narrowest product-page container is Tripsy's 1000 px. Strong default: 1,000-1,216. Archetype: 1,376-1,440 for card-led product pages (012, 013); 1,760-1,906 for edge-to-edge editorial mosaics (015, 001), which are an art-direction decision rather than a safe default.

The narrow-column outliers are the most instructive. REF-009 (600 px text column, A5) and REF-005 (760 px, A3) are already "mobile layouts at desktop width": one axis, one idea at a time. They work because the content is a narrative (founder letter, essay) and the visuals are deliberately wider than the text (REF-009 feature rows are 2-up 340 + 330 and overflow the 600 px column). They fail as product pages: REF-005 has no CTA and 38 % blank.

### 2.2 Vertical rhythm: gaps of about 180 px at 1920, never constant

OBS-004-LA-1 | global | measured | VERIFIED | Cap repeats pill chip > H2 > serif sub > pastel panel > caption > feature grid, then 230-260 px of nothing, 7 times; density runs flat for 7 consecutive slice pairs (2.7, 3.6, 14.0, 4.2, 2.6, 1.6, 2.5 ...). Broken once by the Screenshot Mode split (OBS-004-022) and once by a 1060 px banner card (OBS-004-021). | gaps 119-482
OBS-018-LA-1 | global | measured | VERIFIED | dusk bot keeps the tightest gap spread of the corpus (CV 0.11, 103-220 px, median 158) yet never reads monotone, because saturated pixel scenes (full-bleed, 227-432 px tall) interrupt white stretches every ~1500 px. Regular spacing is survivable when the content form changes. | CV 0.11
OBS-010-LA-1 | global | measured | STRONG | Raycast has the widest gap spread (100-628 px, 4.2x). On a dark ground the long gaps (410-628) read as pauses between "scenes"; whether some are unfired reveals is UNKNOWN. | max 628

Pooled median 183 px (IQR 148-271). The analysts' bands agree: Tripsy 115-200 (image heavy), Vovy about 190 constant, Cap 120-275, Cluely 269-385 (luxury slow), Calendly 224-237. Gap size tracks content density: the more image per section, the smaller the gap (Tripsy, Dockset 145-150); the sparser the section, the larger (Cluely, Raycast, Butter 270-470).
**Source tokens (VERIFIED as declared CSS).** Cap sections are `py-20 lg:py-32` (80 then 128 px of padding on each side), Cluely `main` is `gap-12 md:gap-24 lg:gap-32` (48/96/128 px), Artec `--section` is 68/96/128 px at under 768 / 768 / 1100 px, Dockset `--section-space` is `clamp(80px, 9.4vw, 120px)`. The designed tokens are therefore 96-128 px per boundary on desktop and all are capped in px; the measured ink-to-ink gaps (Cap 239, Cluely 271, Artec 179, Dockset 174, from the table) are 1.4-2x the token because they add padding on both sides and inner spacing. The 183 px median is thus a measured output of a 96-128 px token, not a value to type in. Text-led pages set their own rhythm: REF-009 (narrow narrative column) has the smallest median gap (132), REF-005 177, REF-015 (editorial) 331.

**Spread matters as much as size.** Corpus pages vary section spacing by a median 2.6x (CV 0.32); the unguided baselines are almost flat: BM-A-baseline gaps of 187-262 px (1.4x, CV 0.10) and BM-C-baseline 234-269 px (1.15x, CV 0.04). REF-018 shows constant gaps can work, so this is a SHOULD with a stated exception, not a MUST.

### 2.3 Grids, gutters and card shape

- Gutter is one value per page in 14 of 18 and it is small relative to the card: 11-17 px on 370-390 px cards (about 4 %), 24-25 px on 340-420 px cards (6-7 %). A3's P5 (one container, one radius family, one gutter) is confirmed across 003, 007, 011, 012, 014, 016, 018 (equal-width card groups with identical gutters in every band).
- Bento rows use unit multiples of one column: REF-011 383 + 781 (1/3 + 2/3), then 782 + 383, then 383 x 3, then 721 + 388, all at 16 px: the same two numbers recombined. REF-007 uses 3 x 373 at 20 px, 4 x 278 at 19 px. A bento is one grid unit, not many layouts.
- Card shape is portrait-to-square: of 19 measured groups, median w/h 0.88, 14 at or under 1.03, 2 above 1.3 (REF-016 344 x 200 is the landscape outlier, text-only cards). Phone-led cards (REF-014 288 x 598, 0.48; REF-007 278 x 417; REF-013 235 x 423) are the tall end. WEAK (detection bias).
- Splits: visual and text are not equal. REF-017 580 visual + 80 gap + 540 list, 580 px tall, three identical rows; REF-015 868 + 25 + 867 panels at 50/50 but 880-960 px tall; REF-003 (572 + 82 + 358). Alternating left/right on consecutive rows is the cheapest rhythm device (REF-003 mirror, REF-012 x3, REF-015, REF-017).

OBS-011-LA-1 | section-7 | measured | VERIFIED | Appdeck bento (y13639-16652): rows of 383+781, 782+383, 383x3, 721+388 at a constant 16 px gutter, row heights 881/416/435/712. Same grid unit, four row recipes. | gut 16
OBS-017-LA-1 | section-4 | measured | VERIFIED | Calendly feature rows are identical (580 px tall, 235 px gap, 388/405, 428/387, 388/541 splits) and the capture shows the same anatomy three times: metronomic by design, and the one place where its own hero energy is absent. | 3 x 580

### 2.4 Composition

**Eye path.** Hero eye paths in the records are the same everywhere (headline, proof or CTA, product); the useful composition insight lives lower. In the middle of long pages, attention is held by *objects that change the field*, not by new copy:

- A dark chapter on a light page: REF-013 from y4956 (left-margin sampled; 3,469 px per A5, four identical 620 px cards, about 25 % of the page) carries "Bevel Intelligence" and the longest feature set; REF-002 uses a single dark mass for the security story (A1 principle 10); REF-014 saves its only black band for the final CTA.
- A colour-slab pair: REF-012 sets an olive slab with a lime card ("Move from plan to space.") and vermilion slabs inside a white-to-grid-paper zone (overview, A3 OBS-012-039); positions not measured.
- An oversized statement: REF-018 renders "free" at 316 px in pixel blocks (full-bleed band at y7424-7856); REF-006 renders "GO Club" at 330 px over a runner illustration as page close.
- A stat row: REF-008 stats split, REF-025 four stats with attached chips ("0 bank accounts"), REF-006 four counters.
- A strip that bleeds off both edges: REF-012 project tiles, REF-006 award cards, REF-013 review carousel, REF-010 carousels.

OBS-013-LA-1 | section-5 | measured | VERIFIED | Bevel's dark chapter flips the field from white to near-black starting at y4956 (length 3,469 px per A5); only the card tint changes (lilac, peach, blue-grey). The template stays "heading + big card"; the field colour does the chaptering. Density mean 42.7 % there against 20-22 % in the white chapters. | dark block
OBS-018-LA-2 | section-6 | observed | VERIFIED | Rotated model-name tape crosses the full viewport width between two left-aligned text blocks; it is the page's only diagonal and the only element that touches both edges. The grid break reads as an event because everything around it sits on one 1160 column. | 1 break
OBS-007-LA-1 | section-9 | observed | STRONG | Artec's device overflows its CTA panel (A1 OBS-007-030): second break of the page, arriving exactly once, at the end, as a bookend of the hero. | 1 break
OBS-014-LA-2 | global | measured | VERIFIED | Tripsy: longest flat run of the corpus (7 adjacent slice pairs within 2x of each other, ink 4.6 to 11.8 %) over 9 near-identical heading + paragraph + phone modules; the analysts' weakness list names the same thing. | run 7
OBS-004-LA-2 | global | measured | VERIFIED | Cap: run 7 as well, mean ink 3 % mid-page against 57 % in the painted hero. The page holds attention only through its tab pills and pastel panel changes. | run 7

**Dominant element per view.** Each viewport slice in the best pages has one object that outweighs the rest: Bevel's cards, Rayon's slabs, Raycast's framed UI, dusk bot's pixel scenes. In REF-006 the hand-held phone, in REF-013 the watch/phone, and in REF-015 the Butter keychain dominate; supporting text is always small. Failing slices hold two competing heavies (REF-006's hero with about 17 elements, A3).

**Symmetry versus asymmetry.** 66 % of mid-width bands are centred (median), 17 % are left-axis aligned (heuristic). Pages that are almost fully centred (REF-016 96 %, REF-013 95 %, REF-006 94 %, REF-014 88 %) rely on field colour, card tint or big objects for variety; the rest add asymmetric text/visual splits (12 of 18 pages) or a left-aligned heading with a right-weighted paragraph (REF-018 x1083). A3 P12 (break a run of centred sections with one asymmetric block every 3-4 sections) is consistent with the data: the 4 pages with the longest flat density runs (004, 014, 015, 010) are also 77 %, 88 %, 60 %, 58 % centred, with splits missing or rare in 014.

**Negative space.** Whitespace works when it frames one thing: Tripsy's phones inside 460 px side margins, Raycast's 260-520 px pauses on a dark ground, Cluely's 270-380 px between panels. It fails when the thing is missing: the 700 px or longer voids (6 pages) hold nothing in the capture; whether that is an unfired reveal, a pinned stage (REF-016, OBS-016-MO-1) or lazy media is UNKNOWN, but a user without the mechanism sees a void either way, and REF-005's "essay in sky" survives only because each idea has a phrase of heading scale.

**Frame-and-panel / inset card.** Rounded panels on a neutral ground are the base component in 14 of 18 (A4: "every page is frame + panels"). Two pages inset the hero: REF-013 (hero card inset, rounded) and REF-017 (24 px inset on 1872 px, then 1200 px content). REF-004 wraps the whole page in a rounded container; REF-024 is the concept version (frame x80-1520, radius about 14). Inset hero gives a hard, designed lower edge (A5 candidate 2).

**Edge-crop to imply scale.** 10 of 18 pages crop media at a viewport or card edge (list above). Rule of thumb in the records: put the fold through the product (about 40-50 % above y=1080, A2 principle 1) and let strips run off both edges to imply "more".

**Chapter change by field flip.** Pages that flip the field mid-page: 002 (gradient / white / grey / dark / light), 005 (sky / white / night), 006 (blue spectacle / dark quiet / blue / dark / blue), 012 (cream / white / grid paper with slabs / white / dark academy / beige / black), 013 (white / dark 25 % / dark green card). Pages that flip only at the end: 003, 004, 008, 014. The first group is less repetitive in the density curve (longest flat run 1-4) than the second except 004/014 (7), supporting P4.

### 2.5 The middle of the page

Heroes are denser than the middle in 13 of 18 pages (median hero ink 18 %, middle 10 %) so the page may need re-entry points. The "about every 3 screens" spacing is a design heuristic derived from the median (12 sections of about 880 px), NOT a tallied observation: I did not classify and count re-entry events (field flip, statement, stat row, full-bleed scene, bleeding strip) per page. What is measured is the density side (44 % of adjacent slices swing 2x; longest flat run median 3 pairs, max 7 on REF-004 and REF-014); those two pages are the ones whose analysts' weaknesses read "11 near-identical modules", "flat mid-page grey cards", "metronomic". Treat the 3-screen figure as WEAK.

### 2.6 Contrast with the unguided baseline

RED observations R3-R6: one section anatomy (tracked eyebrow, serif H2, body, block) top to bottom; three-card 01/02/03 grids; numbered steps; dark band + two-column FAQ + coloured CTA. Measured (base.py): BM-A-baseline section gaps 187-262 px, CV 0.10; BM-C-baseline 234-269, CV 0.04, against the corpus median CV 0.32. Density swings in the baselines (3 of 4 and 2 of 5 adjacent pairs at 2x or more, n tiny) are within corpus range, so the density curve alone does NOT discriminate; the discriminators are constant gap, one anatomy, no field flip beyond one dark band, no asymmetric or edge-cropped moment. The rules COMP-003, COMP-004, COMP-005, COMP-007 and SPACE-002 target those.

## 3. Taxonomy

### 3.1 Layout archetypes seen in the 18 full pages

| Archetype | REFs | Container | Rhythm device | Lesson |
|---|---|---|---|---|
| Centred 1000-1216 column over product | 002, 003, 004, 007, 008, 011, 014, 016, 018 | 1000-1216 | repeated anatomy; breaks by split, band, bento | needs a rule against anatomy repetition (004, 014) |
| Card-led wide frame | 012, 013, 006 | 1170-1440 | colour slabs and dark chapters | field flips carry the rhythm |
| Editorial 50/50 split on wide frame | 015, 017 | 1200-1760 | mirrored rows, huge type | slow, gallery pace; needs designed idle states |
| Mosaic | 001 | 1906, gutter 7-8 | card tones, two blue blocks | no section backgrounds, rhythm from tile colour |
| Narrow narrative column | 005, 009 | 600-760 | one idea per screen, dashed rules | right for essay or founder note; zero product proof |
| Dark flat | 010 | 1204 | voids and two-tone headings | rhythm via voids and one second visual language |

### 3.2 Principle labels

- Universal: one reused container; one gutter; one radius family; page closes differently from the body; designed idle state (no voids).
- Strong default: container 1000-1216; gaps near 150-270 at 1920; fold slices through the product; alternate L/R splits.
- Archetype: 1376-1440 card frames (012, 013); 1760+ editorial (015); 600-760 narrative columns (005, 009); mosaic with 7-8 px gutters (001).
- Reference-specific: rotated tape (018), pixel "free" (018), page-as-graph-paper with corner handles (012), inline 3D tiles in sentences (015).
- Trend: floating pill nav (7 of 11 concept designs), glass cards with invented numbers (A6).

## 4. Implementation recipes

**Container and gap tokens (1920 baseline, scale with clamp):**

```css
:root{
  --wrap: min(1160px, 100% - 2*var(--gutter-page));
  --gutter-page: clamp(16px, 4vw, 48px);
  --gap-section: clamp(72px, 9.4vw, 128px);  /* token; measured ink gap at 1920 is 1.4-2x this (section 2.2) */
  --gap-chapter: calc(var(--gap-section) * 1.6);
  --gap-in: clamp(12px, 1.25vw, 24px);        /* card gutter */
}
.wrap{ width:var(--wrap); margin-inline:auto }
.section + .section{ margin-block-start:var(--gap-section) }
.section--chapter{ margin-block-start:var(--gap-chapter) }
```

**Bento from one unit:** `grid-template-columns: repeat(3, minmax(0,1fr))` with spans `span 2 / span 1 / span 1 x3` per row (REF-011); never mix unrelated column counts in one bento.

**Chapter by field flip:** wrap the chapter in `<section class="chapter chapter--dark">` that changes only `--bg` and `--fg` custom properties; keep the inner template identical (REF-013).

**Edge crop:** `.strip{ margin-inline: calc(50% - 50vw); overflow:hidden }` with children wider than the viewport and `scroll-snap-type:x mandatory` for the touch version (inference).

**Void-proofing:** content visible by default; reveal only enhances (`@media (scripting:enabled){ .reveal{opacity:0} }` plus a fallback); reserve a fixed `min-height` only when media exists.

## 5. Responsive: what is known, what is not

**VERIFIED:**
- Tripsy (REF-014, Framer f0b0ee4) publishes three layouts keyed to `(min-width:1200px)`, `(min-width:1024px) and (max-width:1199.98px)`, `(max-width:1023.98px)` (live-site-forensics). So the "mobile" variant on that site starts at 1023.98 px, not 767.
- Rayon (REF-012, Framer 2dea36b) ships a separate `hero-video-mobile.mp4` (live-site-forensics): hero media is swapped, not just scaled, at least on that site.
- REF-022 vs REF-002 (A6 OBS-022-012): RETRACTED as evidence that the headline is fluid in width at wide desktop. The WorkOS H1 is `max(36px, 65.28*var(--design-px))` with `--design-px: min(1px, 100vw/1333, max(100svh/1024, .85px))`; the 0.967 ratio equals 990/1024 (REF-022 viewport height, per research-review-1), so the H1 is height-driven and inert above 1333 px width. The container is a fixed `--container-width:1200px`.

**Source-read responsive values (VERIFIED as declared CSS, 7 sites; rendered 390 px result NOT CHECKED).**

| Site | Container (desktop) | Mobile side padding | Section token mobile to desktop | Breakpoints seen | H1 at 390 |
|---|---|---|---|---|---|
| WorkOS | 1200 (`--container-width`), page padding 56 | 20 (`px-5`) | not read | md 768, design-px 1333 | 35.9 px |
| Cap | max-w 1120-1200 | 20 (`px-5`) | `py-20` 80 to `lg:py-32` 128 per side | sm 640, lg 1024 | 34 px |
| Cluely | max-w-7xl 1280 minus 2 x 32 = 1216 | 12-20 (`px-3`/`px-5`) | main gap 48 / 96 / 128 | md 768, lg 1024 | 56 px |
| Tripsy | 1000 | not read | not read | 1199 / 1023 (Framer) | 54 px (preset) |
| Raycast | 1204 (`--container-width`) | 16 (`--spacing-2`) | not read | 420, 720 | 36 px |
| Dockset | 1080 (`.page-shell`) | 18 (`calc(100% - 36px)`) | `clamp(80px, 9.4vw, 120px)` | 759 (+ height 740) | 54 px |
| Artec | 1240 minus 2 x 40 = 1160 | 12 (`--gutter`; 28 at 768, 40 at 1100) | 68 / 96 / 128 | 768, 1100 | 40.6 px |

Breakpoints are chosen per site (420 to 1199): there is no shared value.

**REF-025 is NOT mobile evidence.** I measured it directly: the page frame is x61-666 (606 px) in a 728 px canvas, headline x213-515 (302 px = 50 % of the frame, identical to REF-024's 718/1440 = 50 %), 3-up step cards and 4-up stats stay in their desktop columns, nav pill unchanged. A6 recorded the scale as 0.422 of the 1440 artboard (OBS-025-001); this confirms it. It is a zoomed-out crop of the same desktop composition and shows nothing about reflow. OBS-025-LA-1 | global | measured | VERIFIED | REF-025 is a 0.42x portrait crop of the desktop design (headline 50 % of frame in both); no breakpoint behavior can be read from it. | 302/606 vs 718/1440

**Evidence available on mobile behaviour** besides the source-read values above is only the unguided baselines' `mobile-full.jpg` (780 px wide = DPR 2 of 390; 16,772 and 20,910 px tall = 8,386 and 10,455 CSS px against 5,624 and 6,875 on desktop, so mobile pages are about 1.5x longer): that shows what an agent produces, not what good looks like. Everything below is GENERAL RECOMMENDATION unless a verified item is cited.

### Mobile transformation rules (general recommendation)

| Desktop pattern | At 390 px | Survive / reorder / remove |
|---|---|---|
| Centred hero stack over product | one column, headline first, CTA second, product third cropped at the fold | MUST survive: H1, primary CTA, one proof element; product cropped, not removed |
| Floating UI cards and orbit discs around the product | cut to 1-2 or drop (see Rayon's separate mobile hero media) | removable decoration; keep the card that proves a claim |
| 2-up text + visual split | stack, text above visual (DOM order), alternation removed | reorder |
| 3-up and 4-up cards | stack (3 = 1 col) or 2 x 2 (4); optionally horizontal snap strip with a peeking next card | reflow |
| Bento 2/3 + 1/3 | stack in reading order; keep the big card first | reflow |
| Edge-bleeding strip | keep bleeding, show about 85 % of one card | survive |
| Section gap token 96-128 px (ink gap about 183 at 1920) | 48-80 px token (source: Artec 68, Cluely 48, Cap 80, Dockset 80), never under the intra-section gap | shrink about 1.5-2x |
| Container 1160 | 100 % minus 12-20 px side padding (source) | shrink |
| Pinned or scroll-driven stage | static stacked frames with the same copy | replace, never leave a runway of empty height |
| Dark chapter / colour slab | keep the field flip; it carries rhythm on mobile too | survive |
| Rotated tape / giant glyph | keep if it fits; scale the glyph, reduce rotation | survive, scaled |
| Floating pill nav | collapse to logo + one CTA + menu | reduce |

## 6. Anti-patterns for this domain

1. One section anatomy repeated more than three times in a row (REF-014 x9, REF-004 x7, baselines R3).
2. Constant section spacing with no chapter beat (baselines CV 0.04-0.10).
3. Voids: 700 px or more of empty rows (6 of 18 captures, up to 47 %); cause UNKNOWN (unfired reveal, pinned stage, lazy media or fixed-height placeholder), harmful in every case when the mechanism fails.
4. A 1920-wide stretched container (1760+) without an editorial reason; or a 600 px column for a product page.
5. Three equal cards with 01/02/03 numerals as the default feature layout (R4).
6. Decorative shapes with no hierarchy role (R7).
7. A hero visual that ends at the fold in a straight line (A5 candidate 2).
8. Responsive treated as scaling: a zoomed-out desktop (REF-025 is exactly this and is not a mobile design).
9. Horizontal overflow at desktop widths (R11: scrollWidth 1469 at 1440).

## 7. Open questions

1. Is the 183 px section gap a perceptual preference or an artifact of 1920 capture? Source says the token is 96-128 px (section 2.2); the same pages at 1440 and 1280 via `tools/capture.py` would show how the ink gap scales (REF-002, 003, 004, 007, 008, 012, 014, 016, 018 all have URLs).
2. How do the 12 splits behave under 1024? Evidence: capture the live sites at 768 and 390.
3. Which of REF-010's 410-628 px gaps and REF-013's dim blocks are designed, and what causes the 6 voids of 700 px or more (REF-016 is a pinned stage, OBS-016-MO-1)? Evidence: capture in default motion and with `--no-js`, with scripting on and a scroll-through, then compare.
4. Is "re-entry moment about every 3 screens" a threshold or a taste? Evidence: eye-tracking is out of scope; weak proxy is bounce by scroll depth on analytics.
5. The 14-of-19 portrait-to-square card statistic needs a hand count of cards because the detector favours text-heavy rows.

## Corrections log (research-review-1)

- F2 (layout part): RESP-002 and section 5 no longer use WorkOS REF-022 vs REF-002 as width-scaling evidence; the H1 is height-driven through `--design-px` and inert above 1333 px (section 5, layout-rules RESP-002).
- F5: voids reclassified as cause UNKNOWN; the "630 px ceiling of design whitespace" argument withdrawn as circular (sections 0 and 2.4, anti-pattern 3, open question 3); REF-016 void tied to a pinned stage (OBS-016-MO-1); SPACE-004 validation changed to default motion plus `--no-js`, and its implementation to the MOTION-001 arming pattern (rules file).
- F6: LAYOUT-005 downgraded to a REF-017-specific CONSIDER (rules file).
- F12 (layout part): survivorship statement added; mobile padding, section tokens and containers taken from source CSS (section 5 table).
- F13: re-entry "about every 3 screens" relabelled a WEAK design heuristic, not a tally (section 2.5, COMP-007); COMP-006 Why aligned with its Constraints and section 2.6 (rules file).
- F16: OBS-xxx-Sn renamed OBS-xxx-LA-n.
- Adaptability: COMP-002, COMP-005, COMP-007 and SPACE-001 rescoped (rules file); section 2.2 now states the designed token (96-128 px) behind the measured 183 px gap and that text-led pages are exempt; section 4 `--gap-section` max lowered to 128 px.
