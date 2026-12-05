# Hero and navigation systems
> **Read when:** choosing a hero structure, laying out the first viewport, designing the nav, or keeping text legible over imagery. **Rules:** HERO-001/002/003/005/006/007/008/012/014/015/018/019, NAV-001..005/007, A11Y-002, COLOR-007, TYPO-003/005/018/019, COMP-004, ART-002/004. **Evidence:** references-db/research/hero.md (sections 1b, 3, 4, 5, 8; read its corrections log first), references-db/research/typography.md section 1b.

Corpus caveat: 28 independent heroes, curated premium software/app pages (24 centred, 14 atmosphere-first, 2024-2026 English SaaS), no failed or generic heroes, no mobile captures, no e-commerce, publisher, local-service or enterprise suites. Counts describe what survived curation, not what causes conversion. Mobile statements are source CSS or GENERAL.

## Core idea
A hero answers three questions in one glance: what is it, is it real, what do I do. Structure follows the assets and copy you can really supply, not the template of the moment. Memorable heroes own one non-UI picture or one type move; competent heroes without it read as the same page. Legibility over imagery is a measured gate, not a taste call.

## Decisions

### 1. Brief to structure (HERO-001: record the pick, the three inputs, one rejected alternative)
Inputs: headline length, strongest asset you can really supply, how much the audience reads before acting.

| Brief signal | Structure | Basis |
|---|---|---|
| Headline up to ~7 words; a wide product UI is legible at 60 % of viewport width and is the differentiator | A stack-over-stage, centred | corpus: 12 live pages (curated) |
| Headline or sub needs more than 2 short lines, a list, a definition | D split, left-aligned | corpus: 001, 006, 021 left-aligned; reading measure is general |
| One owned object, hand-held device or directional photograph | D or F; object crosses the lane edge | corpus: 006, 021 (D), 015 (F) |
| Voice is the product (campaign, agency, editorial, event) | E type-as-image | corpus: 005 only (n=1) |
| Product is a kit of small pieces | B orbit, only with pinned-stage choreography and a static fallback | corpus: 016 (motion-dependent), 029 (concept) |
| Known audience, brand feeling first, art-directed image owned | C mood field with copy-lane scrim | corpus: 010 plus concepts |
| Audience reads before acting (finance, developer, health, enterprise) | D left-aligned with a proof column next to the CTA | GENERAL: no corpus hero does this; corpus fintech (5) and health (2) are mostly centred |
| Long-word languages, user-generated headlines | left-aligned | GENERAL: no multilingual corpus page |
| Action is typing or a store install | input CTA with submit inside the field; store badge as primary | corpus: 011, 019, 031, 032; 013, 024 |

A centred stack is allowed with a recorded reason (HERO-001 MUST); left alignment is not a default either (HERO-002). If two briefs with different audiences yield the same structure, justify it.

### 2. Taxonomy (counts over 28; geometry observed at 1920 unless stated)
| Pattern | n | Geometry | Communicates | Works when |
|---|---|---|---|---|
| A stack-over-stage (A1 framed screen, A2 device-led, A3 panel/grid/card) | 16 | H1 52-108 px (median 80), 25-47 % vw wide (median 31 %), top at 0.11-0.29 vh (median 0.19); stage 1000-1340 px wide, top 0.46-0.73 vh (median 0.54) | "it already works, here it is" | screen is the differentiator, UI legible when cropped |
| B orbit | 2 | headline block at 0.43-0.45 vh; 3-9 cards ring it; object area ~14 % of viewport | modular kit, delight | each object is a real product fragment and a settled end state exists |
| C mood field | 5 | H1 25 % wide, top 0.35; product below the fold or a token card | brand feeling, confidence | audience knows the category; image is owned |
| D split with object | 3 | headline lane 28-31 % vw, object 29-45 % vw, fully inside the fold | one precious thing, editorial reading | copy runs long; object has direction or a hand |
| E type as image | 1 | 100-190 px, 55-65 % vw, 1-3 words | voice is the brand | the promise is one short phrase; calm surround |
| F centred hero-object | 1 | object 435x400 hung from the top edge; content ends at ~0.65 vh | craft, one object people recall | you can own a bespoke object |

Modifiers (any structure): container (inset rounded panel 8 of 28, HERO-014: only when the field is a slab; radius 24-32, page colour visible on all four sides) · CTA mode · proof slot (COPY-005) · in-hero interaction (5 of 18 live; INTERACT-004: each state shows distinct real content, first state complete without JS).

A1 crops pass through repeating rows or a device edge. A2 phone ~300-340 px wide, satellites carry the width, fade the phone into the field. A3 is strongest when it changes state.

### 3. Focal point and eye path
- One dominant mass (HERO-003, MUST): largest direct visual block's `getBoundingClientRect()` area at least 1.5x the second (E: the H1 box; B: the headline is the focal point). Corpus visual:text ratio median 1.95, range 0.4-4.8 (image estimate, +-15 %): 1.3-3.5 is a sanity band for A and D, not a gate.
- Order: headline, then CTA, then stage. In A the CTA-to-stage gap is 63-151 px (median ~90); above ~150 px claim and proof disconnect (002, 004, 017).
- The primary CTA is the highest-contrast small element, never a second mass. Unguided baselines failed here: card 565x605 vs text 540x506, two equal 49 px buttons.
- Split heroes (HERO-015, archetype D): object at least as heavy as the text block, one edge bleeding past the lane or container, 80 px or more between sub and object (006's 30 px is a defect).

### 4. Fold strategy
| Quantity | Value | Kind |
|---|---|---|
| Primary CTA bottom at or above the viewport bottom at 1440x900, 1280x720, 834x1194, 390x844 | hard gate, every archetype (HERO-005) | general |
| A: headline top | 80 px to 0.30 vh | observed band; warning needing a reason |
| A: CTA bottom | at or below ~0.62 vh; corpus median ~0.45 | observed |
| A: visible stage | design target 30-45 % vh; gate max(180 px, 22 % vh) at the capture set (HERO-006) | design target; corpus median 494 px (46 %) at 1080, 314 px (35 %) at a literal 900, 3 of 12 show a rim only |
| Closed hero: next section peeks 60 px or a cue of 44 px+; empty band under last element 12 % vh or less (HERO-007) | | GENERAL |

Why the cut works (reasoning, no conversion data): a cropped object implies continuation and puts claim and proof in one glance. Cut through repeating structure or a device edge, never through the stage's only title; soften with a mask or mist (013, 009). 11 of 18 live pages cut a product visual at 1080.
A closed hero is right for B, C, E, F and for D when the whole object is the point; give it HERO-007 treatment (corpus dead zones: 379 px on 015, 180 on 005, 126 on 010). The Dockset arrow is a skip link out of a pinned 260svh stage, not a fold cue.
A real 1080p browser viewport is about 940-970 px tall (general knowledge, not measured). Clamp hero height (`min(100svh,1080px)`) on ultra-wide screens, never the content.

### 5. Navigation (NAV-001: choose by field and destination count; the pill is one option)
| Pattern | Live n=17 | Use when |
|---|---|---|
| Transparent bar, 64-88 px | 8 | light or flat field; 3-5 links (12 of 17 navs; 7-12 only for multi-surface products) |
| Floating pill, 52-64 px, 12-24 px from top, 25-63 % vw, 5 links max | 7 | atmospheric or image field, or an inset hero (NAV-003 bands apply only after choosing it) |
| Full-width bar 68-76 px | 2 | 7+ destinations, or an inset panel below |
| None | 1 | type-led pages |

- Pills are grouping shapes: all 7 live pills sampled differ from their field by 1.00-1.26:1; the nested CTA carries contrast. Separate by edge (NAV-005): `border:1px solid rgb(0 0 0/.08);box-shadow:0 1px 2px rgb(0 0 0/.06),0 8px 24px rgb(0 0 0/.06)`. A dark pill is an object only at 7:1 or more (023 17.6, 033 ~7).
- Nav CTA (NAV-002): 14 of 17 carry one; it repeats the hero action in 11 and is the only action where the hero has none (001, 014). 30-48 px tall (hit area 44, A11Y-007), same label verb as the hero button (COPY-003), fill and radius from the brand. Source radii: Cap 10 px, Dockset 11 px, Cluely 12 px; none is a pill. Login is a text link or outline.
- Links over atmosphere need 4.5:1 (NAV-004, MUST): Artec 3.1, Portal 3.3, Cluely 4.4 fail. Fix by dark ink, a darkened nav lane, or a 60 %+ white glass pill with dark text; glass per SURF-004 (blur 20 px or less, `prefers-reduced-transparency` and forced-colours fallbacks).
- Mobile (NAV-007, GENERAL): logo, CTA, 44 px menu button, one row at most 64 px; CTA visible without opening the menu.
- Sticky and hide-on-scroll behaviour: UNKNOWN from stills. UNRESOLVED: whether the pill beats a bar on conversion; an A/B or session data would settle it.

### 6. Contrast over imagery (A11Y-002 is the only gate)
- A11Y-002 (MUST): normal text 4.5:1; large text 3:1 (24 px+, or 18.66 px+ at weight 700+); measured at the worst decile of the rendered background (`contrast[].worst` in report.json), per line, at desktop and 390. Median is reported beside it and is a lower bound on failures. Glow and text-shadow never count.
- COLOR-007 (SHOULD): aim the H1 over sky, gradient, photo or video at 4.5:1; a value between 3.0 and 4.5 needs a row in the direction's Exceptions.
- White-text arithmetic: contrast = 1.05 / (L_bg + 0.05). 4.5:1 needs background luminance L <= 0.183 (#767676); 3:1 needs L <= 0.30. For a saturated blue near hue 215: #2173e6 4.51, #5896ec 3.0, #5aaaed 2.5, #b4d7f5 1.5.
- Corpus: of 11 light-text heroes measured, 9 fall below 4.5 at the median and 4 below 3 (019 1.75, 033 2.43, 027 2.97, Cluely line 2 2.5). Cluely's H1 fails 3:1 (2.96 and 2.50 median; 2.92 and 2.43 worst decile). The sub measured lower than its own H1 in all 6 pairs.
- Fix order: (1) dark ink on pale atmosphere (021-024: 12.9-18.9:1; #0b1b33 on #b4d7f5 = 11.5); (2) grade the copy lane deep (L at or below 0.18), lighten toward edges and bottom; (3) local scrim, e.g. navy `#0a1f4d` at 40 % lifts #5aaaed from 2.5 to 5.0 (arithmetic checked); #b4d7f5 needs ink instead.
- Copy lane (HERO-012, MUST): no card, cloud, object or texture overlaps any H1, sub, nav or CTA line box (029 line 3 reached 1.35:1 worst; 005 cloud hides an "n"). Check per line; contrast degrades down a block. Verify sub, nav links and micro-line, not only the H1.

### 7. CTA geometry (HERO-008 MUST, HERO-019 SHOULD)
One filled primary (computed background alpha above 0.5 or gradient); a second action is outline, ghost or text. 44-56 px tall (corpus median 48, range 36-70), radius from the brand family, fill from the field (near-black 11, brand hue 8, white 5 on saturated fields). At most 2 body buttons (0 of 28 had 3+; survivorship). Focus ring 3:1 (A11Y-003): WorkOS's `#0003` outline is ~1.6:1 on white, the counter-example.

### 8. Memorable versus generic (hypotheses, not findings)
Evidence is two unguided baselines against hand-picked best heroes: it shows what the baselines lack, not what causes memorability. Apply as checks:
1. One owned non-UI picture or one type move (ART-002): Cap's painted wallpaper, Butter's keychain, Portal's painted hill, Bevel's iridescent streak, dusk bot's pixel sky and inline sprite; type moves: mascot in the headline (003), serif italic second line (004), toggle as a word (007, TYPO-024), 190 px words (005). Stock imagery fails; a hero of rebuilt UI cards on a flat field is ANTI-005.
2. One frame break (COMP-004): the stage crosses the fold, container edge, lane edge or nav (015 object behind the nav pill, 021 aircraft crossing the panel).
3. Decoration carries a meaning (Portal dusk, train window), not lilac and peach discs.
4. Proof near the CTA is specific (rating counts, live counter), or absent on purpose.
Machine checks: largest visual block at least 1.5x second; at least one hero element rect crosses the fold, container or lane; the asset manifest lists an owned hero element (file, source, licence). Judgement, not a gate: swap two briefs and see whether the description survives.

### 9. Corpus bias to correct for
Centred stacks reflect wide-UI software and a 2024-2026 launch-page lineage; they map to mobile easily and can hide weak art direction behind symmetry. Both baselines chose left splits and were forgettable, while the four non-centred corpus heroes (001, 005, 006, 021) are among the most distinctive, so alignment does not separate generic from memorable. Sky plus glass plus pill nav is a trend (ART-004 gates the sky default). Do not choose centred, cropped, pill or near-black because the corpus did.

## How it changes by archetype
Starting points mapped by judgement (GENERAL), not corpus rules; the direction overrides them.
| Archetype (knowledge/archetypes.md) | Structure and fold | Nav | Contrast approach |
|---|---|---|---|
| Quiet Product Stage | A, centred, stage peeks | bar or edge-separated pill | flat ink, passes easily |
| Sky and Glass Atmosphere | A or C; sky owned, lane graded | pill over sky only with NAV-004 fix | ink or scrim; ART-004 reason required |
| Scene as Place | C or A3 with a scene frame | pill or bar | scrim; scene keeps a calm lane |
| Night Stage | C; product below fold allowed, mood slab above | bordered dark pill (1.03:1 plus border) | light on near-black; check glow regions |
| Flat Slab and Paper | A3 panel, or D | bar | ink on slab |
| Object Stage on Neutral | F or D; object breaks frame | detached pills (015) | ink on neutral |
| Playful World | D or A2; mascot or inline object | bar with brand-radius CTA | check hue fields per line |
| Playful Maximalist (no corpus) | D or A2 with a mascot or sticker cluster from one shape system; the headline keeps a calm lane; GENERAL | bar with brand-radius CTA | ink on a pale lane or check each saturated field at the worst decile (A11Y-002) |
| Editorial, Swiss, Documentary, Blueprint (no corpus) | D left-aligned or E; GENERAL | bar or none | ink |
| Typeset / Printed Ephemera (no corpus) | E or a printed-object hero (menu card, label, receipt, specimen) set in type and rules; the object's top edge can sit above the fold as its own "peek"; GENERAL | text-only bar or the object's own header | ink on paper; no imagery to fight |

## Recipes
**A stack over stage** (H1 per `knowledge/typography.md`):
```css
.hero{padding-top:clamp(88px,13svh,150px)}                 /* no min-height: the stage must cross the fold */
.copy{max-width:clamp(480px,34vw,700px);margin-inline:auto;text-align:center;min-height:calc(100svh - var(--peek))}
:root{--peek:clamp(200px,34svh,420px)}                      /* design target, tune per page */
.stage{margin-top:clamp(56px,6svh,96px);width:min(100% - 2*var(--gutter),1160px);
  mask-image:linear-gradient(#000 70%,transparent)}         /* soft cut */
```
**C mood field with lane scrim**
```css
.hero{position:relative;min-height:min(100svh,980px);display:grid;place-items:center;isolation:isolate}
.hero::before{content:"";position:absolute;inset:0;z-index:-2;background:var(--field)}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;
  background:radial-gradient(60% 45% at 50% 42%,rgb(10 31 77/.4),transparent)}  /* re-measure after tuning */
```
**D split, object out-weighs copy**
```css
.hero{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);align-items:center;min-height:min(100svh,1000px);column-gap:80px}
.hero .object{margin-right:calc(-1*var(--gutter));scale:1.08}
```
**E type as image**: `h1{font-size:clamp(3rem,9.5vw,12rem);line-height:.88;letter-spacing:-.045em;overflow-wrap:anywhere}` plus `.inline{display:inline-block;height:.82em;vertical-align:-.08em}` for an inline object (TYPO-019/024).
**F object**: `.object{position:absolute;top:0;left:50%;translate:-50% -4%;width:clamp(220px,23vw,440px)}` `h1{margin-top:clamp(180px,38svh,420px)}`.
**B orbit** needs a pinned-stage choreography (killer-motion MOTION-010). Fallback to copy: Dockset's reduced-motion and short-viewport layout is `.hero-scroll,.hero-stage{display:contents}` with particles hidden, a static preview and a 44 px skip link out of the pinned stage. Drift amplitude is NOT verified.
**Mobile re-authoring (HERO-018, MUST; GENERAL composition)**: separate 390 composition, never a scaled desktop. Stack text first. H1 per TYPO-018 (source 34-56 px, 3 lines target). CTA full width or 44 px+ tall, bottom above y 844. A: crop the stage to the one interaction that proves the claim, stage top at or above ~62 % of 844. B: 3-4 card scroll-snap strip or drop it. C: cap field at 100svh minus nav, re-crop art, keep scrim. D: object second, 85-100 % wide, cropped. E: size by vw (13-16vw), line-height 0.9, 3 lines. F: object 55-65 % wide. Production sites re-author per breakpoint (Rayon ships a separate mobile hero video; Dockset shortens its stage to 190svh at 759 px).

## Failure modes
| Failure | Fix |
|---|---|
| Stage shows only a rim at 900 px high (004, 011, 007) | `--peek` custom property; test the capture set |
| Stage empty, blurred or tiny-text at the crop (012, 011, 008) | real, legible content at the crop; first readable element above the fold |
| Dead zone below the CTA (015, 010, 005) | HERO-007 cue or lift the next section |
| White H1 on mid sky (019, 027, 033, 008) | section 6 fix order; ink first |
| Card or cloud overlaps text (029, 005) | HERO-012 lane |
| Equal-weight columns and buttons | HERO-003/008 |
| Interactive stage that does not change state | INTERACT-004 or remove the affordance |
| Pinned stage with no skip or reduced-motion layout | MOTION-012 plus static fallback |
| Desktop composition scaled to 390 | HERO-018; overflow check at 390 |

## Checks
- `report.json` all four viewports: CTA `rect.bottom <= innerHeight` (HERO-005); `contrast[]` no `fail`, worst decile noted for H1, sub, nav (A11Y-002, HERO-012, NAV-004); `horizontalOverflow` false and `smallTargetCount` 0 at 390 (HERO-018, A11Y-007).
- DOM at 1440x900 and 390x844: largest hero block at least 1.5x second (HERO-003); exactly one filled hero button (HERO-008); button height 44-56 (HERO-019); no non-text hero rect intersects a text line box (HERO-012); visible stage at least max(180 px, 22 % vh) for A (HERO-006); H1 lines per TYPO-005.
- `--reduced-motion` and `--no-js` captures show the stage content, not an empty panel (MOTION-011, QA-004).
- Nav: pill bounds visible, fill-to-field ratio stated (NAV-005); CTA label equals hero label (NAV-002); links 4.5:1 at top and scrolled states (NAV-004).
- Direction file names structure, three inputs, rejected alternative, the one owned picture or type move, and any Exceptions row (HERO-001, ART-002).
- NOT CHECKED: conversion effect of any choice; real mobile wrapping of source H1s; nav sticky behaviour.
