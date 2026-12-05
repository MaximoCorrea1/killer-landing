# Colour and Surfaces
> **Read when:** you choose the page field, accent budget, gradients, text-over-image contrast, depth, shadows, glass, a dark page or scheme, or the colour tokens. **Rules:** COLOR-001/002/003/005/007..013, SURF-001..006, SHADOW-001..005; gates A11Y-002 (contrast), COMP-002 (field flips), ART-004 (sky default), ILLUS-004 (texture). **Evidence:** references-db/research/color-surfaces.md (T1-T9, 3.4-3.6, 7, 13, 14).

**Corpus caveat.** 28 independent designs: 18 live pages (REF-001..018) plus 10 concepts (REF-020/030 re-crop 019, 022 = 002, 025 = 024, 026 has no hero). A curated gallery of 2024-2026 software launch pages: 12 of 18 live fields are white, 2 dark, skies blue. A share is a genre convention, not a law; contrast arithmetic and light direction do not depend on the corpus.

## Core idea
- Value carries hierarchy and legibility; hue carries identity. Vary value in two or three chapters, hold hue constant.
- Depth is one overhead light, shadows tinted by the ground, higher elevation = longer, softer, paler shadow.
- The baseline's defect is not warm paper or hue count: it gave one palette (field, type voice, accent) to two opposite briefs (n=2 runs). Choose and record a palette per brief.

## Decisions

### 1. Chroma budget and hue
| Quantity | Value | Kind |
|---|---|---|
| Chromatic area | median 13 %; 14 of 18 pages at 25 % or less (7 at 10 % or less, 7 at 10-25 %, 4 above) | observed, all pixels incl. screenshots |
| Hue sectors above 1 % area | 0 on 8 pages, 1 on 7, 2 on 3 (REF-008, 012, 018); never 3 | observed |
| Above 25 % | REF-005 cyan field, 006 ultramarine on black, 007 sky hero, 017 gradient hero: ONE hue family as the field, rest white or black | exception |
| Multi-hue | REF-012 (4 slabs), REF-004 (5 pastel mode tints) | exception, COLOR-011 |

- COLOR-001 (SHOULD): one hue family; chroma in at most three named zones (hero, one block, closing CTA); the rest on the neutral ramp. 25 % applies to neutral-shell pages; a hue-as-field page stays in one 60-degree band plus white/black.
- COLOR-002 (SHOULD, product/B2B palettes): one brand hue plus one functional hue (status, rating); black or white is the action colour when the brand hue is the field. Polychrome archetypes declare their own palette.
- COLOR-011 (CONSIDER, multi-mode products): constant L and C, hue carries the mode (Cap tints L .935-.956, C .019-.031).
- Calibration used all pixels (masking showcase bands moved shares -1.8 to +4.1 points, no pass/fail changed). Check chrome tokens in CSS, not pixels. BM-C broke the budget with six hue families.
- COLOR-010: colourful UI gets neutral chrome (REF-010, 011, 014, 016); neutral UI gets a hue-matched stage and CTA (REF-012, 006); a light screenshot on a light ground needs a hairline or ΔL step.

### 2. Field and chapters
- COLOR-003 (SHOULD): record `field: oklch(...) /* brief reason */`. Observed menu: white #fefefe-#eee (12 of 18), cool tint H 250-290 C .007-.011 (001, 004), faint warm C .005 (017), dark oklch(.14 .005 262) (010), saturated #31c0e3 (005). Warm paper (C .008-.023, H 78-91) is valid for craft, editorial, hospitality when the reason is written. Two unlike briefs sharing field + type + accent need a stated reason (ANTI-001).
- Field flips (COMP-002): 1-3 per page, max 3 (REF-012). Forms: black trust band (002), saturated closing card (001, 003), navy footer (017), dark stage panels (015). Layout side: `knowledge/layout-and-composition.md`.
- COLOR-005 (CONSIDER, atmospheric archetype only): first slice 45 % or more chromatic, slices 2-3 at 25 % or less, closing slice 50 % or more or a dark flip. Observed: 007 94/17/21..79, 008 68/25/3, 017 75/10/6..70/92.

### 3. Sky ramp: principle versus trend
**Durable:** (1) atmospheric perspective: value rises, chroma falls toward the horizon, hue drifts toward cyan as it lightens in 6 of 10 ramps (T4; 2 flat, 2 drift to violet or pink); a reversed ramp (019) reads as a lit floor and needs ink type; (2) value zones place the type: white in the deep zone, ink in the pale; (3) atmosphere at the edges, calm copy lane (HERO-012); (4) saturate the peak, release below; (5) occlusion gives depth without shadows; (6) sky only with meaning (travel, focus, flow).

**Trend (question it):** white type at L .70+; floating glass pill nav; double-stroke white cards with invented numbers; grids or beams under 10 % contrast; mirrored cloud banks; thin white weights with a glow. 15 of 28 designs carry the sky tag. ART-004 (AVOID, gated) governs the default.

### 4. Contrast is a value problem
White text needs background luminance Y 0.183 or less for 4.5:1 and 0.30 or less for 3:1 (`1.05 / (Y + 0.05)`), any hue.

| Text | Needs | OKLCH L of the lightest decile behind it |
|---|---|---|
| White, normal | 4.5:1 | about .57 or less (blue .567-.573; any hue .53-.59) |
| White, large (24 px+, or 18.66 px at weight 700+) | 3:1 | about .67 or less (blue .668-.675; any hue .64-.69) |
| Ink #0b1b33 on that blue | 4.5:1 / 3:1 | L .606 or more / .51 or more |

- Method = `scripts/capture.py`: text luminance at the 98.5th percentile of the box; background = the 60 % of pixels farthest in luminance from the text; report median and worst decile (10th percentile of that set); pass on the decile. `report.json` `contrast[]` has `size`, `mode` (`solid` exact, `sample` over imagery), `need`, `median`, `worst`, `fail`, `note`. A median-only audit passes REF-008 line 1 (3.10) that fails at 2.92. Glow and text-shadow never count. The tool skips nav states, footer, hover/focus and the dark scheme: compute those the same way (QA-006).
- Gate: A11Y-002 (MUST, WCAG AA at the worst decile, desktop and 390). COLOR-007 (SHOULD) aims an H1 over imagery at 4.5:1; 3.0-4.5 needs an Exceptions row in DESIGN-DIRECTION.md; a quiet headline half is exempt from the target (TYPO-009). Error is about ±0.3: do not defend a pass by 0.09.
- Worst-decile figures, H1 / sub: REF-017 5.39 / 4.75 pass (type zone L .42-.57); REF-007 4.21 / 2.98; REF-029 4.29, 3.41, 3.09 / 2.42; REF-008 2.92, 2.43 fail / 1.92; REF-033 2.44, 1.70 / 1.43; REF-019 1.58, 1.67. Dark-ink heroes 12.9-18.9:1.
- Fix order: (1) the zone's ink (7.9-9.5:1 on the failing skies); (2) move the text into the deeper zone; (3) a local scrim under the text only (20 % navy #132b5a lifts #66b6f5 to 3:1, 43 % to 4.5:1); (4) never a glow. Test glass labels on the lightest backdrop.

### 5. Depth regimes and surfaces
| Regime | Of 28 | REF |
|---|---:|---|
| Flat or near-flat | 12 | 001, 002, 006, 010, 012, 013, 016, 018, 021, 027, 031, 032 |
| Selective (nav, one hero object, one panel) | 8 | 003, 004, 011, 014, 015, 017, 023, 024 |
| System (shadow on every card) | 8 | 005, 007, 008, 009, 019, 028, 029, 033 |

- SHADOW-001 (SHOULD): one regime; a lone deviation needs a reason (REF-013's single hard black ellipse on a flat page reads as an accident). All 8 system designs are sky-tagged; no non-sky system page exists, so this is a genre cluster, not a cause. System depth suits cards floating over an image plane or gradient; on a plain field use value step and hairline.
- SURF-002 (SHOULD, light pages): ΔL .02-.05 first (REF-016 #efefef on #fefefe, .045), then hairline, then shadow.
- SURF-003: 1 px alpha stroke as an inset ring: light `oklch(0 0 0 / .06-.10)`, dark `oklch(1 0 0 / .06-.13)`, plus a 1 px top highlight on raised dark or glass objects (17 of 28 designs use 1 px hairlines).
- SURF-001 (SHOULD): radius ladder by size: control 8-12, chip 12-16, card 24-32, slab 36-60, pill 999. 25 of 28 designs have a 20-32 card radius (all 18 live); median 4 distinct non-pill radii. Card tier within ±4 px, at most 6 distinct, inner = outer minus padding (GENERAL). Sharp archetypes use a smaller ladder.

### 6. Shadow stacks
- SHADOW-002 (SHOULD): x offset 0, top edge clean, negative spread. All four profiled edges are top-lit (REF-004, 007, 015, 019): top 0-0.01, bottom 0.10-0.24, spread -16 to -24 px, offset 0.65-0.70 x blur in three fits (Vovy ships 0.38). Scope of the x-offset check: outer drop layers only (blur and y above 0); inset highlights, rings and glows are exempt (Dockset `inset 1px 0 1px`). Cluely's upper-left keycaps are a declared object exception; hard-offset styles declare one direction.
- SHADOW-003 (SHOULD): contact plus ambient per tier; elevation by blur, not darker colour: contact 1-3 px, card 20-24, panel 42, hero object 110, alpha .05 up to .40. WorkOS: five layers, offsets 3/5/10/18/44, blur 4/8/16/30/66, alpha .02-.05, indigo #110735; Cluely six. One large blur on a small card is the amateur signature.
- SHADOW-004 (SHOULD): tint toward the ground: 6 of 7 readable drop colours are tinted (WorkOS, Vovy #02508c, Cluely #798cb6, Dockset #201a30; Tripsy black); neutral on a neutral ground is right (REF-007, 015). UNRESOLVED: tint follows the ground (Vovy blue) or the brand (Dockset plum on light grey)? A controlled render would settle it.
- SHADOW-005 (SHOULD): glow from a light source in its own hue, low alpha, wide (Vovy `ht-bloom`, Cap `0 0 8px 1px / 0 0 28px 4px`, REF-006). Text glows (REF-011, 027, 029) compensate for about 2:1 contrast, which glow does not fix.

### 7. Glass with fallbacks
- SURF-004 (SHOULD): glass is mostly alpha, not blur: white alpha .14-.30 (019 .25-.30, 029 .15, WorkOS .16, Vovy .22), 1 px rim .45-.70, top light .50, blur 8-14 px with saturate 160-180 %; static blur 20 px at most (Vovy ships 22), animated 5. Over a smooth gradient blur adds nothing, so the fallback is a more opaque white.
- Order: opaque-enough base, enhance in `@supports`, revert under `prefers-reduced-transparency` and forced colours. Only 3 of 14 source sites ship the rule. Browser support: NOT CHECKED; base-first needs none.
- SURF-005 (AVOID as house style): glass only where content passes behind; one translucent level; name the backdrop. About 21 of 28 designs show translucency; only 5 blur real content (005, 007, 008, 009, 010).

### 8. Dark pages
- COLOR-008 (SHOULD, dark-technical): page oklch(.14 .005 262) = #08090b; plain tiers step ΔL .03-.04 (Dockset's dark scheme .07-.11 above an L .178 page; untested whether base lightness explains it); edge a 1 px stroke at L about .26 (#29272a). Text #fff / #9a9a9c (7.09:1) / #6c6d6f (3.85:1, large only; REF-010 uses it at 20 px regular and fails). Chrome monochrome; chroma in imagery and brand-faced cards (radial face core alpha about .7, glow in the same hue at .05-.10).
- SURF-006 (SHOULD): raise by lightness, edge with a ring (white .06), top light (white .10), tinted glow. **Raycast's card shadows are not a depth recipe.** `0 30px 50px /.40-.50` is inline on 11 of 17 gradient-faced store cards; on #08090b it lowers luminance by 1.02:1. Faces (1.2-1.6:1 at the core), ring and top light separate them. Framed windows use six black layers at alpha .035-.12 between a white .10 and a black .10 ring. A dark panel on a light page (REF-015) may carry the page's one deep shadow; there it shows.

### 9. Dark scheme and forced colours
- COLOR-012 (CONSIDER, WEAK INFERENCE: two sites, read in source, never rendered dark): a token swap, not an inversion. Dockset: `color-scheme: light dark`, 10 swapped tokens, 7 component overrides, per-scheme `theme-color`. Page #fff to #111; muted 4.98 to 10.60:1; faint 4.63 to 7.85; hairline 1.33 to 2.03; focus #3974d5 to #8bbcff; accents re-picked (#2877e4, #9364d9, #269d85 to #8bbcff, #b79bef, #6fc7ae). Near-miss: #22a0fa on #213742 at 12 px is 4.42:1. Cap's 4 dark blocks are boilerplate plus a `color:#000` pin: a half-switch. Ship the swap or pin the page light on purpose; raster art is not inverted, so decide on a dark variant.
- COLOR-013 (SHOULD): forced colours replace colours and drop shadows (GENERAL, not fetched), so shadow-only or one-step boundaries vanish. 3 of 6 source sites ship rules (Artec gradient text to `currentColor`; Cluely transparent 2 px outlines; Dockset native radios); none covers shadow-only separation or glass. Absence is not proof of failure.
- NOT CHECKED: colour-blind safety of status pairs; any ramp at 390 px (text wraps over a different part: re-measure).

### 10. Tokens
COLOR-009 (SHOULD): neutrals as one OKLCH ramp, C .002-.012, hue from the brand family, hex fallbacks, four text tiers; components use tokens only (at most 10 neutral tokens); each tier's contrast documented. C 0 is fine for a clinical look.

## How it changes by archetype
| Archetype | Decisions |
|---|---|
| Quiet Product Stage | neutral shell 3-9 % chroma; black action; selective depth; one dark band |
| Sky and Glass | hero 45-94 % chroma; value zones; system depth, tinted shadows, glass with fallback; ink type if pale; ART-004 reason |
| Scene as Place | picture supplies palette, UI white or ink; scrim `oklch(.2 .03 260 / .4)` lifts #5aaaed from 2.5 to 5.0:1 |
| Flat Slab and Paper | closed palette, constant L/C (COLOR-011); action #fc3e0c: white on it 3.60:1 (large or bold), #111 on it 5.25:1 |
| Object Stage | selective depth; dark stage #0a0a0a/#111 on a light page |
| Typeset / Printed Ephemera (general) | paper L .93-.98, C .005-.03; ink L .22 or less; one or two spot inks at C .12-.22, as text only if 4.5:1 (A11Y-002), else fill or rule; flat fills, no shadow; grain opacity .08 or less; no sepia by reflex. GENERAL RECOMMENDATION, no corpus |
| Editorial Luxury, Maximalist, Blueprint, Documentary (general) | luxury: field L .96-.98 C .008-.02, accent C .12 or less; maximalist: 4-6 hues at L .80-.88, C .10-.16; blueprint: hairline 8-14 % white on L .14; documentary: text lane L .18 or less. GENERAL RECOMMENDATION |

## Recipes
```css
:root{ /* hex fallback first, OKLCH after; hue follows the brand family */
  --n-0:#fcfdff;--n-0:oklch(.995 .002 255);  --n-50:#f5f7f9;--n-50:oklch(.975 .004 255);   /* page */
  --n-100:#edf0f4;--n-100:oklch(.955 .006 255);  /* card on page, ΔL .02 */
  --n-200:#e3e7ec;--n-200:oklch(.925 .008 255); /* hairline */
  --ink-1:oklch(.317 .012 255); --ink-2:oklch(.448 .012 255); /* 12:1, 7:1 */
  --ink-3:oklch(.551 .012 255); --ink-4:oklch(.650 .012 255); /* 4.5:1 smallest body grey, 3:1 large */
  --sky-top:oklch(.56 .20 262); --sky-mid:oklch(.72 .12 252); --sky-low:oklch(.88 .05 245); --sky-hz:oklch(.96 .012 250);
  --ink-sky:oklch(.22 .05 262);
  --r-ctl:10px; --r-chip:14px; --r-card:28px; --r-slab:40px; --r-pill:999px; --pad-card:12px; --r-inner:calc(var(--r-card) - var(--pad-card));
  --sh-c: .2 .02 255;
  --sh-1: 0 1px 2px oklch(var(--sh-c) / .12);
  --sh-2: 0 1px 3px oklch(var(--sh-c) / .22), 0 12px 22px -12px oklch(var(--sh-c) / .24);
  --sh-3: 0 28px 42px -20px oklch(var(--sh-c) / .17), 0 2px 6px oklch(var(--sh-c) / .06);
  --sh-4: 0 72px 110px -24px oklch(0 0 0 / .40);
  --sh-tint: 0 18px 48px -16px oklch(.38 .09 255 / .32); /* coloured ground */
}
.hero{background:linear-gradient(180deg,var(--sky-top) 0,var(--sky-mid) 45%,var(--sky-low) 80%,var(--sky-hz))}
.hero h1{color:#fff} /* only inside the --sky-top band; below it use --ink-sky */
```
Shadow tokens were rendered in Edge on `--n-50` (darkness within .03 of the measured profiles). Dark ramp: `oklch(.14 .005 262)` page, then L .17, .20, .24, line .27.

Glass (the base is the fallback):
```css
.glass{ background:oklch(1 0 0 / .72); border:1px solid oklch(1 0 0 / .6);
  box-shadow:inset 0 1px 1px oklch(1 0 0 / .5), 0 8px 24px -8px oklch(.38 .09 255 / .25) }
@supports (backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px)){
  .glass{ background:oklch(1 0 0 / .22); -webkit-backdrop-filter:blur(14px) saturate(160%); backdrop-filter:blur(14px) saturate(160%) } }
@media (prefers-reduced-transparency:reduce){ .glass{ background:oklch(1 0 0 / .94); -webkit-backdrop-filter:none; backdrop-filter:none } }
@media (forced-colors:active){ .glass,.card{ background:Canvas; border:1px solid CanvasText; box-shadow:none } .gradient-text{ -webkit-text-fill-color:currentColor; background:none } }
```
Dark scheme: `:root{color-scheme:light dark}`, one `@media (prefers-color-scheme:dark){:root{--page:#111;--ink:#f5f5f5;--accent:#8bbcff}}`, a `theme-color` meta per scheme.

## Failure modes
| Failure | Fix |
|---|---|
| White H1 or sub on pale sky, glow as rescue (REF-019, 027, 033, 008, 029 line 3) | ink in the pale zone; white only at L .57 or less; scrim; no glow |
| Same warm field + serif + accent for unlike briefs | record the field per brief (COLOR-003, ANTI-001) |
| New saturated background or hue per section | one hue family; chapters by field flip |
| One wide blur on a small card; black shadow on coloured ground; mixed regimes | layered, tinted, x 0, one regime |
| Glass on glass, blur over flat colour, no fallback | base-first, one level |
| Black card drop as the only separation on #08090b | ring, top light, tinted glow, ΔL steps |
| Dark block with `color:#000` pinned; light accents on dark | token swap, re-picked accents |
| Grids or beams with no job | remove, or give a job (ILLUS-004: grain 4-8 % over the gradient only) |

## Checks
- A11Y-002: `contrast[]` has no `fail: true` at desktop and 390; each `note` entry judged by eye; nav, footer, hover/focus, dark text computed. NOT VERIFIED if the capture could not run.
- COLOR-007: at the lightest decile behind white type Y is 0.183 or less; ramp L rises and C falls at 4 / 50 / 96 % of hero height.
- COLOR-001/002/005: CSS names at most three accent hue angles (grep `--accent*`, `--brand*`, `--mode*`); the direction lists the chroma zones. Pixel share: `python scripts/palette_audit.py <qa dir>/<run>/desktop-full.jpg` (chromatic % overall and per viewport slice, hue families — the study's definitions).
- SHADOW-001/003/004: list every outer `box-shadow` layer by element class (DOM over `getComputedStyle`); flat = 0 cards, selective = nav + 1-2 objects, system = every card of a class; shadow hue within 30 degrees of the ground when ground chroma exceeds .02. SHADOW-002: only drop layers need x 0.
- SURF-002/006: card and parent backgrounds (OKLCH) differ by ΔL .02-.05, or a 1 px ring of alpha 0.06 or more exists; on dark, a ring or 1.15:1 face-to-page luminance without the black drop.
- SURF-004: base, `@supports` and reduced-transparency blocks exist; label 4.5:1 with `backdrop-filter: none`.
- COLOR-012: `python scripts/capture.py <url> out-dark --viewports desktop,mobile --dark`: no `contrast[]` fail; both `theme-color` metas; no hard-coded colour outside tokens.
- COLOR-013: `--forced-colors` run: every `focus_pass` stop shows an indicator; crops show an edge on every card, button, input, glass surface; or a `forced-colors` branch per shadow-only or glass class.
- NOT CHECKED: grain amplitude; dark and forced-colors rendering of any recipe here.
