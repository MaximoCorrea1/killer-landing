# Synthesis: what makes an exceptional landing page, across all studies

Synthesis and quality pass over 6 analyst batches, 8 specialist studies, 2 independent reviews, live-site forensics, the skill audits and the RED baseline. It compares, ranks, resolves and finds gaps; it does not repeat the studies. Archetypes are also in `research/archetypes.md`; every principle and archetype is traceable in `research/evidence-index.md`.

**Labels.** VERIFIED (measured from pixels or read from source CSS/HTML) / STRONG INFERENCE / WEAK INFERENCE / UNKNOWN / GENERAL RECOMMENDATION (reasoning, no corpus evidence). Where a principle mixes grades, the grade of its weakest load-bearing claim is shown first.

**Ground rules carried from review.** Source CSS beats stills (stills estimates are STRONG at best: stills over-read weight by 100-200 and size by up to 5.7 % on the sites where source exists). Count over 28 independent designs, not 33 records (REF-002 = 022; 019 = 020 = 030; 024 = 025; REF-026 is a crop of the 024 brand). The corpus is a curated, survivorship-biased sample of premium software/app pages: 18 live full-page captures, 1 live single viewport, 9 Dribbble/X concepts; 2 dark-dominant pages; 0 mobile captures; 0 non-software products; 0 generic or failed pages. Frequencies in it are not base rates, and no outcome data (conversion, bounce, time on page) exists for any page.

**Five things this synthesis concludes that no single study says**
1. The discriminator between "competent" and "exceptional" is not hierarchy, contrast or spacing (the unguided baseline already gets those mostly right) but **direction and ownership**: a brief-specific choice among genuinely different archetypes, plus one owned non-UI picture or type move, plus section forms that change with purpose (RED R1-R10 against corpus art-direction levers). [STRONG INFERENCE: n=2 baselines vs a hand-picked-good corpus; direction of cause not testable.]
2. The look most often called "premium" in the corpus (blue sky, white glass, floating pill nav, centred stack, round invented numbers) is a 2024-26 genre cluster. Its **durable cores** are depth through an image plane, value zones for text, one hue with a tonal range, saturate the peak and release below, and crop the product at the fold. The costume is the cliché layer.
3. The studies converge on a restraint core (neutral shell, bounded chroma, one container, one gutter, one radius family, one depth regime, one primary action) that is **universal across archetypes**, and diverge on everything that carries identity (type voice, field colour, imagery medium). Restraint is cheap to copy and does not make a page memorable; identity is expensive and is what the baseline lacks.
4. Several stills-derived claims were wrong when checked against source (weight 600-700 vs 400-600, "fluid H1", "glass blur", Cluely CTA timing, REF-005 "1.41:1" copy). The corrections are consistent in direction: **stills overstate boldness, scale, blur and failure**. Anything still resting on stills alone is graded WEAK here.
5. The middle and end of pages are under-evidenced relative to the hero: 6 of 18 live captures hold blank runs of 700 px or more, 10 concepts show only a hero, and the "re-entry every 3-4 screens" figure was never tallied. Rules about the middle are mostly reasoning from density measurements (STRONG for density swing, WEAK for any attention claim).

---

## a. Ranked principles (28)

Ranked by expected impact on the quality of a new page, weighing (i) how much the unguided baseline loses without it, (ii) corpus strength, (iii) breadth. Each gives: **Decision** (what to do) / **Mechanism** / **Support** (counts over 28 independent designs unless stated) and counter-examples / **Scope** / **Domains** / **Baseline** / **Grade**. Rule IDs in brackets are the specialist rules that operationalise the principle (cited, not copied).

### Tier 1: direction and ownership

**P1. Choose the direction from the brief, write the five art-direction fields, and name the default you are rejecting.**
- Decision: before any layout, state archetype, field colour and why, type system, imagery medium and light, and one rejected alternative. [ART-001, HERO-001, TYPO-001, COLOR-003]
- Mechanism: distinctiveness is a property of choices made against alternatives; a skipped choice defaults to the model's habit. Cognitive: a page is recognised by its few consistent decisions (medium, light, palette), not by quantity of decoration.
- Support: the best-art-directed pages hold one lever constant across every asset (REF-018 pixel world, 015 chrome on grey, 001 ice-blue glass, 016 rotated product widgets, 012 25 px grid, 004 painted skies) [assets section 3, STRONG; 7 hand-picked pages]. Baselines: same signature for opposite briefs (RED R1 Fraunces + Inter + JetBrains Mono / Fraunces + Figtree; R2 same warm paper; R3 same section anatomy).
- Counter: n=2 baselines; the corpus cannot show unguided pages that are also exceptional.
- Scope: universal (process). Domains: all. Baseline: failed completely. Grade: STRONG INFERENCE.

**P2. Own one picture or type move that is not interface, and echo it at the end.**
- Decision: one signature asset or moment that no other product could use (keychain, painted hill, pixel world, 316 px "free", chrome wordmark, train window, photographed interior), written in the asset manifest. [ART-002, HERO-010, ART-006]
- Mechanism: a distinct visual anchor gives recall; a UI screenshot alone is category-generic (Von Restorff style isolation, GENERAL).
- Support: 28 of 28 designs carry at least one non-UI art asset (sky, photo, render, painting, mesh, mascot) [VERIFIED, assets G7 recount]; the baseline ships none (R10). Memorable hero items in the corpus: 004 wallpaper, 015 keychain, 009 hill and robot, 013 iridescent streak, 018 pixel sky and inline sprite, 016 rotated widgets, 003 mascot in the headline, 005 190 px type.
- Counter: the 28 of 28 is survivorship (no generic pages sampled) and the "memorable" list is the analysts' judgement; most of those assets are ones a code-only build cannot make (photo, painting, character: assets 0 point 3). REF-002/023/024 reach premium polish with near-white pages and no art asset beyond product UI plus one accent (A6) [contradicts "28 of 28" as necessary].
- Scope: strong default (not a MUST for restrained or text-led archetypes). Domains: assets, hero, content. Baseline: absent. Grade: STRONG INFERENCE (presence VERIFIED, causal link UNKNOWN).

**P3. One dominant focal mass per view; the headline is the largest text.**
- Decision: in each viewport slice and in the hero, one object outweighs the rest (largest box at least 1.5x the second); the H1 is clearly the largest text unless the final CTA is deliberately larger. [HERO-003, COMP-001]
- Mechanism: the eye needs a first fixation; two competing heavies split it and slow the decision (GENERAL; consistent with the corpus failures).
- Support: strong pages have one dominant mass (Bevel cards, Rayon slabs, Raycast framed UI, dusk bot scenes, REF-006 hand-held phone); failures hold two (REF-006 hero with about 17 elements, OBS-006-010; REF-014 flat scale H1 54 px vs H2 43 px, OBS-014-034; REF-033 numerals taller than the headline, cap 47 vs 41).
- Counter: REF-004 holds hierarchy at H1:H2 1.11 (source 60 vs 54 px) using weight, space and a serif sub; the ratio is not the principle, the dominance is.
- Scope: universal. Domains: hero, layout, typography. Baseline: one weight everywhere (hero.md section 7 item 3, WEAK). Grade: STRONG INFERENCE.

**P4. Text must be readable on the real pixels: measure per text block at the worst decile.**
- Decision: large text (>= 24 px, or >= 18.66 px bold) at least 3:1, everything else (sub, nav, micro-line, labels) at least 4.5:1, measured on the lightest 5-10 % of the background behind each block, not on one pixel or the median; where white type sits on a gradient, put it in the deep zone (lightest decile darker than about OKLCH L .57) or switch to dark ink. [COLOR-006, COLOR-007, HERO-012, A11Y-002, ART-005]
- Mechanism: luminance contrast, not hue, drives legibility; a hero image varies per line, so a point sample is wrong (REF-029: 4.45 / 3.95 / 3.29 median, 3.30 / 2.67 / 2.12 lightest-5 %).
- Support: 9 of the 11 light-text heroes measured fall below 4.5:1 at the median; 4 (019, 027, 033, 008 line 2) fall below 3:1 at worst decile; dark-ink heroes reach 12.9-18.9:1 (021, 022, 023, 024, 032) [VERIFIED measurements, concepts WEAK for exact values]. Sub is lower than its H1 in every pair measured (008 2.1 vs 3.05).
- Counter: 3:1 is the WCAG floor for large text, not a target; TYPO-017 still requires 4.5:1 per H1 line; this synthesis keeps 3:1 as the gate and 4.5:1 as the target (see section d, C1). REF-005's "1.41:1" is a pre-reveal scroll state, not a contrast finding (section d, C2).
- Scope: universal. Domains: color, typography, hero, engineering. Baseline: passed (ink on field 15.2:1; BM-C coral CTA uses ink text 5.9:1). Grade: VERIFIED (method) / STRONG (counts).

**P5. Budget chroma: neutral shell, one hue family in bounded zones, peak in the hero and release below.**
- Decision: choose a palette strategy explicitly (neutral shell with colour only in assets; one brand hue in bounded zones; hue-as-world with white/black type; multi-hue by assignment at constant lightness and chroma), cap UI accent hues at two plus one functional hue, and place the chroma climax in the hero. [COLOR-001, COLOR-002, COLOR-005, COLOR-011]
- Mechanism: the eye reads chroma against its surround; 87 % neutral makes 13 % chroma unmissable; value (not hue) carries hierarchy and legibility.
- Support: 14 of 18 live pages keep 25 % or less chromatic area (median 13 %); 15 of 18 have at most one accent hue above 1 % of area; the top two 1080 px slices hold 60 % or more of all chroma on 10 pages [VERIFIED, all-pixel basis incl. screenshots]. Palette strategies over 28: A neutral shell 7, B one hue bounded 9, C atmosphere then release 13 (overlapping), D hue is the world 4, E multi-hue by assignment 4, F dark mono 1.
- Counter: four worlds built from one hue as the field (005, 006, 007, 017); multi-hue pages (004 pastel per mode, 012 four slabs, 017 chips) work because lightness and chroma are held constant and hue = meaning; BM-C broke it with six hue families.
- Scope: strong default; the "one hue" part is universal in the corpus, the "neutral shell" part is archetype-dependent. Domains: color, assets. Baseline: BM-A fine, BM-C 6 hue families. Grade: VERIFIED counts / STRONG interpretation.

### Tier 2: typography and hierarchy carry identity

**P6. Set display type tight and short, and author the breaks.**
- Decision: hero H1 two balanced lines (21 of 28), 11-25 characters per line, block about 22-38 % of viewport width; size 54-80 px at desktop in source-verified sites with a clamp or steps that stops growing at 1100-1400 px; leading 0.96-1.0, tracking -0.03 em median (range -0.004 to -0.05) chosen by face and size; weight 400-600 (median 500); the H1 about 3x the sub; one H2 size repeated. [TYPO-003, -004, -005, -006, -016, HERO-004]
- Mechanism: short lines are read in one fixation as a slogan; tight leading binds the lines into one shape; heavy strokes need less air.
- Support: 7 source-checked sites: weight 400-600, leading 0.96-1.0 (6 of 7), tracking median -0.03 em, H1 54-80 px, H1:H2 1.11-2.0 (median 1.38) [VERIFIED source]. Live-18 stills: median 82 px, width 31 % of vw, 14 of 18 two lines [WEAK sizes, VERIFIED widths]. Breaks authored for sense (002 "Vibe-code anything. / Secure everything.", 011 "Your apps, / run by agents.").
- Counter: type-as-image archetype breaks every number (005 190 px, 015 131 px, 018 316 px "free"); stills said 600-700 and the source said 400-600 (WorkOS 500, Cap 400, Cluely 500); Artec hero leading is 1.2; "tight tracking on all display type" as a house style yields one heavy look (review 1 adaptability).
- Scope: strong default for sans display in stack-over-stage heroes; archetype exceptions named. Domains: typography, hero. Baseline: serif display at default feel; not measured. Grade: VERIFIED (source n=7), STRONG elsewhere.

**P7. Carry identity in the type system: a workhorse plus at most one voice, used as a system.**
- Decision: choose families from the brief; one workhorse sans plus at most one voice face (serif accent, mono label, or rounded friendly sans), applied the same way in every section; three visible roles at most. Never reuse the default pairing across briefs. [TYPO-001, -002, -010, -011, -012]
- Mechanism: a second voice adds temperature or credibility without extra colour; consistency makes it a system rather than a garnish.
- Support: workhorse grotesque plus voice face on the sites with source: serif accents Instrument Serif (Raycast), Source Serif (Cap), EB Garamond (Cluely), Newsreader (Dockset); mono labels IBM Plex/Geist/JetBrains/Fragment/DM Mono; rounded sans Open Runde/Nunito/Google Sans for friendly products [VERIFIED, live-site forensics 4-5]. Archetypes over 18 live: one-voice grotesque 10, sans plus serif 5-6, sans plus mono 3 strong, rounded 4, type-as-image 4.
- Counter: Cluely uses the serif on the H1 only and loses it after the fold (OBS-008-037); commercial brand grotesques (Untitled Sans, Graphik, ABC Diatype, Die Grotesk, KMR Waldenburg, Calendly Sans) cannot be reused, so the free proxy changes the identity.
- Scope: universal that a system exists; which system is archetype. Domains: typography, content. Baseline: Fraunces on both briefs (R1), eyebrow-serif anatomy (R3), italic accent word with a squiggle (R8). Grade: VERIFIED fonts / STRONG principle.

**P8. Hierarchy of claim: the H1 names a concrete thing, the sub carries the mechanism, the H2 chain tells the story.**
- Decision: H1 passes the swap test (cannot belong to a competitor), the sub names a feature noun, number, platform or integration (13 of 17 live subs do), section headings are claims so reading only the H2s gives the narrative; labels like "Features" are not headings. [COPY-001, -002, -009, SECT-001]
- Mechanism: comprehension in the first 3 seconds (feeling plus fact); a heading spent on a label spends the page's strongest scan device on nothing.
- Support: H1 median 4 words, sub 17 words, 11 of 18 H1s are period-terminated (trend), 0 of 18 state a problem (1 of 9 concepts does); T1-T13 slop tells in concepts and BM (content section 13); claim-style H2 chains in 002, 004, 011, 017.
- Counter: REF-006 ships "Features" and "What makes us stand out" and still wins on proof density; 001's "Software for business, reimagined." survives on visual only (grade: copy-visual gap); baselines have specific, voiced copy (R12) and must not be flattened.
- Scope: strong default. Domains: content, hero. Baseline: strong copy, repeated rhetorical device on every H2 (content T10). Grade: STRONG INFERENCE.

### Tier 3: show the product honestly and stage it

**P9. Show real, specific product output, staged and cropped; never invented proof.**
- Decision: choose the presentation by what is real (HTML-built UI with plausible, sample-flagged data; real screenshot; device mock; floating cards rotated at most 12 degrees; place as product); stage it on an image plane, with tilt or overlap, and let the fold cut through it so about 30-45 % of the stage peeks above the fold. [IMG-001, -002, -003, COMP-005, HERO-006]
- Mechanism: "it already works" is proven in the same glance as the claim; a crop implies continuation and scale; invented round numbers prove nothing and cheapen the rest.
- Support: HTML-built UI in 14 of 28 designs (12 of 18 live); the fold cuts the stage in 11 of 18 live heroes (stage visible 293-582 px at 1080); 10 of 18 crop media at a viewport or card edge; invented numbers ($3,050.00, 42 %, 10X, "+10,000 users") in 019, 024, 028, 030, 033 (OBS-033-CO-1). 9 designs use device mockups.
- Counter: UI text under about 11 px is illegible at page scale (OBS-002-024, OBS-011-008); a hero fully above the fold is fine when the object is the proof (REF-006 phone; 015 keychain); scale of the "fold cut" depends on viewport height (400-900 px laptops).
- Scope: strong default for software; archetype elsewhere. Domains: hero, assets, layout. Baseline: rebuilt UI cards only, contained inside the fold (R10). Grade: STRONG.

**P10. Place proof where doubt arises and scale it to what exists; never fabricate people, logos or metrics.**
- Decision: one line of risk reversal, price, platform or count within about 15-45 px of the primary CTA; proof strip under the hero only if real proof exists; output over logos; named humans (founder memo, maker line) when third-party proof is missing; sample data labelled. [HERO-009, COPY-005, -006, -007, IMG-008, SECT-007]
- Mechanism: doubt peaks at the moment of commitment; unverifiable proof reads as manufactured and lowers trust for everything else.
- Support: micro-line under the CTA in 9 of 18 live pages (024 at 15 px, 023 at 40 px, 016 about 20 px); 13 of 18 have third-party proof; 6 have a human maker line (005, 006, 009, 011, 016, 018); 006 shows the overload failure (laurels, press, stats, award cards before the product is explained); 016 works with three plain quotes; baselines used plain serif words for logos (R9) but labelled sample data well.
- Counter: 5 of 18 have no third-party proof (002, 003, 005, 009, 017) and 0 of the pages states a problem; "proof-first" works when the proof is real (013, 014 awards, 4.8 from 64.7k ratings).
- Scope: universal for honesty (GENERAL, no corpus can show it); strong default for placement. Domains: content, hero, assets. Baseline: partially. Grade: STRONG INFERENCE.

### Tier 4: the page as a system

**P11. Vary section form and field with purpose: at most three consecutive sections in one anatomy, one to three field flips, re-entry moments in long pages.**
- Decision: every section has one job-question and a form chosen for it; break a run of repeated anatomy with a split, bento, stat row, dark chapter, full-bleed scene or bleeding strip; flip the field colour for 1-3 chapters; alternate dense and airy. [COMP-002, -003, -006, -007, SECT-002, COLOR-004]
- Mechanism: habituation (GENERAL): identical modules lower the novelty signal and attention drops; a field change is a chapter marker that costs no new template.
- Support: pages with the longest flat density runs are Cap (7 pairs) and Tripsy (7), which repeat one grammar 7 and 9 times; pages with chapter flips (002, 005, 006, 012, 013) have runs of 1-4 [VERIFIED density]; flip forms: black band 002, saturated closing card 001/003, navy footer + photo CTA 017, midnight finale 005; observed ceiling of 3 flips on any light page. 44 % of adjacent slices swing 2x; corpus gap spread CV 0.32 vs baselines 0.04-0.10.
- Counter: dusk bot has constant gaps (CV 0.11) and never reads monotone because scene bands interrupt every ~1500 px; Calendly repeats three identical 580 px rows and still works; baseline density swings are within corpus range, so the density curve alone does not discriminate. The ceiling of "3" is a heuristic from two pages and the 3-4 screen cadence was never tallied (layout 2.5).
- Scope: universal that variety exists; the numbers are WEAK. Domains: layout, content, color. Baseline: one anatomy top to bottom (R3), 3-card 01/02/03 (R4), numbered steps (R5), dark band + FAQ + coloured CTA (R6). Grade: STRONG (density) / WEAK (attention claims).

**P12. One system of container, gutter, radius ladder and grid unit, held across every section.**
- Decision: one content container (1000-1216 px at 1920 for product pages; 1376-1440 for card-led frames; narrower 600-760 for narrative), one gutter, a radius ladder keyed to size with the card tier held to one value, equal-width card groups; bento = one grid unit recombined. [LAYOUT-001, -003, SURF-001, SURF-002]
- Mechanism: repeated measures let the eye predict, so deviations read as events; consistency is the cheapest source of perceived quality.
- Support: 25 of 28 designs have a card radius in 20-32 px (all 18 live); median largest radius 32 px; ladder: control 8-12, chip 12-16, card 24-32, slab 36-60, pill 999; 14 of 18 use one gutter per page; Appdeck bento uses 383 / 781 at 16 px recombined four ways; container median about 1165 px (60 % of 1920), narrowest Tripsy 1000.
- Counter: mosaic pages with 7-8 px gutters (001) and edge-to-edge 1760+ editorial layouts (015) are valid archetype decisions; 999 px pills are one option (Dockset 11, Cluely 12, Cap 10 px rounded rectangles).
- Scope: universal (system), archetype (values). Domains: layout, color/surfaces. Baseline: stable but sameness (R3). Grade: VERIFIED counts.

**P13. Keep asset unity: one medium and one light across all non-UI assets.**
- Decision: fix medium, light, material, palette and camera in the art direction, check every asset against it, and refuse mixtures with no shared treatment. [ART-003, ILLUS-001, -002, -003]
- Mechanism: coherence signals authorship; mismatched mediums read as stock assembly.
- Support: all seven best-directed pages hold at least one lever constant (assets section 3); failures: REF-031 anime-style cloud over a clean sans payments UI, REF-014 glossy 3D folder beside flat pastel discs, REF-019 stock 3D avatar pack, REF-017 placeholder arc art (WEAK).
- Counter: the seven pages are the analysts' most art-directed selection; no sample of unified-but-dull pages exists.
- Scope: universal where there is more than one asset. Domains: assets, color. Baseline: absent (UI cards plus flat SVG). Grade: STRONG.

**P14. End the page differently from the body, and echo the hero.**
- Decision: close with a decisive, ownable block (brand-colour CTA card with a short prompt, a hero-echo scene, an oversized wordmark over art, a night finale), repeat the primary CTA with the same label, change the ground, and keep a human maker line where it fits. [SECT-006, -008, COPY-003, -014, ART-006]
- Mechanism: peak-end and bookending (GENERAL): the closing frame is remembered and is the last chance to act; repeating the label reduces decision cost.
- Support: closing CTA repeats the hero label on at least 8 of 16 pages; 16 of 18 have a final CTA at median position 0.89; 7 of 16 light pages end on a slice darker than Y 0.5; sign-offs: octopus band 016, 330 px wordmark over runner art 006, pixel sailboat 018, moon 005, blue CTA card 001, photo CTA + navy footer 017, black band 014; counter-example plain black footer 012.
- Counter: 015 closes on a wordmark with no CTA after 17,000 px (brand-led, conversion risk); 005 closes with no CTA by design.
- Scope: universal that the end differs; type of ending is archetype. Domains: content, layout, color. Baseline: coloured CTA band (R6), no ownable sign-off. Grade: STRONG.

**P15. Make the still state, the no-JS state and the reduced-motion state complete: no voids, no hidden-by-default content.**
- Decision: every reveal, sticky stage, lazy media and video has a designed idle state and fixed aspect box; hidden states are armed by working JS (Artec pattern); content visible with scripting off; pinned runways have a static stacked fallback; blank runs of 700 px or more are bugs. [MOTION-001, -010, -012, SPACE-004, HERO-017, INTERACT-006]
- Mechanism: a user whose mechanism fails (JS, motion preference, slow network, screenshot) sees a void; first paint must carry the claim.
- Support: 6 of 18 live captures have blank runs of 700 px or more (001, 005, 011, 015, 016, 017), REF-011 is 46 % blank, REF-005 38 %; Dockset's void is a pinned stage with a `display:contents` fallback and skip link; Cluely's CTA is inline `opacity:0` revealed by JS (a violation of the same rule); reduced motion appears on 12 of 14 sites inspected; the baseline BM-C shipped desktop horizontal overflow (R11).
- Counter: capture.py shows most voids resolve after scroll-through, so some are capture artifacts; cause UNKNOWN for many (section d, C7).
- Scope: universal. Domains: motion, engineering, layout, hero. Baseline: partially (R11 overflow). Grade: VERIFIED (mechanisms) / UNKNOWN (cause of each void).

### Tier 5: depth, restraint and motion

**P16. Pick one depth regime per page and build shadows as top-lit, layered, tinted elevation.**
- Decision: choose flat, selective or shadow-as-system before styling; separate surfaces by a lightness step (delta L .02-.05) before border or shadow; light from above (x offset 0, negative spread, offset about 0.65 x blur), 2-6 layers, tinted toward the ground hue; glow only from a visible source. [SHADOW-001..005, SURF-002..004]
- Mechanism: the brain assumes overhead light; tinted transmitted light keeps surfaces clean; one regime avoids "accident" shadows.
- Support: regimes over 28: flat 12, selective 8, system 8; shipped CSS layers: WorkOS 5, Cluely 6, Raycast 4, Dockset 3 plus inner light; 6 of 7 readable drop colours are tinted; 17 of 28 designs use a 1 px hairline.
- Counter: the system regime is carried by 8 of 15 sky-tagged designs but 7 of the 15 are flat or selective, so sky is not a cause; REF-013's black ellipse on a flat page reads as an accident; Raycast's `0 30px 50px / .40` is inert on near-black (review 2 G2).
- Scope: universal that a regime is chosen; archetype which. Domains: color-surfaces. Baseline: single large blur on one card (BM-A second card), hard offset shadows in BM-C. Grade: VERIFIED.

**P17. Every graphic and texture has a job; remove decoration.**
- Decision: each shape, grid, beam or texture names what it does (separates, points, represents, signals state); texture stays out of the copy lane and under a stated ceiling. [ILLUS-002, ILLUS-004, SURF-007]
- Mechanism: decoration without a hierarchy role adds noise and dilutes focus.
- Support: faint grid and beam overlays under 10 % contrast with no job in 019, 030, 031 (A6); BM-C's lilac and peach discs (R7); counter-examples with a job: 012 grid paper as the "page is a canvas" metaphor (two zones only), 010 blueprint grid in the developer section.
- Counter: grain on gradients is described in 3 records but could not be measured in JPEG captures (color 4); a job is subjective unless named.
- Scope: universal. Domains: assets, color, layout. Baseline: present (R7). Grade: STRONG.

**P18. Motion is small, short, authored once and safe.**
- Decision: entrances 8-20 px or one masked line, 0.4-1.0 s ease-out, stagger 100-200 ms, lead plus support in at most about 1.5 s; ambient drift under 8 px at 9 s or longer and paused off-screen; controls 100-300 ms; transform and opacity only; reduced motion removes movement but keeps state. [MOTION-002..005, -008, -012, -013, INTERACT-001]
- Mechanism: motion reallocates attention; small displacements read as polish, large ones as delay; compositor-only animation protects performance.
- Support: source: WorkOS rise 18 px; Cluely word rise 1.25em; Tripsy spring 400/30 with delays .2/.4 s; Dockset drift +-2-4 px; Artec IO threshold .2 and rootMargin -10 %; reduced motion on 12 of 14 sites [VERIFIED]; 5 of 6 sites declare `transition: all` (review 1 F9) so the corpus is not the bar; easing does not converge (Cap 59x `(.4,0,.2,1)`, Raycast 21x `(.23,1,.32,1)`).
- Counter: stills cannot show motion feel (UNKNOWN); frame timings below about 300 ms are unreadable; motion-dependent heroes (016 pinned stage) are a legitimate archetype move; emil's under 300 ms rule governs repeated controls, not one-time marketing entrances.
- Scope: strong default. Domains: motion, engineering. Baseline: not measured. Grade: VERIFIED (parameters of 6 sites) / UNKNOWN (feel).

**P19. Whitespace frames one thing; spacing tracks density, not a constant.**
- Decision: spacing token about 96-128 px per boundary at desktop (measured ink gap 115-270 px at 1920, median 183), larger where sections are sparse, smaller where image-heavy, with a chapter beat; whitespace must hold one object or one idea. [SPACE-001, -002, -003, LAYOUT-002]
- Mechanism: whitespace separates figure from ground only if something is the figure; empty rows with no object read as broken.
- Support: tokens read from source: Cap `py-20 lg:py-32`, Cluely `gap-12 md:gap-24 lg:gap-32`, Artec 68/96/128, Dockset `clamp(80px, 9.4vw, 120px)`; gaps by density: Tripsy 115-200, Dockset 145-150, Cluely 269-385, Raycast 100-628, Butter 270-470; corpus spread 2.6x median; Tripsy's 460 px side margins frame the phones.
- Counter: 183 px is an output of a 96-128 token, not a value to type in; constant spacing works at REF-018 (CV 0.11); 700 px or longer voids are not whitespace (section d, C7).
- Scope: strong default. Domains: layout. Baseline: constant 187-269 px (CV 0.04-0.10). Grade: VERIFIED tokens / WEAK perceptual claim.

**P20. Break the grid once, on purpose, from a calm base.**
- Decision: one deliberate overflow, rotation, oversized glyph, inline headline component or device crossing a panel edge per page, built so it cannot cause horizontal overflow. [HERO-011, COMP-004, IMPL-006]
- Mechanism: a single violation reads as an event only against a regular base (GENERAL).
- Support: dusk bot rotated tape (the page's only diagonal), Artec device overflowing the CTA panel (once, at the end), SkyWings aircraft breaking the panel (021), Butter keychain over the nav, Artec's inline toggle inside the headline (OBS-007-005); BM baselines: nothing breaks the container (hero.md 7 item 2).
- Counter: the baseline's own failure is the opposite defect (desktop scrollWidth 1469 at 1440, R11); break frequency in the corpus is not tallied.
- Scope: strong default; reference-specific forms. Domains: layout, hero, engineering. Baseline: absent. Grade: STRONG INFERENCE.

### Tier 6: gating, conversion and robustness

**P21. One dominant primary action per viewport, one label, repeated; a nav CTA that mirrors it.**
- Decision: at most two body CTAs, the second visibly lighter; verb plus object labels; a persistent nav CTA; the primary visible without scrolling at real viewports; CTA colour that no neighbour out-contrasts. [HERO-005, -008, -009, -019, NAV-002, COPY-003, -004, A11Y-007]
- Mechanism: one learned target reduces decision cost; competing buttons split the decision.
- Support: hero-body CTAs: 0 on 001, 005, 014; 1 on 14; 2 on 11; the OAuth trio on 017 reads crowded; closing label repeats the hero label on at least 8 of 16; button heights 44-56 px; nav CTA mirrors the primary on 11 of 17 navs.
- Counter: 3 of 28 have no hero-body CTA and are still premium (001 and 014 convert through a 32 px nav pill: a gap; 005 by design); 012 shows 13 CTA labels with "Learn more" six times; counts are survivorship-limited (hero open question 8).
- Scope: universal (one dominant primary: GENERAL UX) / SHOULD for counts. Domains: hero, content, engineering. Baseline: acceptable. Grade: STRONG for placement, WEAK for counts.

**P22. Make atmosphere earn its place, and give it value zones.**
- Decision: use a sky, mood or place field only when it carries the story (travel, focus, bliss, a metaphor for the product); build it as a value ramp (zenith deep, horizon pale, hue drifting toward cyan), keep texture at the edges and the copy lane calm, saturate the peak and release below. [ART-004, COLOR-007, HERO-013, SHADOW-005]
- Mechanism: atmospheric perspective gives depth with a physical logic; a reason makes it memory rather than wallpaper.
- Support: sky-tagged 15 of 28 designs (the crowded corner); ramp pattern in 6 of 10 sampled ramps; sky with a reason: 029 travel, 027 bliss, 032 train window, 021 aircraft; sky without one wraps payments (019, 028, 031), productivity (033), OS (027), focus (032); counter-evidence of premium without it: 022, 023, 024.
- Counter: this is the only principle where the trend and the principle overlap heavily; the costume (glass nav, invented numbers) lives alongside; generated cloud art shows mirror symmetry (r 0.93 in 029).
- Scope: archetype (sky and glass; scene as place). Domains: color, assets, hero. Baseline: none, which is not a defect for restrained briefs. Grade: STRONG.

**P23. Re-author the page for mobile; do not scale the desktop composition.**
- Decision: define three layout states, declare per section what survives, reflows or goes, collapse splits in reading order, H1 at 34-56 px with a character budget, one CTA plus menu in the nav; test 390, 768, 1024, 1440. [RESP-001..006, HERO-018, TYPO-018, NAV-007]
- Mechanism: a zoomed-out desktop is unreadable; the thumb zone and a 390 px measure need a different hierarchy.
- Support: source gives only declared sizes: H1 at 390 px WorkOS 35.9, Cap 34, Dockset 40-53, Cluely 56, Artec 40.6 (median 40.6); two mechanisms coexist (fluid clamp topping out at 1100-1400 px, stepped sizes at 420-1100 px). REF-025 is a zoomed desktop, not a mobile design. NO mobile capture exists [UNKNOWN].
- Counter: no rendered 390 px result was checked in any study.
- Scope: universal (GENERAL RECOMMENDATION; evidence is declared CSS only). Domains: layout, typography, hero, engineering. Baseline: BM-C overflow at 1440 (R11) shows the check is not automatic. Grade: GENERAL RECOMMENDATION.

**P24. Treat accessibility and performance as design gates.**
- Decision: one h1 and ascending headings, real landmarks and a skip link, visible 3:1 focus ring on every control (WorkOS `#0003` ring is 1.61:1 and fails), 24-44 px targets, opaque fallback for glass under reduced transparency and forced colours, tokens in one place, hero image as LCP with dimensions, lazy below the fold, video muted/inline/posterised, no horizontal overflow, capture report FLAGS clear. [A11Y-001..008, PERF-001..006, IMPL-001, -002, -006, -007]
- Mechanism: robustness is part of perceived quality; a defect found by a user is a brand statement.
- Support: reduced motion is the norm (12 of 14); forced-colors in 3 of 6 CSS sets; only 3 of 14 ship `prefers-reduced-transparency`; WorkOS is the lightest page at 909 KB, 99 requests, 326 KB script, so budgets are provisional; BM-C overflow missed by its own QA (R11).
- Counter: the references are not an engineering bar (Bevel GTM error, 92 lazy images on WorkOS); budgets are uncalibrated (review 2 G13); mock-UI h1 conflict (Raycast's second h1 inside a built editor: A11Y-008).
- Scope: universal. Domains: engineering. Baseline: defect in BM-C. Grade: VERIFIED (measurements), STRONG (priorities).

**P25. Decide light or dark from a stated use scene; if dark, plan the tiers first.**
- Decision: write the use scene before choosing the mode ("by category" is not a reason); for dark, tier the surfaces by lightness (page L .14, cards +.02-.04, edge as 1 px stroke), keep text tiers at known contrast (#fff, #9a9a9c 7.09:1, #6c6d6f only for large text at 3.85:1), put colour in imagery and brand-faced cards, decide the scheme-swap (Dockset ships 8 dark rules, Cap 4) or pin light on purpose. [COLOR-008, -012, SURF-006]
- Mechanism: dark surfaces need lightness steps because shadows are invisible; chroma reads more strongly against dark so budgets tighten.
- Support: 2 dark-dominant pages of 28 (010, 006); dark chapters inside 5 light pages; Raycast ramp measured at 7 heights [VERIFIED]; two-tone follow-up at 20 px fails 4.5:1.
- Counter: base rate 2 of 28 is a gallery fact, not a verdict on dark; button and body contrast on dark was not measured; dark-scheme rendering was never captured.
- Scope: archetype. Domains: color, typography. Baseline: not tested for dark. Grade: WEAK INFERENCE (n=2).

**P26. Navigation is a persistent task container; the pill is one option, chosen not defaulted.**
- Decision: choose pill, transparent bar or full-width bar from the hero field and number of destinations; nav CTA mirrors the primary; links over atmosphere pass 4.5:1; a pill separates by an edge, not by fill; glass nav only with fallbacks; mobile nav is logo, one CTA, one menu button. [NAV-001..007]
- Mechanism: nav is the one persistent element and the second place a decision is made.
- Support: floating pill 14 of 28 by the hero study's count (7 of 18 live, 7 of 10 concepts), transparent bar 10, full-width bar 3, none 1; pill-to-field luminance ratio 1.00-1.26 on all 7 live pills sampled (REF-012 1.06:1); heights 52-74 px, median 58; the records' own tag counts 11 pills (looser definition).
- Counter: no evidence a pill helps or hurts conversion (hero open question 1); Dockset, Cluely, Cap use 10-12 px rounded rectangles.
- Scope: trend (shape), universal (persistent CTA). Domains: hero. Baseline: standard bars. Grade: VERIFIED counts / UNKNOWN effect.

**P27. Present pricing and FAQ as short decisions, in order.**
- Decision: at most three tiers, one highlighted by inversion, border or a chip (never a new hue), a plain headline that the grid earns, billing toggle with a discount chip, pricing before FAQ, FAQ before the final CTA, objections answered where they arise. [COPY-010, -011, SECT-003, -004]
- Mechanism: price is the largest residual doubt; an FAQ after it handles the rest just before the ask.
- Support: 6 of 18 live pages have pricing (toggle on 5; discount chip on 4 of 5; recommended tier marked on 4 of 6, by inversion, gradient or chip); FAQ on 8 of 18, directly before the final CTA on 7 of 16 closers; pricing precedes FAQ on 5 of 5 pairs.
- Counter: 9 of 18 have neither (download-led apps or capture voids); 018's three identical white pills have no highlight (weakness); no pricing-page study exists.
- Scope: context (products that sell on-page). Domains: content. Baseline: dark band + 2-column FAQ + CTA band (R6), generic. Grade: STRONG (n=6).

**P28. When an asset cannot be produced, say so, substitute honestly, and keep a slot for the real one.**
- Decision: state the gap once and early, name the substitution and its fidelity (F scale), keep a stable box with a CSS fallback of the same hue and a provenance row `placeholder: true`, offer the unblock; never ship a stock-looking substitute as final unannounced. [ART-007, IMG-004, -005, -008]
- Mechanism: an honest placeholder preserves trust and layout; a silent decoration trains the user to distrust the page.
- Support: environment: no working image generator was found (survey section 3); a code-only agent can make HTML UI, CSS surfaces, gradient meshes, grain, grid paper, pixel worlds and icon systems at near-reference fidelity, and sky, glass and rendered objects at "recognisable approximation"; it cannot make photography, painterly illustration, characters or lifestyle shots (assets 0). Licence facts verified by fetch: unDraw bans AI training, Poly Haven is CC0, Spline watermark-free export is paid; Unsplash/Pexels 401/403 not re-verified.
- Counter: AI-generated image licensing was not researched.
- Scope: universal for this production setup. Domains: assets, content. Baseline: BM-A/BM-C documented form placeholders in NOTES.md (R12) but not art gaps. Grade: VERIFIED environment facts.

---

## b. Archetype catalog (summary; full catalog in `research/archetypes.md`)

| # | Archetype (by direction) | Independent members | Evidence grade |
|---|---|---|---|
| 1 | Quiet Product Stage | 002, 011, 014, 024 | STRONG (live n=3) |
| 2 | Sky and Glass Atmosphere | 007, 008, 017, 019, 028, 029, 031, 033 | STRONG (5 of 8 are concepts) |
| 3 | Scene as Place | 004, 009, 021, 027, 032 | WEAK (3 of 5 concepts) |
| 4 | Night Stage | 006, 010 | WEAK (n=2) |
| 5 | Flat Slab and Paper | 012, 023 | WEAK (n=2) |
| 6 | Object Stage on Neutral | 001, 013, 015, 016 | STRONG (live n=4) |
| 7 | Playful World | 003, 005, 018 | WEAK-STRONG (n=3) |
| 8-12 | Editorial Luxury, Swiss/Typographic Grid, Playful Maximalist, Documentary Photographic, Technical Blueprint | none | GENERAL RECOMMENDATION |

Each entry carries signature, members, fit, misfit, not-a-template changes, measured starter tokens, risks and the selection procedure; see the file.

---

## c. Trend versus principle ledger

Shelf-life signals are inference: the corpus is one snapshot (2024-26) with no dated series, so durability is judged from the mechanism (physical, perceptual or commercial reasons last; a look tied to one toolchain or one lineage does not), from prevalence in the gallery, and from the cliché markers the analysts already flagged (shared headlines, category-agnostic use, generated artifacts).

| Trend (corpus evidence) | Durable principle underneath | Cliché risk | Shelf-life signals | Use when | Avoid when |
|---|---|---|---|---|---|
| Atmospheric sky (15 of 28 tagged; 8 of 10 concepts) | Depth by image plane and atmospheric perspective; value zones; saturate the peak, release below (P22) | Very high: same sky across payments, productivity, travel, OS; REF-019 and 031 share a headline; mirror-symmetric generated clouds | Gallery-wide prevalence plus a shared generator look = early saturation (WEAK inference) | The sky is the story (travel, focus, bliss) and a licensed or built ramp exists | Payments, infrastructure, compliance; no art-directed asset |
| Glass cards, double-stroke white (alpha .14-.30 plus rim) | Lift the action to the highest value; selection as elevation (P16, P22) | High: invented round numbers on glass; blur over a flat gradient does nothing (blur carries content in 5 of 28) | Alpha-plus-rim is cheap; a house style invites fatigue | Over a real image plane, as the highest-value action surface, with an opaque fallback | As the default for every card; over flat fields |
| Floating UI widgets and fanned cards | Show the product's own output, staged; occlusion for depth (P9) | Medium: widgets with no hierarchy, all equal size, fake data | Durable when the widgets are real product outputs (016 rotated 3-12 degrees); dated when decorative | The product is a kit of small outputs; the fold must be crossed | Product has one big screen; data would be invented |
| Centred stack (24 of 28) | Short claim in one fixation; stage cut by the fold (P6, P9) | High: hides weak art direction behind symmetry; unguided baselines went left and were also forgettable | Inherited from Apple/Linear/Stripe lineage; survives because it maps to mobile with no rework (GENERAL) | Headline up to about 7 words, wide UI is the proof | Long copy, object/photo-led, reading-heavy, long-word languages (GENERAL) |
| Two-tone headline (11 of 18) | Separate claim from payoff without a second face (P6, P8) | Medium: payoff line often fails contrast (010 3.85:1 at 20 px; 011 about 2.95-3.1:1) | A tone device is stable; the grey value is where it breaks | Quiet line >= 24 px and >= 3:1, or >= 4.5:1 below | Small text; stacking with gradient text or a second device |
| Pill nav (14 of 28) | Persistent, low-weight nav with a mirrored CTA (P26) | High: 7 of 10 concepts; pill/field ratio 1.00-1.26 so the pill barely reads | Concept-heavy prevalence, no conversion evidence | Short link list on a calm field; separated by an edge | Many destinations; busy atmosphere; as unexamined default |
| Product in a macOS-style window (003, 004, 008, 009, 018) | A framed, labelled screen is legible and honest (P9) | High: window chrome plus wallpaper repeats across the genre | Tied to desktop-app era; window chrome is easy to copy | Desktop product; wallpaper carries meaning (004 Golden Gate) | Mobile-first or non-desktop product; wallpaper is generic |
| Period-terminated headlines (11 of 18; 6 of 7 source sites) | Declarative calm; punctuation as a voice choice (TYPO-015) | High: a voice trend, not a quality signal; "Reimagined." tails | Easily spotted, quickly dated | Brand voice is calm and the sentences are concrete | Every heading by default; a brief that wants warmth or energy |
| Mono eyebrows and labels (015, 010, 018; 3 strong) | Third texture at no size cost; developer credibility (P7) | Medium: becomes the default eyebrow on every section (baseline R3) | Stable for developer products; cliché when used by category | Dev or builder audience; meta only (labels, counts) | Consumer or warm briefs; every section |
| Large radii (25 of 28 cards 20-32 px; slabs 36-60) | Friendly, container-like object shapes; one family (P12) | Medium | Radius fashions turn over; the ladder logic lasts | Product UI that is itself rounded | Brand wants sharp or technical tone |
| Soft-skeuomorphic cool-blue CTA (Cap, Vovy, Cluely) | A visible edge and highest contrast make the action tactile | Medium | Tied to the sky-and-blue palette | Cool-blue light pages where the CTA must beat neighbours | Brands with non-blue palette; button weaker than the nav's black one (Cap) |
| Invented round-number proof ($3,050.00, 42 %, 10X, +10,000) | None (proof must be real; P10) | Very high; reads as template residue | Becomes a tell quickly | Never as proof; only as labelled sample data in mock UI | Anywhere it substitutes for real proof |
| Serif accent in a sans page (004, 008, 009, 016, 017) | A second voice carried as a system (P7) | Medium: baseline used Fraunces for every brief | Newsreader/Instrument Serif/EB Garamond are currently fashionable; the system logic lasts | The voice is human, editorial or craft, and it is carried | Used once and dropped (Cluely); a developer tool with no editorial voice |
| Dark chapter on a light page (002, 013, 015, 014) | A field flip as a chapter marker (P11) | Low-medium | Mechanism is stable | The longest or most important block; the trust story | More than 3 flips; decoration |
| Marquee logo bars (4 verified) | Compact trust proof | Medium: plain-word logos (R9) and fake logos | Pausable with reduced-motion handling is stable | Real logos with permission | Fake or typed-out logos |
| Inline glyph/object in the headline (003, 007, 015, 018, 019) | Replace a word with its object; the interface as the topic (P8) | Medium (needs strong assets); copied badly it is noise | Distinctive when brand-specific | The brand owns a sprite or mascot | Borrowed from a pack |
| Bento grid (9 sections-type occurrences; 6 pages) | One grid unit recombined; compression of features (P12) | Medium | Currently widespread | Many features of mixed importance | Features of equal weight (use a list) |

---

## d. Contradictions remaining across studies, investigated

Status: RESOLVED (evidence settles it), RESOLVED BY DEFINITION (two numbers, two counting rules), RULE EDIT PENDING (the study text is settled but a rules file still disagrees; the integrator must fix), UNRESOLVED (what would settle it is named).

| # | Contradiction (sources) | Investigation | Resolution |
|---|---|---|---|
| C1 | H1 contrast bar: TYPO-017 (MUST, 4.5:1 on every H1 line; "Cluely passes") vs HERO-012, COLOR-006, ART-005, A11Y-002 (3:1 for large text, 4.5:1 otherwise) | Re-read both rule texts (TYPO-017 still says "the 3:1 floor is never a target"). Corpus: dark-ink heroes 12.9-18.9:1; white-on-sky 029 lines 4.29 / 3.41 / 3.09 and 031 at 3.66 pass 3:1 but not 4.5:1; Cluely H1 worst decile 2.7 and 2.3 fails both (review 2 G4). WCAG 1.4.3 thresholds are general knowledge, not re-fetched | RULE EDIT PENDING. Gate: every H1 line at 3:1 or better at the worst decile (and any text >= 24 px, or >= 18.66 px bold); target 4.5:1 for the H1 when achievable without losing the art direction; 4.5:1 required for sub, nav, micro-line, labels. TYPO-017's "Cluely passes" is wrong |
| C2 | REF-005 "unread words 1.41:1" cited as a contrast failure (A3 P11, TYPO-017, content, hero) vs OBS-005-009 (STRONG: all five paragraphs show only the first word black, the rest dim: a scroll-linked word reveal caught at its start state) | Looked at `overviews/REF-005_overview.jpg`: "We", "But", "As", "When", "Dada", "fixed" are dark, the rest of each paragraph dim: the same pattern in every paragraph, consistent with a reveal. The section titles ("emerging trends", "resources and events") are also dim teal; whether those are also unrevealed cannot be determined from the still | RESOLVED for body copy: the 1.41:1 is a pre-reveal state, not a design contrast; remove it as contrast evidence. The real lesson is P15 (no readable still state). Title dimness 1.38:1 stays UNKNOWN until a scroll-through capture |
| C3 | Display weight: stills estimates 600-700+ (001, 002, 013, 014, 021, 022 at 650-700; 003, 023 at 800) vs source 400-600 | Source: WorkOS 500 (still 600-700), Tripsy 600 (still 700), Cap 400, Cluely 500 (still 400), Raycast 600, Dockset 500, Artec 500-600; median 500 | RESOLVED: stills weight is unreliable by 100-200 in both directions and biased heavy on grotesques. Rule band is 400-600; 700+ only with source evidence |
| C4 | "H1 scales with viewport" (typography first edition, HERO-004 Why, RESP-002, TYPO-018) vs source | WorkOS `min(1px,100vw/1333,max(100svh/1024,.85px))` is height-driven; Cap clamp tops at 1364 px; Cluely fixed 80 px; Dockset clamp tops at 1270 px | RESOLVED: retracted. At 1920 every source H1 sits at a ceiling (60-80 px). Fluid scaling exists only below about 1100-1400 px; a clamp is a recommendation, not a corpus finding |
| C5 | H1 clamp values differ: RESP-002 (2.25rem + 5.2vw, max 88), TYPO-018 (40-82), HERO-004 (floor 34-56, ceiling 60-80), plus HERO-018 "34-44 px" | Source at 390: Cap 34, WorkOS 35.9, Dockset 40-53, Artec 40.6, Cluely 56 (median 40.6). Source ceilings 60 / 65.28 / 80 / 80 | RULE EDIT PENDING: one recommendation `clamp(2.125rem, 4.4vw, 4.5rem)` (34 to 72 px, GENERAL) for stack-over-stage, ceilings 60-80 px per source; type-as-image archetype exempt |
| C6 | Mobile H1 lines: <= 3 (RESP-002) vs <= 4 (TYPO-005, COPY-001) | No rendered 390 px result exists in any study | UNRESOLVED. Settle by rendering 14 live sites at 390 px (capture.py mobile) and counting lines |
| C7 | Whitespace vs voids: SPACE-004 says voids of 700 px or more are bugs; layout 2.4 says whitespace works when it frames one thing; 6 of 18 captures hold voids up to 47 % | REF-016's void is a pinned stage (source), REF-011's is pinned runways (OBS-011-015..017), the motion study says capture.py scroll-through resolves most; whether REF-001, 005, 015, 017 voids are reveals, lazy media or designed is not known; validation with `--reduced-motion` cannot catch unfired reveals (review 1 F5) | UNRESOLVED per page. Rule stays: a void is a bug unless it frames one object. Settle by re-capturing the 6 pages in default motion and with `--no-js` after a scroll-through |
| C8 | "One dominant hue" (analysts, COLOR-001) vs multi-hue pages 004, 012, 017 and 6-hue BM-C | Colour study 3.3: Cap panel tints L .935-.956, C .019-.031 across hues 267/302/168/81/236; Calendly chips L .91 | RESOLVED: legitimate when lightness and chroma are constant and hue = meaning; BM-C fails for the missing rule, not the count |
| C9 | Sky as cause of depth (A6 trend list) vs colour T9 | 8 of 8 system-depth designs carry the sky tag, but 7 of 15 sky-tagged designs are flat or selective, and no non-sky system page exists to test the converse | RESOLVED as "co-occurs, cause UNKNOWN" |
| C10 | Centred (24 of 28) vs "unguided baselines chose left splits and were forgettable" vs the four non-centred corpus heroes being among the most distinctive | Hero section 6: alignment is not what separates generic from memorable; the four non-centred heroes cross the lane edge with an object or type | RESOLVED: alignment follows content (copy length, object-led); do not centre by default and do not left-align by default |
| C11 | Constant section gaps: layout wants spread (corpus CV 0.32 vs baselines 0.04-0.10) vs REF-018 CV 0.11 reads varied | Layout OBS-018-LA-1: full-bleed scenes every ~1500 px interrupt; baseline density swings are within corpus range | RESOLVED: spread is a SHOULD; the discriminator is change of form and field, not gap arithmetic |
| C12 | Adjacent same-anatomy sections: SECT-002 (<= 2, labelled a baseline with no tally) vs COMP-003 (<= 3) vs premium pages Cap (7), Tripsy (9), Calendly (3 identical rows) | The only data: analysts flagged Cap and Tripsy as the flattest density runs (7 pairs); no tally of adjacent identical forms exists | RULE EDIT PENDING: ceiling 3 (COMP-003), target 2; both WEAK; premium pages break it, so it predicts fatigue, not quality |
| C13 | Section count: SECT-003 8-12 vs SPACE-003 / layout 8-14 (median 12) vs content median 11 (range 8-16) | Content counts "artifacts removed"; layout counts including hero and footer; 14 of 18 pages within 8-12, above: 004, 014, 015, 018 | RESOLVED BY DEFINITION: 8-12 default; up to 16 when the product has several distinct modes |
| C14 | Eyebrows: impeccable hard ban ("no brief earns it back") and design-review flag vs corpus: Butter mono eyebrow in 8 sections, Raycast one section, WorkOS "Atlas" grey eyebrow, chips in 017/030 vs claim-style H2 chains on 002/011 vs building-landing-home "one per section" | The baseline defect is the uniform anatomy (eyebrow + serif H2 + body + block on every section), not the eyebrow itself (R3) | RESOLVED: default off; allowed as a voiced system (mono, meta, one chapter) when section forms differ; never as the default anatomy |
| C15 | Hero CTA count: "0 of 28 have 3+" (hero) vs "3 sign-up options on 017" (content) | 017 shows two buttons (Google, Microsoft) plus a text link | RESOLVED BY DEFINITION: buttons vs links |
| C16 | Glass in "about 21 of 28 designs" (colour T9) vs "blur carries real content in 5" | Different definitions: any translucency vs a backdrop with something to blur | RESOLVED BY DEFINITION |
| C17 | Sky counts: A6 "7 of 11", hero "14 of 28 atmosphere-first", colour/assets "15 of 28 tagged", records "17 of 33" | Duplicates counted up to three times in the older numbers (019/020/030) | RESOLVED: 15 of 28 tagged (14 atmosphere-first); 8 of 10 concepts |
| C18 | Hue: A6 "H201-221" vs colour "OKLCH 241-265" | HSV vs OKLCH conventions | RESOLVED BY DEFINITION |
| C19 | Motion durations: emil "under 300 ms" vs corpus 0.55-1.0 s entrances; emil stagger 30-80 ms vs Cluely 100 ms, Raycast 150-200 ms; apple "avoid 0.2 Hz loops" vs ambient drift | Frequency gate: controls seen many times stay 100-300 ms; one-time marketing entrances can be longer (out-expo arrives 90 % in about 200-260 ms); apple's loop line sits in its reduced-motion section | RESOLVED (motion study section 4) |
| C20 | Shadow evidence: SURF-006 used Raycast's `0 30px 50px / .40` as hero framing vs source | It sits on 11 inline extension-store cards with brand gradient faces | RESOLVED: retracted (review 2 G2); dark depth = lightness steps plus ring plus tinted glow |
| C21 | Cluely CTA at 1.2 s (MOTION-004) vs source | Inline `opacity:0` on `#download-button`, revealed by JS at an unknown time | RESOLVED: Cluely is a violation, not a model; reveal time UNKNOWN (bundle unread) |
| C22 | REF-014 "Inter live, capture shows fallback" (typography) vs source | Live H1 computed `system-ui`, only Inter 400 loaded | UNRESOLVED: font-load failure vs intended system face. Settle by Wayback or a re-capture of the CSS at the capture date. REF-003's below-hero fallback is likewise UNKNOWN cause |
| C23 | Live site vs capture: Cluely's CTA is now a black gradient button, the capture shows blue; REF-011's live H1 differs from the capture | Forensics and review 2 | UNRESOLVED by nature: source evidence is the current site, stills a snapshot. Mark capture-vs-source drift wherever both are used |
| C24 | Gradient and eyebrow bans across skills (baseline-ui "NEVER gradients", impeccable bans gradient text, building-landing-home uses an accent gradient; Cluely H2 and Vovy use gradient text) | Installed-skills survey conflicts table | RESOLVED by precedence: the landing skill owns art direction (ADR-001, reference audit C4); gradient text only as an archetype decision with contrast checked, not a default |

**Cross-study convergence worth noting.** The hero study (alignment), layout study (gap spread, density curve) and colour study (hue count) each independently conclude that the measure they tested does not separate the baseline from the corpus. Together with the RED reading, this implies the separating factors are not in the standard craft metrics: they are direction, ownership and form variety (P1, P2, P11).

---

## e. Exceptional outliers: what each teaches that the majority does not

| REF | What is different | What it teaches | What not to copy / risk |
|---|---|---|---|
| 005 essay microsite ("conversation design") | No nav, no CTA, no product; 190 px lowercase type as the hero image; 760 px column; sky, white, night chapters; pearly 3D clouds as dividers; one idea per screen | The unit of design can be a sentence at heading scale; a spatial metaphor (sky to night) can pace a long read; chapters need no new template, only a field change | 38 % blank in capture; word-by-word reveal needs a readable still; no conversion path; the dim-text contrast number is an artifact (section d, C2) |
| 015 Butter, 3D keys | A chrome keychain hung from the top edge, overlapping the nav; 131 px one-line headline; chroma only from assets; mono eyebrows in 8 sections; dark product panels on a grey page; closes on a wordmark | An owned rendered object on a neutral shell gives recall that UI decoration cannot; crossing the nav breaks the frame without a grid break elsewhere; inline 3D tiles replace words | 17,000 px with no CTA after the hero; needs Blender-quality assets; 470 and 746 px gaps float when the statement is not tied to visuals |
| 010 Raycast, dark | Whole page near-black (L .139), colour only in red slashes, linework and brand cards; white-lead / grey-follow headings; a second developer register (blueprint grid, 14 px mono) | Dark can be a restrained instrument rather than a "dark mode"; a second audience gets its own visual language inside one page; tiered near-black ramp | Grey follow-ups at 3.85:1 on 20 px text; 260-628 px voids of unknown cause; card shadows are inert; n=2 dark pages |
| 012 Rayon, orange block | One vermilion slab is the hero stage; cream grid paper with corner handles makes the page a canvas; four hue slabs each with one meaning; photography of real work | A closed palette of flat fields and one action colour echoed in the hero visual; a page-as-product metaphor; mirrored cards in a narrower inner grid read as objects | Hero panel empty in the capture (video not captured); 13 CTA labels; plain black footer; nav pill at 1.06:1 |
| 032 Railroad.ai, framed window | The page sits inside a photographed train window with a dark frame mass at the edges; desaturated sky | The frame itself is the art direction: an image plane with a physical edge gives depth, mood and a natural text lane; the metaphor (a journey, focus) ties image to promise | Concept only; generated-image smear at the window edge (OBS-032-011); "Focus in a Constantly Distracted World" is an era-opener template headline |
| 027 Windows XP, retro | The OS wallpaper is both the hero and the product; nostalgia as brand asset | An owned cultural asset beats an invented one; the picture can be the product when the product is the experience | Thin white type at 2.45:1; a fan concept; nostalgia is not transferable without an existing asset |
| 018 dusk bot | 16-bit world, rotated tape, "free" at 316 px, sprite cast as bullets, lowercase voice; light page with saturated scenes every ~1500 px | A complete medium can be cheap (a 16-bit palette); constant gaps survive when the form changes; the main promise can be the largest visual | Plain white pricing cards with no highlight; works because the product is playful |
| 006 GO Club | Dark page, ultramarine light, hand-held phone, borrowed Apple laurels, 330 px wordmark over runner art | Borrowed trust (App Store awards) and a human-scale device image carry an app page; an oversized wordmark ends the page | About 17 elements in the hero; weak final CTA; "Features" labels |
| 021 SkyWings | An aircraft breaks the panel edge in a split hero | Crossing the lane or panel edge makes a hero feel physical | Title Case, exclamation marks, template copy; concept only |
| 009 Portal | Painted dusk hill with a robot holding the product; 600 px text column; founder memo as the only proof; dashed rules | A 600 px column and a founder letter can replace a logo wall for a pre-proof product; the picture belongs to the product story | Typos in the copy; no third-party proof; narrow column suits narrative only |
| 016 Dockset | Nine rotated widgets orbiting the headline; pinned scroll stage with a static fallback and a skip link | The product's own output as the hero image; the fallback pattern (`display:contents`, skip link) is the model for motion-dependent heroes | Orbit needs choreography; mid-page flat grey cards (OBS-016-036) |
| 023 ContextCon | Action page: one question, why, vote, live counter 29-40 px under the button, a globe as the horizon | A single-action page can be the hero only; proof next to the button; a map as horizon links action and subject | Single-viewport capture; no evidence below |
| 001 dashline | Mosaic of 7-8 px gutters, glass cube, flat blue blocks, no hero CTA | A page can be a sheet of tiles with no section backgrounds; one flat blue in three weights carries the brand | Hero without a content CTA; identity unresolved (site not found) |

**What the outliers do that the majority does not:** own a non-UI picture (015, 012, 032, 027, 018), cross a frame edge (015, 021, 007), carry a metaphor through the whole page (005 sky to night, 012 paper grid, 018 pixel world), give a second audience its own register (010), and replace missing third-party proof with a human artefact (009, 016).

---

## f. The page as a system

**Chapters and re-entry.** Corpus pages run 8-16 sections (median 11), about 880 px per section at 1920. Heroes are denser than the middle on 13 of 18 pages (median hero ink 18 %, middle 10 %), 44 % of adjacent slices swing 2x, and the longest flat runs are Cap and Tripsy (7 pairs). The chapter devices observed: (1) field flip: black band 002, 25 % dark chapter 013, night finale 005, saturated closing card 001/003, olive and lime slabs 012; a light page flips 1-3 times, never more in this sample; (2) oversized statement: dusk bot "free" 316 px, GO Club wordmark 330 px; (3) stat row (008, 025, 006); (4) full-bleed scene (018 every ~1500 px); (5) a strip bleeding off both edges (012, 006, 013, 010); (6) a mirrored split (003, 012 x3, 015, 017). The "one re-entry every 3-4 screens" cadence is a design heuristic and was never tallied (WEAK). What held attention in the best long pages was objects that change the field, not new copy (layout 2.4).

**Density alternation.** Dense and airy alternate when section form changes; constant gaps are acceptable (018, CV 0.11) if each section differs in form and an interruption arrives about every 1500 px; they are not acceptable when one anatomy repeats (Cap, Tripsy, BM). Gap size tracks density: image-heavy 115-200 px, sparse 270-470 px, luxury pace 270-385 px (Cluely).

**Endings.** 16 of 18 pages have a final CTA at median position 0.89; FAQ is directly before it on 7 of 16; closers repeat the hero label on at least 8 of 16; the last frame echoes the hero in 002, 007, 009, 010, 013, 016, 018, 001 and changes the ground (lavender fade 008, blue fade 003, navy footer 017, black band 014); ownable sign-offs: octopus band 016, wordmark over runner art 006, pixel sailboat band 018, moon 005, wordmark 015. A page that ends on a link farm or a plain black footer (012) wastes its last frame; one that ends with no CTA (005, 015) is a brand choice with a conversion cost.

**Imagery and whitespace together.** The two studies never met: assets measure art direction, layout measures gaps in pixels. Combining their evidence: (a) atmosphere goes to the edges and the copy lane stays clear (029 clouds at both edges, 008 mountains at the sides, 007 cloud banks below the product); (b) whitespace frames an object (Tripsy's 460 px side margins around phones, Raycast's 260-520 px pauses around a UI, Cluely's 270-380 px between panels); (c) a void with nothing in it is a bug; (d) an image that crosses the fold or a panel edge converts whitespace into direction; (e) an image plane plus occlusion gives depth without a shadow budget. Not measured anywhere: figure-to-ground ratio per section, image-to-text area, text-lane geometry outside sky (blind-spot audit, i).

**Typography versus gradients for identity.** Identity in the corpus is carried three ways: (1) type-defined (Dockset serif H1, Cap sans plus serif italic, Butter 131 px, GO Club and dusk bot lowercase, 005 at 190 px); (2) asset-defined (Butter keychain, Portal painting, Bevel streak, Cap wallpaper); (3) gradient-defined (Artec, Cluely, Calendly, Vovy, the sky concepts). The first two survive removing the logo and the colour; the third is the most interchangeable (REF-031 and REF-019 share a headline over the same blue) and the one that most often fails contrast. Source check: all seven source-verified pages carry weight 400-600 and tracking -0.004 to -0.05 em, four use a second face, none relies on gradient text to be recognisable (Cluely's H2 gradient fill and Vovy's gradient on "Vovy builds." are accents). **Conclusion:** type and one owned asset carry identity; gradients and effects carry mood and depth. In stills a bright sky reads louder than a font choice, which is why the research drifted toward sky (section i).

---

## g. Foundations, rewritten as operational principles

Each foundation gives the working rule, the measurable check and the corpus anchor. They restate P1-P28 at foundation level; none is new.

1. **Visual hierarchy.** One thing wins each screen; the rest rank by size, weight, tone and position, in that order. Check: largest visual box at least 1.5x the second in the hero (DOM rects); H1 clearly the largest text; CTA contrast at least that of every neighbour. Anchor: P3; Cap holds hierarchy at H1:H2 1.11 by weight and space, Tripsy's flat scale is the failure.
2. **Composition.** Compose the hero as copy lane plus stage plus one crossing element; the stage starts 0.46-0.73 of vh and the fold cuts it (30-45 % peeks); one element crosses the fold, container or lane edge. Check: one bbox crosses a boundary. Anchor: P9, P20; hero pattern A (16 of 28).
3. **Contrast.** Luminance difference measured on the real pixels per block: 3:1 large, 4.5:1 other, worst decile; value does the legibility work and hue the identity. Check: a per-line contrast list. Anchor: P4; 9 of 11 light-text heroes below 4.5:1 at the median.
4. **Negative space.** Space is allocated, not leftover: a section token of 96-128 px per boundary, a 1000-1216 container, space that frames one object. Check: no empty run of 700 px or more without a mechanism; spacing drawn from tokens. Anchor: P19; Tripsy's 1000 px column, SPACE-004.
5. **Colour relationships.** Neutral shell, one hue family bounded to zones or forming the whole field, hue assigned to meaning at constant L and C, tinted shadows, one action colour echoed in the hero art. Check: chroma share per slice, accent sectors above 1 % area, UI hue families at most two plus one functional. Anchor: P5; 14 of 18 live pages at 25 % or less chromatic.
6. **Typography.** Two voices at most, tight and short at display, 15-17 px body at 55-75 characters per line, centred copy only up to 3 lines, rendered family and weight verified. Check: computed `font-family` and weight per role; H1 lines and characters per line. Anchor: P6, P7; 7 source sites.
7. **Rhythm.** Vary form, density and field on a pattern the eye can learn: at most three same-anatomy neighbours, 1-3 field flips, an interruption every 3-4 screens (heuristic, WEAK), alternate L/R splits. Check: anatomy tally and density curve. Anchor: P11; REF-018 as model, Cap and Tripsy as counter-examples.
8. **Depth.** One regime; separation by lightness step first; top-lit, layered, tinted shadows; occlusion before shadow; glass is alpha first, blur second. Check: shadow declarations per elevation tier, one regime. Anchor: P16; regimes 12 flat / 8 selective / 8 system.
9. **Art direction.** Five written fields (light, material, era or medium, palette, camera) before assets; each asset checked against them; one signature moment; honest substitution. Check: asset manifest rows with provenance. Anchor: P1, P2, P13, P28.
10. **Consistency.** One container, gutter, radius ladder, shadow regime, CTA label, heading grammar (one H2 size, one left edge); tokens in one place. Check: counts of distinct radii (corpus median 4), gutters, H2 sizes. Anchor: P12; Appdeck's bento grid unit.
11. **Restraint.** Spend each device once and with a job: one grid break, one tone split, one ambient motion class, one signature asset; decoration with no job is removed. Check: a named job per graphic. Anchor: P17, P18, P20; RED R7.
12. **Distinctiveness.** Distinct pages differ from competitors on direction (archetype), an ownable picture or type move and voice, not on effects. Test: does the page survive removing the logo, and would two opposite briefs have produced the same design? Check: archetype record with the rejected alternative; the copy swap test; compare fonts, field and anatomy against the RED signature. Anchor: P1, P2, P7; RED R1-R3.

---

## h. Anti-pattern synthesis (ranked)

**Ranking basis:** how often it occurs in the baselines or in corpus failures, how much it costs (conversion, legibility, trust, recall), and how certain the evidence is.

**The unguided default signature, precisely** (both baselines, n=2, same model, no skill; formal blind scoring is pending). A display serif such as Fraunces plus Inter plus a mono face (BM-A: Fraunces + Inter + JetBrains Mono; BM-C: Fraunces + Figtree); a warm tinted paper field (#F6F4EE and #FFF5E6, OKLCH C .008-.023, H 78-91) for two opposite briefs; a left-aligned split hero with a rebuilt UI card entirely inside the fold; then every section built as tracked small-caps eyebrow, short serif H2, body and a block; a 3-card feature grid numbered 01/02/03; a numbered 3-step "how it works"; a dark band, a two-column FAQ and a coloured final CTA band; an italic accent word with a hand-drawn squiggle underline; a logo row of plain serif words; decorative pastel circles; no photograph, texture, 3D or illustration system; constant section gaps (CV 0.04-0.10); no grid break; and QA that missed desktop horizontal overflow (scrollWidth 1469 at 1440). Its copy is specific and voiced and its contrast is fine, which is why a skill that only enforces basics will not beat it (RED reading).

| Rank | Anti-pattern | Why it fails | What to do instead | Evidence |
|---|---|---|---|---|
| 1 | One direction (field, type pair, anatomy) for every brief | Sameness across unlike briefs; the page is the model's taste, not the product's | Archetype selection with a rejected alternative (P1) | RED R1-R3; colour section 9; typography 10 |
| 2 | Headline or sub on atmosphere below the contrast bar | Unreadable lines; the sub is always lower than its H1 | Value zones, dark ink, scrim; per-line worst decile (P4) | 9 of 11 below 4.5:1 at the median; 029 line 3 worst 1.35:1 |
| 3 | One section anatomy repeated beyond three sections | Habituation; scroll fatigue | Vary form, flip the field, interrupt with a statement or scene (P11) | RED R3-R6; Cap x7; Tripsy x9; layout section 6 |
| 4 | Voids, hidden-by-default content, pinned runways with no fallback | A broken first paint; content invisible with JS or motion off | Armed reveals, static fallback, designed idle states (P15) | 6 of 18 captures; Cluely CTA inline opacity 0; MOTION-001 |
| 5 | Decoration with no job (pastel circles, faint grids and beams, blobs) | Noise; dilutes focus; signals "generated" | Name the job or remove it (P17) | RED R7; A6 trend 6 |
| 6 | Fabricated proof (round numbers, fake logos, stock faces, unsourced "#1") | Unverifiable; lowers trust in everything else | Real proof or labelled sample data; a human artefact (P10) | OBS-033-CO-1; content T5, T13; RED R9 |
| 7 | Mixed asset mediums with no shared treatment | Reads as stock assembly | One medium, one light (P13) | 031, 014, 019, 017 |
| 8 | Glass, pill nav and sky as house style without a reason | The most crowded 2024-26 look | Reason-gated use with fallbacks (P22, P26) | 15 of 28 sky; 14 of 28 pill nav |
| 9 | Flat hierarchy (H1 about H2) or numerals larger than the headline | No first fixation | Dominant mass; H1:H2 about 1.25-2.0, or weight and space as in Cap (P3) | 014, 019 (1.18), 033 |
| 10 | Hero fully inside the fold with nothing crossing | A closed rectangle with no continuation cue | Peek the stage 30-45 %; one crossing element (P9, P20) | RED R10; hero.md section 7 items 2 and 7 |
| 11 | No hero CTA, competing CTAs, "Learn more" repeats | Lost conversion path; split decision | One dominant primary, second lighter, same label repeated (P21) | 001, 005, 014; 012 (13 labels); 017 |
| 12 | Grey tone-split follow-up or sub under its size-appropriate contrast | The quiet line fails and readers skip it | At least 24 px and 3:1, or 4.5:1 below | 010 3.85:1 at 20 px; 011 about 3.0:1; 022 sub 4.25:1 |
| 13 | A serif or italic accent used once and dropped, or an italic word with a squiggle | Inconsistent voice; "AI template" tell | Carry the voice as a system (P7) | 008; RED R8 |
| 14 | Mobile treated as scaling; horizontal overflow; QA that ignores report FLAGS | Zoomed-out desktop; trust breach | Re-authored states, overflow gate, FLAGS clear (P23, P24) | RED R11; REF-025 |
| 15 | Constant section spacing with no beat | Metronome | Tokens plus a chapter beat (P19) | baselines CV 0.04-0.10 |
| 16 | Template hero copy ("Make Your [noun] Fast and Secure, with [Brand]", "reimagined", era openers, negation triples, one rhetorical device on every H2) | Fits any brand; AI tell | Concrete sub, claim-style H2s, ration devices (P8) | content T1-T13 |
| 17 | System fallback font shown instead of the intended face | Wide, heavy, off-brand | Verify the computed family; metric-matched fallback | 003 (cause UNKNOWN); 014 (UNRESOLVED) |
| 18 | Logos as plain serif words, or fake wordmarks | Weakest proof device | Real logos with permission, or no strip | RED R9; 028 invented wordmarks |
| 19 | Eyebrow on every section as the default anatomy | Uniform rhythm | A voiced eyebrow as a system, or none (C14) | RED R3; 015 is the one corpus counter-example |
| 20 | Gradient text, thin white headlines with glow, text glow to rescue contrast | Contrast failure disguised as style | Ink on pale, deepen the lane, scrim; glow only from a source (P4, P16) | 027, 029; 011 final CTA glow about 2:1 |

---

## i. Blind-spot audit

**Did the research over-focus on heroes versus the middle?** Partly, and the middle's evidence is the weaker. Analyst observations are not hero-heavy: of 891 OBS lines in the six batches, 252 are `hero`, 45 `nav`, 349 `section-*`, 70 `transition-*`, 23 `footer`, 150 `global` and 2 `fold` (hero plus nav 33 %, sections plus transitions 47 %) [VERIFIED by count over `research/analysts`]. But: (1) specialist depth leans to hero and colour (hero study about 11.8k words, colour 13.0k, layout 5.7k, the smallest; rule counts are balanced: hero + nav 26, typography 24, motion + interaction 25, colour + surfaces 25, layout 23, content 23, assets 24, engineering 22); (2) 10 of 28 designs are hero-only concepts (mid-page evidence only from REF-025 and REF-026); (3) middle-of-page claims rest on captures with voids on 6 of 18 pages (REF-011 is 46 % blank), so unfired reveals bias every density, gap and rhythm measure; (4) the re-entry cadence heuristic was not tallied; (5) heroes were quantified to the pixel (Tables 1-4) while sections were counted and described. **Verdict: yes in depth, no in raw coverage.** Fix: tally section forms and re-entry events per page; re-capture the voids.

**Did it over-value gradients and under-value typography?** In the stills, yes; in the rules, no. Keyword tally over the OBS lines (rough regexes, upper bounds, WEAK as a measure of emphasis): gradient/glow/sky/mesh 144, type words (font, tracking, leading, weight, serif, case) 138, whitespace/gap/void 115, photo/image/render/3D/mascot 134, shadow/glass/blur 84, copy/CTA/label 177, motion 54, mobile 12. The sky received a dedicated dissection (A6 section 4) over 11 designs, while typography from stills carried measurement error (weight estimates off by 100-200, sizes up to 5.7 % high) until source CSS was read on 7 sites. 24 TYPO rules against 25 colour/surface rules is balanced. Typography still lacks any study of face character (why one grotesque feels different from another), optical sizing, italic and weight pairing success, and a licence-aware substitution test for commercial brand faces. **Verdict: typography is under-evidenced rather than under-ruled; the sky is over-dissected because stills make it salient.**

**Did it ignore the imagery plus whitespace interplay?** Yes. Assets study art direction; layout studies gaps in px; no study measures figure-to-ground, image-to-text area ratio, text-lane geometry outside sky, or how crops serve whitespace. The interplay appears only as observations (edge-loaded atmosphere, side margins around phones). Fix: a figure/ground measurement per section and the text lane per hero.

**Did it confuse appearance with implementation method?** Yes, repeatedly, and the corrections show it: "fluid H1" was height-driven; "glass blur" was mostly alpha plus rim (blur carries content in 5 of 28); grain could not be measured in JPEG; Cluely's CTA timing was a decorative `<hr>`; Raycast's card shadow was a brand-card drop; box-shadow and background images vanish under forced colours; video is under-recorded in stills (the records list one video, source shows 19 on Bevel and 8 mp4 on Artec). Builders on the 15 identified sites: Next.js 5, Astro 3, Framer 3, Webflow 1, static 2, Vite 1. Remaining risks: JS bundles were never inspected (a library absent from forensics is not proven absent), and live source is the current site, not the capture date (C23). **Verdict: the largest systematic error source; "source beats stills" stays a hard rule.**

**Did it overgeneralise from one brand?** In places. WorkOS Atlas (REF-002 and 022, once counted twice) anchors fluid-type, shadow-layer and glass CSS; Cluely anchors motion and shadow stacks; Gabrun counted three times inflated the sky counts until recounted; typography rules lean on 7 source sites, motion on 6, colour CSS on 14. Rules with n=1 or 2 (REF-005 essay, 012 grid paper, 018 tape, 015 keychain) are reference-specific and labelled so.

**What is missing entirely.**
- **Mobile:** zero mobile captures; declared CSS only (34-56 px H1 at 390); no rendered check of line counts, tap targets or navigation.
- **Dark mode:** 2 dark-dominant pages of 28; Dockset (8 rules) and Cap (4 rules) ship `prefers-color-scheme: dark` and nobody captured it; button and body contrast on dark was not measured.
- **Motion feel:** stills plus a frame loop with no timestamps; nothing below about 300 ms is readable; easing does not converge; scroll-linked behaviour (sticky nav, pinned stages, parallax) mostly unseen.
- **Pricing and forms:** pricing on 6 pages, no pricing-page study, no sign-up, contact or email-capture study.
- **Non-software products:** none (no e-commerce, publisher, local service, nonprofit, hospitality, hardware or enterprise suite).
- **Accessibility of the corpus itself:** white-on-sky failures, a WorkOS focus ring at 1.61:1, reduced motion on 12 of 14 sites but reduced transparency on 3 of 14, forced colours in 3 of 6 CSS sets; screen-reader, zoom and text-resize behaviour never tested.
- **Outcome data:** no conversion, bounce or attention data for any page; every "works because" is mechanism plus survivorship.
- **Others:** localisation and text expansion; video heroes; hover and focus states; cookie banners; field performance (cold-load measured on 6 sites only); AI-generated image licensing; the long tail of ordinary pages.

---

## j. Missing research (what, and how to get it)

| # | Item | Why it matters | How to obtain |
|---|---|---|---|
| 1 | Mobile renders of the 14 live sites (390 and 768) | Every mobile rule is GENERAL; H1 line counts and fold behaviour are unknown | `tools/capture.py --viewports mobile` on the URLs in `live-site-forensics.md`; count H1 lines; crop the stage; compare with declared CSS |
| 2 | A non-curated sample of about 30 SaaS homepages (random draw from a public list) measured with the same fields | Count rules (24 of 28 centred, no page with 3+ CTAs, 14 pill navs) are survivorship-limited | Draw from a public ranking or sitemap; run capture.py and the refq record schema; compare distributions with the corpus; include weak pages |
| 3 | Non-software exemplars (hospitality, DTC, editorial, nonprofit, local service, hardware, enterprise suite), 15-20 pages | Archetypes 8-12 have no evidence | Curate by category from public award sites; capture; record with the same schema |
| 4 | Outcome data: conversion and engagement | Without it, "works" is mechanism only | Published A/B and CRO case literature or the user's own analytics; label as secondary evidence |
| 5 | Scroll-through and `--no-js` re-capture of the 6 void pages (001, 005, 011, 015, 016, 017) | Settles C7 and the middle-of-page measures | capture.py in default motion, scroll-through, and `--no-js`; compare slices |
| 6 | Dark-scheme, forced-colours and reduced-transparency captures (Dockset, Cap, Raycast) | Dark rules are untested | Playwright `emulateMedia` with `colorScheme: 'dark'`, `forcedColors: 'active'`, `reducedMotion`; measure tiers as in colour T5 |
| 7 | Motion recordings with timestamps | Motion feel is UNKNOWN; frame labels are not wall-clock | Playwright video or trace; or read keyframes and the JS reveal code; extend to the Next.js and Astro bundles |
| 8 | Source CSS for the remaining live sites (Tripsy, Artec hero, Portal and Rayon Framer appear data, Bevel GSAP, Calendly) | Type and motion rules rest on 6-7 sites | `curl` HTML plus linked CSS as in forensics; `getComputedStyle` via Playwright |
| 9 | Figure/ground and text-lane measurement | The imagery plus whitespace blind spot | PIL: segment foreground and background per section; worst-decile luminance of the text lane; image-to-text area ratio |
| 10 | Saliency or first-fixation proxy | Hierarchy claims (P3) are reasoning | An open saliency model if one can be obtained (no installs allowed in this pass); otherwise a structured squint and 5-second review with a rubric |
| 11 | Pricing and form studies | 6 pricing sections only | Capture 15-20 pricing pages and 10 sign-up or contact forms; code structure, highlight, toggle and friction |
| 12 | Accessibility testing: 200 % zoom, text resize, keyboard walk, screen reader | The corpus is not an accessibility bar | axe-core if allowed, plus a manual keyboard and zoom pass on references |
| 13 | Identity of REF-001, 005, 006 and 023 live pages | Source evidence missing for 4 pages | Reverse image search; search by headline and brand; ask the user for provenance |
| 14 | Font-load state at capture date for REF-014 and REF-003 | C22 | Wayback captures of CSS, or a re-capture with `document.fonts` read |
| 15 | AI-generated image licensing and fidelity | Asset gap; no generator available | Read the terms of any generator the user supplies; test output against ART-005's text lane; keep `generated-external` provenance |
| 16 | Blind scoring of baseline against skill output | The skill's value is the delta; RED is n=2 | The benchmarks plan with fresh-context scorers and the 13-dimension rubric |
| 17 | Localisation and long-word behaviour | Centred stacks break on long words (GENERAL) | Re-render hero copy in German and Finnish samples at 390 and 1440; count lines |

**Notes for the orchestrator, outside this brief (not acted on).** (1) Rules files still carry the conflicts marked RULE EDIT PENDING in section d (TYPO-017; RESP-002, TYPO-018 and HERO-004 clamps; SECT-002 against COMP-003; SECT-003 against SPACE-003; RESP-002 against TYPO-005 line counts). (2) Several specialist files still cite the old `OBS-0xx-S1` IDs. (3) A3 P11 and TYPO-017 still cite REF-005 1.41:1 as a failure. (4) The `refq tags` counts (floating-pill 11, glass-3d) use looser definitions than the hero and colour recounts. (5) Dimension counts of the hero study treat REF-023 as a concept in its nav table although it is a live single-viewport capture; the 18 live / 10 other split is used here.
