# Visual archetype catalog

Synthesis pass over the 33-image corpus (28 independent designs: 18 live full-page captures REF-001..018, REF-023 a live single viewport, 9 Dribbble/X concepts; REF-022, 020, 030, 025 are duplicates, REF-026 is a mid-page crop of the CentryAI concept). Companion to `research/synthesis.md`; traceability in `research/evidence-index.md`.

**Labels.** VERIFIED = measured from pixels or read from source CSS. STRONG INFERENCE = consistent reading of several stills or studies. WEAK INFERENCE = single still, estimate, or concept (idealised, no responsive proof). UNKNOWN = cannot be known from the evidence. GENERAL RECOMMENDATION = design reasoning with no corpus evidence.

**Limits that apply to every archetype below.** The corpus is a curated, survivorship-biased gallery of premium software and app pages (2024-26): no generic or failed pages, 2 dark-dominant pages of 28, no mobile captures, no non-software product. Archetype membership is a clustering judgement made for this synthesis (the records' `aesthetic.primary` tags are looser: atmospheric-sky is tagged on 15 of 28 designs, but 7 of those are not "sky and glass" pages). Counts are over independent designs. Source CSS beats stills: type weights and sizes below use source values where the study could read them (7 sites) and are marked WEAK otherwise.

---

## Part 1. Archetypes present in the corpus (7)

### 1. Quiet Product Stage
Neutral light field, ink type, the product UI is the proof and the picture.
**Members (4 independent):** REF-002 (= 022) WorkOS Atlas, 011 Appdeck, 014 Tripsy, 024 (= 025, 026) CentryAI concept. Partial overlap: 023 ContextCon, 016, 018.
**Signature** [measured]
- Field: #fefefe-#f7f7f5 (OKLCH L .97-.995, C < .01); chroma share 3-9 % of page (002 9, 011 3, 014 4) [VERIFIED, color T1]. One accent or none; the action colour is black or near-black.
- Type: one grotesque voice, H1 source 54-65 px (002 65.28 at weight 500, leading 1.0, tracking -0.05 em; 014 54 px at 600) [VERIFIED source]; stills estimate 54-96 px [WEAK]. H1:H2 1.26 in both source-checked pages. Two-tone claim/payoff in 011 (quiet line ~3.0:1, see synthesis d).
- Colour logic: neutral shell, colour only inside the product or one event (002's green "Private network only" chip and one dark security band; 014's one orange accent and an end-of-page black band).
- Surfaces: soft grey cards #f2f2f0 on white, radius 22-34, hairline or no border, shadow selective or none [STRONG, A1 shared pattern 5].
- Assets: HTML-built UI with specific data (002 icon grid, 011 dashboard with "$5,377", 014 phone plus floating cards).
- Hero: centred 2-line stack, 25-36 % of viewport wide, stage starts 0.46-0.73 of vh and is cut by the fold.
- Rhythm: one 1000-1216 px column; gaps 115-200 px at 1920 (014), band-tone alternation (002); ends on a dark or tinted band.
- Motion: small rises (WorkOS `atlas-rise` 18 px), reduced-motion present [VERIFIED].
**Fits.** Products whose screen is the differentiator, buyers who evaluate (B2B, productivity, dev and finance tools), mid to high price, serious personality.
**Misleads.** When the product has no legible UI, when the category already looks like this (it is the most generic cluster: the same stack, grey cards, black pill), or when the UI would need invented data to look full (011's dashboard is legible only at page scale, OBS-011-008).
**Make it not a template.** Pick one non-UI move (002's single dark mass for the trust story; 014's black end band; a specific product event frozen mid-state as in 002's "state change"). Stage the UI on something (image plane, rotation, overlap); do not show it bare. Use two-tone type only if the quiet line is dark enough (see risk). Let one section break the card anatomy.
**Starter tokens.** field `oklch(.98 .005 hue)`; ink `#0b0b0f`-`#111`; sub `#434446`-`#6b6b6b` (>= 4.5:1); card `L .95` on `L .99` (delta .02-.05); radius card 24-32, control 8-12; container 1000-1216; H1 `clamp(34px, 4.4vw, 64px)` weight 500, leading 1.0, tracking -0.03 em; section token 96-128 px (measured ink gap 115-200).
**Risks.** Grey sub-copy under 4.5:1 (REF-022 #727272 4.25:1; 011 quiet line 2.95-3.1:1); tiny UI text at page scale; flat H1:H2 (014 source 1.26 holds only because of weight and space); nine identical modules (014 ran one anatomy 9 times, longest flat run in the corpus).
**Evidence.** OBS-002-024, -026, -028, -030; OBS-011-005, -010, -028; OBS-014-007, -028, -032, -034; OBS-024-005, -014; typography.md 1b; color T1; hero A3; layout OBS-014-LA-1/-2.

### 2. Sky and Glass Atmosphere
A graded blue (or blue-to-violet) field is the hero; white glass cards and pills float on it; the page releases to white below.
**Members (8):** REF-007 Artec, 008 Cluely, 017 Calendly (gradient hue sweep), concepts 019 (= 020, 030) Gabrun, 028 flowpay, 029 Capsule, 031 Paywize, 033 Monopol. Secondary overlap: 013 Bevel (iridescent streak), 004, 009 (see archetype 3).
**Signature**
- Field: hero 45-94 % chromatic, rest of page 0-25 % (live pages 16-38 % overall: 007 33, 008 16, 017 38) [VERIFIED, color T1-T3]. Hue HSV 201-221 = OKLCH 241-265 across 10 of 13 blue-field heroes; the durable part is the ramp, not the hue: deep and saturated at the zenith, pale and less chromatic toward the horizon, hue drifting 10-20 degrees toward cyan as it lightens (6 of 10 ramps) [VERIFIED, T4]. Portal drifts violet, Calendly sweeps to pink.
- Type: light to regular grotesque (weights 300-600; Cluely EB Garamond H1 at 500, 80 px fixed [VERIFIED source]); leading 0.9-1.05 reads expensive, 1.25-1.4 reads template (A6) [STRONG]. Headline block 25-55 % of viewport.
- Colour logic: one hue, tonal range only; white is the accent; second colours are functional (black CTA, green status chip).
- Surfaces: glass = white alpha .14-.30 plus 1 px rim (WorkOS .16, Vovy .22 shipped); real backdrop blur over carried content in only 5 of 28 designs [VERIFIED]; shadows layered and tinted (Cluely 6 layers, slate #798cb6) [VERIFIED source].
- Assets: sky (photo, baked render or CSS ramp), white UI cards fanned or cropped, wallpaper-in-macOS-window (007/008).
- Hero: centred stack, floating pill nav (7 of 10 concepts; 7 of 18 live pages across all archetypes), product or cards cropped at the fold.
- Rhythm: climax then release; hero is the colour peak, closing block echoes it (lavender fade 008, blue fade 003-like, navy footer 017).
- Motion: word-rise on the H1 (Cluely `translateY(1.25em)`), 8-20 px section reveals.
**Fits.** Aspirational consumer or prosumer apps, creator and productivity tools, products with a metaphor for air, flow, travel or focus. Light personality, mid to low price.
**Misleads.** It is the crowded corner (15 of 28 designs carry the tag; REF-019 and 031 share one headline). When the sky has no reason (payments, compliance, B2B infrastructure), it is wallpaper. White type on pale sky fails: 9 of the 11 light-text heroes measured fall below 4.5:1 at the median and 4 (019, 027, 033, 008 line 2) fall below 3:1 (hero.md section 8).
**Make it not a template.** Gate it with a reason (travel, focus, flow). Run value zones: white text only where the lightest decile behind it is darker than OKLCH L .57 (3:1 up to ~.67), otherwise dark ink (12.9-18.9:1 in 021, 022, 023, 024, 032). Put texture at the edges and keep the copy lane clear. Show real, specific product states instead of $3,050.00 and "10X". Make one asset non-generic (Portal's painted hill, Cap's wallpaper are owned pictures; mirrored cloud banks are not).
**Starter tokens.** zenith `oklch(.45-.58 .17-.22 255)`, horizon `oklch(.88-.95 .03-.06 235)`; copy-lane zone L <= .52 for white type (Y <= .183 gives 4.5:1) or ink `#0b1b33`; glass `rgb(255 255 255 / .14-.30)` + 1 px `rgb(255 255 255 / .5)` rim + opaque fallback; pill nav 52-74 px tall, offset 15-26 px, separate from the field by an edge (pill/field luminance ratio is only 1.00-1.26); H1 weight 400-500, 56-80 px, leading .96-1.05.
**Risks.** Contrast on sky; faint grid or beam overlays under 10 % contrast with no job; generated cloud art (mirror symmetry r 0.93 in 029, smear in 032); `backdrop-filter` with no opaque fallback (3 of 14 sites ship `prefers-reduced-transparency`).
**Evidence.** A6 section 4; color T2-T5, 3.5; hero section 8; assets 4.1-4.2; OBS-019-004, -023, -024; OBS-029-004, -005, -010; OBS-008-006, -037; OBS-017-003, -030; OBS-007-013, -033.

### 3. Scene as Place
The image plane (painting, photograph, wallpaper, window) is the story; the UI sits in it or is replaced by it.
**Members (5):** REF-004 Cap (painted wallpaper inside a macOS window, neutral shell), 009 Portal (painted dusk hill, orange robot, product pane), concepts 021 SkyWings (aircraft breaking the panel), 027 Windows XP (bliss wallpaper as hero and product), 032 Railroad.ai (train-window frame). Overlap: 023 (globe as horizon).
**Signature**
- Field: the image itself; 004's page shell is neutral (#f2f6fa, 4 % chroma) with the painted scene inside the product window; 027 80 % blue-hue pixels; 032 desaturated 16 % [VERIFIED].
- Type: sans plus serif voice (Cap: sans line 1, serif italic line 2, Source Serif sub; H1 `clamp(34px,4.4vw,60px)` weight 400 [VERIFIED source]; Portal 52 px serif, 600 px text column).
- Colour logic: the picture supplies the palette; UI stays white or ink.
- Surfaces: framed or inset panel (004 rounded container; 032 physical frame with a dark mass at the edges); glass pane over the painting (009).
- Assets: painterly or photographic raster, art-directed crop with a safe text zone.
- Hero: centred stack over a scene, or a split where the object breaks the panel edge (021).
- Rhythm: scene hero, then neutral body; 004 runs one section grammar 7 times; 009 uses dashed rules and a founder memo.
- Motion: ambient drift is plausible but unmeasured here (UNKNOWN).
**Fits.** Brands with a mood, craft or indie products, travel and lifestyle apps, "place" metaphors; when there is a real licensed or commissioned image.
**Misleads.** A code-only build cannot make the picture (painting, photograph, lifestyle): without it the archetype collapses into archetype 2's wallpaper. Concepts 027 and 032 are single images; generic copy undermines them ("Focus in a Constantly Distracted World").
**Make it not a template.** Choose an image with a reason that matches the product's promise (focus = train window, bliss = the OS wallpaper, freelance toolbox = a hill at dusk); crop for a copy lane and for mobile; carry the same treatment through every asset (ART-003).
**Starter tokens.** text lane scrim `rgb(10 31 77 / .40)` takes #5aaaed from 2.5 to 5.0:1 [computed]; image weight: serve WebP/AVIF (a 1199x666 sample 52 KB WebP, 42 KB AVIF, WEAK as a budget); H1 weight 400 serif or sans; container 600-1120.
**Risks.** Image generation unavailable in this environment (survey), licence, heavy LCP image, subject collision with the headline (029 line 3, 005 "n"), 027 thin white headline 2.45:1.
**Evidence.** OBS-004-037, -038; OBS-009-017, -030, -035; OBS-021-004; OBS-027-002, -008, -010; OBS-032-001, -002, -010, -011; assets 3, 4.

### 4. Night Stage
Dark field, colour only as light inside imagery and brand-faced cards.
**Members (2 dark-dominant of 28):** REF-010 Raycast (whole page), 006 GO Club (near-black body, ultramarine light). Dark chapters inside light pages: 002 (security band), 013 (25 % of the page), 015 (#0a0a0a/#111 product panels), 014 (end band), 005 (night finale).
**Signature**
- Field: #08090b = OKLCH(.139 .005 263) at all 7 sample heights (010); #0e0e0f L .16 (006) [VERIFIED]. Chroma share 4 % (010) to 40 % (006); colour sits in red slashes, blue linework, brand-tinted cards, lit device renders.
- Type: 010 Inter weight 600, 64 px, leading 1.0, -0.02 em [VERIFIED source], white lead sentence plus grey follow-up as the default heading unit; 006 lowercase bold 100 px rounded sans [WEAK, still].
- Surfaces: raise by lightness not shadow (nav L .160, card L .16-.17, sidebar ~.21, window edge #29272a as a 1 px stroke), top 1 px inner highlight `inset 0 1px rgb(255 255 255 / .10)` [VERIFIED].
- Rhythm: 010 pauses of 260-628 px read as scenes (but some may be unfired reveals, UNKNOWN); 006 stacks about 17 elements in the hero (overload).
- Assets: product UI, isometric linework, keyboard render, device in hand with light.
**Fits.** Developer, power-user and entertainment-adjacent products, evening-use contexts, brands that sell speed, precision or spectacle.
**Misleads.** Dark is not a style for credibility on its own: 2 of 28 is a base-rate fact about the gallery. Raycast's shipped card shadows (alpha .4-.5) are inert on near-black and are not a depth recipe (review 2 G2).
**Make it not a template.** Give the page a second register (010's blueprint grid and mono for developers), one imagery system, and a text tier plan: #fff / #9a9a9c (7.09:1) / #6c6d6f (3.85:1, large text only).
**Starter tokens.** page `oklch(.14 .005 hue)`; surface steps +.02-.04 L (Raycast) or +.07-.11 (Dockset dark tier); hairline `rgb(255 255 255 / .06-.13)`; text `#fff`, `#9a9a9c`; chroma only in images; keep a light-scheme fallback decision (COLOR-012).
**Risks.** Grey follow-up lines at 20 px/500 fail 4.5:1 (010 3.85:1); button and body contrast on dark was not measured (review 2 gap); forced-colors; dark pages in the corpus have the least implementation evidence.
**Evidence.** OBS-010-003, -010, -035, -036, -038; OBS-006-003, -008, -010, -025, -037; color 3.6, 13; typography 4.3.

### 5. Flat Slab and Paper
Closed palette of flat saturated fields on cream or grid paper; photography and real work carry the content.
**Members (2):** REF-012 Rayon (vermilion #fc3e0c on cream #f6f5f0, olive, lime, maroon slabs), 023 ContextCon (orange action over a #f7f7f7 page, a globe as horizon). Secondary: 001 dashline (flat blue blocks).
**Signature.** Field cream L .97 C .007 H 97 in the hero and toolbox zones only [VERIFIED]; chroma 24 % (012), with 4 hue slabs each carrying one meaning; slabs radius 28-40; heavy neo-grotesque 88 px (est, WEAK) with weight bold-extra; page-as-canvas: 25 px grid-paper with 12 px corner handles; 1376 container with an 852 inner grid for mirrored 2-up cards; irregular gaps 30-443.
**Fits.** Craft, design, architecture and studio tools; products whose users are visually literate; media-rich portfolios.
**Misleads.** Needs real photography and project work (012's hero panel was empty in the capture, UNKNOWN cause); 13 CTA labels with "Learn more" six times; plain black footer is the weakest ending.
**Make it not a template.** Echo the action colour in the hero visual (vermilion button on a vermilion panel, OBS-012-005/-006), and assign each slab colour one meaning.
**Starter tokens.** cream `#f6f5f0`, ink `#111`, action `#fc3e0c` (computed in this pass: white on it 3.60:1, so large or bold text only; `#111` on it 5.25:1; it is 3.30:1 as text on the cream; the page itself ships ~4.3:1 orange on maroon, color study); radius ladder 12 / 28 / 40; hairline grid 25 px at ~4 % ink.
**Risks.** Nav pill almost invisible (1.06:1 vs page), a hero stage that depends on video, four hues drifting into confetti if lightness and chroma are not held constant (color 3.3).
**Evidence.** OBS-012-001, -005, -006, -009, -018, -037, -039, -040, -041; OBS-023-006, -007, -008; layout OBS-012-LA-1.

### 6. Object Stage on Neutral
A grey or white shell where one rendered object, device, glass form or orbit of widgets is the only loud thing.
**Members (4):** REF-015 Butter (chrome keychain, 131 px one-line headline), 001 dashline (glass cube, #eceff4 mosaic), 013 Bevel (phone and watch with an iridescent streak, inset hero card), 016 Dockset (nine rotated widgets around the headline; pinned scroll stage, source-checked).
**Signature.** Chroma 1-14 % (001 13, 013 14, 015 6, 016 1), all from the assets [VERIFIED]; headline 80-131 px at weight 400-500 (015 131 px, 013 80 px est, 016 Newsreader 80 px source, 001 3 lines 103 px est); cropped hero object crossing the nav or the fold (015 overlaps the nav pill); dark stage panels on a light page (015 #0a0a0a/#111); gutters 7-25 px; containers 1080 (016) to 1906 (001 mosaic); 013 flips a 25 % dark chapter, 015 closes on a wordmark with no CTA.
**Fits.** Tools sold on a single memorable idea or object, creative tools, hardware-adjacent or device-led apps, narrow feature sets.
**Misleads.** Needs a real owned render (Blender or commissioned); 015 has 17,000 px with no CTA after the hero; dashline has no hero CTA; wide edge-to-edge layouts are an art decision, not a safe default.
**Make it not a template.** Keep one medium and one light across all assets (REF-015: chrome speculars and one soft top light; REF-016: the product's own widgets rotated 3-12 degrees). Break the frame exactly once.
**Starter tokens.** field `#f9f9f9`-`#fefefe`; dark stage `#0a0a0a`-`#111`; one shadow regime (selective); headline max-width 15-25 characters per line or a 1250 px single line; object crosses fold/nav by 40-100 px.
**Risks.** A hero that sits entirely above the fold reads closed (BM baselines); the dark ellipse under a phone on an otherwise flat page (013) reads as an accident (SHADOW-001); motion-dependent orbit (016) needs a stacked reduced-motion layout and a skip link.
**Evidence.** OBS-015-005, -009, -011, -014, -029, -031, -032; OBS-001-006, -012, -022, -024; OBS-013-002, -019, -025; OBS-016-007, -008, -030, -033, OBS-016-HE-1, OBS-016-MO-1; assets 3.

### 7. Playful World
A named world with its own medium: pixel, mascot, cloud 3D, rounded type, lowercase voice.
**Members (3):** REF-018 dusk bot (16-bit pixel scenes, sprite cast, "free" at 316 px), 003 Vovy (mascot in the headline, blue gradient, hard-edge 3D button), 005 "conversation design" (cyan sky essay microsite, 190 px lowercase, 3D clouds and folders).
**Signature.** Chroma 18 % (003, 018) to 89 % (005); rounded or heavy sans (Nunito in 003/007, 018 General Sans, 005 geometric 800); H1 100-190 px, lowercase or sentence case, weight 500-800 [WEAK except 018]; section rhythm broken by full-bleed pixel scenes 227-432 px tall about every 1500 px (018) with constant gaps (CV 0.11) that still do not read monotone; rotated tape as the page's only diagonal; footer sign-off in the world (night moon, sailboat band).
**Fits.** Consumer apps, indie tools, products with a personality and a mascot, free or low-price offers, communities.
**Misleads.** The baselines' playful brief (BM-C) went to cream paper, flat SVG plant and pastel discs: playful is a world with rules, not decoration (R7, R10). Voice must carry (lowercase, named bots, jokes that explain).
**Make it not a template.** Build the world from a grid and a palette (ILLUS-003): pixel scenes, a sprite cast used as bullets, avatars and inline headline glyphs. Keep a calm base so one grid break reads as an event.
**Starter tokens.** container 1152-1160; radius 20-30; pixel scenes 16-bit palette, 227-432 px tall; headline lowercase 100-108 px weight 500 (018); H2 56 px; chips and bullets from the same sprite sheet.
**Risks.** 005 has no nav, no CTA, 38 % blank and (in the still) copy at 1.41:1, though that number is a pre-reveal scroll state, not a design contrast (see synthesis d); 003's below-hero type fell back to system fonts in the capture (UNKNOWN cause); copy walls repeat the visuals.
**Evidence.** OBS-018-004, -021, -023, -031, -037; OBS-003-003, -032, -033; OBS-005-003, -009, -020, -034, -037; layout OBS-018-LA-1/-2.

---

## Part 2. Archetypes absent from the corpus (GENERAL RECOMMENDATION, no corpus evidence)

These exist so that a brief about a jeweller, a bank, a children's brand or a developer API is not forced into the corpus taste (blue sky, glass, centred stack). Values are design reasoning, not measurements; verify against the build's own contrast and QA gates. Typographic claims about specific faces are general knowledge, not verified in this session.

### 8. Editorial Luxury (GENERAL RECOMMENDATION)
- **Signature.** Warm or cool neutral field with a deep ink, one restrained metal or jewel accent; a high-contrast text serif or a refined grotesque at 56-96 px with generous leading (1.05-1.15) and a quiet sans for UI; large photographic plates with deliberate crops; asymmetric 12-column layout with wide margins; long sections of 8-10 viewports; slow, sparse motion.
- **Fits.** Premium goods, hospitality, high-ticket services, fashion and objects, anything priced on taste. **Misleads** for dense, tool-like or price-comparison pages.
- **Not a template.** Photograph direction (one lens, one grade), a distinct typographic gesture (a drop cap, a big numeral), captions and credits as texture. **Risks.** Low-contrast grey on cream; heavy image payloads; "luxury = thin weights = illegible". The unguided baseline's warm paper plus Fraunces plus eyebrow anatomy is a cheap imitation of this archetype: it keeps the costume and drops the photography and the asymmetry.
- **Starter ranges.** Field L .96-.98 warm tint C .008-.02; ink L <= .2; accent chroma <= .12; H1 weight 300-500 serif; container 1100-1280 with image plates up to full-bleed; gaps 160-320 px.

### 9. Swiss / Typographic Grid (GENERAL RECOMMENDATION)
- **Signature.** A visible grid, one or two sizes of one grotesque used at extreme scale contrast (e.g. 14 px labels against 120-240 px headlines), flush-left ragged-right, hairline rules, numbered indices, black/white with one signal colour, almost no imagery or shadow; information design as the picture.
- **Fits.** Agencies, studios, publishers, developer-facing and data-dense products, anything with a lot to say. **Misleads** for consumer apps that need warmth or for pages with no content to set. Corpus bridges: 005 and 015 (type as image), 001 (mosaic with 7-8 px gutters), 010 (mono voice).
- **Not a template.** Let the grid break once; choose a typeface with character; use a real idea for the big words. **Risks.** Cold monotony; accessibility of tiny labels; "brutalist" cosplay without content.
- **Starter ranges.** 12-column grid, 8 px baseline, size ratio >= 6:1 between display and label, tracking -0.04 em at display, hairline 1 px at 12-20 % ink.

### 10. Playful Maximalist (GENERAL RECOMMENDATION)
- **Signature.** Saturated multi-hue palette with fixed lightness and chroma, big rounded shapes, stickers, hand-drawn marks, mixed type sizes and rotated elements, motion with bounce, illustrated characters; density is the point.
- **Fits.** Children, education, games, social and creator products, community brands. **Misleads** for trust-led or high-risk purchases. Corpus bridges: 018 (world-building), 003 (mascot), 012 (four slab hues with a rule).
- **Not a template.** Pick a system (shapes from one grid, one outline weight, a limited palette) and keep a calm reading lane for the copy. **Risks.** Confetti (BM-C had six hue families); contrast of text on saturated fields; motion overload and reduced-motion handling.
- **Starter ranges.** 4-6 hues at the same OKLCH L (.80-.88) and C (.10-.16) as tints, ink at L <= .25; radius 24-56; hard offset shadow only if the brief earns it (neo-brutal); bounce 0.1-0.3 only here.

### 11. Documentary Photographic (GENERAL RECOMMENDATION)
- **Signature.** Full-bleed, honest photography (people, places, process) with captions, minimal chrome, text on scrim or beside the image, quiet grotesque or humanist serif, long narrative scroll, real names and numbers.
- **Fits.** Nonprofits, healthcare services, local services, food, travel, B2B services with human proof, brands whose evidence is people. **Misleads** when no real photography exists (stock faces destroy it; IMG-008 forbids fabricating people).
- **Not a template.** One grade and one lens; crops planned for mobile; captions that carry facts. **Risks.** LCP and weight (budget images with AVIF/WebP and `fetchpriority`), text over busy photographs (use the worst-decile contrast method), licensing.
- **Starter ranges.** Hero image <= 250 KB at 1600 px WebP (provisional), text lane L <= .18 behind white type or ink on a pale area, 3:1 at the worst decile for large text.

### 12. Technical Blueprint (GENERAL RECOMMENDATION)
- **Signature.** Dark or pale-blue engineering ground, hairline grid, monospaced labels and annotation callouts, schematic linework in one signal colour, code and diagram as hero, tabular numerals, restrained motion (draw-on lines).
- **Fits.** APIs, infrastructure, hardware, security, data products with expert buyers. **Misleads** for consumer storytelling. Corpus bridges: 010's developer section (blueprint grid, 14 px mono, isometric linework), 012's grid paper with corner handles, 018's mono meta.
- **Not a template.** Draw diagrams of the real system; use real code and real numbers; give the grid a job (alignment of callouts). **Risks.** Illegible 11 px labels, low-contrast hairlines on dark, decorative grids with no job (the sky-concept trend). 
- **Starter ranges.** Hairline 1 px at 8-14 % white on `L .14`; mono 12-14 px with +0.06-0.1 em tracking; signal chroma .15-.2 at one hue; `font-variant-numeric: tabular-nums`.

---

## Part 3. Selection procedure

Run top to bottom; stop eliminating when one or two archetypes remain; then run the distinctiveness check. Write the answers and the archetype chosen, plus the nearest alternative rejected and why (as HERO-001 and TYPO-001 already require for structure and type).

1. **Is there a legible product surface?**
   - Real UI or a UI that can be built with specific data: keep 1, 2, 4, 6. A real object or device: 6, 4. Only a place, mood or story: 3, 11, 8. None and the copy is the product: 9, 7 (essay), 8.
2. **What can actually be produced or licensed?** (Environment check, not taste.) No image generator, no photographer, no Blender: eliminate 3, 8, 11 and render-led 6 unless the user supplies assets; say so plainly (ART-007) and substitute the code-makeable version (HTML UI, CSS ramps, pixel or vector worlds). Blender available: object stage 6 is open. A licensed image the user supplies: 3 and 11 open.
3. **How does the audience decide?** Reads and compares before acting (finance, infrastructure, enterprise, health): 1, 4 (developer), 9, 12; avoid 2, 7, 10 as primary. Decides on feeling (consumer, creator, travel, kids): 2, 3, 6, 7, 10. Decides on proof by peers: add the proof device before choosing look.
4. **Price and risk.** High ticket or high trust (money, health, data): 1, 8, 9, 11, 12 and a calm contrast posture; low or free: 2, 6, 7, 10 allowed more risk. One-time or app-store ask: device-led 6 and the App-Store proof strip (006, 013, 014).
5. **Brand personality as three adjectives.** Map: precise/calm to 1 and 9; luminous/aspirational to 2; crafted/warm to 3, 5, 8; fast/technical to 4 and 12; witty/friendly to 7 and 10; distinctive/object-led to 6. If the three adjectives do not map to one archetype, pick the one that matches the adjective the brand would least like to lose.
6. **Field and mode.** Daytime, reading, broad audience: light. Evening use, developer, media, spectacle: dark (archetype 4) is allowed, plan the text tiers first. Record a one-sentence use scene (impeccable's rule) before choosing light or dark; "by category" is not a reason.
7. **Differentiation check.** Would three competitors plausibly look like this? Sky and glass (15 of 28 designs tagged) and Quiet Product Stage are the crowded corners. Then keep the archetype only if you apply its "not a template" column and own one non-UI picture or type move (ART-002, HERO-010). Also test against the unguided default: warm paper plus Fraunces-style serif plus eyebrow-anatomy sections (RED R1-R3): if the draft matches it and the brief did not ask for it, restart from step 1 with a different archetype.
8. **Gate checks that cut across archetypes.** Contrast plan (3:1 large and 4.5:1 other, worst decile), a still state for every reveal, a mobile plan (no corpus evidence: re-author, do not scale), and a stated reason for any sky, glass or pill nav (ART-004, SURF-005, NAV-001).

**Output of the procedure.** `archetype: <name> | rejected: <name> because <reason> | non-UI signature: <what> | field: <colour and reason> | type: <system> | proof: <devices and where> | assets: <real, built, substituted, missing>`.
