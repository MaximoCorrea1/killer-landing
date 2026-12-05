# Assets and art direction: domain study

Specialist: visual assets and art direction (prefixes ART, IMG, ILLUS, 3D). Rules: `assets-rules.md`. Date: 2026-12-02.
Inputs: 33 records (`python tools/refq.py fields visual_assets.*`), A1-A6 batch cross-references, `live-site-forensics.md`, `installed-skills-survey.md`, `benchmarks/runs/RED-baseline-observations.md`, crops and tiles re-inspected, PIL measurements on originals, five code-only experiments (section 7) and web verification of licences (section 8).

**Sample base (research-review-2, G7).** 33 images, 28 independent designs: REF-022 is the live WorkOS hero (= REF-002), REF-020 and REF-030 re-crop REF-019 (Gabrun), REF-025 crops REF-024, REF-026 is a mid-page crop with no hero. "S28" = the other 28 (18 live pages 001-018 plus concepts 019, 021, 023, 024, 027-029, 031-033). Every "of 33" count of the first edition was recounted over S28 from the records; unchanged numbers are those that never touched a duplicate.

**Survivorship caveat.** The corpus is a hand-collected gallery of strong 2024-2026 software pages and concepts, with no generic or failed pages and no controls beyond two baselines (n=2). "31 of 33 carry an art asset" or "17 of 33 tag sky" says what collected pages do, not what makes a page work; rules built on those shares are SHOULD or CONSIDER and carry that scope. The experiments in sections 4 and 7 are my own code outputs: they show what an agent can produce here, not what any reference did.

Evidence words follow `reference-record.md`. Experiments are mine and VERIFIED as "this code produced this image here"; they say nothing about how any reference was made. Fonts belong to `typography.md` (link only).

## 0. Short answer

1. The corpus is not asset-poor, it is asset-directed: all 28 independent designs carry at least one non-UI art-direction asset (sky, photo, render, painting, mesh, mascot), and still all 28 when icon sets, logo walls and avatars are not counted as art. The first edition's 31 of 33 had two misses, REF-020 (a mockup wrapper, a re-crop of REF-019) and REF-026 (a mid-page crop outside S28). The baseline agents ship none (R10).
2. The strongest pages are strong because one *medium* and one *light* run through every asset (REF-018 pixel world, REF-015 chrome objects on grey, REF-001 ice-blue glass in studio light), not because the assets are expensive.
3. What a code-only agent can make at near-reference fidelity: product UI as HTML, frosted CSS surfaces, gradient meshes, grain, grid paper, pixel-art worlds, icon systems. What it can make at "recognisable approximation" fidelity: sky (WebGL or baked), CSS 3D glass, Blender-rendered objects where Blender exists. What it cannot make without a human or an external generator: photography, painterly illustration, characters, lifestyle/hand-in-phone shots, 3D people.
4. The honest course is a named substitution with a stated fidelity gap and a visible slot for the real asset, never a silent decoration.

## 1. Quantitative tables (28 independent designs; first edition used all 33 records)

Source: `visual_assets` in each record. Over the 28 independent designs: 126 asset entries, 2-8 per design (median 5), 78 marked essential (62 %). (First edition over 33 records: 137 entries, 1-8, median 4, 86 essential; the five dropped records are re-crops or have no hero.)

| Asset type | Designs | Essential / decorative | REF IDs |
|---|---:|---|---|
| product-ui-html | 14 | 13 / 1 | 001 002 004 007 008 009 010 011 015 016 017 018 029 033 |
| photography | 13 | 9 / 4 | 001 003 007 010 011 012 013 014 015 017 021 027 032 |
| glass-3d (tag conflates CSS glass with 3D renders) | 10 | 7 / 3 | 002 005 006 007 008 015 019 028 032 033 |
| device-mockup | 9 (10 entries: REF-006 lists two) | 9 / 1 | 003 004 006 007 008 011 013 014 024 |
| icon-set-flat | 8 | 4 / 4 | 001 002 003 004 009 012 017 027 |
| 3d-render-object | 7 (8 entries) | 3 / 5 | 005 009 012 013 014 015 024 |
| sky-clouds | 7 | 7 / 0 | 004 005 007 008 013 028 029 |
| logo-wall | 7 | 3 / 4 | 001 006 010 013 014 015 019 |
| avatars | 6 | 0 / 6 | 004 005 008 019 021 023 |
| grid-paper-texture | 5 | 1 / 4 | 001 004 012 019 031 |
| icon-set-3d | 4 | 2 / 2 | 002 010 011 014 |
| gradient-mesh | 4 | 3 / 1 | 013 017 019 024 |
| product-ui-screenshot | 4 | 4 / 0 | 008 012 013 014 |
| character-mascot | 3 | 2 / 1 | 003 016 018 |
| painterly-illustration | 3 (+REF-018 "painterly-illustrative") | 4 / 0 | 004 009 031 018 |
| vector-illustration, grain-texture, abstract-shapes, light-effects | 3 each | mostly decorative | 005/006/010 · 005/009/016 · 010/012/017 · 003/004/006 |
| singletons | 1 each | | 3d-render-scene 001, video 012, map-globe 023, emoji 014, hand-drawn 009, pixel-wordmark 003, pixel-type 018 |

(Dropped with the re-crops: product-ui-html 022 025 026, device-mockup 020 025, glass-3d 030, gradient-mesh 030, grid-paper-texture 030, icon-set-3d 022 025, data-viz 026.)

Product presentation split (records with any of html / screenshot / device): html 14 (12 of the 18 live pages, 2 of the 10 independent concepts), screenshot 4, device 9. HTML-only (no screenshot, no device): 10 designs (001 002 009 010 015 016 017 018 029 033). Device without HTML: 5 (003 006 013 014 024). Designs with no product-ui-* or device asset type: 8 (005 019 021 023 027 028 031 032); REF-005 is a narrative microsite, the rest are concepts, and 019/028 show CSS glass cards as a product stand-in.

Atmosphere: `atmospheric-sky` is the primary aesthetic of 15 of the 28 designs (17 of 33 records) but only 7 carry a `sky-clouds` asset; the rest use a blue gradient or mesh. Sampled sky hues stay in H201-221 (A6; my samples H203-221, section 11).

Verified media in live sites (`live-site-forensics.md`, counts are references in raw HTML/CSS): Artec 8 `.mp4` + 91 `.webp`; Rayon hero `<video>` + 52 `.webp` + 484 `.png`; Portal 114 `.webp` + 79 `.png`; Tripsy 116 `.png` + 16 `.jpg`; Bevel hero background `.mp4` ("tunnel") with `.avif` posters; Calendly many `.riv` with `.webp` posters; Vovy Rive runtime; dusk bot 17 `.webp`. Reading: pre-rendered raster and short video are the delivery norm on the sites that could be inspected; no site shows three.js in HTML, but JS bundles were not grepped (UNKNOWN, not "absent").

## 2. Asset catalogue

Fidelity scale used below (my definition): F1 = indistinguishable from the reference class at 1x; F2 = convincing, same visual language, a trained eye sees the difference; F3 = recognisable approximation, the genre reads, simplification is visible; F4 = placeholder only. "Hypothesis" confidence is the analyst's, carried over.

| # | Asset class | Where (REF) | Purpose | Essential? | Likely made (confidence) | What reproduces it | Code-only fidelity | Cost (author / runtime) |
|---|---|---|---|---|---|---|---|---|
| 1 | Product UI as HTML | 14 designs; hero in 002 007 008 010 011 017 018 | Proof of output at the fold; micro-interaction per feature | Yes in 13 of 14 | DOM/CSS components, sometimes real data (STRONG for 002 007 011 018; WEAK 004 008 009 010) | Hand-written HTML/CSS, `grid`, `clamp`, SVG gauges, CSS keyframes for typing/scan states | F1-F2 (it is the same material) | Medium / light (KB of markup) |
| 2 | Product screenshot | 008 012 013 014 | Real states, tight crops | Yes | Real exports (STRONG) | User-supplied PNG; `object-fit`, rounded mask | F1 only if user supplies; else not possible | Low / medium (WebP/AVIF) |
| 3 | Device mockup (phone/laptop frame with UI) | 9 designs; Apple-style in 006 013 014 024 | Context, credibility, "Apple association" | Yes in 9 of 10 entries | Rendered frames + composited UI (STRONG raster; tool WEAK) | CSS/SVG device frame + HTML UI inside (REF-011 phone is HTML, STRONG); Blender render of a phone mesh | F2 flat frame; F3 lit/angled render | Medium / light-medium |
| 4 | Device-in-hand photography | 006 (2 shots) | Human scale, lit blue rim | Yes | 3D render or stock hand composited (WEAK) | Nothing here without photo/3D hand | Not possible (F4 at best: tilted CSS phone, no hand) | High / medium |
| 5 | Photography (lifestyle, destination, portraits) | 13 refs | Emotion, human proof, replaces UI when no product (021 027 032) | Yes in 9 of 13 | Stock, user photos, AI-generated (032 smear artefacts, WEAK) | Unsplash/Pexels/Poly Haven, user uploads; PIL crop/grade/overlay | F1-F2 if sourced and graded; 0 if none sourced | Low-medium / heavy (budget needed) |
| 6 | Sky / clouds | 004 005 007 008 013 028 029 (+031 painted, 027 wallpaper) | Atmosphere, metaphor, text lane | Yes (7/7) | Photo cut-outs, renders, AI (STRONG on look; method WEAK) | Section 4 | F3 (WebGL/baked); F1 only with a licensed photo | Medium / light (baked) to heavy (photo) |
| 7 | 3D hero object / scene | 001 (glass wall scene), 015 (keychain), 005 (moon), 024 (tiles), 033 (ghost die) | Focal object; memory | Yes in 001 015 024 | Pre-rendered, possibly real-time (STRONG 3D; delivery UNKNOWN for 001 and 015) | Blender headless render to AVIF/WebP/MP4; three.js procedural; CSS 3D | F3 (tested, section 7) | High / light (image) to heavy (WebGL) |
| 8 | Frosted-glass UI surfaces | 005 folders, 019 (= 020, 030) and 028 cards and pills, 032 nav/email pill | Product stand-in, depth over image plane | Yes | Figma-built or CSS (STRONG) | `backdrop-filter`, 1 px light borders, layered shadows | F1-F2 | Low / medium (blur cost) |
| 9 | 3D / emoji-style icon tiles | 002 010 011 014 | Module identity, scan anchors | Half | Apple-emoji-style glyphs on glass squares (STRONG look) | CSS tile + flat icon (F3 substitute); Blender-extruded icons (untested); user/licensed 3D set | F3 substitute | Medium / light |
| 10 | Flat / line icon sets | 8 refs (1.5 px stroke, rounded chips) | Scannability | Half | Lucide-like (STRONG) | Lucide, Phosphor, Heroicons (MIT/ISC) | F1 | Low / light |
| 11 | Gradient mesh / glow / light effects | 013 017 019 024; 003 004 006 | Atmosphere without imagery; emissive blue | Mostly | CSS radial gradients; blurred mesh + grain (STRONG look; method UNKNOWN for 017) | Layered `radial-gradient`, `filter: blur`, SVG grain; WebGL shader for animated mesh | F2 (static), F3 (REF-017 quality) | Low / light |
| 12 | Painterly / pixel scenes | 004 wallpapers, 009 dusk painting, 018 pixel worlds, 031 clouds | Brand world, "era" | Yes | AI-generated or hand-made (STRONG raster) | Pixel art by code (tested F3); painterly needs external generation or user art | Pixel F3; painterly not possible | Medium / light |
| 13 | Mascot / sprite cast | 003 robot (3 poses), 016 octopus, 018 sprites in 6+ colours | Brand memory, replaces icon system | Yes in 003 018 | 3D/AI robot (003); flat vector (016); 16x16 sprites (018) | SVG rect sprites (018 style, feasible); vector silhouette (016); 3D robot not possible | Pixel F2; vector F3; 3D not possible | Medium / light |
| 14 | Vector illustration | 005 stamps, 006 runner band, 010 isometric FIG_01-06 | Vignettes, technical-manual feel | No (2 of 3) | Bespoke SVG/halftone (STRONG) | Hand SVG; isometric via CSS transforms or Blender line render | F3 | High / light |
| 15 | Textures: grain, grid paper, dots | grain 005 009 016; grid 001 004 012 019 031 | Tactility; drafting metaphor (012) | 1 of 8 essential | Noise overlay; hairlines at ~3 % darker (012) | SVG `feTurbulence`, `repeating-linear-gradient` | F1 | Low / light |
| 16 | Logo walls, avatars | 7 and 6 refs | Borrowed trust, human proof | Logos half, avatars never essential | Real marks, stock/real faces | User-supplied only; initials avatars; never invent customers | F1 only with user input | Low / light |
| 17 | Abstract brand shapes | 010 red slashes, 012 selection handles, 017 arcs | Brand mark; canvas metaphor | 010 yes | Render + grain (WEAK) / 12 px squares (STRONG) | CSS gradients + SVG grain; absolute squares | F2-F3 | Low-medium / light |
| 18 | Map/globe, data-viz, video, hand-drawn | 023 (map), 012 (video), 009 (hand-drawn); 026 (data-viz) lies outside S28 | Place as product; metric made tangible | 023 012 yes | WebGL globe (WEAK), SVG gauge (STRONG), MP4 loop | SVG map/gauge; MP4 via ffmpeg (tool present, NOT exercised) | Gauge F1; globe F3; video needs source footage | Medium / medium |

Observation on `glass-3d`: the tag mixes two different things. CSS frosted UI (019, 028, 030, 032 pills, 005 folders hypothesis) is reproducible at F1-F2; true rendered objects (007 icons, 008 keycaps, 015 tiles, 033 block, 006 App Store icon) need a render. Rules treat them separately (ILLUS vs 3D).

## 3. Art direction: what unifies the best pages

An "art-direction moment" is a recognisable, ownable visual decision that survives removing the logo. Five levers that the best pages hold constant across *every* asset:

| Lever | REF-018 dusk bot | REF-015 Butter | REF-001 dashline | REF-016 Dockset | REF-004 Cap | REF-009 Portal | REF-012 Rayon |
|---|---|---|---|---|---|---|---|
| Light | flat, no shading (pixel) | single soft top light, chrome speculars | soft studio light, glass edge highlights | soft shadow, even | soft sunlight gradient on clouds | dusk glow, UI pane lit by painting | warm tungsten in photos, flat UI |
| Material | pixel / matte | chrome, enamel, neon plastic | translucent glass, one saturated blue solid | paper-like white cards | cloud, glass, paper | glass pane over painting | paper (cream grid), slabs |
| Era / medium | 16-bit pixel throughout (scenes, sprites, type "free") | 3D render + neutral UI | 3D render + line icons | product-derived UI | rendered sky + painted wallpapers | painted raster + UI | photo + screenshots |
| Palette | blue/green sky + bot colours | grey field, chroma only in objects | ice blue + one royal blue | white, colour only inside widgets | pastel per mode | dusk violet/pink + one blue CTA | cream + vermilion |
| Camera | frontal, game-like | slightly low, hanging object | three-quarter, isometric-ish | frontal floating | frontal | frontal | frontal crops |

Pattern (STRONG; the seven pages are my selection of the most art-directed, not a random sample): on all 7 the lever that carries identity (medium, light or palette) is held constant for all non-UI assets and the UI itself is kept neutral (A1 principle 1, A3 P1, A4 principle 1, A5 principle 1: "spend chroma in bounded zones"). Unity does not require a big budget: REF-018's whole world is a 16-bit palette; REF-016's is the product's own widgets, rotated 3-12 degrees; REF-012's is a 25 px grid and 12 px corner squares (OBS-012-009, -018).

Failure modes when the unity is missing (all observed, with evidence):

1. **Medium mixing without a shared treatment.** REF-031: anime-style cloud art over a clean sans payments UI (A6 OBS-031-006); REF-014: glossy 3D folder next to flat pastel disc icons (A2); REF-017: placeholder-looking pastel arc art in the four collapsed cards (A4, WEAK); REF-019: stock 3D avatar pack "to humanise the diagram" (A6).
2. **Decoration with no job.** Faint grid and light-beam overlays under 10 % contrast (A6 OBS-019-009, -030-008/009, -031-007); the baseline's lavender and peach circles (R7).
3. **Generic-model look.** Mirrored cloud banks (my OBS-029-AS-1, correlation 0.93), smear at the window edge (OBS-032-011), mirror-symmetric generation in REF-029. Result: the page reads as a style, not a point of view (A6 trend item 4).
4. **Asset overpowers the message.** White headline over sky, worst decile (capture.py method): 4.29, 3.41, 3.09 down the three lines of REF-029, 3.66 REF-031, 2.45 REF-027 (see section 4.2 and `color-surfaces.md` T5).
5. **No moment at all.** The baseline: UI cards only, flat SVG plant, warm paper, Fraunces; one taste for opposite briefs (R1, R2, R10).

Corollary for a skill: the art-direction decision must come *before* asset selection and must be written down in five fields (light, material, era/medium, palette, camera) so every later asset can be checked against it (ART-001).

## 4. Atmospheric sky deep dive

### 4.1 Trend versus principle

Principle (STRONG, A6 section 4): a background image plane gives depth by occlusion without 3D tooling; one hue with a value range; white objects carry action; atmosphere at the edges, copy lane clear; saturate the hero, release below; atmosphere carries a story when it has a reason (travel 029, "bliss" 027, window for focus 032).

Trend (STRONG): 15 of the 28 independent designs tag it primary (17 of 33 records before de-duplication), 8 of the 10 independent concepts carry the tag (019, 021, 027, 028, 029, 031, 032, 033); floating pill nav in 7 of those 10 concepts (`hero.md`); white glass cards with invented numbers; category-agnostic (payments, productivity, travel, OS, focus share one backdrop; REF-019 and REF-031 share a headline). Counter-evidence that it is not required: REF-022, 023, 024 reach the same polish with near-white pages and one accent (A6).

Trend risk for this project: any brief that does not give the sky a reason will land in the most crowded 15/28 corner. It must be gated (ART-004).

### 4.2 Contrast note (a correction to the "fails" shorthand)

A6 states white headlines on sky "fail" at 1.5-3.7:1. WCAG 2.x SC 1.4.3 asks 4.5:1 for body text and 3:1 for large text (>= 24 px regular or >= 18.66 px bold). Hero H1s are large, so their bar is 3:1; sub-copy below 24 px needs 4.5:1. All figures now use one method, the worst decile of the rendered background behind the text (the method of `tools/capture.py`; `color-surfaces.md` T5 lists median and decile side by side): REF-029 lines 4.29, 3.41, 3.09 and REF-031 3.66 pass 3:1 as large text; REF-027 (2.45) fails. The first edition's numbers (4.16, 3.76, 3.43; 3.17; 2.37) were single-point samples of the local sky, a third method, and are superseded (research-review-2, G11). Rule ART-005 uses: every line at 3:1 (large) or 4.5:1 (smaller) at the worst decile, with no separate 4.5 target for the H1. (Source for thresholds: general knowledge of WCAG 1.4.3; not re-fetched this session.)

### 4.3 Production methods compared

Experiments are in `scratchpad\assets\` (section 7 for paths). Same composition each time: 1440x900, blue gradient (#0b6fd6 to #bfe0fb), centred white 84 px headline, cloud banks at bottom corners.

| Method | How | Result seen | Weight | Fidelity | Licence | Risk |
|---|---|---|---|---|---|---|
| A. Licensed photo (cumulus), crop + grade | Unsplash/Pexels/Poly Haven skies; PIL crop, hue shift to the page blue, gradient overlay for text lane; WebP/AVIF | Not exercised (no photo sourced this session; NOT CHECKED). This is how REF-021/027/028/029 look (STRONG) | Poly Haven 8K tonemapped JPG pages list about 4-6 MB (search result); no licensed photograph was weighed; indicative non-synthetic point: REF-029 (clouds plus UI cards, 1199x666, already JPEG-compressed) encodes to 52 KB WebP q80 / 42 KB AVIF q60, about 84 / 68 KB scaled to 1440x900 by pixel count, measured only as a weight sample and not shipped | F1 | CC0 / Unsplash / Pexels (section 8) | Stock-looking; same photos on other sites; heavy if not downscaled |
| B. Photo cut-outs (alpha) | Luminance/blue-difference key of white cloud on blue sky, RGBA WebP, positioned at corners (REF-007 hypothesis, STRONG look) | Not exercised (NOT CHECKED) | RGBA 1600x700 sprites measured 103-117 KB for a procedural stand-in (synthetic noise, not a photograph) | F1-F2 | as A | Hard edges where cloud meets haze |
| C. SVG `feTurbulence` + `feDiffuseLighting` on divs | Three `div`s with `filter:url(#cloud)` | Reads as cotton wool or popcorn texture, cream tint (my matrix), crumbly edges; sky bands read only at a glance | 2 KB page | F3 low; I would not ship at hero size | n/a (own code) | Filter re-rasterises on resize; animating it is expensive (not measured) |
| D. Raw WebGL fbm fragment shader | 25-line GLSL, 6 octaves, value noise with smooth interpolation, density from fbm + vertical envelope, shade from offset sample | Soft cumulus banks with directional shading; the nearest to REF-028/029 at thumbnail scale; lacks crisp billow edges and the white-to-blue haze of photos | 2 KB page; GPU cost per frame NOT measured (one static draw) | F3 | n/a (own code) | Mobile GPU cost, battery; needs pause-offscreen, DPR cap, static fallback |
| E. Bake D to an image | Capture or `canvas.toBlob`, then WebP | 27 KB WebP at 1440x900 (headline text included in my capture; smooth procedural content, see the weights caveat below) | 27 KB (synthetic) | F3 | n/a | Loses animation; best default |
| F. numpy/PIL bicubic-upsampled noise sprite | Random grid, `Image.resize(BICUBIC)`, density threshold, offset-shade | Streaky diagonal hatching, grid-wrap seam, obviously procedural | 103-117 KB RGBA | F4 | n/a | Reject; shows the lesson: interpolation kind and domain warping matter more than octave count |
| G. CSS gradient blobs (`radial-gradient` stacks, `box-shadow` clouds) | Not exercised (NOT CHECKED) | Cartoon clouds only | tiny | F3-F4 | n/a | Reads as "flat illustration", suits REF-031/005 cartoon direction, not photo direction |
| H. Painted/pixel | Pixel clouds as rects with dithered gradient (section 7 test) | Clean 16-bit sky | 5 KB PNG (1280x480) | F3 for a pixel brand; wrong for photo-sky brands | n/a | Only if the whole page is pixel (REF-018 logic) |

**Weights caveat (research-review-2, G12).** The weights in this table and in section 7 (27 KB baked shader, 8 KB and 7 KB Blender render, 103-117 KB noise sprite, 5 KB pixel PNG) come from smooth, procedural or flat-colour content that compresses far better than photographs, grain or detailed renders. They show that these methods are cheap to deliver; they are **not** a basis for a page-weight budget. The only non-synthetic weight sample is the REF-029 point above, itself a recompressed capture. A budget needs the real asset at the real size (IMG-007).

Reading: the sky is the one asset where licence-clear *photography* (A or B) beats anything an agent can write, and where the honest fallback (E) is good enough to ship with a stated gap. Never ship C at hero size.

### 4.4 Licence-clear sources for each method

- Photos: Unsplash (free, commercial, no attribution; no selling unmodified; no competing service), Pexels (free, edit, no attribution; no implying endorsement, no trademark use), Poly Haven skies HDRIs (CC0; 8K tonemapped JPG available). Links and quotations in section 8.
- Procedural: own code (D, E). Blender Cycles sky/volume clouds: not tested (NOT CHECKED).
- Painted: not producible without generation or user art (section 7).

### 4.5 Implementation recipe (sky, default)

1. Decide with ART-004 whether sky is justified. If yes, choose A/B when a licensed photo is available, otherwise E (baked shader) with the gap stated.
2. Write the copy lane first: a gradient overlay `linear-gradient(180deg, rgba(8,40,110,.35), transparent 55%)` behind the headline, then measure contrast (ART-005).
3. Edge-load the clouds: banks at left/right/bottom, centre calm (A6 principle 4; REF-028, 029, 031).
4. Serve AVIF/WebP at 1x and 2x widths, `fetchpriority="high"` only on the LCP image, CSS gradient as the paint-before-image fallback of the same hue.
5. Release below the hero: saturated hero, near-white (#f8fbff in REF-033) sections beneath (A6 principle 5).

## 5. Product presentation

Options and when each wins (evidence in parentheses; the skill context matters: most briefs will not come with a real product build):

| Option | Wins when | Evidence | Loses when |
|---|---|---|---|
| HTML-built UI (DOM/CSS) | No real screenshots exist; the UI is the proof; you want crisp 11 px text, state changes, typing, hover; light payload | 14 of 28 designs (12 of 18 live pages); live: 002, 007, 010, 011, 015, 017, 018 (REF-018's window literally says "a live demo. click around."; REF-010 typed text with cursor, A5 OBS-010) | Data is invented and presented as proof (A6: "$3,050.00, 42 %, 10X" proves nothing); text below ~11 px at page scale is illegible (A1 OBS-002-024, OBS-011-008; REF-001 9-11 px) |
| Real screenshot | A shipped product exists; authenticity beats polish (012 Rayon tight crops; 013 Bevel; 008 notes/participants) | 4 designs | Heavy, blurry at DPR 2 if exported small, goes stale |
| Device mockup (CSS frame + HTML/screenshot) | Native app, "Apple product marketing" archetype (006 013 014 024; REF-011 phone is HTML) | 9 designs | Flat frame looks dated; lit angled renders need Blender; hand-held needs photo/3D |
| Floating UI cards, rotated 1-12 degrees | You have several small outputs, the product is widgets/results, or the fold must be crossed (REF-016 9 floaters at 3-12 degrees; REF-009 1-4 degrees; REF-029 -6/+5; REF-028 fan; REF-014 cards around phone) | 5-6 records | Cards float with no hierarchy; every card the same size |
| Device-in-hand photography | Consumer app wanting human scale (REF-006 only) | 1 record | Needs a photo or a 3D hand; not producible here |
| Product-as-place (wallpaper, window, globe) | The sky/place is the metaphor and there is no UI worth showing (027 032 023 021) | 4 records | Needs licensed imagery and a safe text zone |

Decision for this environment: HTML-built UI is the default because it is the only presentation that is both reproducible at F1-F2 and honest, *provided* the data is plausible-and-specific, flagged as sample, and the container is labelled for assistive tech (ART/IMG rules). Staging matters as much as the UI: every strong page stages it (image plane behind: 004, 008, 009, 011; occlusion/overlap: 029, 028, 019; tilt: 016, 009; fold crossing: 004 014 003 008 per A2 principle 1).

## 6. 3D: what is feasible

| Route | What it is | Evidence in corpus | Feasible here? | Weight/perf | Licence |
|---|---|---|---|---|---|
| Pre-rendered image/video | Render offline, ship WebP/AVIF or MP4/WebM | 001 (STRONG 3D; "video or sequence" hypothesis), 015, 005 moon, 024 tiles; verified `.mp4`/`.webp` on Artec (8 mp4 orbit clips), Bevel (hero mp4), Rayon (hero video) | Yes where Blender exists: Blender 2.90 headless rendered a glass-tile scene (Cycles CPU, 960x540, 40 samples + denoise) in about 18 s render time; 572 KB PNG, 8 KB WebP, 7 KB AVIF (section 7; smooth synthetic render, not a budget basis). Blender is present on this machine only (NOT CHECKED elsewhere) | Lightest delivery | Blender GPL; output is yours; textures CC0 (ambientCG, Poly Haven) |
| Procedural CSS 3D | `perspective`, `preserve-3d`, `rotateX/Y`, `backdrop-filter` tiles, layered shadows | 019 030 (Figma-built frosted, CSS candidate), 005 folders (hypothesis) | Yes; tested wall of 12 frosted tiles + blue slab (section 7): reads as frosted glass in perspective, flat, no thickness/refraction | Light; blur cost scales with area | n/a |
| three.js (vanilla) | Real-time WebGL scene, MIT | 015 keychain and 023 globe candidates (WEAK; no verification) | Writable; no render test run (needs the library via npm/CDN; install is out of scope here; NOT CHECKED) | Bundle size NOT measured; GPU per frame | MIT, 2010-2026 three.js authors (raw LICENSE fetched) |
| React Three Fiber | React renderer for three, MIT (Poimandres 2019-2025) | none verifiable | Same as three.js, adds React dependency | Same | MIT |
| Spline | Visual 3D editor with web export | 005 hypothesis only ("Spline/Three.js scene", WEAK) | Needs the Spline GUI and an account; not an autonomous code path. Free plan: web exports carry a watermark; code export only Pro+ (pricing page). Export menu lists GLTF/GLB, PNG/JPG, MP4/WebM/image sequences; plan limits for those NOT CHECKED. Community files: CC BY 4.0 (attribution) | Spline runtime weight NOT measured | CC BY 4.0 for community files (docs) |
| Rive / Lottie | Vector animation runtimes | 003 Vovy (Rive, verified), 017 Calendly (`.riv`, verified) | Playback yes; authoring `.riv` needs the Rive editor; Lottie JSON is hand-writable but costly. Use community files only with CC BY attribution | Small | Rive community CC BY; LottieFiles free licence; lottie-web MIT |

Reading: the corpus evidence points to *pre-rendered* for hero objects and *CSS/HTML* for UI; real-time WebGL is a rarity (two candidates, both WEAK). For this project: render offline if Blender exists, else CSS 3D with the fidelity gap stated, else a flat illustrated tile; use three.js only when interaction is the product (rule 3D-003).

## 7. What the missing image generator rules out, and what still works

Environment fact (`installed-skills-survey.md`, section "Image generation"): no built-in image tool; `design.exe` and impeccable's `generate-image.mjs` need an OpenAI key (presence NOT CHECKED); `claude-seo:seo-image-gen` needs an unconfigured MCP. Treat generation as unavailable.

Ruled out (unless the user supplies the asset or a generator is configured): painterly/AI scenes (REF-009 dusk painting, REF-004 wallpapers, REF-031 clouds), photoreal composites (REF-032, 029), characters (REF-003 3D robot, 019 3D avatars), lifestyle and hand-in-phone photography (REF-013 UGC, 006), cut-out product photography, 3D emoji sets unless modelled.

Still works (experiments, `scratchpad\assets\`; all rendered/captured with `tools/capture.py` or Blender or PIL here):

| Experiment | Artefact | Finding |
|---|---|---|
| SVG turbulence sky | `demo\sky-svg.html` -> `out\sky-svg\desktop-fold.jpg` | Cotton-wool texture; F3 low |
| Raw WebGL fbm sky (no library) | `demo\sky-webgl.html` -> `out\sky-webgl\desktop-fold.jpg`; capture report: 0 errors, 0 overflow | Soft cumulus, F3; baked WebP 27 KB (`webgl_bake.webp`; smooth procedural content, see the weights caveat in 4.3) |
| CSS 3D frosted wall | `demo\glass3d.html` -> `out\glass3d\desktop-fold.jpg` | Frosted tiles in perspective, F3, flat |
| Procedural numpy sprite | `gen_cloud.py` -> `preview.jpg`, `cloud.webp` | Streaky; F4; 103-117 KB RGBA |
| Blender Cycles glass wall | `blend\glass.py` -> `blend\glass.png` / `.webp` / `.avif` | Real thickness, refraction, reflections; F2-F3 material, my framing crude; 8 KB WebP (smooth synthetic content) |
| Pixel landscape by code | `pixel_scene.py` -> `pixel_scene.png` | 1280x480, 5 KB PNG; clean 16-bit sky/hills/clouds with Bayer dithering; lacks the sprites and detail of REF-018 (F3); a plausible route to a REF-018-style world |
| PIL/webp/avif capability | `features.check` | webp True, avif True; ffmpeg present (not exercised); Node present |

Capture tool note: `capture.py` printed a `ConnectionResetError` after two of three runs but wrote all images and reports (orchestrator may want to look).

## 8. Sourcing and licensing (verified 2026-12-02 by fetching the pages)

Always re-check at use time; licences change. Where a page was silent, the table says "not addressed on the page", not "allowed".

**Verification status (research-review-2, G12).** Every row was read by me from the cited page on 2026-12-02 and each claim keeps its URL. The independent reviewer re-fetched and confirmed three claims: unDraw's ban on AI/ML training, Poly Haven's CC0, and that Spline's watermark-free export is on a paid plan. The Unsplash and Pexels pages returned 401/403 to the reviewer, so those two rows are **fetched by me but not re-verified by the reviewer**; treat them as unconfirmed until someone opens the pages. All other rows (Kenney, ambientCG, Spline community files, LottieFiles, Rive, Lucide, Phosphor, Heroicons, Open Peeps, Humaaans, three.js) were not re-checked by the reviewer.

| Source | Licence (as read) | Attribution | Restrictions stated | URL | Notes |
|---|---|---|---|---|---|
| Unsplash | Unsplash licence: "All images can be downloaded and used for free", commercial and non-commercial | Not required ("appreciated") | No selling without significant modification; no compiling to build a competing service. Identifiable people, brands/trademarks, API/hotlinking: not addressed on the page (NOT CHECKED elsewhere). No date on page | https://unsplash.com/license | Self-host downloads; do not hotlink |
| Pexels | "All photos and videos on Pexels are free to use"; edit allowed | Not required | Identifiable people not in a bad light; no selling unaltered; no implying endorsement; no use as trademark/business name; no redistribution on other stock/wallpaper sites. No date (footer 2026) | https://www.pexels.com/license/ | Stock faces as "customers" implies endorsement: avoid |
| Poly Haven | CC0 for all HDRIs, textures, 3D models | Not required | CC0 covers assets only; site text/logos/user renders need permission; ToS prohibits scraping; AI training: not addressed on the page | https://polyhaven.com/license | HDRI skies: pages list an "8K Tonemapped JPG" (about 4-6 MB) per search result (e.g. https://polyhaven.com/a/rocky_ridge); downscale |
| Kenney | Public domain CC0, commercial OK | Not required | none stated | https://kenney.nl/support | Game assets (low-poly, sprites, UI packs): style rarely fits premium landing pages |
| ambientCG | CC0 1.0 Universal, including previews | Optional (suggested line given) | none listed | https://docs.ambientcg.com/license/ | PBR textures for Blender renders and CSS backgrounds |
| Spline community files | "All the community files are licensed under CC BY 4.0" (read from the docs page source, not a summary; one search summary claimed CC0 and was wrong) | Required (credit, licence link, indicate changes per CC BY) | Plan limits on export (below) | https://docs.spline.design/basics/community-platform | Spline library models: docs said to be free for commercial use per a search summary (not fetched, NOT VERIFIED) |
| Spline free plan | Free: "Web exports with watermark"; Download Code Export only Pro, Max, Enterprise; Hobby+ remove the 3D watermark | n/a | Commercial use on any plan: not stated on the pricing page | https://www.spline.design/pricing | Free exports with watermark unsuited to client work |
| LottieFiles free animations | Licence page: use "including for commercial purposes", attribution not required but encouraged; must not impose extra terms; modifications are derivative works under same terms | Optional | Not for compiling a competing service; resale, standalone use, trademark, AI training: not addressed on the page | https://lottiefiles.com/page/license | lottie-web player is MIT (Bodymovin 2015) |
| Rive community and marketplace | "Marketplace files are all shared under a CC BY license"; community files likewise (search result of the docs; community-overview page redirected) | Required (CC BY) | Rive page does not address commercial use; CC BY 4.0 permits it with credit (https://creativecommons.org/licenses/by/4.0/). Version of CC BY not stated on Rive's page | https://www.rive.app/docs/community/marketplace-overview | Rive runtime licence NOT CHECKED |
| Lucide | ISC (Lucide) + MIT for Feather-derived icons; "Copyright (c) 2026 Lucide Icons and Contributors" | Notice must stay in copies | Keep copyright and permission notice | https://lucide.dev/license (raw LICENSE read) | Icons inlined as SVG: keep a LICENSE note in the repo |
| Phosphor | MIT, Copyright 2023 Phosphor Icons (raw LICENSE of phosphor-icons/core) | Notice in copies | as MIT | https://github.com/phosphor-icons/core | |
| Heroicons | MIT, Tailwind Labs, Inc. | Notice in copies | as MIT | https://github.com/tailwindlabs/heroicons/blob/master/LICENSE | |
| unDraw | Free for commercial and non-commercial; no credit required | Not required | No packs/redistribution; no competing service; **no AI/ML training or fine-tuning without written permission**; included logos belong to owners | https://undraw.co/license | Corporate-Memphis look; see ILLUS-001 |
| Open Peeps | CC0, "Open Peeps by Pablo Stanley" | Not required | none stated | https://www.openpeeps.com/ | Hand-drawn people; ILLUS-001 caution |
| Humaaans | CC0 "by Pablo Stanley" | Not stated | none stated | https://www.humaaans.com/ | Same caution |
| three.js / R3F | MIT | notice | | raw LICENSE files read (github.com/mrdoob/three.js, pmndrs/react-three-fiber) | |

### 8.1 Gap: AI-generated image licensing (NOT RESEARCHED)

No source on the licensing of AI-generated imagery was fetched, so this study makes **no claim** about it. Open questions an integrator or the user must close before generated art is shipped as final: who owns or may register output in the target jurisdiction; the generator's own terms (commercial use, ownership, indemnity, limits on logos, people and trademarks); whether outputs can reproduce protected works and who carries that risk; and disclosure or labelling duties. The unDraw row in the table above concerns using unDraw assets to train models, not the status of generated output. Interim handling in the rules: a generated image gets a provenance row with `origin: generated-external`, the generator name and version, the terms URL and retrieval date, and `licence: UNVERIFIED` until the user confirms; the agent does not decide this. No generator is configured in this environment (section 7), so the case arises only when the user supplies output or configures one.

Reference images in the repo root are third-party designs (live captures and Dribbble/X concepts). They are research evidence, never deliverable assets: do not crop them into pages (IMG-005). Fonts: see `typography.md` (link only).

## 9. Asset decision tree

Need -> best method -> fallback (each fallback states the fidelity it reaches). F-levels per section 2.

| Need | Best | Fallback 1 | Fallback 2 |
|---|---|---|---|
| Hero atmosphere, sky justified (ART-004) | Licensed photo graded + text lane (A/B), F1 | Baked WebGL sky (E), F3 | CSS gradient + SVG grain, F3; state the gap |
| Hero atmosphere, no sky reason | Gradient mesh + grain (REF-017/013 type), F2 | Flat colour field + one object | Paper/grid canvas with metaphor (REF-012), F1 |
| Product visual, no real product | HTML-built UI with sample-flagged specific data, staged, F2 | HTML UI in CSS device frame, F2 | Floating rotated cards, F2 |
| Product visual, real screenshots supplied | Screenshot in rounded frame on image plane, F1 | HTML rebuild of one key panel next to it | - |
| Device-in-hand | User photo | CSS phone, no hand, F3 | Cropped HTML phone at the fold |
| Hero focal 3D object | Blender render -> AVIF/WebP (3D-005), F2-F3 | CSS 3D glass/tiles (3D-002), F3 | Flat vector object with grain, F3 |
| Real-time 3D needed (interaction is the product) | three.js, lazy, static fallback (3D-003) | Pre-rendered turntable video | Image sequence on scroll |
| Icon system | Lucide / Phosphor / Heroicons, one family (ILLUS-001) | Hand SVG, same stroke | - |
| 3D-style / emoji tile icons | User-supplied or licensed set | CSS glass tile + flat glyph, F3 | Blender-extruded icons (untested) |
| Mascot / character | User art | Pixel sprites by code (REF-018 logic), flat silhouette (REF-016) | None: omit, do not fake |
| Scenes / painterly world | User art | Pixel scene by code if brand allows | Photo + grade; else omit |
| People / testimonials | User-supplied names and photos | Initial avatars, labelled sample | Omit the section |
| Logo wall | User-supplied logos | Typographic placeholders explicitly marked | Omit |
| Texture | SVG `feTurbulence` grain; hairline grid with a metaphor | none | none |
| Charts / gauges | SVG arcs/bars | Canvas | - |
| Short animation | CSS/SVG keyframes | Lottie/Rive community file with CC BY credit | MP4 loop from capture frames |

### 9.1 Provenance record template (one per asset; keep as `assets/PROVENANCE.md` or YAML in the repo)

```yaml
- id: hero-sky
  job: "what decision does this serve (metaphor | proof | depth | guide)"   # ILLUS-002
  art_direction_fit: "light/material/era/palette/camera: how it matches ART-001"
  origin: downloaded | user-supplied | authored-code | rendered-local | generated-external
  source_url: ""            # page, not the CDN link
  retrieved: 2026-12-02
  type: photo | render | svg | css | webgl | video | icon | font-link
  licence: "CC0 | Unsplash | Pexels | CC BY 4.0 | MIT | ISC | proprietary | n/a"
  licence_url: ""
  attribution: "text and where it appears (or 'none required')"
  restrictions: "e.g. no selling unmodified; do not imply endorsement"
  format: "avif+webp fallback | svg | mp4"
  dimensions: "1920x1080 @1x, 3840x2160 @2x"
  weight_kb: {avif: 0, webp: 0}
  loading: "eager+fetchpriority=high (LCP) | lazy | on-interaction"
  dependencies: "none | three@x (MIT) | rive-canvas"
  performance_impact: "LCP candidate? backdrop-filter area? GPU frame cost? measured by capture.py report"
  alt_or_aria: "alt text or aria-hidden with reason"
  fidelity_vs_intent: "F1|F2|F3|F4 and the one-line gap"                    # ART-007
  placeholder: false        # true when a slot awaits a real asset
```

## 10. The honesty rule

When a needed asset is missing or cannot be produced at the intended quality:

1. **Say it once, early, in plain words.** "No image generator is configured, so I cannot create photographic or painted sky art, a mascot, or lifestyle photography."
2. **Say what you built instead and the gap**, using the F scale: "The hero sky is a baked WebGL cloud render (F3): soft cumulus with directional shading, but without the billow detail and haze of a photograph."
3. **Keep a slot for the real asset**: stable aspect-ratio box, `data-asset-slot`, provenance row `placeholder: true`, and a CSS fallback of the same hue so the layout does not move when the asset arrives.
4. **Offer the unblock**: user photo, a licensed source from section 8 (the agent can download and process it), or a configured generator.
5. **Never**: ship a stock-looking substitute as final without the note; invent customers, logos, ratings or metrics; reuse reference screenshots; use a decorative shape to make a page "feel designed".

Contrast with the baselines (`RED-baseline-observations.md`): BM-C put lavender and peach circles behind the hero (R7), BM-A used UI cards only (R10); neither stated an art direction, a gap, or a slot. The skill's advantage is not better decoration but a decision (ART-001), a signature move (ART-002), a named substitution (IMG/ILLUS/3D rules) and an honest gap (ART-007).

## 11. Specialist observations (OBS-<ref>-AS-<n>)

- OBS-005-AS-1 | hero | measured | STRONG | Flat cyan #31c0e3 area (x100-500,y200-500 of tile 1) has per-channel stddev 3.08; REF-012's flat CSS cream measured 1.59 on the same method, so a noise overlay is likely present on REF-005's sky (JPEG noise floor about 1.5) | std=3.08 vs 1.59
- OBS-029-AS-1 | hero | measured | VERIFIED (measure) / STRONG (inference) | Left cloud bank (x0-200,y80-330) correlates 0.927 with the horizontally mirrored right bank at zero offset (lower-half whole-image correlation only 0.19, so the mirror is local to the banks) | r=0.927
- OBS-029-AS-2 | hero | measured | VERIFIED (bbox, capture.py method) | White headline over each line's bbox, worst decile / median: line 1 4.29 / 4.54, line 2 3.41 / 3.63, line 3 3.09 / 3.46 (first-edition single-point samples #087ede 4.16, #0f87e2 3.76, #1e8fe6 3.43 superseded) | A6's "4.2 falling to 2.0" reproduced in direction; my values are higher on line 3
- OBS-031-AS-1 | hero | measured | VERIFIED (bbox, capture.py method) | White headline over the H1 bbox: 3.66 worst decile, 3.86 median (single-point sample on #2f95eb was 3.17) | pass for large text only
- OBS-027-AS-1 | hero | measured | VERIFIED (bbox, capture.py method) | White headline over the H1 bbox: 2.45 worst decile, 2.92 median (single-point sample on #7fa7fe was 2.37) | fails both bars
- OBS-028-AS-1 | hero | measured | VERIFIED (sampled) | Hero sky #0187ff H208 S100 V100; REF-029 #0671d5 H209; REF-031 #3eacef H203; REF-027 #8eb2fd H221 | hue cluster H203-221 holds
- OBS-011-AS-1 | hero | measured | STRONG | Bezel mosaic cell pitch about 5 px (row autocorrelation minimum at 5 and 10 px at 1920 wide) | pitch=5
- OBS-032-AS-1 | hero | measured | VERIFIED | 30.4 % of pixels have luminance < 70: the frame is a dark mass, the only dark-edged hero among the concepts | L<70: 30.4 %
- OBS-001-AS-1 | hero | observed | VERIFIED | The glass-tile wall (x950-1700, about 39 % of width) is the only chromatic object; one saturated royal-blue extruded form shows through ice-blue tiles under soft white light; page chrome is white/ink; icons are 1 px white line glyphs on frosted tiles | single saturated element
- OBS-015-AS-1 | hero | observed | VERIFIED | Keychain hangs from the viewport top on a grey #c8c8c8-to-#e6e6e6 field: chrome, black enamel, magenta and acid-green plastic, orange lanyard; cropped by the top edge; headline 80 px below | chroma only inside the object
- OBS-018-AS-1 | hero | observed | VERIFIED | Window chrome, sprites (16x16 up-scaled) and sky are different mediums (HTML, pixel sprites, pixel scene) held together by one hue family and mono labels; the bots double as list avatars | one era, three mediums
- OBS-013-AS-1 | hero | observed | VERIFIED | Hero card carries a photo/render sky plus a horizontal rainbow smear fading to white at the bottom; device renders (phone, Watch) sit on top and are cropped by the card edge | gradient release at the lower edge
- OBS-016-AS-1 | hero | observed | VERIFIED | Nine floaters (app icon, widgets, a yellow note) rotated about 3-12 degrees around the headline, soft shadows, no imagery | product output as art direction
- OBS-ASSET-AS-1 | global | measured | VERIFIED | 126 asset entries over the 28 independent designs: 2-8 each, median 5, 78 essential (62 %); all 28 have at least one non-UI art asset (first edition: 137 entries over 33 records, 86 essential, 31 of 33) | see section 1

## 12. Anti-patterns specific to this domain

- Decorative blobs, circles or beams with no job (R7; A6 trend 6).
- Same sky for every category; white H1 on unmeasured sky.
- Invented metrics inside HTML mock UIs shown as proof; fake logo walls; stock faces as testimonials.
- Mixing photo, render, flat illustration and pixel with no shared treatment.
- Shipping a heavy 8K photo or three.js scene for a decorative background.
- An uncredited CC BY file (Spline/Rive community), a watermarked Spline embed in client work, hotlinked stock photos.
- Copying reference screenshots into the build.
- Using SVG `feTurbulence` clouds at hero size.

## 13. Open questions and what would settle them

1. How were REF-001's glass scene and REF-015's keychain delivered (video, sequence, WebGL)? Needs live URLs (REF-001 unresolved) and a bundle/network inspection; forensics did not grep JS.
2. Is real-time three.js present anywhere in the corpus? Same evidence.
3. Does a licensed cumulus photo with a luminance key reach F1 at corners (method B)? Needs one sourced photo; not run.
4. Mobile GPU cost of the fbm shader and `backdrop-filter` surfaces: needs a throttled or real-device capture; not measured.
5. Does ffmpeg-encoded MP4 from Blender/HTML frames clear LCP better than WebP for 3D heroes? Not exercised.
6. Which export options (PNG/MP4) of Spline free plan carry the watermark? Pricing page names "web exports"; others NOT CHECKED.
7. AI-generated image licensing: not researched (section 8.1).
8. A weight budget for hero photography: needs a licensed photograph at its real size (the only non-synthetic weight sample is a recompressed capture, section 4.3).

## 14. Not checked

AI-generated image licensing (section 8.1); the Unsplash and Pexels terms (fetched by me, not re-verified by the reviewer); weights of photographic assets; motion of any reference (stills only); licences of Spline library models, Rive runtime, Lottie per-file overrides; Unsplash and Pexels clauses on identifiable people/trademarks beyond what their licence pages state; WCAG thresholds re-fetched (general knowledge); bundle sizes of three.js, R3F, Spline runtime; GPU/battery cost; any image I did not open (REF-024 `.jfif` would not display; its record was used).

## Corrections log (research-review-2)

| ID | Status | What changed |
|---|---|---|
| G7 | fixed | Recounted over the 28 independent designs: asset entries 126 (median 5, 78 essential, was 137 / 4 / 86), art asset in 28 of 28 (was 31 of 33), sky tag 15 of 28 (was 17 of 33), concepts with the sky tag 8 of 10 (was 7 of 11 "blue sky"), HTML-built UI 14 of 28 (was 17 of 33), device mockups 9 (was 11), pill nav 7 of 10 concepts; type table, product-presentation split and catalogue rows regenerated from the records (`scratchpad/fix-color-assets/recs.py`). |
| G11 | fixed | REF-029/031/027 contrast figures recomputed with the capture.py method (worst decile, median alongside); first-edition single-point samples marked superseded. |
| G4 | fixed | ART-005 now uses WCAG 4.5:1 normal and 3:1 large (>= 24 px or >= 18.66 px bold) at the worst decile; the separate 4.5:1 target for the H1 was removed. |
| G12 | fixed | Weights (27 KB, 8 KB, 7 KB, 103-117 KB, 5 KB) caveated as smooth synthetic content, not a budget basis; one non-synthetic sample added (REF-029 as a weight sample: 52 KB WebP / 42 KB AVIF at 1199x666); licence rows keep their URLs; Unsplash and Pexels marked fetched by me but not re-verified by the reviewer (401/403); unDraw, Poly Haven and Spline claims marked reviewer-confirmed. |
| Coverage | added | Section 8.1 gap note on AI-generated image licensing (not researched, no claim made); IMG-004 provenance handling for `generated-external`. |
| Naming | done | OBS-xxx-Sn renamed OBS-xxx-AS-n; ASSET-S1 became OBS-ASSET-AS-1. The colour study uses the same numeric suffixes with `-CS-`, so the two files no longer collide (OBS-015-S1 and OBS-029-S1/S2 existed in both). |
| Survivorship | added | Caveat in the header and in the rules file. |
