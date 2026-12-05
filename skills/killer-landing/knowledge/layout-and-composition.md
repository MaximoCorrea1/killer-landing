# Layout and Composition
> **Read when:** you plan containers, grids, section spacing, section order and density, the page's chapter changes, a grid break, or the mobile layout. **Rules:** COMP-001..006, LAYOUT-001/003/004/005, SPACE-001/002, RESP-001/003..006, SECT-003 (count), HERO-014 (inset), TYPO-008 (measure), TYPO-018 (H1 clamp), A11Y-007/009 (targets, text floor), QA-004 and MOTION-001 (voids). **Evidence:** references-db/research/layout.md (sections 1, 2.2-2.5, 5), color-surfaces.md T1 (field flips).

**Corpus caveat.** 18 live full pages (REF-001..018, measured at 1920 px) are a curated, survivorship-biased sample of premium English software pages. "n of 18" describes that sample; it is not a base rate. Text-led, editorial and narrative pages are exempt where marked. Pixel values below are at 1920 unless stated; build with `clamp()`, and gate at the capture set (1440x900, 1280x720, 834x1194, 390x844).

## Core idea
- A page reads as designed when one container, one gutter and one grid unit hold still while spacing, density, form and field colour move on purpose.
- Measurable monotony: corpus section gaps vary by a median 2.6x (CV 0.32); the unguided baselines sit at CV 0.04-0.10. Regular spacing is survivable only if something else interrupts it (REF-018: full-bleed scenes every ~1500 px).
- Attention in the middle of a long page is held by objects that change the field (dark chapter, slab, statement, stat row, bleeding strip), not by new copy.
- Mobile is re-authored, not scaled: decide per section what survives, reflows, goes.

## Decisions

### 1. Container, measure, grid
| Quantity | Value | Kind |
|---|---|---|
| Content container | 1,000-1,216 px | observed: 12 of 18 pages; median 1,165 (61 % of 1920) |
| Declared examples | Tripsy 1000, Dockset 1080, Cap 1120-1200, Artec 1160, WorkOS 1200, Raycast 1204, Cluely 1216 | declared CSS, 7 sites |
| Card-led wide frame | 1,376-1,440 (REF-012, 013) | archetype |
| Edge-to-edge mosaic | 1,760-1,906 (REF-015, 001) | art direction, not a default |
| Narrative column | 600-760 (REF-009, 005) | archetype: essay or founder note; REF-005 has no CTA and 38 % blank |
| Inner grid in a wider frame | Rayon: 1376 frame, 852 grid for mirrored 2-up cards | observed on REF-012; narrow cards read as objects |
| Prose / section sub-line | at most 760 px (75 ch) / 640 px | TYPO-008; media may be wider than text |
| Card gutter | one value per page (14 of 18): 11-17 on 370-390 px cards, 24-25 on 340-420, 28-34 on wide 3-up | observed; 4-7 % of card width |
| Card shape | w/h 0.6-1.1 for cards with UI; landscape for demo frame or text-only card | LAYOUT-004 CONSIDER, WEAK (detector favours text rows) |

- LAYOUT-001 (MUST): one container, reused. Exceptions (walls, demo frames, bleeding strips) are declared.
- LAYOUT-003: one gutter and one column unit. Bento = one unit recombined: REF-011 rows 383+781, 782+383, 383x3, 721+388 at 16 px. Never mix unrelated column counts in one bento.
- Split rows (LAYOUT-005, CONSIDER, n=2 for the unequal recipe): visual 52-62 % and text 38-48 %, gap about 80 px, next row mirrored (REF-017, REF-003). The equal 50/50 split at a 24-25 px gap (REF-015, REF-012) is equally valid and reads as two paired panels. Two identical rows maximum; the third changes anatomy (COMP-003).
- Alternating left/right on consecutive rows is the cheapest rhythm device (REF-003, 012, 015, 017).

### 2. Section spacing as a system
| Quantity | Value | Kind |
|---|---|---|
| Section token per boundary | 96-128 px desktop | declared CSS: Cap 80 then 128 per side, Cluely 48/96/128, Artec 68/96/128, Dockset `clamp(80px,9.4vw,120px)`; all capped in px |
| Measured ink-to-ink gap | median 183, IQR 148-271; per-page medians 132-331 | observed; 1.4-2x the token (padding both sides plus inner spacing); never type 183 |
| Density bands | image-heavy 115-200; sparse or luxury 240-380 | observed (Tripsy, Dockset vs Cluely, Raycast) |
| Spread per page | max/min of gaps of 140 px+ : median 2.6x (1.5x REF-018 to 4.2x REF-010, 017) | observed; baselines 1.4x (CV 0.10) and 1.15x (CV 0.04) |
| Text-led exemptions | REF-009 132, REF-005 177, REF-015 331 | reading rhythm sets spacing; SPACE-001 does not apply |

- SPACE-001 (SHOULD, media-led pages): one token, scaled by density, capped in px by about 1,100-1,300 px viewport. No ink gap over 300-400 px without a pace reason (REF-008 271 and REF-015 331 are the slow pages).
- SPACE-002 (SHOULD): three tiers. Within a section at most 1/4 of the section gap; between sections 1x; before a chapter flip or proof beat 1.5-2x (`--gap-chapter`). Tie every larger gap to a content reason; this is not randomisation.
- Pass condition: gaps of 140 px or more have max/min of at least 1.5x, or the page has 3 or more full-bleed scenes or field flips (REF-018 exception, CV 0.11).
- Anti-signature: `section{padding:120px 0}` on every section (the baselines).

### 3. Anatomy, density, section count
- COMP-003 (MUST, scope universal): label each section (centred heading + one panel; split text|visual; card grid; bento; strip; full-bleed scene; statement; stat row; text-only; list). No run of three with one label; a mirrored pair counts as one anatomy; on 8+ sections use at least 4 labels. Lists (FAQ, pricing tiers, logo wall) are one section each and exempt. Warning pages: REF-014 (9 near-identical modules), REF-004 (7).
- COMP-006 (SHOULD, pages over 5 screens): label each section dense (grid, bento, UI wall, stats) or airy (statement, single object, scene). Fail when 5 or more consecutive sections share a label and no re-entry event (section 5) occurs.
- Observed density: 44 % of adjacent 1080 px slices swing 2x (67 of 153); longest flat run median 3 pairs, max 7 (REF-004, 014). The baselines also swing within that range, so density is a necessary check, not proof of quality; the discriminators are constant gap, one anatomy, no field flip, no asymmetric or cropped moment.
- SECT-003 (SHOULD): 8-12 sections; more only when each is a distinct job-question and COMP-003 holds. Corpus recount of layout.md table 1: median 12, 12 of 18 at 8-12, range 8-16. SECT-003's own "median 11, 14 of 18" does not reproduce from that table. About 0.8 viewport per section (880 px effective) is WEAK and not a gate.
- The section skeleton is a coverage checklist, not an order (ANTI-002: five or more of hero, logo row, 3 cards, numbered steps, dark band, FAQ, CTA band in that order needs a recorded reason).

### 4. Composition inside a view
- COMP-001 (SHOULD): each 1080 px slice has one heaviest object (product render, framed UI, statement, slab, scene), 1.5-2x the area of the next; supporting text one size step down. A row of equal cards counts as one object. Failing slice: two competing heavies (REF-006 hero, about 17 elements).
- Hero eye path is the same everywhere (headline, proof or CTA, product); the lower page differs. Name the dominant element per slice in the plan.
- Symmetry: 66 % of mid-width bands are centred, 17 % left-axis (heuristic). Pages 88-96 % centred (REF-016, 013, 006, 014) rely on field colour, card tint or big objects; 12 of 18 add at least one asymmetric text|visual split. Break a centred run with one asymmetric block.
- Negative space works when it frames one thing (Tripsy phones in 460 px margins; Raycast 260-520 px pauses on dark). Blank runs of 700 px or more occur in 6 of 18 captures, cause UNKNOWN (unfired reveal, pinned stage, lazy media): never ship a void (QA-004, MOTION-001).

### 5. Breaks, frames, crops, chapters, re-entry
- COMP-004 (SHOULD): one deliberate grid break, two at most, between calm sections on the one container: rotated band (REF-018 tape, 56-80 px tall), oversized glyph or word (316 px "free"), device overflowing its panel (REF-007, once, at the CTA), inline component in a headline. Not in the first 1080 px unless it is the hero. Clip the section (`overflow-x: clip`), never `body`.
- Frame-and-panel: rounded panels on a neutral ground are the base component of most live pages (analyst count 14 of 18). Inset hero (HERO-014, only when the field is a slab): 16-24 px inset, radius 28-40, `overflow: clip`; 3 of 18 live pages (REF-013, 017; REF-004 wraps the page). Gives a designed lower edge; avoid on dark edge-to-edge scenes.
- COMP-005 (CONSIDER, product-led pages): crop media at an edge to imply scale. 10 of 18 pages crop (001, 005, 006, 007, 009, 010, 012, 013, 015, 017). Product-led hero: 40-60 % above y 1080; HERO-006 owns the fold. Strips bleed off both edges (REF-012 tiles, REF-006 awards, REF-013 reviews). Never crop the proof element (price, key number, CTA, readable UI text).
- COMP-002 (CONSIDER, 8+ sections on one field): change chapters by field colour while the inner template stays identical; only `--bg`, `--fg`, card tint move. Observed 1-3 flips (ceiling 3; max REF-012). Mid-page flips: 002, 005, 006, 012, 013; end-only: 003, 004, 008, 014. Reserve the dark or saturated field for the trust, security or finale story (REF-013 dark chapter from y4956, about 25 % of the page; REF-002 one dark mass). Contrast holds on both fields (A11Y-002). Test: adjacent 1080 px slices differ by 0.35 mean luminance.
- Re-entry (COMP-006): field flip, oversized statement, full-bleed scene, stat row with attached proof, bleeding strip. Each carries content; never two back to back. Hero ink exceeds mid-page ink on 13 of 18 pages (median 18 % vs 10 %). "A re-entry about every 3-4 screens" is a WEAK heuristic, not a tally. Keep a table in the brief: section number, event type.

### 6. Responsive re-authoring
Evidence tiers: **VERIFIED** only Tripsy's three Framer layouts (min 1200; 1024-1199.98; max 1023.98) and Rayon's separate `hero-video-mobile.mp4`. **Declared CSS, not rendered at 390:** side padding, section tokens, containers of 5-7 sites. **GENERAL RECOMMENDATION:** everything else. No corpus capture at 390 exists; REF-025 is a 0.42x crop of the desktop (headline 302/606 px = 50 % in both) and shows nothing about reflow. Breakpoints have no shared value (Raycast 420/720, Cap 640/1024, Artec 768/1100, Cluely 768/1024, Dockset 759, Tripsy 1199): choose them where the content fails.

| Desktop pattern | At 390 | Survive / reflow / remove |
|---|---|---|
| Centred hero over product | H1, primary CTA, one proof element, product cropped at the fold | MUST survive; product cropped, not removed |
| Floating cards, orbit discs | keep the one that proves a claim; swap hero media if needed (Rayon) | remove decoration |
| 2-up split | one column, text before visual, alternation removed (RESP-003) | reorder |
| 3-up / 4-up cards | stack, or 2x2, or snap strip with a peeking next card | reflow |
| Bento | stack in reading order, big card first | reflow |
| Edge-bleeding strip | keep bleeding, about 85 % of one card visible | survive |
| Pinned or scroll-driven stage | static stacked frames, same copy, no empty runway | replace |
| Dark chapter / colour slab | keep the flip | survive |
| Rotated tape / giant glyph | keep, scale the glyph, reduce rotation | survive scaled |
| Floating pill nav | logo, one CTA, menu | reduce |
| The direction's signature move | survives, or a named mobile equivalent (RESP-004) | survive |

Mobile values (declared CSS unless noted): side padding 12-20 (Artec 12, Dockset 18, WorkOS/Cap/Cluely 20); section token 48-80 (Cluely 48, Artec 68, Cap/Dockset 80); card gutter 10-16 (Artec 10); container 100 % minus padding (about 90-95 % of the viewport, against 61 % on desktop). Targets 44 px (A11Y-007) and body 16 px (A11Y-009) are floors. Baseline mobile pages run about 1.5x the desktop height. H1 size and lines belong to TYPO-018 and TYPO-005.

## How it changes by archetype
| Archetype | Container, rhythm, composition |
|---|---|
| Quiet Product Stage | 1000-1216; ink gap 115-200; band-tone alternation; one dark band; break the card anatomy once |
| Sky and Glass | 1100-1216; hero is the peak, release below; fold crosses the product; closing block echoes hero |
| Scene as Place | 600-1120; scene hero, neutral body; text lane designed for mobile crop |
| Night Stage | 1200; pauses of 260-628 px read as scenes (some may be unfired reveals); dark throughout, field flip not available |
| Flat Slab and Paper | 1376 frame, 852 inner grid; irregular gaps 30-443; slabs carry rhythm |
| Object Stage | 1080-1906; one owned render crossing fold or nav by 40-100 px; break the frame once |
| Playful World | 1152-1160; full-bleed scenes every ~1500 px; calm base so the break reads |
| Playful Maximalist (general) | 1100-1280, dense but on one grid; stickers and rotated shapes from one shape system; a calm reading lane of 600-760 between busy bands; GENERAL RECOMMENDATION, no corpus |
| Typeset / Printed Ephemera (general) | the format sets the container: 560-720 for essay, menu, receipt, ticket; 960-1200 for specimen or label sheets; section gaps 64-128; break the grid once (stamp or tear crossing the column edge, COMP-004); GENERAL RECOMMENDATION, no corpus |
| Editorial Luxury, Swiss, Documentary (general) | 1100-1280 with full-bleed plates; gaps 160-320; asymmetric 12-column; GENERAL RECOMMENDATION, no corpus |
| Text-led or narrative | one column 600-760; own spacing; SPACE-001, COMP-002, COMP-005 do not apply |

## Recipes
Tokens (the 56 px floor is my choice between Cluely 48 and Cap 80, general recommendation; the 128 cap is declared CSS):
```css
:root{
  --gutter-page: clamp(16px, 4vw, 48px);
  --wrap: min(1160px, 100% - 2*var(--gutter-page));
  --gap-section: clamp(56px, 9.4vw, 128px);
  --gap-chapter: calc(var(--gap-section) * 1.6);
  --gap-in: clamp(12px, 1.25vw, 24px);
}
.wrap{ width:var(--wrap); margin-inline:auto }
.section + .section{ margin-block-start:var(--gap-section) }
.section--chapter{ margin-block-start:var(--gap-chapter) }
.chapter--dark{ --bg:var(--field-dark); --fg:var(--ink-on-dark) }  /* only custom properties change */
```
Bento from one unit: `grid-template-columns: repeat(3, minmax(0,1fr))`; rows use spans 2+1, 1+2, 1+1+1.
Edge-bleeding strip (clip the section, not the body): `.strip{ margin-inline: calc(50% - 50vw); overflow-x: auto; scroll-snap-type: x mandatory } .strip > *{ flex: 0 0 85%; scroll-snap-align: start }`. The 50vw offset adds the scrollbar width on desktop: verify no `horizontalOverflow`.
Void-proofing: hidden initial states exist only after script arms them, inside `no-preference` (MOTION-001): `@media (prefers-reduced-motion:no-preference){ [data-motion] [data-reveal]:not(.is-in){ opacity:0; translate:0 18px } }`. A bare `@media (scripting:enabled){.reveal{opacity:0}}` hides content when the observer never fires. Reserve `min-height` only on elements that have content.

## Failure modes
| Failure | Fix |
|---|---|
| One anatomy repeated (REF-014 x9, REF-004 x7, baselines) | COMP-003 labels; split, bento, scene, statement between |
| One gap everywhere (CV 0.04-0.10) | three tiers, chapter beat, or 3 or more scenes/flips |
| Container per section (1080, 1280, 960) | one `--wrap`, declared exceptions |
| 1760+ container or 600 px column on a product page without a reason | 1000-1216 default; wide only as stated archetype |
| Void of 600 px or more | content visible by default; static fallback for pins; QA-004 |
| Desktop zoomed out as mobile (REF-025) | re-author per section (RESP-004) |
| Hero visual ends in a straight cut at the fold | crop through the product, or inset with a radius |
| Rotated tape or break on every section | one or two breaks, one container |
| Horizontal overflow (baseline scrollWidth 1469 at 1440) | clip the section, `min-width:0` on grid children, no negative margin on rotated items |
| Fixed 120 px section padding at 390 | 48-80 px token |

## Checks
- COMP-003: section label list in order; longest identical run 2 or fewer (final value: no run of three); 4 or more labels on 8+ sections.
- COMP-001/006/002: dominant element named per 1080 px slice of `desktop-full.jpg`; dense/airy labels; field flips counted by slice luminance.
- LAYOUT-001: left and right edges of content in 6 or more sections within 8 px of `--wrap` at the 1440 capture.
- SPACE-001/002, DOM snippet: `[...document.querySelectorAll('main > section')].map((s,i,a)=> i? s.getBoundingClientRect().top - a[i-1].getBoundingClientRect().bottom : 0)` plus the padding tokens; max/min of gaps of 140 px or more at least 1.5; `--gap-section` in `:root`.
- RESP-006: `report.json` `horizontalOverflow` false and `overflowOffenders` empty at every viewport (`scrollWidth` shows the excess).
- RESP-004/005: at 390, H1, primary CTA and one proof element in the first 844 px; `smallTargetCount` 0; content width at least 342 px.
- QA-004: longest blank run 600 CSS px or less in the default-motion and `--no-js` full captures; `--reduced-motion` alone cannot catch an unfired reveal.
- NOT CHECKED here: tablet (834) behaviour of the 12 splits; rendered 390 result of the 7 declared-CSS sites; whether the 183 px gap scales the same at 1440; which of REF-010's 410-628 px gaps are designed. UNRESOLVED: re-capture the live URLs at 1440/834/390 in default motion and `--no-js` would settle all four.
