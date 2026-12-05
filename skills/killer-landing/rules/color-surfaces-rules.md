# Colour, surfaces and depth rules (COLOR, SURF, SHADOW)

Scope: palette and chroma budget, neutral ramp, dark and forced-colour schemes, radii, hairlines, glass and elevation. The contrast gate itself is A11Y-002 (engineering-rules.md); COLOR-007, SURF-004 and SHADOW-005 point to it. Source study: `references-db/research/color-surfaces.md` (tables T1-T9; `study §n`, `OBS-...`, `A1..A6 principle n` citations in `Evidence:` resolve to `references-db/research/<domain>.md`). Counts are over the 28 independent designs (REF-020/030 re-crop 019, REF-022 = 002, REF-025 = 024, REF-026 has no hero), not the 33 images. Corpus caveat: the corpus is a curated, survivorship-biased sample of premium English software pages (centred, blue, glassy); a share such as "25 % or less chroma" or "12 of 18 live pages white" describes that gallery's genre and era, so share-based rules are SHOULD or CONSIDER and carry that scope; rules resting on WCAG arithmetic or on physics (light from above) do not. Number kinds: `baseline`, `contextual`, `observed` (measured on a REF, not a law), `exception`. Pixel-share checks need `scripts/palette_audit.py` (shipped; run it on a full-page capture). Product screenshots count as chroma in pixel share, so the CSS and judgement checks stay the gate when they disagree. `scripts/capture.py --dark` and `--forced-colors` emulate the two schemes.

Retired: COLOR-004 → COMP-002 (chapter field flips are one chapter-marker rule in the layout file)
Retired: COLOR-006 → A11Y-002 (one contrast gate; the H1 4.5:1 target stays here as COLOR-007's SHOULD)
Retired: SURF-007 → ILLUS-004 (texture and decoration merged into one rule)
Absorbed: A11Y-005 and NAV-006 → SURF-004 (glass fallbacks and sticky-nav use).

---

## COLOR

### COLOR-001 · Budget the chroma: one hue family, bounded zones
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Spend chroma in at most three bounded zones (hero, one block, the closing CTA) drawn from ONE hue family; if the brand hue IS the field, keep everything else white or black.
- **When to apply:** Any page whose brand has one dominant colour; decide before choosing section backgrounds.
- **Why:** Chroma is read against its surround; 87 % neutral makes 13 % chroma the first thing the eye lands on, and one hue family reads as identity where several read as assembly. Grade note: The counts are measured on 18 live captures; the band thresholds are fitted to a survivorship-filtered gallery.
- **Implementation:** Name the three zones in the design notes before coding. Surfaces outside them use the neutral ramp (COLOR-009). Hue tokens: one `--brand-*` family, one `--ok`/`--warn` for status.
- **Constraints:** On neutral-shell pages (archetype: neutral-shell) keep at least 75 % of the page area near-neutral, chromatic pixels at 25 % or less (observed median 13 % over 18 live pages of a curated gallery: a genre convention). Hue-as-field pages (cyan field REF-005, ultramarine-on-black REF-006, saturated sky hero REF-007, mesh hero REF-017) exceed 25 % legitimately; they must still stay inside one hue family (60 degree band in HSV) plus white/black. The calibration counted all pixels of the full-page capture, product UI and photographs included; a section-band-masked rerun on the 18 live pages moved shares by -1.8 to +4.1 points and changed no pass/fail. A product whose own UI is saturated counts against the budget.
- **Anti-pattern:** A different saturated background per section; five pastel icon colours plus a brand colour in the UI chrome (BM-C: six hue families).
- **Validation:** CSS: custom properties name at most three distinct accent hue angles (grep `--accent*`, `--brand*`, `--mode*`); the direction lists the three chroma zones; the fold crop is inspected for hue families (judgement). Optional pixel check, valid only with `scripts/palette_audit.py` (run on `<qa dir>/<run>/desktop-full.jpg`): share of pixels with HSV S >= 0.12 and V >= 0.12 is 25 % or less on neutral-shell pages; above 25 % pass only if 80 % or more of the chromatic pixels fall in one 60 degree hue band.
- **Evidence:** REF-001..018 (study T1: chromatic % median 13, 14 of 18 at or below 25 %, top-two-slice concentration 63-89 % on 10 pages) · OBS-010-036, OBS-016-034, OBS-012-040, OBS-006-037 · A1/A3/A4/A5 candidate principles 1
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COLOR-009 · conflicts-with COLOR-011 (resolution: COLOR-011 only when each hue carries a named mode)

### COLOR-002 · Cap the accent hues in UI chrome at two
- **Priority:** SHOULD
- **Scope:** context: product or B2B software palettes; playful polychrome archetypes declare their own palette
- **Instruction:** Allow one brand hue plus at most one functional hue (status or rating) in buttons, chips, links, icons and rules; black or white serves as the action colour when the brand hue is the field.
- **When to apply:** When defining the token set and again when reviewing the fold capture.
- **Why:** Every extra hue splits attention and weakens the brand mark; the corpus pages that read premium stay at 0-1 accent hue at 1 % area. Grade note: The counts are measured; the cap of two is an inference.
- **Implementation:** `--accent` (brand), `--accent-ink` (text on it), `--ok` (status). Gold laurels and orange stars count as the functional hue, not extra brands.
- **Constraints:** Multi-mode products may assign one hue per mode under COLOR-011. The calibration counts all pixels, so colours inside product screenshots are counted (study s.1); a CSS-level check of chrome tokens is the cleaner test for UI chrome.
- **Anti-pattern:** Coral, butter, lilac, peach, leaf and sky all appearing as UI accents (BM-C); rainbow icon sets in the chrome.
- **Validation:** CSS: at most 3 distinct accent hue angles among custom properties (grep `--accent*`, `--brand*`, `--mode*`); buttons, chips, links and icons resolve to the brand hue plus at most one functional hue (judgement on the fold crop). Optional pixel check, valid only with `scripts/palette_audit.py` (run on `<qa dir>/<run>/desktop-full.jpg`): 30-degree hue sectors with S >= 0.35 covering at least 1 % of non-blank area: 1 or fewer (observed: 15 of 18 live pages).
- **Evidence:** study T1 (accent sectors 8 / 7 / 3 pages with 0 / 1 / 2 at 1 %) · OBS-007-022 · BM-C `styles.css` custom properties (benchmarks/runs/BM-C-baseline) · RED R7
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COLOR-001

### COLOR-003 · Choose the page field from the archetype and brief, and record why
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Pick the page field (white, tinted white, warm paper, dark, saturated) from the archetype and brief, record it as an OKLCH token with a one-line reason, and do not hand two unlike briefs the same field, type pairing and accent by default; no field (warm paper included) is penalized for being the field.
- **When to apply:** First colour decision of every build.
- **Why:** The field sets the whole mood and is the cheapest differentiator. The unguided baseline gave the same warm paper field to a premium AI brief and a playful consumer brief (n=2 runs): the failure is one default palette for opposite briefs, not warm paper. The corpus mix (12 of 18 live pages white, 1 faintly warm) describes a gallery of software launch pages and is a menu, not a verdict on any field. Grade note: Corpus counts and baseline tokens are measured; that the baseline's sameness generalises beyond two runs is weak; the brief-to-field menu is inferred. Curated sample, not a base rate.
- **Implementation:** Reference menu (observed on the live pages): neutral white #fefefe-#eee (12 of 18), cool tint H 250-290 C 0.007-0.011 (REF-001, REF-004), faint warm C 0.005 (REF-017), dark oklch(.14 .005 262) (REF-010), saturated #31c0e3 (REF-005). Warm paper (C 0.008-0.023, H 78-91, the baseline's choice) is a valid menu item for craft, editorial, hospitality or wellness briefs and for any brief where the reason is written down. Put `field: oklch(...)  /* reason */` in the token file.
- **Constraints:** Corpus rarity is not a reason to avoid a field; pair the field with a type voice and accent that follow the same brief (COLOR-009 ramp hue follows the brand family).
- **Anti-pattern:** `--bg:#F6F4EE` plus a serif display copied unchanged into every brief (BM-A, BM-C); picking the field because it is the modal corpus value without a brief reason.
- **Validation:** The direction states the field token as OKLCH with a one-line brief reason; ANTI-001 checks the field-type-accent triple against the default signature. Fail: no recorded reason.
- **Evidence:** study T1 modal fields; study s.9 (n=2 baselines) · references-db/research/RED-baseline-observations.md R1, R2 · BM-A/BM-C `css/styles.css` tokens
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COLOR-009, BRAND-001, BRAND-004 · related ANTI-001

### COLOR-005 · Peak the chroma in the hero, release below, bookend at the end
- **Priority:** CONSIDER
- **Scope:** archetype:atmospheric-sky and gradient-hero pages
- **Instruction:** Make the hero the page's chroma peak (45-95 % chromatic in the first slice), let the next two slices fall to 25 % or less, and return to saturation or a dark flip in the closing block.
- **When to apply:** When the hero carries a sky, mesh or photographic atmosphere.
- **Why:** One peak is read as the brand moment; releasing below keeps the product and copy legible, and echoing it at the end closes the page. Grade note: Measured on 4 live pages; applicability beyond the archetype is weakly inferred.
- **Implementation:** Hero background token set (COLOR-007) reused for the final CTA block; sections between use `--n-50`.
- **Constraints:** Not for neutral-shell pages (REF-004, 010, 014, 016) where chroma lives in assets; do not repeat the atmosphere in the middle.
- **Anti-pattern:** Gradient bands in every section; a hero that is quieter than the footer with no reason.
- **Validation:** Judgement on the full-page capture, one label per 1080 px slice (peak / released / bookend): the first slice is the page's chroma peak, slices 2-3 are neutral-shell, the closing block returns to saturation or a dark flip. Optional pixel check, valid only with `scripts/palette_audit.py` (run on `<qa dir>/<run>/desktop-full.jpg`): percent chromatic per slice; observed REF-007 94 / 17 / 21 ... 79; REF-008 68 / 25 / 3; REF-009 86 / 4 / 0; REF-017 75 / 10 / 6 ... 70 / 92; pass: first slice at or above 45 %, slices 2-3 at or below 25 %, a closing slice at or above 50 % or a dark flip.
- **Evidence:** study T3 · OBS-019-023, OBS-028-014, OBS-033-001 (A6 principle 5) · OBS-007-030, OBS-017-021
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COLOR-007 · related COMP-002

### COLOR-007 · Build gradient fields as value ramps and keep white type in the deep zone
- **Priority:** SHOULD
- **Scope:** context: any hero or band where a gradient or single-hue field carries type (atmospheric sky is the main corpus case, and a trend; the ramp is the durable part)
- **Instruction:** Build the field as a ramp from a deep saturated zone to a pale low-chroma zone, and place white type only where the lightest decile of the local background has relative luminance Y at or below 0.183 (4.5:1) or 0.30 (3:1, 24 px and up), about OKLCH L 0.57 and 0.67 for blues; everywhere lighter use dark ink. For an H1 over a sky, gradient, photo or video aim for 4.5:1; 3:1 is the MUST floor (A11Y-002); an H1 between 3.0 and 4.5 needs a row in DESIGN-DIRECTION.md "Exceptions" saying why that tone is worth the margin. The quiet half of a two-tone headline (TYPO-009) is exempt from the 4.5:1 target, not from the floor.
- **When to apply:** Any hero with a blue (or other single-hue) atmosphere, mesh or gradient behind type.
- **Why:** Atmospheric perspective makes a believable gradient (value up, chroma down toward the horizon) and a value-zoned ramp puts white and dark text each where they pass. White on a background passes 4.5:1 at Y <= 0.183 and 3:1 at Y <= 0.30 for any hue; bisected over hue 30-350 at chroma up to .15 the L at those Y values stays within .53-.59 and .64-.69 (blue H 250-260: .567-.573 and .668-.675). The 4.5:1 target is a SHOULD, not the floor, because the measurement error is about +-0.3 (JPEG, decile estimate, a line that wraps differently at another width): REF-029 line 3 passes 3:1 by 0.09 and REF-008 fails both lines. Grade note: Ramps are measured and the thresholds are WCAG arithmetic; the durable-versus-trend split is inferred.
- **Implementation:** Stops measured as the recurring set: zenith about oklch(.56 .20 262) (#2c6be7), mid oklch(.72 .12 252), low oklch(.88 .05 245), horizon oklch(.96 .012 250); hue drifts 10-20 degrees toward cyan as it lightens in 6 of the 10 measured ramps (REF-007 263 to 255, REF-031 255 to 229, REF-029 254 to 241; two are flat and two drift the other way). Tokens in study 7.2.
- **Constraints:** A sky with no story is wallpaper (A6): keep it when it carries meaning (travel, focus) or is the brand world; otherwise use a neutral-shell strategy. A reversed ramp (pale top, REF-019) needs ink type throughout. This rule is about legibility on a gradient; it implies nothing about card shadows or depth regime (SHADOW-001).
- **Anti-pattern:** Flat #82c2ff or #31c0e3 behind white type; a gradient that darkens toward the horizon under the sub-copy; cloud art under the copy lane.
- **Validation:** `report.json` `contrast[]` for the H1 entry: `worst` is at least 3.0 (the A11Y-002 floor) and at least 4.5 (the target), or the Exceptions row exists. White type sits only where the lightest decile of the local background has Y at or below 0.183 (L about 0.57) or 0.30 (L about 0.67, 3:1 at 24 px and up); the ramp's L rises and C falls from top to bottom within the hero (check at 4 / 50 / 96 % height of the fold crop).
- **Evidence:** study T2, T4, T5, 3.5 · REF-007 (OBS-007-CS-3), REF-029, REF-031, REF-033, REF-017 (5.4-5.6:1 at L .42-.57) · A6 sky dissection
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on A11Y-002 · related COLOR-005, SURF-005, HERO-012

### COLOR-008 · Dark technical palette: tiered near-black, colour in imagery and brand-faced cards
- **Priority:** SHOULD
- **Scope:** archetype:dark-technical (REF-010; REF-006 emissive variant)
- **Instruction:** Use a cool near-black page (oklch about .14 .005 262), raise plain cards by delta L .03-.04 per tier with a 1 px edge (white alpha .06, or a solid edge at L about .26) and a 1 px top highlight (white alpha .10), keep UI chrome (nav, buttons, text) monochrome, and put chroma into imagery and brand-faced cards (a radial gradient of the brand hue, core alpha about .7, fading to the ground, with a glow in the same hue at alpha .05-.10); body-size grey text must reach 4.5:1 (L .57 or lighter on the page).
- **When to apply:** Developer tools, security and infrastructure products, dark whole-page designs.
- **Why:** Raycast holds one field (#08090b at 7 heights), steps plain surfaces by lightness, and lets imagery and the 17 gradient-faced store cards carry the colour; chroma in images and card faces cannot be mistaken for UI state. Its black drops (`0 30px 50px /.40-.50`, on those cards) are not what separates them: computed on #08090b a .40 black drop changes luminance by 1.02:1. Grade note: Measured and source values from one site (Raycast), not rendered here; the 1.02:1 figure is arithmetic.
- **Implementation:** Ramp and text tiers in study 7.1; card and window recipes in study 7.3 (source values). Measured: page #08090b, nav #0d0d0f, card #0e0c0f-#101012, window edge #29272a, text #fff / #9a9a9c (7.1:1) / #6c6d6f (3.85:1). Brand face example from source: `radial-gradient(84.6% 73.5% at 50% 26.5%, rgba(4,63,150,.70), rgba(6,18,37,.25))` with `0 4px 24px rgba(3,15,129,.09)`.
- **Constraints:** #6c6d6f passes only as large text (24 px regular, 18.66 px bold); REF-010 uses it at 20 px regular, which fails: do not copy that. An emissive variant (REF-006) puts the brand hue as light on near-black (#0c1640 to #2454ff) and matches the CTA glow to the field. A black drop on this field is optional and must not be the only separation (SURF-006).
- **Anti-pattern:** Pure #000 with pure #fff and a neon accent in the chrome; grey text on near-black below 4.5:1; a different dark tint per section; reading the Raycast `0 30px 50px` drop as the recipe for hero objects (it is the card recipe).
- **Validation:** Page, plain-card and edge L within .13-.15 / .16-.24 / .25-.28; secondary body text passes A11Y-002 on its own surface (`contrast[].worst` in `report.json`); optional pixel check, valid only with `scripts/palette_audit.py` (run on `<qa dir>/<run>/desktop-full.jpg`): chromatic share (HSV S >= 0.12) of the page at or under 10 % for the monochrome-chrome variant (observed 4 %, strong 1 % on REF-010; the emissive REF-006 variant is 40 % and exempt).
- **Evidence:** REF-010 (OBS-010-003, -036, OBS-010-CS-1/2/3/4; source: `pFn2Lq_card` inline styles, `.PWOhDG_windowItemInner`) · REF-006 (OBS-006-009) · REF-002 (OBS-002-019)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COLOR-009 · related SURF-006, COLOR-012

### COLOR-009 · Tokenize neutrals as a tinted OKLCH ramp with semantic aliases
- **Priority:** SHOULD
- **Scope:** universal for the token structure; context: the OKLCH tint (chroma 0 is allowed for clinical or product-led looks)
- **Instruction:** Define page, card, hairline and text neutrals as one OKLCH ramp (chroma 0.002-0.012, hue from the brand family) with hex fallbacks and four text tiers, and reference only tokens in components.
- **When to apply:** At token setup.
- **Why:** A tinted ramp keeps greys from looking dirty beside the brand hue and makes contrast checks computable; corpus neutrals are tinted on 6 of 18 live pages (C .003-.011), and Raycast's near-black is exactly oklch(.14 .005 262). Grade note: Token values were computed and rendered in Edge; the tinting preference is general. Curated sample, not a base rate.
- **Implementation:** `--n-50:#f5f7f9; --n-50:oklch(.975 .004 255); --ink-1:oklch(.317 .012 255) /*12:1*/; --ink-2:oklch(.448 .012 255) /*7:1*/; --ink-3:oklch(.551 .012 255) /*4.5:1*/; --ink-4:oklch(.650 .012 255) /*3:1, large/decoration*/`. Full ramp in study 7.1.
- **Constraints:** Pure neutral white is the modal field (12 of 18); use C 0 when the brief wants a clinical or product-led look.
- **Anti-pattern:** Raw hex greys scattered in components; #000 body text on tinted fields; a grey tier that fails 4.5:1 used for body copy.
- **Validation:** CSS grep: every neutral colour resolves to one of at most 10 tokens; each text tier's computed contrast against its surface is documented and at or above its stated floor.
- **Evidence:** study T1, 7.1 · OBS-010-CS-1 (oklch(.139 .005 263)) · source: Cluely oklch scale (apparently Tailwind v4 greys) · general
- **Confidence:** STRONG INFERENCE
- **Relations:** supports COLOR-001, COLOR-003, COLOR-008

### COLOR-010 · Decide how colour relates to the product screenshot
- **Priority:** SHOULD
- **Scope:** universal (pages with product UI)
- **Instruction:** If the product UI is colourful keep the chrome around it neutral; if the UI is neutral or dark, let the brand hue make the stage and echo the CTA hue in the hero visual; separate any light screenshot from a light ground with at least a hairline or a lightness step.
- **When to apply:** When placing a screenshot, device render or mock card in the hero or a feature block.
- **Why:** One saturated source must win; the screenshot's own colours or the brand stage, not both at once. A button in the stage's hue reads as part of the scene.
- **Implementation:** Five observed patterns: neutral chrome (REF-010, 011, 014, 016), hue-matched stage (REF-012 vermilion button + panel, REF-006), picture plane behind UI (REF-003, 004, 008, 009), dark stage on a light page (REF-015 #0a0a0a/#111 panels, REF-017 navy), tinted mode panel (REF-004).
- **Constraints:** Hue-matched stages need the CTA to keep 4.5:1 against its own label and 3:1 against the stage.
- **Anti-pattern:** Colourful screenshot on a saturated gradient with a third accent in the CTA.
- **Validation:** Fold crop (judgement): saturated hue families outside the screenshot number two or fewer; the screenshot's edge differs from its ground by a computed 1 px border or inset ring with alpha >= 0.06, a lightness step of delta L >= 0.04 (SURF-002 snippet) or a shadow (SHADOW-003). Optional pixel check: `scripts/palette_audit.py` (run on `<qa dir>/<run>/desktop-full.jpg`), sectors with S >= 0.35 at 1 % area.
- **Evidence:** study 3.7 · OBS-010-036, OBS-016-034, OBS-012-005/006, OBS-006-007, OBS-015-011, OBS-004-016 · A3 P14, A5 principle 1
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COLOR-002 · related SHADOW-003

### COLOR-011 · Multi-mode palettes: constant lightness and chroma, hue carries the meaning
- **Priority:** CONSIDER
- **Scope:** archetype:multi-mode products (modes, products or categories with distinct identities)
- **Instruction:** Assign one hue per mode or product, hold the tint panels at the same L and C across hues, and show each hue only where its mode appears.
- **When to apply:** Products with three or more parallel modes (Cap), or a suite with product chips (Calendly).
- **Why:** Equal weight prevents one mode from shouting; constant L and C keeps the set reading as one palette. Grade note: Two references only.
- **Implementation:** Cap's tints measure L .935-.956, C .019-.031 at H 267 / 302 / 168 / 81 / 236 with accent icons L .54-.63. `--mode-tint: oklch(.94 .026 var(--h))`, `--mode-ink: oklch(.58 .17 var(--h))`.
- **Constraints:** Do not apply to single-idea products (COLOR-001); keep the brand hue in the CTA only.
- **Anti-pattern:** Hue per section with no mode meaning; mode accents at unequal saturation.
- **Validation:** Tint panels within delta L <= 0.02 and delta C <= 0.01 across hues; each hue maps to one named mode; CTA stays one hue.
- **Evidence:** REF-004 (OBS-004-015, -020, -023, OBS-004-CS-2) · REF-017 chip colours (OBS-017-030) · A2 principle 4
- **Confidence:** STRONG INFERENCE
- **Relations:** overrides COLOR-002 (inside the mode set)

### COLOR-012 · Ship a dark scheme as a token swap with re-picked accents, or pin the page light on purpose
- **Priority:** CONSIDER
- **Scope:** context: the brief or product calls for a dark scheme, or the page already carries `dark:` utilities
- **Instruction:** If the page answers `prefers-color-scheme: dark`, declare `color-scheme: light dark`, swap page, surface, hairline, text-tier, focus-ring and accent custom properties in one `@media` block with a per-scheme `<meta name="theme-color">`, pick lighter accents for dark rather than reusing the light ones, override components that own their surface separately, and re-measure every text tier in the dark palette; if no dark design exists, pin the page light deliberately instead of half-switching.
- **When to apply:** Developer and utility products whose users run dark systems; any page that ships dark rules at all.
- **Why:** Dockset swaps 10 tokens (page #fff to #111, muted 4.98:1 to 10.60:1, faint 4.63:1 to 7.85:1, hairline 1.33:1 to 2.03:1, icon accents from 3.4-4.3:1 on white to 8.1-9.7:1 on #111) and overrides 7 components. Cap's 4 dark blocks are create-next-app boilerplate, a `body,html{color:#000}` pin and banner utilities: a half-switch (the marketing page stays light) that is not a pattern to copy. Grade note: Source values and arithmetic from 2 sites, never rendered dark.
- **Implementation:** Token table in study 13 (Dockset values: page #111, raised #282828, panel #202020, hairline #474747, ink #f5f5f5, muted #c2c2c2, faint #a7a7a7, focus #8bbcff). Off-white ink rather than #fff; accents at OKLCH L .75-.79; surfaces raised by lightness (delta L .07-.11 above an L .18 page; .03-.04 above Raycast's L .14).
- **Constraints:** Evidence is two software sites read in source and not rendered in dark mode; raster art (sky, photos) is not inverted automatically, so decide whether the hero image has a dark variant. A dark scheme doubles contrast checking (A11Y-002) and shadow checking (SURF-006).
- **Anti-pattern:** `filter: invert(1)`; light-scheme accents left on dark (a 3.4:1 green); a dark media block that recolours the background but pins `color:#000`; `dark:` utilities with no page-level tokens.
- **Validation:** `python scripts/capture.py <url> out-dark --viewports desktop,mobile --dark`: no `contrast[]` entry with `fail` true; both `theme-color` metas exist; no hard-coded colour outside the token block (grep).
- **Evidence:** study 13 · OBS-016-CS-1, OBS-004-CS-3 · WCAG thresholds (general)
- **Confidence:** WEAK INFERENCE
- **Relations:** depends-on COLOR-009 · related COLOR-008, A11Y-002, SURF-003, QA-001

### COLOR-013 · Keep boundaries and focus visible under forced colors
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Give every surface that is separated only by a shadow, a glow, a glass fill or a one-step lightness difference a `@media (forced-colors: active)` fallback with a real border (`1px solid CanvasText` or `ButtonText`), keep focus outlines (an `outline: 2px solid transparent` still shows), let gradient text fall back to `currentColor`, and use `forced-color-adjust: none` only where the colour is the content (a swatch, a switch).
- **When to apply:** Every page; check cards, glass pills, inputs, switches and gradient headlines.
- **Why:** Three of the six sites with CSS in the source set ship `forced-colors` rules (Artec: gradient text to `currentColor`, switch exempt; Cluely: transparent 2 px outlines; Dockset: native radios and selects restored); Cap, Raycast and WorkOS ship none, and none of the six has a fallback for shadow-only separation or glass. GENERAL (not fetched here): forced-colors mode replaces author colours with system colours and drops box-shadow, so shadow-only boundaries disappear. Grade note: Backed by source CSS of 3 of 6 sites; the forced-colours behaviour is general. Curated sample, not a base rate.
- **Implementation:** `@media (forced-colors:active){.card,.glass{border:1px solid CanvasText;box-shadow:none;background:Canvas}.gradient-text{-webkit-text-fill-color:currentColor;background:none}}` (the glass recipe in study 7.4 already has the branch).
- **Constraints:** Absence of a rule in a shipped site is not proof of failure (not rendered under forced colors). Hairline-separated cards (SURF-003) usually keep their border; the shadow-only and alpha-only cases need the fallback.
- **Anti-pattern:** A card that is only a white fill and a soft shadow; `outline:none` with no replacement; text clipped to a gradient with no fallback.
- **Validation:** `python scripts/capture.py <url> out-fc --viewports desktop,mobile --forced-colors`: every `focus_pass[]` stop carries an indicator (`outline` or `shadow` true); the fold and one section crop show every card, button, input and glass surface with an edge and no text disappears; or the CSS holds a `forced-colors` branch for each shadow-only or glass class (grep).
- **Evidence:** study 14 (Artec `._displayBlue_hsugr_138`, Cluely `outline-hidden`, Dockset `.license-option input`) · forced-colors behaviour GENERAL
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on A11Y-003 · related SURF-003, SURF-004


---

## SURF

### SURF-001 · Use a radius ladder keyed to size; hold the card tier to one value
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Define a radius ladder (control, chip, card, slab, pill), keep every card at one card-tier value, and nest inner radii concentrically (outer = inner + padding).
- **When to apply:** Token setup and any card-in-card or image-in-card.
- **Why:** 25 of the 28 independent designs carry a 20-32 px card radius (all 18 live pages); the pages that read polished keep that tier to one value (+-4 px) and scale smaller elements down. The corpus answer to "one radius or several" is a size-keyed ladder (median 4 distinct non-pill radii per design; live pages 4.5). Grade note: The corpus distribution is verified; concentric nesting is general. Curated sample, not a base rate.
- **Implementation:** `--r-ctl:10px; --r-chip:14px; --r-card:28px; --r-slab:40px; --r-pill:999px; --r-inner:calc(var(--r-card) - var(--pad-card))`. Observed values: control 8-12, chip 12-16, card 24-32, slab 36-60, pill 999.
- **Constraints:** Sharp-edged archetypes (retro, brutalist, editorial) use a smaller ladder, not a random one; hero or footer sheets may use 40-60 px.
- **Anti-pattern:** Same radius on outer and inner element with padding; five card radii on one page; a pill button next to a 4 px card with no ladder logic.
- **Validation:** Computed `border-radius` of all card-class elements within +-4 px of one value; no more than 6 distinct non-pill radii; inner radius equals outer minus padding within 2 px. (QA aid: `--eval review/qa-snippets.js` lists the distinct radii in `eval.radii`.)
- **Evidence:** study T8 · OBS-013-035, OBS-016-033, OBS-012-041, OBS-008-035 · source: Dockset 5/6/8/10/12, Raycast 4/6/8/10, WorkOS 4/6/12/pill · skill:better-ui surfaces.md (concentric radius, general)
- **Confidence:** STRONG INFERENCE
- **Relations:** related LAYOUT-003

### SURF-002 · Separate surfaces by a lightness step before using border or shadow
- **Priority:** SHOULD
- **Scope:** archetype:light pages with flat or selective depth (20 of 28 independent designs, 18 once the two dark pages are removed)
- **Instruction:** Separate a card from its ground first by a lightness step of delta L 0.02-0.05 (OKLCH), then add a hairline (SURF-003) or shadow (SHADOW-003) only where the step is not enough.
- **When to apply:** Cards, panels and tiles on a light field.
- **Why:** A value step keeps surfaces calm and print-clean; observed cards sit at delta L .045 (REF-016 #efefef on #fefefe), .027 (REF-025 white on #f6f6f6) and use a 1 px outline when the step is smaller (REF-001).
- **Implementation:** `--card: var(--n-100)` on `--n-0` (delta .04); on `--n-50` cards use `--n-0`. Measure: `const L=c=>{const[r,g,b]=c.match(/[\d.]+/g).slice(0,3).map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4});const l=Math.cbrt(.4122214708*r+.5363325363*g+.0514459929*b),m=Math.cbrt(.2119034982*r+.6806995451*g+.1073969566*b),s=Math.cbrt(.0883024619*r+.2817188376*g+.6299787005*b);return .2104542553*l+.793617785*m-.0040720468*s}; const bg=e=>getComputedStyle(e).backgroundColor; L(bg(card))-L(bg(card.parentElement))` (OKLab L of the computed rgb colours; if a computed value is already `oklch(...)`, read its L).
- **Constraints:** Over photographs or gradients the step is meaningless; use SURF-004 or a shadow.
- **Anti-pattern:** White card on white field with only a faint border; shadow doing all the separating on a flat page.
- **Validation:** Computed `background-color` of the card and its parent converted to OKLab L (snippet in Implementation): delta L 0.02-0.05, or a computed 1 px border or inset ring with alpha >= 0.06; the card edge is visible in the crop at 100 %.
- **Evidence:** REF-016 (OBS-016-033), REF-025 (OBS-025-013), REF-001 (OBS-001-026), REF-003 (OBS-003-016) · A1 shared pattern 5
- **Confidence:** VERIFIED
- **Relations:** related SHADOW-001, SURF-003

### SURF-003 · Draw hairlines as 1 px alpha strokes (inset ring), not dark borders
- **Priority:** SHOULD
- **Scope:** context: soft or physical surface languages; hard-edged archetypes (brutalist, retro) use their own border weight
- **Instruction:** Make borders 1 px with alpha (light mode `oklch(0 0 0 / .06-.10)` or a ramp token at L about .90, dark mode `oklch(1 0 0 / .06-.13)`), preferably drawn as an inset box-shadow so layout does not shift; add a 1 px top highlight on raised dark or glass objects.
- **When to apply:** Cards, inputs, pills, framed screenshots.
- **Why:** Alpha strokes adapt to the surface behind them; inset rings keep box sizes constant; the top highlight is the cheapest cue that a surface catches light from above.
- **Implementation:** `box-shadow: inset 0 0 0 1px oklch(0 0 0 / .08), inset 0 1px oklch(1 0 0 / .5);` (light); dark: `inset 0 1px oklch(1 0 0 / .10), 0 0 0 1px oklch(1 0 0 / .06)`. Source: Vovy `inset 0 0 0 1px #e2e8f0`; Raycast `inset 0 1px rgba(255,255,255,.10)` (13 uses); WorkOS `0 0 0 .5px #1f2d6314`; Cap `inset 0 1.5px #ffffff1a`.
- **Constraints:** Cards separated by a value step (SURF-002) need no stroke; a 2 px accent border is for selection or the one highlighted plan (REF-007, REF-011).
- **Anti-pattern:** 1 px solid #000 or #ccc borders; double borders on every card as a house style (REF-019, REF-030) without a job.
- **Validation:** Computed border or ring is 1 px (0.5-1.5 px allowed for a rim), colour has alpha <= 0.13, and removing it does not change the box size (inset).
- **Evidence:** 17 of 28 designs with 1 px hairlines · OBS-010-CS-1 (#29272a on #0e0c0f) · OBS-001-026 (#dde0e5) · source T7 (Vovy, Raycast, WorkOS, Cap, Dockset)
- **Confidence:** VERIFIED
- **Relations:** related SURF-006, COLOR-013

### SURF-004 · Glass: fallback first, enhance in @supports, switch back under reduced transparency and forced colours
- **Priority:** SHOULD
- **Scope:** context:translucent surfaces over imagery, gradients or video
- **Instruction:** Write the opaque-enough fallback first (white alpha .7-.9 with a rim), then enhance with `backdrop-filter: blur(8-14px) saturate(160-180%)` and alpha .14-.30 inside `@supports`, with blur at or below 20 px. For every translucent surface that carries text or controls provide a solid fill under `@media (prefers-reduced-transparency: reduce)`, `@supports not (backdrop-filter: blur(1px))` and `@media (forced-colors: active)` (add a 1 px `CanvasText` border there), and keep text at 4.5:1 over the busiest backdrop it can sit on (A11Y-002). On a sticky nav use glass only if contrast holds over the worst content beneath; prefer a scroll-edge gradient to a divider line; never stack a light translucent surface on a light translucent surface.
- **When to apply:** Nav pills, badges, overlay cards and keycaps that sit over an image plane.
- **Why:** Measured glass is mostly alpha plus rim (REF-019 pill white about .25-.30 with a #c7efff 1 px edge; REF-029 about .15; source WorkOS .16, Vovy .22). Over a smooth gradient the blur adds nothing, so the fallback costs nothing. Translucent text surfaces change contrast with whatever scrolls behind them; users who set reduced transparency or high contrast get an unreadable panel otherwise (apple-design plugin copy, `background: white; backdrop-filter: none`). In forced colours `box-shadow` is not painted, so shadow-only pill edges disappear; `forced-colors` rules exist on 3 of 6 source-read sites (Artec 2, Cluely 3, Dockset 2) and `prefers-reduced-transparency` on 2 of 6 (Dockset 5, WorkOS 1). The corpus never proves sticky-nav glass behaviour (full-page captures show one header). Floating glass pill navs: 7 of 17 live heroes and 7 of 10 concepts (hero.md Section 4). Curated sample, not a base rate.
- **Implementation:** CSS in study 7.4. Source values: WorkOS `blur(12px) saturate(1.8)`, background #ffffff29, rim .70, top light .50, reduced-transparency to `#fff`; Vovy `blur(22px) saturate(180%)`, border `rgba(255,255,255,.45)`, shadow `0 18px 48px -16px #02508c52`. Fallback chain: `.glass{background:oklch(1 0 0/.6);backdrop-filter:blur(16px)} @media (prefers-reduced-transparency:reduce){.glass{background:var(--color-surface);backdrop-filter:none}} @supports not (backdrop-filter:blur(1px)){.glass{background:var(--color-surface)}} @media (forced-colors:active){.glass{border:1px solid CanvasText}}`.
- **Constraints:** Text on glass is checked per A11Y-002 against the lightest backdrop it can sit over. Blur above 20 px is costly on Safari and mobile (reference-skill-audit): the ceiling is 20 px static, 5 px animated (MOTION-013). Support for `prefers-reduced-transparency` is NOT CHECKED. Forced-colours styling must not remove focus rings (A11Y-003).
- **Anti-pattern:** `backdrop-filter` with no solid fallback; blur over flat colour; light translucent surface stacked on a light translucent surface.
- **Validation:** The rule set contains the base, `@supports` and `@media (prefers-reduced-transparency: reduce)` blocks plus a `forced-colors` branch; with `backdrop-filter: none` forced in DevTools the label contrast is still at least 4.5:1; blur radius at or below 20 px; a `--forced-colors` run (`scripts/capture.py <url> out-fc --forced-colors`) shows pills that relied on a shadow edge with a border, and every `focus_pass[]` stop still carries an indicator; reduced transparency has no capture switch: toggle it in DevTools emulation or mark NOT VERIFIED.
- **Evidence:** OBS-019-CS-2, OBS-029-CS-1 · source: WorkOS `.atlas-badge`, Vovy `.glass-panel`, Dockset reduced-transparency rules · skill:emil:apple-design L179-197, L207-224 (blur 20 px, saturate 180 %, no light-on-light, reduced-transparency) · skill:emil:apple-design (plugin copy lines 207-224) · study §4.9 of engineering.md (forced-colors rules on 3 of 6 sites) · OBS-012-001 (1.06:1 nav pill) · skill:emil:emil-design-eng L322 · reference-skill-audit L119
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on A11Y-002, COLOR-013 · related SURF-005, NAV-004, MOTION-013

### SURF-005 · Do not make glass the house style
- **Priority:** AVOID
- **Scope:** universal
- **Instruction:** Use translucent glass only where real content or an image plane passes behind it and a single translucent level suffices; do not apply it to every card, nav and badge by default.
- **When to apply:** Any time glass is proposed for the nav pill, cards or chips.
- **Why:** Glass over nothing is a white fill with a rim, and the floating glass pill nav appears in 7 of the 10 independent concepts as a default, not a decision (A6 trend, recounted in `hero.md`). Only 5 of the 28 independent designs show a backdrop that carries content to blur. Curated sample, not a base rate.
- **Implementation:** Count the translucent surfaces on the page: at most one level; list what each blurs. Opaque white pills with a soft shadow serve the same role (REF-024).
- **Constraints:** Allowed when the glass is the metaphor (REF-005 folders showing blurred previews, REF-010 launcher windows over slashes, REF-008 overlay on video).
- **Anti-pattern:** Frosted nav, frosted chips and double-stroke white cards with invented round numbers over a blue gradient.
- **Validation:** Each translucent element names its backdrop content; translucent surfaces stacked at most one deep; at most 3 translucent element types in the fold.
- **Evidence:** study T9 and 4 · A6 trend list (OBS-019-007, OBS-023-002, OBS-029-002, OBS-033-002, OBS-019-025..027) · REF-005 (OBS-005-032), REF-010, REF-008
- **Confidence:** STRONG INFERENCE
- **Relations:** related SURF-004, COLOR-007, ART-004

### SURF-006 · Dark surfaces: raise by lightness, edge with a ring, light with a tinted glow; do not rely on black drops
- **Priority:** SHOULD
- **Scope:** archetype:dark-technical and dark sections inside light pages
- **Instruction:** Raise plain dark cards by delta L 0.03-0.04 per tier, edge them with a 1 px ring (white alpha .06) and a 1 px top highlight (white alpha .10); give brand-faced cards a gradient face and a glow in their own hue (alpha .05-.10); frame windows or screenshots with a layered black ladder (alpha .035-.12) between a white .10 ring and a black .10 outer ring; treat a black drop above alpha .10 as optional decoration that does not separate the surface.
- **When to apply:** Dark pages, dark chapters, dark stage panels (REF-015).
- **Why:** Depth shadows vanish on near-black: computed on #08090b, a black .40 drop lowers luminance by 1.02:1 at its darkest point. In Raycast's source the `0 30px 50px /.40-.50` drop is inline on 17 gradient-faced store cards, where the face colour (1.2-1.6:1 against the page at the core), the ring and the top light do the separating; the framed launcher windows use a different recipe, 6 black layers at .035-.12. Lightness steps, rings and coloured light carry elevation. Grade note: Source CSS and arithmetic; not rendered in a browser here.
- **Implementation:** `--sh-d-win` and `--sh-d-card` from study 7.3 (source values rewritten in OKLCH; not rendered here). Card: `inset 0 1px oklch(1 0 0 / .10), inset 0 0 0 1px oklch(1 0 0 / .06), 0 4px 24px oklch(.29 .18 265 / .09)` on a brand-hue gradient face. Window: `0 0 0 1px oklch(1 0 0 / .10), 0 0 0 1.5px oklch(0 0 0 / .10)` plus six black layers from `0 2.8px 2.2px /.035` to `0 100px 80px /.12`.
- **Constraints:** A dark panel on a light page (REF-015) may carry the one deep shadow on the page (SHADOW-001); there the black drop is visible against light ground and does real work. Shipping Raycast's `0 30px 50px /.40` on dark cards is allowed but must not be the only separation.
- **Anti-pattern:** Relying on a black card drop to separate cards on a #08090b page; flat #000 panels on a #000 page; a dark tier with no ring.
- **Validation:** Adjacent plain surface tiers differ by delta L 0.03-0.04 (up to about .10 when the page itself is L .18, as Dockset's dark scheme); every card edge has a ring (white alpha .05-.13) or a face-to-page luminance ratio of at least 1.15:1 with the black drop removed (observed 1.23-1.55 at the core of Raycast's tinted faces); any drop shadow above alpha .10 on the dark field is listed as decorative.
- **Evidence:** study T7 Raycast rows · OBS-010-CS-1, OBS-010-CS-3, OBS-010-CS-4 · OBS-002-019 · OBS-015-011, OBS-015-014 · skill:better-ui surfaces.md (dark ring)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COLOR-008 · related SHADOW-003


---

## SHADOW

### SHADOW-001 · Pick one depth regime per page
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Choose flat (separation by value and hairline), selective (nav, one hero object, one panel) or system (soft shadow on every card) and keep it; a lone deviation needs a reason.
- **When to apply:** Before writing any `box-shadow`.
- **Why:** Mixed regimes read as accidents: REF-013 has flat cards and a single hard black ellipse under one phone, heavier than any other shadow on the page (OBS-013-025). Observed over the 28 independent designs: flat 12, selective 8, system 8. Priority is SHOULD: this is consistency, not function, and the corpus splits (flat 12 / selective 8 / system 8). Grade note: Counts come from the records; the "pick one" rule is inferred.
- **Implementation:** Flat or selective by default. Choose system when cards or tiles float over an image plane or a gradient and need to be separated from it; all 8 corpus examples are of that kind (005, 007, 008, 009, 019, 028, 029, 033), with one tier of tokens per regime (SHADOW-003). On a plain field separate by value step and hairline instead (SURF-002). The atmospheric sky is not required for system depth: all 8 system designs are sky-tagged, but 7 of the 15 sky-tagged designs are flat (5) or selective (2), and the corpus has no non-sky system page, so the overlap is a genre cluster and not a rule.
- **Constraints:** The one deep panel on a flat page (REF-015 editor) is a deliberate selective use.
- **Anti-pattern:** Shadow on four of six cards; a contact ellipse in one section only.
- **Validation:** CSS: list every outer `box-shadow` layer with its element (DOM snippet `[...document.querySelectorAll('body *')].map(e=>[e.tagName+'.'+e.className,getComputedStyle(e).boxShadow]).filter(x=>x[1]!=='none')`, or `eval.shadows` from `--eval review/qa-snippets.js`); the regime matches: flat = 0 cards, selective = at most nav + 1-2 hero objects, system = every card of a class. No sibling card of the same class lacks it.
- **Evidence:** study T9 (recounted over S28) · OBS-013-025, OBS-015-011, OBS-016-033, OBS-012-041 · records `surfaces.shadows` (28 independent)
- **Confidence:** STRONG INFERENCE
- **Relations:** related SURF-002, COMP-002

### SHADOW-002 · Light from above: x offset 0, top edge unshadowed, negative spread
- **Priority:** SHOULD
- **Scope:** context: soft or physical depth (drop shadows; inset highlights, rings, glows and object-level light are exempt from the x-offset check); hard-offset styles declare one consistent light direction
- **Instruction:** Give every drop shadow a positive y offset and zero x offset, keep the top edge clean, and use negative spread so the sides stay faint; if an object needs a different light (keycap lit from the upper left), use that single direction for the whole object and declare it.
- **When to apply:** Every drop shadow.
- **Why:** All four profiled edges are top-lit (REF-004, 007, 015, 019): top darkening 0 to 0.01, bottom 0.10-0.24, sides 0.015-0.12; the fits have spread -16 to -24 px. An overhead light is the brain's default. Grade note: Four profiled drop shadows, all sky-heavy; the proportions are fitted.
- **Implementation:** `box-shadow: 0 28px 42px -20px oklch(.2 .02 255 / .17)` (offset 0.4-0.7 x blur, spread -0.2 to -0.5 x blur; Vovy ships 18 / 48 / -16).
- **Constraints:** Glows are not shadows (SHADOW-005). Inset highlights and rim lights legitimately carry an x offset (Dockset `inset 1px 0 1px #ffffff59`, Raycast `inset 1px 0 #fff6`) and are exempt, as are `0 0 0 Npx` rings and `0 0 Npx` glows. Cluely's keycap stack uses upper-left light consistently (`-18px -9px` white, `10px 20px` dark) and is a declared object-level exception.
- **Anti-pattern:** Side-offset drop shadows under cards; a shadow that shows above the top edge; shadows that disagree across cards.
- **Validation:** CSS (snippet in SHADOW-001): every outer `box-shadow` layer that is a drop shadow (not `inset`, blur above 0, y offset above 0) has x offset 0, or the element is listed as a declared exception (keycap or other object with its own light, or a hard-offset style with one consistent direction); inset layers, rings and glows are skipped. Optional pixel check: mean darkening 2-12 px above a card's top edge is under 0.02 of the ground and below the bottom value.
- **Evidence:** OBS-015-CS-1, OBS-007-CS-1, OBS-004-CS-1, OBS-019-CS-1 · source: Vovy `0 18px 48px -16px`, WorkOS ladder, Dockset inset highlights, Cluely keycaps · skill:better-ui surfaces.md (general)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on SHADOW-001

### SHADOW-003 · Layer shadows by elevation tier: contact plus ambient
- **Priority:** SHOULD
- **Scope:** universal (regimes selective and system)
- **Instruction:** Build each elevation tier from a tight contact layer and a wider ambient layer, and scale blur and alpha with the tier: control, card, panel, hero object.
- **When to apply:** Cards, panels, floating UI, framed screenshots.
- **Why:** Real contact shadows are small and dark, ambient ones large and pale; single wide blurs on small cards look pasted. Observed REF-007 card: contact -0.14 at 2 px then -0.04 at 12 px. Grade note: Measured profiles and source; token values were rendered in Edge.
- **Implementation:** (rendered and compared) `--sh-1: 0 1px 2px oklch(.2 .02 255 / .12)`; `--sh-2: 0 1px 3px oklch(.2 .02 255 / .22), 0 12px 22px -12px oklch(.2 .02 255 / .24)`; `--sh-3: 0 28px 42px -20px oklch(.2 .02 255 / .17), 0 2px 6px oklch(.2 .02 255 / .06)`; `--sh-4: 0 72px 110px -24px oklch(0 0 0 / .40)`. Higher polish: the WorkOS ladder (offsets 3/5/10/18/44 px, blur 4/8/16/30/66 px, alpha .02-.05).
- **Constraints:** Flat regime uses none of these; mobile may drop the largest tier to save paint cost.
- **Anti-pattern:** `0 10px 30px rgba(0,0,0,.3)` on everything; a shadow bigger than the element it floats.
- **Validation:** CSS (snippet in SHADOW-001): at least two layers on cards and panels; layers per tier match the `--sh-*` tokens. Optional pixel check at 100 %: darkness fraction below the bottom edge at 2/6/12/24 px within 0.03 of the tier targets (sh-2 .125/.072/.036/.004; sh-3 .113/.084/.064/.032; sh-4 .235/.235/.231/.219 on `--n-50`).
- **Evidence:** study T6, T7, 7.3 · OBS-007-CS-1, OBS-004-CS-1, OBS-015-CS-1 · source: WorkOS five layers, Cluely six, Raycast four, Dockset three
- **Confidence:** VERIFIED
- **Relations:** depends-on SHADOW-002 · related SHADOW-004

### SHADOW-004 · Tint shadows toward the ground hue
- **Priority:** SHOULD
- **Scope:** universal (essential on coloured grounds)
- **Instruction:** Make each shadow a dark, mid-chroma version of the hue it falls on (indigo, blue, slate, plum), and use pure black only as the deepest layer on neutral grounds.
- **When to apply:** Shadows over a brand or sky field, or over a tinted neutral ramp.
- **Why:** Light transmitted through a coloured ground stays coloured; black on blue turns grey-dirty. Measured under REF-019 the shadow pixel is R-36 G-28 B-23 against the ground (blue-grey); source: WorkOS #110735, Vovy #02508c, Dockset #201a30, Cluely #798cb6, Artec #0b0d12; Tripsy is pure black. Grade note: The corpus count is verified; hue-follows-ground versus hue-follows-brand is open (study 11, item 7).
- **Implementation:** `--sh-c: 0.2 0.02 255` for neutral grounds; for a blue field `oklch(.38 .09 255 / .32)` (`0 18px 48px -16px`); a shadow for hue H: `oklch(.2-.38 .02-.09 H / alpha)`.
- **Constraints:** On pure neutral grounds a neutral shadow is correct (REF-007, REF-015 measure R=G=B).
- **Anti-pattern:** `rgba(0,0,0,.25)` under white cards on a blue gradient.
- **Validation:** The shadow colour's OKLCH hue is within 30 degrees of the ground hue when ground chroma is above .02; on neutral grounds the shadow chroma is at most .03. Read the colour from the box-shadow list (snippet in SHADOW-001).
- **Evidence:** OBS-019-CS-1 · source T7 (6 of 7 sites with a readable drop-shadow colour tint it) · OBS-004-CS-1 (faint cool cast)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on SHADOW-003 · related COLOR-009

### SHADOW-005 · Glow only from a light source, in its own hue; never to rescue text
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Place glows and blooms behind an object that could emit them, in that object's hue, low-alpha and wide (bloom) or two-layer tight and wide; do not add text glow to compensate for low contrast.
- **When to apply:** Hero products behind devices, CTAs in a same-hue field, keycaps, app icons.
- **Why:** A glow is a light story; a glow with no source is decoration. Examples: Vovy `ht-bloom` (verified in CSS: scale .78 to 1.06, opacity 0 to .86); REF-006 CTA glow in the field's own hue (OBS-006-007); Cap `0 0 8px 1px #d6e4ffb3, 0 0 28px 4px #bed2ff47`; REF-008 halo takes colours from the wallpaper behind (OBS-008-010); REF-003 radial glow behind the blue icon. Grade note: Vovy keyframes and Cap/Raycast CSS are verified; the effect on conversion is not measured.
- **Implementation:** `box-shadow: 0 0 8px 1px oklch(.9 .05 262 / .7), 0 0 28px 4px oklch(.85 .07 262 / .28)`; large bloom as a blurred radial gradient element behind the product, animate only transform and opacity (motion rules own the timing).
- **Constraints:** A glow under a CTA must not reduce the label contrast below 4.5:1.
- **Anti-pattern:** White glow on thin headline weights (REF-027, REF-029); text-shadow standing in for contrast (REF-011 final CTA at about 2:1).
- **Validation:** Every glow's hue is within 20 degrees of the emitting object; text contrast (A11Y-002) passes with the glow disabled.
- **Evidence:** live-site:vovy (ht-bloom keyframes, `references-db/live-site-forensics.md`) · source T7 (Cap, Raycast) · OBS-006-007, OBS-008-010, OBS-003-013, OBS-010-031, OBS-011-034
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on A11Y-002 · related MOTION-013
