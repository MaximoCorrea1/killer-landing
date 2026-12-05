# Hero and navigation: domain study

Specialist: hero. Inputs read: all six batch cross-references, live-site-forensics, reference-skill-audit, installed-skills-survey, the 33 records (`python tools/refq.py`), the two baseline folds and `RED-baseline-observations.md`. Re-inspected directly: tile t01 of all 18 full pages (t02 of REF-001, 004, 017), originals REF-019, 021, 022, 023, 024, 027-033, and both `desktop-fold.jpg` baselines. Measured with PIL on tiles/originals (scripts in the scratchpad, not shipped). Rules are in `hero-rules.md`.

## 0. How to read the numbers

- **Independent heroes = 28.** 33 images minus duplicates: REF-022 is the live WorkOS hero (same design as REF-002), REF-020/030 are re-crops of REF-019 (Gabrun), REF-025 is a crop of REF-024 (CentryAI), REF-026 has no hero. So: 18 live full pages + 10 design concepts (019, 021, 023, 024, 027, 028, 029, 031, 032, 033). REF-023 is a live capture (ContextCon) in the inventory; I count it with the concepts only because it is a single-viewport shot with no scroll context.
- Live pages: 1920 px viewport, y measured on tile t01 (1920x1080, 1:1). Concepts have different artboards, so their sizes are given as **% of page width** and y as a fraction of the hero panel (WEAK; no responsive proof).
- Headline size = cap height / 0.70 (STRONG +-8 %); lowercase headlines (005, 006) have no cap height and use x-height/ascender (see records). Colour/contrast numbers are measured on the original pixels with the text colour assumed white unless stated, background taken from pixels outside a 3 px halo of the glyphs (JPEG +-3).
- Visual-to-text ratio is a **bounding-box ratio** (visual bbox visible in the first viewport / text-stack bbox), +-15 %. It is a comparison tool, not an area measurement.
- Typography families are NOT asserted from screenshots. Where a family is mentioned it comes from `live-site-forensics.md`. REF-014 (Tripsy) and REF-003 (Vovy) show fallback fonts in the capture; their headline widths are therefore unreliable and are used for structure only.
- Motion is never verified from a still; it appears only as "inferred". Where the live HTML/CSS was later read (review 2, see the Corrections log), motion statements are marked "source-checked".
- **Survivorship limit (review 2, G9).** The corpus is a hand-picked gallery of heroes someone chose to collect: it contains no generic or failed heroes, so every count here ("0 of 28 have 3+ buttons", "24 of 28 centred", "11 of 18 cut the stage") describes what curated, successful designs do, not what separates them from weak ones. The memorable-versus-generic argument (Section 7) compares those hand-picked heroes with n=2 unguided baselines (Alder, Fernly): two baselines are an anecdote, not a control group. Rules built on these counts are SHOULD at most unless a general principle (WCAG, UX convention) carries them, and each such rule says which of the two it rests on.
- **Mobile limit (review 2).** The corpus has no mobile hero capture. Every 390 px statement in this study is either read from live CSS (Section 1b, source mobile sizes for 4 sites) or a GENERAL RECOMMENDATION; none is observed in a rendered mobile hero.

## 1. Quantitative tables

### Table 1 live: headline geometry

| REF | Site | Pattern (this study) | Align | Cap px | Size px (% vw) | Lines | Width px (% vw) | Top y (/1080) | Sub px |
|---|---|---|---|---:|---:|---:|---:|---:|---:|
| 001 | dashline | D split with object | L | 72 | 103 (5.4%) | 3 | 530 (28%) | 150 (0.14) | 28 |
| 002 | WorkOS Atlas | A3 stack-over-stage (grid) | C | 48 | 69 (3.6%); source 65.28 | 2 | 586 (31%) | 208 (0.19) | 24 |
| 003 | Vovy | A1 stack-over-stage (window) | C | 72 | 100 (5.2%) | 2 | 613 (32%) | 140 (0.13) | 21 |
| 004 | Cap | A1 stack-over-stage (device) | C | 43 | 62 (3.2%); source 60 | 2 | 905 (47%) | 309 (0.29) | 20 |
| 005 | conversation design | E type-as-image | L* | n/a (lowercase) | 190 (9.9%) | 2 | 1137 (59%) | 560 (0.52) | 15 |
| 006 | steps & water | D split with object (device in hand) | L | n/a (lowercase) | 100 (5.2%) | 1 | 592 (31%) | 390 (0.36) | 46 |
| 007 | Artec | A2 stack-over-stage (device)+B orbit | C | 53 | 75 (3.9%) | 2 | 517 (27%) | 261 (0.24) | 20 |
| 008 | Cluely | A1 stack-over-stage (window) | C | 56 | 80 (4.2%); source 80 | 2 | 485 (25%) | 141 (0.13) | 20 |
| 009 | Portal | A1 stack-over-stage (window) | C | 36 | 52 (2.7%) | 2 | 688 (36%) | 187 (0.17) | 18 |
| 010 | Raycast | C mood field | C | 47 | 64 (3.3%) | 2 | 474 (25%) | 377 (0.35) | 18 |
| 011 | Appdeck | A3 stack-over-stage (panel)+ input CTA | C | 68 | 96 (5.0%) | 2 | 579 (30%) | 299 (0.28) | 20 |
| 012 | Rayon | A3 stack-over-stage (panel) | C | 62 | 88 (4.6%) | 2 | 674 (35%) | 160 (0.15) | 24 |
| 013 | Bevel | A2 stack-over-stage (device) | C | 58 | 80 (4.2%) | 2 | 588 (31%) | 114 (0.11) | 25 |
| 014 | Tripsy | A2 stack-over-stage (device) | C | 39 | 54 (2.8%) | 2 | 620 (32%) | 216 (0.20) | 20 |
| 015 | Butter | F centred hero-object | C | 92 | 131 (6.8%) | 1 | 1257 (65%) | 450 (0.42) | 26 |
| 016 | Dockset | B orbit (motion-dependent: pinned scroll stage, source-checked) | C | 57 | 84 (4.4%); source 80 | 2 | 437 (23%) | 391 (0.36) | 20 |
| 017 | Calendly | A3 stack-over-stage (card) | C | 51 | 73 (3.8%) | 2 | 574 (30%) | 203 (0.19) | 20 |
| 018 | dusk bot | A1 stack-over-stage (window) | C | 77 | 108 (5.6%) | 1 | 725 (38%) | 219 (0.20) | 20 |

**Live-18 summary.** Size px: median 82, quartiles 68-101, range 52-190 (as % of vw: median 4.3%). Width: median 31%, quartiles 27%-36%, range 23%-65%. Top y/1080: median 0.20, quartiles 0.15-0.35, range 0.11-0.52. Lines: 1 line x3 (006, 015, 018), 2 lines x14, 3 lines x1 (001).

**Size column caveat (G1/G6).** Sizes are cap-height / 0.70 from the 1920 captures. Where the CSS was read (WorkOS, Cap, Cluely, Dockset; Section 1b) the source value replaces the inference: it differs by 0 to 5.7 %, always in the same direction (the inference is high). All four source sizes are ceilings at 1920 (60-80 px), so "% of viewport width" at 1920 is a ceiling divided by 1920, not evidence of vw scaling.

**Stack-over-stage subset (n=12: 002, 003, 004, 007, 008, 009, 011, 012, 013, 014, 017, 018).** Headline top y: median 206 px (0.19), range 114-309.

### Table 2: concept heroes (headline as % of page width; WEAK)

| REF | Design | Pattern | Align | Page w | Size px (% pw) | Lines | Width px (% pw) | Top y (/hero panel) |
|---|---|---|---|---:|---:|---:|---:|---:|
| 019 (020, 030) | Gabrun | A3 + C + input CTA | C | 922 | 46 (5.0%) | 2 | 652 (71%) | 0.24 |
| 021 | SkyWings | D split, inset photo panel | L | 888 | 44 (5.0%) | 3 | 278 (31%) | 0.39 |
| 022 | WorkOS live 1853x990 | A3 | C | 1853 | 66 (3.6%) | 2 | 565 (30%) | 0.21 (/990) |
| 023 | ContextCon | A3 (globe horizon) | C | 1847 | 74 (4.0%) | 2 | 575 (31%) | 0.21 (/977) |
| 024 (025) | CentryAI | A2 device-led | C | 1440 | 67 (4.7%) | 2 | 718 (50%) | 0.18 |
| 027 | Windows XP | C + framed scene | C | 828 | 53 (6.4%) | 1 | 301 (36%) | 0.31 |
| 028 | flowpay | A3 inset | C | 600 | 39 (6.5%) | 2 | 258 (43%) | 0.17 |
| 029 | Capsule | B orbit | C | 1199 | 80 (6.7%) | 3 | 463 (39%) | 0.16 |
| 031 | Paywize | C + input CTA | C | 694 | 30 (4.3%) | 2 | 424 (61%) | 0.42 |
| 032 | Railroad.ai | C scene frame | C | 1200 | 55 (4.6%) | 2 | 484 (40%) | 0.31 |
| 033 | Monopol | A3 bento | C | 1199 | 59 (4.9%) | 2 | 660 (55%) | 0.23 |

Concept medians: size 4.95 % of page width (live: 4.3 %), width 42 % (live: 31 %). Concepts set type larger and wider relative to their artboard than shipped sites do; treat the live numbers as the baseline and the concept numbers as "dribbble-scale". (The live "% of vw" figures are ceiling ratios at 1920, see Section 1b.)
**Fluid type check: RETRACTED (OBS-022-HE-1, review 2 G1).** The first version of this study read REF-022 (1853x990) vs REF-002 (1920x1080) as "headline 3.56 % vs 3.59 % of viewport width, so type scales with vw". Source CSS says otherwise (`workos.css`, h1 classes `md:text-[length:max(36px,65.28*var(--design-px))]` and `--design-px:min(1px, 100vw / 1333, max(100svh / 1024, .85px))`): the headline is height-driven and width-inert above 1333 px. At 1920x1080 design-px = min(1, 1.440, 1.055) = 1 -> 65.28 px (the cap-height inference of 69 px was 5.7 % high). At 1853x990 design-px = 0.967 -> 63.1 px, which matches the observed 66/69 ratio (0.957 vs predicted 0.967) because the viewport got shorter, not narrower. Width 565 vs 586 px (30.5 % in both) is a separate fact and unchanged. No claim of vw-proportional type survives for WorkOS.

### 1b. H1 sizes read from source (review 2, G1/G6; fetched live HTML/CSS, 2026-12-02)

| Site | Desktop rule (source) | Stops scaling | At 390 px (source) | Notes |
|---|---|---|---|---|
| WorkOS | `max(36px, 65.28 * --design-px)`, `--design-px: min(1px, 100vw/1333, max(100svh/1024, .85px))` | Height-driven; width-inert above 1333 px; ceiling 65.28 px at 1920x1080 (57.4 px at 1440x900, 55.5 px at 1366x768, computed) | `clamp(28px, 9.2vw, 44px)` = 35.9 px | `leading-none`, `tracking-tighter` |
| Cap | `clamp(34px, 4.4vw, 60px)` | 60 px from 1364 px viewport width | same clamp = 34 px (floor) | `max-w-[15ch]` below `sm`, `leading-[0.98]`, `tracking-[-0.03em]`, `text-balance` |
| Cluely | `text-[80px]` at `lg` (>= 1024 px), fixed | Fixed (no fluid slope): 56 px below `lg` | `text-[56px]`, `max-w-[360px]`, 96 % line height, -1 px tracking | EB Garamond |
| Dockset | motion mode (viewport height >= 640 and no reduced motion): `clamp(54px, 6.3vw, 80px)`; static mode `clamp(42px, 4.2vw, 58px)` | 80 px from 1270 px (motion) | max-width 759 px: motion `clamp(48px, 13.5vw, 68px)` = 52.7 px; static 44 px; 40 px when height <= 740 px | `-0.045em` tracking in motion mode |

What the four sources say together: at 1920 px every H1 is at a ceiling (60-80 px, i.e. 3.1-4.2 % of the viewport), so the live-18 "4.3 % of vw" median (Table 1) is a ceiling ratio. Real fluid behaviour exists only below roughly 1270-1364 px (Cap, Dockset) or follows viewport height (WorkOS); Cluely never scales. Mobile H1 sizes at 390 px span 34-56 px (Cap 34, WorkOS 35.9, Dockset 40-53, Cluely 56): this is the only mobile hero evidence in the corpus and it is CSS, not a rendered mobile capture.

### Table 3: calls to action and navigation (all 28 independent heroes)

| REF | Body CTAs (n; style; h px) | Nav (style; h px; items) | CTA in nav |
|---|---|---|---|
| 001 | 0 (all actions in nav) | detached cards: logo card 720x87 + pills; 2 items | LET'S TALK navy pill 49 |
| 002 | 2; black solid pill 44 + grey pill with play icon 44 | transparent bar 84; 5 | none (outlined "Sign in") |
| 003 | 2; blue pressable (4 px darker bottom edge) 51 + white 51; r 14 | floating tab-pill 860x52 attached to top edge; 3 | same CTA, blue 3D, 34 tall |
| 004 | 2; pale-blue bevel gradient 52 + white hairline 52; r 10 | full-width bar 76 above an inset hero card; 12 | Sign Up outline + Download #181818 |
| 005 | 0 | none | none |
| 006 | 1; glowing ultramarine pill 70 (same hue as field) | transparent bar 120; 3 + 3 social | App Store lockup (text) |
| 007 | 1; white glossy pill 56 + "3 days free" micro-line | transparent bar 72; 5 | white pill 44 + glass-outline Log in |
| 008 | 1; glossy blue 44, r 8 | transparent bar 64; 3 | none |
| 009 | 1; white pill 48 | transparent bar 100, edge-to-edge; 3 | none |
| 010 | 1; light grey 36 + pill link "Introducing Raycast MCP" 32 | bordered dark pill 1203x74 (63 % vw); 10 | light Download 36 |
| 011 | 1; black pill 48 inside a 60 px white input field | transparent bar 88 (record says floating pill; pixels say no container, see OBS-011-HE-1); 5 | black pill |
| 012 | 2; vermilion 48 + pale grey 48 | floating pill 910x58 (47 %); 7 | black pill 41 |
| 013 | 1; App Store badge 52 + QR tile 80 | floating pill 473x54 (25 %); 3 | black pill 37 |
| 014 | 0 (proof row sits in the CTA slot) | floating pill 920x60 (48 %); 4 | black pill 32 |
| 015 | 1; #171717 48 | two detached pills 720x64 and 200x60; 7 | #171717 39 |
| 016 | 1; #19181d 47 + underlined guarantee link | transparent bar 87; 3 | grey pill 40 |
| 017 | 2 OAuth white buttons 50, r 10, + text link | full-width cream bar 68; 4 | navy 48 + outline Log in + text |
| 018 | 2; black split-button pill 48 + grey pill 48 | minimal text bar 75; 3 | black pill 39 |
| 019 | 1; email field 51 with black pill inside (artboard px) | logo + one Menu pill; 1 | Menu |
| 021 | 2; blue pill 36 + white play circle 36 | transparent bar 30; 4 | black pill |
| 023 | 1; orange pill 56 + live vote counter | dark floating pill 56; 4 | orange pill 48 inside the pill |
| 024 | 2 store badges 64 | floating pill 58; 6 | blue gradient pill 54 |
| 027 | 2; green gloss pill 25 + glass chip 23 | transparent bar 30; 3 | green pill 23 |
| 028 | 2; dark-teal 20 + glass 20 | floating pill 24; 4 | white pill 16 |
| 029 | 1; white pill 46 | floating pill 51; 3 | Log in chip only |
| 031 | 1; white email pill with black "Sign up" 27 | full-width bar 40; 4 | black Sign up + glass Log in |
| 032 | 1; frosted email bar 520x44 + white pill 37 | floating pill 40; 4 | white pill in a separate right pane |
| 033 | 2; black 40 + glass-white 39 | dark pill 54; 5 | glow pill 36 |

Counts over 28: 0 body CTAs x3 (001, 005, 014); 1 CTA x14; 2 CTAs x11; **three or more x0**. Primary fill (25 with a CTA): near-black 11, brand hue 8 (003, 004, 006, 008, 012, 021, 023, 027), white 5 (007, 009, 017, 029, 032 - all on atmospheric or saturated fields), light grey 1 (010 on black). CTA height, 15 live buttons: median 48 px, quartiles 44-52, range 36-70 (REF-006's 70 is a one-CTA left-aligned hero). CTA mode: input field x4 (011, 019, 031, 032), store badge as primary x2 (013, 024), OAuth x1 (017), button pair or single the rest.
Nav (17 live with a nav): floating pill 7 (001, 003, 010, 012, 013, 014, 015), transparent bar 8 (002, 006, 007, 008, 009, 011, 016, 018), full-width bar 2 (004, 017), none 1 (005). CTA in nav 14 of 17 (018's is a login pill); same action as the body CTA in 11. Nav CTA fill: near-black 9, light 3 (007, 010, 016), blue 1 (003), text lockup 1 (006). Concepts: floating or dark pill 7 of 10 (019, 023, 024, 028, 029, 032, 033), transparent 2 (021, 027), full-width 1 (031).

### Table 4 live: visual stage, fold and field (viewport 1920; fold 1080 and 900)

| REF | Stage / visual (top y) | Visible at 1080 | Visible at 900 | Visual:text | Field (background treatment) |
|---|---|---|---|---:|---|
| 001 | right 3D glass cube (280) in a pinned scene; left card stack | whole cube, cards end 1073 | body paragraph (y 940-1035) is below the fold | 0.5 | #f3f6f7 grey, white cards, 3D render |
| 002 | icon grid in a bordered frame (640) | 440 of 452 px (97 %) | 260 px (58 %) | 2.5 | off-white to periwinkle vertical gradient (#f9f8f6 to about #b8c4ee) |
| 003 | macOS window (567) | 513 of 780 (66 %) | 333 (43 %) | 2.5 | flat white; wallpaper inside the frame |
| 004 | laptop (780-1513) in a hero card 1520 tall (1.41 viewports) | 300 px (41 % of laptop) | 120 px (bezel and wallpaper rim) | 0.6 | cloud-sky painting in a card inset 32 px on near-white |
| 005 | none; the type is the visual (560-899) | headline whole; 180 px of empty cyan beneath | headline ends at y 899, on the fold | 0.9 | flat cyan #31c0e3 with grain, white cloud edge at top |
| 006 | iPhone in hand (190-850) | whole; laurel strip 950-990 | laurel strip cut | 1.4 | radial ultramarine on navy-black |
| 007 | phone (730) + 6 glass satellites | 350 px | 170 px (status bar and greeting) | 0.4 | saturated blue sky, star dots, cloud banks at the lower corners |
| 008 | macOS window on orange wallpaper (524) | 556 px | 376 px | 3.7 | blue to white sky with mountains; orange wallpaper in frame |
| 009 | tablet frame, painted scene (552-1197) | 528 of 645 (82 %), lower corners mist-faded | 348 (54 %) | 2.7 | violet-blue night sky to pink horizon, painted hills and mist |
| 010 | red grain slashes (decor); first product screenshot at y 1515 | 126 px of empty black under the MCP pill | MCP pill (922-954) below the fold | 4.8 (decor) | #08090b black, red slashes |
| 011 | dashboard in pixel-mosaic bezel (787) | 293 px | 113 px (frame rim) | 1.3 | white; mosaic bezel carries the colour |
| 012 | vermilion panel 1128x634 (526) | 554 px (87 %); empty in the capture | 374 px (59 %) | 3.0 | cream #f5f4ef with grid paper; vermilion #fc3e0c panel |
| 013 | phone + watch + 2 cards + QR tile (498) | 582 px, phone fading into the field | 402 px | 2.0 | pale cloud sky with iridescent streak, card inset 8 px |
| 014 | phone with 4 floating UI cards (605) | 475 px (phone sliced) | 295 px | 1.9 | white |
| 015 | keychain hanging from y 0 to 400 | whole; **379 px (35 % of the fold) of empty gradient** under the CTA | 199 px empty | 0.55 | grey #d0d0d0 to #f9f9f9 vertical gradient |
| 016 | 9 rotated cards ring the copy (150-1033); a transient phase of a pinned scroll stage (source-checked) | whole | two lower cards cut | 0.9 (actual area; bbox 6) | white |
| 017 | tabbed card on gradient (654-1062) | whole card (426 px) | 246 of 408 px (60 %) | 2.0 | navy to blue to lilac to pink mesh in a rounded card inset 24 px on cream |
| 018 | app window in a pixel-sky frame (563) | 517 px (6th of 7 rows cut) | 337 px | 2.5 | white; the pixel sky lives inside the stage frame |

**Stage-over-fold statistics (the 12 stack-over-stage pages 002, 003, 004, 007, 008, 009, 011, 012, 013, 014, 017, 018):** stage top at 0.46-0.73 of 1080 (median 0.54); visible stage at 1080: 293-582 px (median 494 px, 46 % of the viewport); at a literal 900 px viewport: 113-402 px (median 314 px, 35 %); three of twelve fall under 180 px at 900 (004, 011, 007). CTA bottom edge: 435-685 px, median about 490 (0.45); all 12 CTAs sit above y 900. Gap from CTA bottom to stage top: 63-151 px, median about 90. Headline top: 114-309 px, median 206 (0.19). 11 of 18 live pages cut a product visual with the fold at 1080; 5 hold their visual whole (001, 006, 015, 016, 017); 2 show no product (005, 010).
**Visual-to-text ratio, live 18:** median 1.95, range 0.4 (007) - 4.8 (010 decor).
**Field (28 independent):** neutral light or soft pastel gradient 11 (001, 002, 003, 011, 012, 014, 015, 016, 018, 023, 024); atmospheric sky or mood gradient 13 (004, 005, 007, 008, 009, 013, 019, 021, 027, 028, 029, 031, 033); saturated or mesh brand field 2 (006, 017); dark 1 (010); photographic scene 1 (032). About half the corpus heroes (14 of 28) are atmosphere-first.

## 2. Specialist observations (OBS-<ref>-HE-<n>)

OBS-001-HE-1 | hero | observed | VERIFIED | Hero is a pinned-stage composition: left column = logo card (7-727 x 7-94), headline card (7-727 x 101-742), "What we do" card (7-727 x 750-1073); right = 3D glass-tile scene. Tile t02 shows the same 3D plane continuing behind the numbered card "2 Get things done", so hero and first steps share one scene (motion/pinning inferred, STRONG). The 530 px headline sits in a 720 px card with 320 px of deliberate air beneath it. At a 900 viewport the only descriptive copy (y 940-1035) is below the fold | card 720 wide, headline 103 px, 3 lines pitch 88
OBS-002-HE-1 | hero | measured | VERIFIED | Headline y 208-334, x 668-1250 (582 px, 30 %), CTAs y 446-490, grid frame top y 640: CTA-to-stage gap 150 px; 440 of the 452 px of grid visible at 1080, 260 px at 900 | gap 150
OBS-003-HE-1 | hero | measured | VERIFIED | Nav is a tab-shaped pill 860x52 attached to y 0 (corners flare outward); pill and page are both white, the edge is a blue-tinted underline and shadow (edge row #eaeff3 on #fff), pill-to-field luminance ratio about 1.1-1.2:1; nested CTA 34 px tall | 860x52
OBS-004-HE-1 | hero | measured | VERIFIED | Hero is a rounded card inset 32 px on a near-white page: x 32-1888, y 76-1596 (1520 px, 1.41 viewports). Laptop y 780-1513 shows 300 px (41 %) at 1080 and 120 px at 900. Headline 905 px wide (47 %) is the widest of the stack-over-stage group (others 485-688) | card 1856x1520
OBS-005-HE-1 | hero | measured | VERIFIED | Headline block y 560-899 (the g descender ends at y 899): at a 900 viewport it sits exactly on the fold; the upper 52 % of the first viewport is empty cyan under a cloud edge. A glossy cloud covers the final "n" of "conversation" (reads "conversatio"): legibility is traded for depth | block 1137x339
OBS-006-HE-1 | hero | measured | VERIFIED | Copy lane x 291-955, device x 985-1540 (phone 555 px wide = 29 % of vw, y 190-850): the sub-headline ends 30 px before the phone starts, so the two columns touch without a gutter. CTA 258x70, same hue as the field (reads as a lit blob). At 900 the nine-item laurel strip (y 950-990) is cut | CTA 258x70
OBS-007-HE-1 | hero | measured | VERIFIED | White text over the saturated sky: H1 line 1 median 4.3:1, line 2 about 3.9:1 (the line contains a green toggle, so treat as approximate), sub 3.4:1, nav links 3.1:1 | 4.3 / 3.9 / 3.4 / 3.1
OBS-008-HE-1 | hero | measured | VERIFIED | Live site, white serif H1 over blue sky: line 1 median 3.05:1 (worst 5 % 2.7), line 2 2.5:1 (worst 2.3), sub 2.1:1, nav links 4.4:1. A shipping, "premium" hero below the 3:1 large-text floor because the sky lightens toward the sides and the lower lines | 3.05 / 2.5 / 2.1 / 4.4
OBS-009-HE-1 | hero | measured | VERIFIED | White H1 on the violet sky 3.95:1, sub 3.6:1; nav links are pale #bcdeff on #4265fd = 3.3:1 | 3.95 / 3.6 / 3.3
OBS-010-HE-1 | hero | measured | VERIFIED | Nav pill #0d0d0e on #08090b = 1.03:1 (1 px border only). White H1 over the red slashes: median 19.2:1, worst 5 % 5.2:1; sub median 8.9:1 but 1.9:1 where it crosses the slash glow. No product above the fold (first screenshot y 1515); at 1080 there are 126 px of empty black under the MCP pill | slashes 700x650
OBS-011-HE-1 | nav | measured | VERIFIED | Pixels at y 5-95, x 200-1700 are all #ffffff: the nav has no container, so it is a transparent bar with a black CTA pill (CTA has a soft shadow). Disagrees with the record tag floating-pill. CTA field is 60 px tall with a 48 px button inside | field 60
OBS-012-HE-1 | hero | observed | STRONG | Stage panel 1128x634 (y 526-1160) is empty vermilion except a 14 px white square and the tab switcher (y 964-1018). Forensics lists a hero video (mobile file name `hero-video-mobile.mp4`), so the empty panel is a capture artifact and the stage content is UNKNOWN. Nav pill #efeee9 on #f5f4ef = 1.05:1 | panel 1128x634
OBS-013-HE-1 | hero | measured | VERIFIED | Highest headline of the live set (top y 114, 0.11): text stack 112-468 then phone at 498. Hero card inset 8 px; nav pill 473 px (25 % vw) white-blue on pale sky, luminance ratio 1.00 (edge only). A 80 px QR tile bottom-right of the hero is a desktop-to-phone hand-off | stack 356 tall
OBS-014-HE-1 | hero | observed | STRONG | No body CTA: laurels + five stars + review counts occupy the CTA slot (y 470-530); the only action is a 32 px pill in the nav. Capture shows fallback fonts, so headline width is not reliable | proof row 60 tall
OBS-015-HE-1 | hero | measured | VERIFIED | Nav = two detached pills (110-818 x 24-88 with logo + 6 links; 1610-1810 x 26-86). The keychain (x 775-1210, y 0-400) passes behind the left pill, so a 3D object occludes the nav: the strongest depth cue in the nav set. Content ends at y 701, leaving 379 px (35 % of the fold) of empty gradient | dead zone 379
OBS-016-HE-1 | hero | measured (still) + source-checked | VERIFIED (still geometry); source-checked (motion) | Still: headline block is the geometric centre (centre y 468 of 1080, x 960); 9 cards ring it over x 415-1520, y 150-1033; real card area about 14 % of the viewport. Source (`dockset.css`/`dockset.html`, review 2 G3): the still is one frame of a pinned scroll stage. `.hero-scroll` is 260svh tall (190svh at 759 px or less), `.hero-stage` is `position:sticky;height:100svh`, the cards are `.hero-particles` that move while the user scrolls, and once `data-settled=true` the copy gets `opacity:0;visibility:hidden`, the particles `display:none` and `.hero-preview` (the real demo) fades in. Motion mode needs `matchMedia("(min-height:640px)")` and no reduced-motion preference; otherwise `.hero-scroll,.hero-stage{display:contents}`, the particles and the arrow are `display:none`, and the page shows copy plus a static preview grid. The 45 px arrow is `a.hero-skip[href="#setups"][aria-label="Explore the Dock demo"]`, 44 px (32 px small), motion mode only: it skips past the pinned stage, it is not a fold-continuation cue. The earlier reading ("arrow because nothing crosses the fold", "orbit fits one screen") is withdrawn | arrow = skip link, 260svh
OBS-017-HE-1 | hero | measured | VERIFIED | Gradient card x 24-1896, y 68-1182 (1114 tall); product card y 654-1062 is whole at 1080 and 246 of 408 px at 900. Icon carousel y 585-640 acts as the demo's tab bar. Four actions are visible counting the nav | card 920x408
OBS-018-HE-1 | hero | measured | VERIFIED | One-line headline, 725 px (38 %), with an inline sprite as a word (x 858-918); stage frame at y 563: 517 px visible at 1080 (the cut passes through the sixth of seven list rows), 337 px at 900. Label "a live demo. click around." makes the stage interactive | rows 7
OBS-019-HE-1 | hero | measured | VERIFIED | Re-measured white H1 over the Gabrun sky: median 1.75:1, best 5 % 3.15:1, worst 5 % 1.56:1 (A6: 1.5-1.7) | 1.75
OBS-021-HE-1 | hero | observed | VERIFIED | The only left-aligned, photo-led, inset hero: dark ink on the lightest cloud region (copy lane x 248-530), the aircraft crosses the right edge of the panel (panel x 152-1000, aircraft to x 1020), a carved "Know More" notch interrupts the panel corner. Ink-on-pale-sky is the solution to the contrast problem that 019/027/028/033 fail | panel 848x445
OBS-022-HE-1 | hero | measured + source-checked | VERIFIED (width, size ratio); vw-scaling claim RETRACTED | Live 1853x990 vs REF-002 at 1920x1080: headline 66 vs 69 px (cap-height inference; source 63.1 vs 65.28 px), width 30.5 % of the viewport in both. The size change follows viewport height through `--design-px`, not width (see the "Fluid type check: RETRACTED" paragraph under Table 2) | 65.28 px source
OBS-023-HE-1 | nav | measured | VERIFIED | Dark pill (17,17,17) on #f7f7f7 = 17.6:1, 56 px tall, orange CTA nested at 48 px: with REF-033 it is the only pill that is a high-contrast object. Live "votes / here now" counter and avatars sit 40 px under the button | 17.6:1
OBS-024-HE-1 | nav | measured | VERIFIED | Nav pill white #f9f9fa on #f7f8fa = 1.01:1; the 54 px blue-gradient "Download app" pill is the only saturated element on the neutral page | 1.01:1
OBS-027-HE-1 | hero | measured | VERIFIED | White H1 on the Bliss sky median 2.97:1 (best 5 % 3.43), re-measured; A6 recorded 2.3:1 at the lightest patch | 2.97
OBS-028-HE-1 | hero | measured | VERIFIED | White H1 median 3.33:1 (worst 5 % 2.92): the deepest blue of the group, still under 4.5:1 | 3.33
OBS-029-HE-1 | hero | measured | VERIFIED | White H1 per line: line 1 median 4.5:1, line 3 median 3.2:1 with worst 5 % 1.35:1 where the cards and clouds overlap: contrast degrades down the block | 4.5 to 3.2
OBS-031-HE-1 | hero | measured | VERIFIED | White H1 median 3.75:1 (best 4.1): the best of the white-on-sky concepts, still below 4.5 | 3.75
OBS-033-HE-1 | hero | measured | VERIFIED | White H1 median 2.43:1 (worst 5 % 1.61), sub 2.1:1; nav is a black glossy pill (about 7:1 against the sky) | 2.43
OBS-BM-A-HE-1 | hero | measured | VERIFIED | Baseline A at 1440x900: headline x 140-545 (28 % vw), 3 lines, cap 47 px (about 67 px type), pitch 72, top y 217 (0.24). Everything ends by y 730 (card) and the connector row at y 820: **no element crosses the fold**; two buttons both 49 px tall at the same weight; field #f5f4ef flat | 28 % / 0.24
OBS-BM-C-HE-1 | hero | measured | VERIFIED | Baseline C at 1440x900: headline 2 lines (y 242-338, 351-422), x 130-525 (27 % vw), top 0.27; phone x 885-1225 inside a peach disc, lilac disc bottom-left; hero ends inside the fold with a dark strip at y 890+; two store buttons, a text link and a three-item proof line (4 CTA-level elements) | 4 actions

## 3. Hero taxonomy

The vocabulary (13 compositions, 8 used) mixes **layout** with **what fills the stage** with **field**. The corpus supports six structures and four orthogonal modifiers. Merges and splits, with the evidence:

- **Merged:** `centered-stack-over-product` (13), `centered-stack-atmospheric` partly, `inset-card-hero` partly and `bento-hero` become one family, **A stack-over-stage**, because REF-008 (tagged atmospheric) and REF-009 (tagged over-product) have the same geometry: sky, centred stack, stage top at 0.49-0.51. The field is a modifier, not a pattern.
- **Split:** A into A1 framed screen, A2 device-led, A3 panel/grid/card, because the three behave differently at the fold (Section 6) and on mobile.
- **Reclassified as modifiers:** `input-cta-hero` (011, 019, 031, 032: the form is a CTA mode, any structure can use it); `inset-card-hero` and `framed-scene` (8 of 28 heroes are a rounded panel on a page-colour field: 004, 013, 017, 019, 021, 028, 031, 032; a container choice, not a composition).
- **Added (vocabulary lacks them):** B orbit, C mood field (the vocabulary tag `centered-stack-atmospheric` was applied to 010, 019, 030, 008 which are four different things), F centred hero-object, the **sticky stage hero** (001), and the **interactive-state hero** (see modifiers).
- **Corpus-empty vocabulary entries:** `editorial-left-panels`, `device-in-hand` (006 is the one instance, and it is a split), `icon-grid-hero` (002's grid is a stage). No evidence for them beyond that.

Pattern counts over 28 independent heroes: A 16 (A1 5, A2 4, A3 7) - B 2 (029 a static concept; 016 Dockset is motion-dependent, see B) - C 5 - D 3 - E 1 - F 1. (A1: 003, 004, 008, 009, 018. A2: 007, 013, 014, 024. A3: 002, 011, 012, 017, 023, 028, 033 and the Gabrun card trio 019 is counted under C. B: 016, 029. C: 010, 019, 027, 031, 032. D: 001, 006, 021. E: 005. F: 015.) Row sum 16+2+5+3+1+1 = 28. REF-022, 020, 030, 025 are duplicates of 002, 019, 019, 024 and are not in the 28 (Table 2 lists 022 for the 1853 px measurement only).

### A. Stack-over-stage (16 of 28, 57 %): the corpus default

**Definition.** Centred eyebrow/headline/sub/CTA stack in the upper half of the viewport; a wide "stage" (the product, framed) starts at 0.46-0.73 of the viewport height and is cut by the fold.
**Geometry (live, n=12):** headline 52-108 px (median 80), 25-47 % of vw wide (median 31 %), top y 0.11-0.29 (median 0.19); CTA bottom 435-685 px; CTA-to-stage gap 63-151 px (median about 90); stage 1000-1340 px wide (52-70 % of vw), 0.46-0.73 of vh down; visible at 1080 293-582 px, at 900 113-402 px.
**What it communicates.** "It already works, here it is." The headline makes the claim and the crop supplies the proof inside the same glance zone; calm, product-led, low risk.
**When it works.** The product's screen is its differentiator, the UI stays legible at 60 % of the viewport width, the audience knows the category.
**Implementation skeleton.**
```html
<header class="hero">               <!-- min-height: none; the stage MUST cross the fold -->
  <nav>...</nav>
  <div class="copy"> <p class="eyebrow">..</p> <h1>..</h1> <p class="sub">..</p> <div class="cta">..</div> <p class="micro">..</p> </div>
  <figure class="stage"><img|div ..></figure>
</header>
```
```css
.hero{padding-top:clamp(88px,13svh,150px)}
.copy{max-width:clamp(480px,34vw,700px);margin-inline:auto;text-align:center}
h1{font-size:clamp(2.125rem,4.4vw,4.5rem);line-height:.98;letter-spacing:-.03em;text-wrap:balance} /* Cap's source slope and 34 px floor; ceiling 72 px sits inside the 60-80 px source ceilings (Section 1b); an illustration, tune per font */
.stage{margin:clamp(56px,6svh,96px) auto 0;width:min(100% - 2*var(--gutter),1160px);border-radius:28px 28px 0 0}
.copy{min-height:calc(100svh - var(--peek))} /* --peek: clamp(200px,34svh,420px) keeps the stage visible at any height */
```
**Common failures.** (1) Stage shows only its rim at 900 (004: 120 px; 011: 113 px; 007: 170 px) so the hero reads as text-only; (2) the stage is empty or unrendered at the crop (012 capture, 011 blurred dashboard); (3) UI text under 12 px at stage scale (008 chat UI, 003 tool rows), so the proof is unreadable; (4) a 150 px+ gap between CTA and stage disconnects claim from proof (002, 004, 017); (5) the stage is a flat screenshot with a drop shadow and no crop, bleed or frame story.
**Mobile transformation (GENERAL RECOMMENDATION; no mobile capture in the corpus).** Keep centre alignment (source H1 sizes at 390 px are 34-56 px, Section 1b; the two-line count at that size is not observed), CTA full width, and crop the stage to the one interaction that proves the claim instead of scaling the whole window; stage top at or above 62 % of 844 px. Evidence that production sites re-author the stage per breakpoint: Rayon ships a separate mobile hero video file (forensics, REF-012).
**A1 framed screen** (003, 004, 008, 009, 018): window or laptop on a wallpaper; best crops pass through repeating rows (018 sixth of seven rows, 003 chat list) or a device edge. **A2 device-led** (007, 013, 014, 024): phone 300-340 px wide (about 17 % of vw) with floating satellites; the phone is small on a 1920 canvas, so satellites carry the width; crop through the phone's upper half and fade it into the field (013). **A3 panel/grid/card** (002, 011, 012, 017, 023, 028, 033): stage is an icon grid, dashboard, colour panel, tabbed card, globe or bento; strongest when it changes state (002 verification chip, 017 carousel tabs).

### B. Orbit (2 of 28: 029 static concept; 016 Dockset motion-dependent; hybrid 007)

**Status after review 2 (G3).** REF-016 was read from a still. Source shows Dockset's hero is a pinned scroll stage (`.hero-scroll` 260svh, sticky 100svh `.hero-stage`): the ring of cards is the in-motion phase, the copy fades out when `data-settled=true`, and the real demo replaces the cards. In reduced-motion or short viewports (under 640 px high) the ring does not render at all. So B is **motion-dependent (pattern B / REF-016: valid only with the scroll choreography and a static fallback)**, and the only static instance is the concept REF-029 (WEAK, no responsive proof). Use B only when the scroll stage is in scope for the brief and the motion specialist's rules cover it; otherwise treat the orbit as decoration.

**Definition.** Centred copy at the geometric centre; objects (mini-UI cards, icons, tickets) ring it, no single stage. In the still, everything fits one viewport; in the live site it is the first phase of a longer pinned sequence.
**Geometry (still).** Headline 437-463 px wide (23-39 %), block centre at 0.43-0.45 of vh (016: centre y 468), 9 cards (016) or 3 overlapping cards (029) over x 415-1520; real object area about 14 % of the viewport (016).
**Communicates.** A kit of small pieces (widgets, tickets): delight, "many things in one place". Product demonstrates itself with no device frame.
**Works when** each object is legible at 150-250 px and is a real fragment of the product (016's widgets), the product is modular, the audience is consumer or prosumer, and a stage with a settled end state exists (016: the cards resolve into the real demo).
**Skeleton (static fallback layer only; the scroll choreography is not specified here).**
```css
.hero{min-height:min(100svh,1000px);display:grid;place-items:center;position:relative;overflow:clip}
.orbit>*{position:absolute;rotate:var(--r);translate:var(--x) var(--y)} /* --r -6deg..8deg, 8-10 items */
@media (prefers-reduced-motion:no-preference){.orbit>*{animation:drift 9s ease-in-out infinite}} /* amplitude not source-verified; Dockset's verified hover state is translateY(-6px) rotate(-3deg) scale(1.07) */
```
**Failures.** Cards overlap the headline and break contrast (029 line 3: 1.35:1 worst); cards at 10-25 % opacity are unreadable decoration (007 satellites); fixed offsets collide with the copy under 1280 px; a pinned stage with no skip control and no reduced-motion layout (016 ships both: `.hero-skip`, `display:contents` fallback).
**Mobile.** The ring cannot exist: reduce to 3-4 cards in a horizontal scroll-snap strip or a staggered pile under the CTA, drop rotation beyond 3 deg, keep the centred copy first. Dockset itself shortens the stage to 190svh at 759 px or less and sets the H1 to `clamp(48px,13.5vw,68px)` (source).

### C. Mood field (5 of 28: 010, 019, 027, 031, 032; REF-005 is its type-led cousin)

**Definition.** The image plane (sky, slashes, scene, wallpaper) is the visual; product appears below the fold or as a token card/wallpaper window.
**Geometry.** 010: headline 64 px, 474 px wide (25 %), top y 0.35, CTA at 784-820, first product screenshot 435 px below the fold. 031/032/019: email-field CTA directly under a two-line headline, headline top 0.31-0.42 of the panel.
**Communicates.** Brand feeling first, confidence, "you know what this is". Works for products with a known audience (Raycast) and for experiences (032 train window, 027 wallpaper); the event/place variant with a globe (023) is counted under A3.
**Works when** the audience already knows the category, the image is art-directed and owned (not stock), a copy lane is kept clear.
**Skeleton.**
```css
.hero{position:relative;min-height:min(100svh,980px);display:grid;place-items:center;isolation:isolate}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--field)}      /* image or gradient */
.hero::after{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(60% 45% at 50% 42%,rgb(10 31 77/.4),transparent)} /* copy-lane scrim, see Section 8 */
```
**Failures.** Contrast (Section 8); category-agnostic atmosphere (the same sky wraps payments, an OS and a focus app: A6); "what is it" answered only in an 18 px sub (010: median 8.9:1 but 1.9:1 across the glow); no proof in the first screen.
**Mobile.** Field height capped at 100svh minus the nav, art re-cropped to its centre of interest, headline sized from the source band at 390 px (34-56 px, Section 1b; line count not observed), scrim kept.

### D. Split with hero object (3 of 28: 001, 006, 021; also the shape both baselines chose)

**Definition.** Left text column (28-31 % of vw for the headline) and a right object (phone in hand, 3D scene, photograph) taking 29-45 % of vw, entirely inside the fold.
**Geometry.** 006: copy x 291-955, phone 555 px wide at x 985-1540, headline top 0.36, CTA 70 px tall, laurels below; 001: text column 720 px, headline 103 px over 3 lines, object top 0.26; 021: headline 31 % of the panel, aircraft overlapping the panel edge.
**Communicates.** One precious thing; editorial reading flow; asymmetry is the signature, so it stops looking like a template.
**Works when** copy needs more than two short lines, the object has a direction or a hand (006, 021), the product is a single object, audiences read (B2B, health, travel).
**Skeleton.**
```css
.hero{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);align-items:center;min-height:min(100svh,1000px)}
.hero .object{margin-right:calc(-1*var(--gutter));scale:1.08}  /* bleed or overlap the lane edge: the object is bigger than its cell */
h1{font-size:clamp(2.125rem,5.2vw,6.25rem);max-width:12ch;text-align:left} /* 001/006 sizes are cap-height inferences (103/100 px), no source CSS read */
```
**Failures.** Object smaller than the text block (both baselines: card 565x605 vs text 540x506, same weight); equal-weight columns, no focal point; nothing bleeds or overlaps; copy lane too close to the object (006: 30 px).
**Mobile.** Single column, text first, object second at 85-100 % width and cropped, or the object behind the copy with a scrim; never shrink to a thumbnail.

### E. Type as image (1 of 28: 005; partial 015, 018, 003, 007)

**Definition.** The headline is the dominant visual: 100-190 px, 55-65 % of vw, short (1-3 words), sometimes with inline objects (003 mascot, 007 toggle, 018 sprite, 019 logo).
**Geometry.** 005: 190 px, 1137 px wide (59 %), y 560-899, upper half empty; 015: 131 px single line 1257 px (65 %); 018: 108 px, 725 px with sprite.
**Communicates.** Confidence, voice, "the words are the brand". Works for brand-led, editorial, campaign and agency pages, and for products whose promise is one short phrase.
**Skeleton.**
```css
h1{font-size:clamp(3rem,9.5vw,12rem);line-height:.88;letter-spacing:-.045em;text-transform:lowercase;overflow-wrap:anywhere}
h1 .inline{display:inline-block;height:.82em;vertical-align:-.08em}   /* inline sprite or toggle as a word */
```
**Failures.** Occlusion that kills legibility (005 cloud over "n"); long headlines; a weak face (display type must be a verified, licensed face); the empty half of the screen with no scroll cue (005's 180 px below the headline).
**Mobile.** Size by vw (13-16vw), allow 3 lines, line-height 0.9, break at word boundaries; inline objects shrink with `em`.

### F. Centred hero-object (1 of 28: 015)

**Definition.** One signature 3D/photo object enters from an edge, copy below it, CTA under the copy.
**Geometry.** Keychain 435x400 hanging from y 0, headline top 0.42, 131 px, content ends y 701; 35 % of the fold below the CTA is empty.
**Communicates.** Craft and memory: one object people recall. **Works when** you can own a bespoke object that references the brand. **Failures.** Dead zone under the CTA; the object carries no product proof; a heavy asset. **Mobile.** Object 55-65 % wide, hanging from the top edge, headline below; hide nothing.
```css
.hero .object{position:absolute;top:0;left:50%;translate:-50% -4%;width:clamp(220px,23vw,440px)}
.hero h1{margin-top:clamp(180px,38svh,420px)}   /* object height + 50px; nav sits above the object, object overlaps nav */
```

### Modifiers (apply to any structure)

| Modifier | Corpus evidence | Decision rule |
|---|---|---|
| **Container**: full-bleed vs inset rounded panel | inset 8 of 28 (004 inset 32, 013 inset 8, 017 inset 24, 019, 021, 028, 031, 032); full-bleed 20 | inset when the field is a colour/image slab and the page is neutral; the page colour must stay visible on all four sides |
| **CTA mode** | one CTA 14 (of which input field 4: 011, 019, 031, 032; store badge 1: 013), two CTAs 11 (of which store badges 1: 024; OAuth pair 1: 017), none 3 | input only if the product's first action is typing or an email capture; store badge if the action lives in an app store |
| **Proof slot** | micro-line under the CTA in 9 of 18 live (003, 004, 007, 010, 011, 013, 016, 017, 018); award/rating strip in the slot in 2 (006, 014); live counter in 023 | one line of risk reversal, price, platform or count within 15-45 px of the CTA (A6: 024 15 px, 023 40 px) |
| **In-hero interaction** | 5 of 18 live have a switchable control inside the first viewport (004 mode tabs + "Click me", 011 input, 012 tab switcher, 017 carousel, 018 "a live demo. click around."); 002/022 change state | add only if the stage genuinely changes content; otherwise it is a dead affordance |

### Sticky-stage hero (REF-001 n=1 motion inferred; REF-016 Dockset source-checked)
Hero and first process steps share one pinned scene: left card stack scrolls over a fixed 3D plane (REF-001, inferred). Dockset (REF-016) is the source-checked second instance: a 260svh `.hero-scroll` with a sticky 100svh stage whose copy fades out when the animation settles (OBS-016-HE-1); it ships a skip link and a `display:contents` static layout for reduced motion and short viewports, which is the fallback pattern to copy. Good for agencies/services with a 3-step process; risky for performance and for fold tests (copy at 900 is below the fold). Needs a static fallback and reduced-motion layout.

## 4. Navigation patterns

| Pattern | Live (17) | Concept (10) | Height | Width | Pill vs field |
|---|---:|---:|---|---|---|
| Floating pill / detached cards | 7 (001, 003, 010, 012, 013, 014, 015) | 7 (019, 023, 024, 028, 029, 032, 033) | 52-74 px, median 58; top offset 15-26 | 25-63 % of vw (013 25 %, 003 45 %, 012 47 %, 014 48 %, 010 63 %); 015 split 38 % + 10 % | luminance ratio 1.00-1.26 in 7 of 7 live pills sampled (001 1.09, 003 about 1.1-1.2, 010 1.03, 012 1.05, 013 1.00, 014 1.00, 015 1.26); dark pill 17.6:1 (023), about 7:1 (033) |
| Transparent bar | 8 (002, 006, 007, 008, 009, 011, 016, 018) | 2 (021, 027) | 64-120 px, median about 85 | content width 1060-1340 px in 7 of 8; 009 edge to edge | n/a |
| Full-width bar | 2 (004 76 px, 017 68 px) | 1 (031) | 68-76 | 004 sits above an inset hero card; 017 cream bar above a gradient card | bar is the page colour |
| None | 1 (005) | 0 (REF-026 is a mid-page strip, no nav visible) | - | - | - |

- **CTA shape is not a pill by default.** Source radii: Dockset `.site-button` 11 px, Cluely CTA `rounded-xl` (12 px), Cap nav CTA `rounded-[10px]` (10 px); Table 3 also lists r 14 (003), r 10 (004, 017), r 8 (008). The pill is one option among rounded rectangles; the CTA radius follows the brand radius family (rules NAV-002, HERO-019). Nav container shape (floating pill) is a separate choice (NAV-001).
- **CTA in nav:** a filled pill or lockup at the right end in 14 of 17 live navs (018's is a login pill, so 13 if you count only conversion actions). It repeats the hero's primary action in 11 (003, 004, 006, 007, 010, 011, 012, 013, 015, 016, 017) and is the page's only action where the hero has no body CTA (001, 014). Fill: near-black 9, light 3, blue 1, text lockup 1. Items: 3-5 in 12 of 17 live navs; 7-12 only for multi-surface products (004 12, 010 10, 012 7, 015 7).
- **Pills are grouping shapes, not contrast objects.** All 7 live pills sampled (001, 003, 010, 012, 013, 014, 015) differ from the field by 1.0-1.26:1, and the concept pill of 024 by 1.01 (REF-014: pill #fff on #fff, the edge is one row of #f4f4f4; REF-013: #f4f8ff on #f2f7ff). The contrast is carried by the nested CTA. Only the dark pills of 023 (17.6:1) and 033 (about 7:1) are visible objects.
- **Transparency over atmosphere costs legibility.** Nav link contrast: Artec 3.1:1, Portal 3.3:1 (pale #bcdeff on #4265fd), Cluely 4.4:1; over white or the dark Raycast field the links are not a problem (006: about 15:1). All three transparent navs measured over a sky field (007, 008, 009) fall below 4.5:1 for 15 px links (3.1, 4.4, 3.3).
- **Sticky/hide behaviour is UNKNOWN:** full-page stitches show one header; 016 shows no repeat; do not infer.
- **Material values** for glass nav come from the plugin copy `emil:apple-design` lines 179-197 (`rgba(255,255,255,.6)`, `backdrop-filter: blur(20px) saturate(180%)`, no light-on-light stacking) and must be performance-checked in Safari (`emil:emil-design-eng` line 322); not corpus-verified.
- **Mobile nav:** no corpus evidence. Recommend logo, CTA, menu button (44 px target); CTA stays visible.

## 5. Fold strategy (why cutting the stage works, and when it does not)

**Why it works (reasoning, supported by the counts).**
1. *Continuation without an arrow.* A cut object tells the eye there is more below. Where nothing crosses the fold the corpus leaves dead space (015: 379 px; 010: 126 px; 005: 180 px) and the hero feels closed. (The 45 px arrow on 016 was first read as a continuation cue; source shows it is a skip link out of a pinned scroll stage, so it is not evidence for this point.)
2. *Claim and proof in one glance.* Headline + CTA sit at 0.11-0.45 of the viewport, the stage begins at about 0.54 (median) so the first look contains an assertion and the beginning of evidence. 11 of 18 live pages (61 %) cut a product visual at 1080.
3. *Scale.* A crop through a window or list shows that the product is larger than the frame.
4. *Reading order.* The top-down order headline, CTA, stage requires no decision: the stage is where the eye lands after the CTA, 63-151 px later.
5. *Soft cuts convert better than hard ones (inference, no test data).* 013 fades the phone into the field, 009 hides the corners in painted mist, 011 warps and blurs the frame: the fold reads as a horizon, not a clipped screenshot.
**Where the cut should fall.** Through repeating structure (018 sixth of seven rows; 003 chat list; 002 grid rows) or a device edge, with the stage's first readable element (title, key number, prompt bubble) above the fold. Avoid cutting through the stage's only headline or face.
**When it fails.**
- *Shorter or wider viewports.* A real 1080p monitor has a browser viewport of about 940-970 px (general knowledge, not measured here), and a 1440x900 laptop shows the corpus layout at about 1200 corpus-px. At a literal 900 px the median visible stage drops from 494 to 314 px and three pages (004, 011, 007) show a rim only. Rule of thumb in the rules: guarantee a `--peek` of 30-45 % of the viewport height.
- *The stage is empty at the crop* (012 vermilion panel in the capture; 011 blurred dashboard).
- *No scroll affordance when it fits entirely* (017 on tall viewports; 015, 010, 005 leave dead space): the hero becomes a closed rectangle.
- *The CTA is pushed below the fold* by long copy or three-line headlines (001 at 900 loses its only paragraph).
- *Mobile:* a stage below the CTA is below 844 px unless the copy is trimmed; re-crop, do not scale.
- *Ultra-wide or portrait:* stage fully visible or fully hidden. Clamp the hero height (`min(100svh, 1080px)`), not the content.

## 6. Corpus bias: why 24 of 28 independent heroes are centred

`python tools/refq.py tags` reports alignment over all 33 images: center 29, left 4; that count includes duplicates (REF-022 = 002, 020/030 = 019, 025 = 024) and REF-026 (no hero). Over the 28 independent heroes: 24 centred (86 %); the four non-centred are 001, 005, 006, 021 (and each puts an object or type across more than half the width).
**What the bias reflects.**
- **Genre.** All 28 are software, app or event pages whose proof is a landscape screen: ai-saas 8, fintech 5, productivity 4, dev-tool 3, travel 3, health 2, creative 2 (identity tags). A wide screenshot or card wants the centre axis; a headline of 3-7 words wraps cleanly into two balanced centred lines. No e-commerce, publisher, local-service, nonprofit or enterprise-suite page is in the set.
- **Era and curation.** The set is a 2024-2026 "premium AI-SaaS / app launch" gallery: 9 of 28 are Dribbble/X concepts (idealised, no responsive proof) and a tenth (023) is a single-viewport capture, half the field choices are atmospheric (14 of 28), 7 of 10 concepts use a floating pill nav. The centred stack + glow + cropped product is the dominant template of that moment, inherited from the Apple/Linear/Stripe lineage; it is a style cluster, not a law (A6 trend list).
- **Practical bias.** Centred stacks map to mobile with no rework, are the safest for A/B testing, and hide weak art direction behind symmetry.
**Evidence that the default is not enough:** both unguided baselines chose left-aligned splits (OBS-BM-A-HE-1, OBS-BM-C-HE-1) and were competent but forgettable; the corpus's four non-centred heroes are not weaker, they are among the most distinctive (006's hand and phone, 021's aircraft breaking the panel, 005's 190 px type, 001's pinned stage). Alignment is not what separates generic from memorable (Section 7); the structure must follow content.
**When to choose which.** The "Basis" column separates what a corpus instance supports from what is reasoning only (review 2, G8). Rows marked GENERAL RECOMMENDATION have no corpus hero that makes that choice for that reason; they are design reasoning and are not evidence-backed.
| Condition | Choose | Basis |
|---|---|---|
| Headline up to about 7 words, a wide product UI is the proof | A stack-over-stage, centred | corpus: 12 live stack-over-stage pages (curated sample) |
| Headline or sub needs more than 2 short lines, bullets or a definition | D split, left-aligned (centred multi-line copy reads poorly beyond 3 lines) | corpus: 001 (3-line H1), 006, 021 are left-aligned; reading-measure reasoning is general |
| One owned object, hand-held device or photograph with direction | D or F; let the object cross the lane edge | corpus: 006, 021 (D), 015 (F) |
| Brand voice is the product (campaign, agency, editorial, event) | E type-as-image, or left-aligned editorial type with a large image | corpus: 005 only (n=1) |
| Audience reads before it acts (finance, developer, health, enterprise) | D left-aligned with a proof column or table next to the CTA | GENERAL RECOMMENDATION: no corpus hero of a finance, enterprise or health product uses D with a proof column; fintech (5) and health (2) heroes in the set are mostly centred stacks |
| The product is a kit of small pieces | B orbit, only with the pinned-stage choreography (Section 3 B) | corpus: 016 (motion-dependent), 029 (concept) |
| Known audience, strong brand feeling | C mood field, with a copy lane scrim | corpus: 010 and concepts |
| Many copy languages, long German-style words | left-aligned; centred lines break badly | GENERAL RECOMMENDATION: no corpus page is multilingual or has long-word copy |
The skill must decide structure from the brief (audience, copy length, available visual asset), state the choice and the one structural alternative rejected, and must not centre by default. Equally it must not left-align by default: the table is a decision aid, not a ranking, and the corpus (24 of 28 centred) cannot say which is better for a given audience.

## 7. Memorable versus generic: why the baselines are competent but forgettable

Baseline A (Alder, premium AI SaaS) and baseline C (Fernly, playful consumer) at 1440x900. Both are clean, correct, readable, brief-specific copy. The corpus contrast shows concretely what they lack:
1. **No owned picture.** Every visual is a rebuilt UI in a rounded card (A: briefing card; C: a flat SVG plant in a CSS phone). Memorable corpus heroes own one picture that is not interface: Cap's painterly Golden Gate wallpaper, Butter's keychain, Portal's painted hill with the orange robot, Bevel's iridescent streak, dusk bot's pixel sky and inline sprite, Dockset's rotated widgets. REF-009's brief is a freelance toolbox and its hero is a painting; the product is the tablet in it. RED note R10 agrees: "no art-direction moment".
2. **No break of the frame.** Nothing overlaps, bleeds or is cropped in either baseline: card, phone and logos all sit inside the 1160 px container and inside the fold (nothing crosses y 900). Corpus heroes cut the stage (11 of 18), overlap the nav (015), cross a panel edge (021) or cover a letter (005). A hero that fits entirely is a closed rectangle.
3. **One weight everywhere.** In A the headline block, the 565x605 card and the two 49 px buttons carry similar visual weight, so there is no single focal point; the corpus heroes have one dominant mass (A6/A4 candidate principle: "one dominant non-text visual").
4. **The default template skeleton.** Eyebrow, headline, paragraph, two buttons, micro-line, logo strip: A's connector strip in serif words is the weakest proof device available (R9). Corpus proof is specific and near the CTA (013 "4.8 / 64.7k ratings", 023 live vote counter 40 px under the button), or absent on purpose.
5. **No signature move in the type.** Same serif display for opposite briefs (R1, same field colour R2). Corpus headlines carry one move each: mascot inside the headline (003), serif italic second line (004), toggle as a word (007), two-tone claim/payoff (011), 190 px type (005).
6. **Decoration without meaning.** C's lilac and peach discs (R7) change nothing; corpus fields carry a metaphor (Portal's dusk, Windows XP's bliss hill, Railroad's train window).
7. **The fold promises nothing.** Both baselines end with air at 830-890 px: no stage peeking, no strip, no arrow.
What the baselines do well and the skill must keep: specific copy from facts, a working demo (A's cited-number card), honest "sample data" labels, 4.5:1 text.
**Limit of this argument (review 2, G9).** The comparison is between n=2 unguided baselines and hand-picked best heroes of a gallery with no generic or failed hero in it (survivorship; Section 0). It shows what the baselines lack relative to the best of the corpus; it does not show that the listed traits cause memorability, and the corpus cannot show the traits are absent from forgettable shipped heroes. Treat items 1-7 as hypotheses the skill applies, not findings.
**Memorability test for the rules** (machine-checkable parts first; reviewer judgement last and labelled). (a) Exactly one dominant mass: among the hero's direct visual blocks the largest bounding box is at least 1.5x the second largest (DOM `getBoundingClientRect`, no tolerance issue, unlike the +-15 % image estimate used for the corpus). (b) At least one element's box crosses the fold line, the container edge or the copy-lane edge (DOM rects against `innerHeight`, container and lane boxes). (c) One owned non-UI asset: an entry in the asset manifest with a file, a source and a licence, whose element is not a rebuilt UI card. (d) Reviewer judgement only, not machine-checkable: the description cannot be swapped between two briefs.

## 8. Contrast: keeping atmospheric heroes legible

Measured (white text assumed, medians; Section 2): 019 1.75, 033 2.43, 008 H1 2.5-3.05 and sub 2.1, 027 2.97, 028 3.33, 031 3.75, 009 3.95, 007 4.3 (sub 3.4, nav 3.1), 029 line 3 3.2 (worst 1.35), 017 5.5; dark-ink heroes 12.9-18.9:1 (A6). **Of the 11 light-text heroes measured (006, 007, 008, 009, 017, 019, 027, 028, 029, 031, 033), 9 fall below 4.5:1 at the median (all except 006 and 017) and 4 fall below the 3:1 large-text floor (019, 027, 033, and 008 line 2). The sub-headline is lower than its own headline in every pair measured** (008 2.1 vs 3.05, 033 2.1 vs 2.43, 028 2.8 vs 3.33, 007 3.4 vs 4.3, 009 3.6 vs 3.95, 017 5.3 vs 5.5) because it is smaller (4.5:1 applies below 24 px, or 18.66 px bold) and sits lower, where the sky lightens.
**Arithmetic.** For white text, contrast = 1.05 / (L_bg + 0.05); 4.5:1 needs background relative luminance L <= 0.183 (equal to #767676 grey), 3:1 needs L <= 0.30. For hue 205-225 blues at saturation 0.8: 4.5:1 needs HSL lightness <= about 0.52 at hue 215 (#2173e6 passes at 4.51; #5896ec is 3.0; the sampled #5aaaed is 2.5 and #b4d7f5 is 1.5).
**Three fixes, in order of preference.**
1. **Dark ink on pale atmosphere** (021, 022, 023, 024: 12.9-18.9:1). Ink #0b1b33 on #b4d7f5 = 11.5:1, on #5aaaed 6.9:1. Lets the sky stay light.
2. **Deepen the copy lane.** Grade the sky so the zone behind headline, sub, CTA and nav is at or below L 0.18, then lighten toward the edges and the bottom ("edge-loaded atmosphere, clear text lane": A6).
3. **Scrim.** A soft radial of navy under the copy: navy #0a1f4d at 40 % takes #5aaaed from 2.5:1 to 5.0:1 and #82a9fe from 2.3:1 to 4.7:1; #b4d7f5 needs 50 % to reach only 4.3, so use ink instead. Text shadow does not count for WCAG; use it only as a supplement on photographic fields.
**Never** let objects, clouds or cards overlap a text line (029 line 3, 005 "n"); verify per line (contrast degrades down a block) and verify the sub, the nav links and the micro-line, not only the H1. Check with the capture tool's screenshot and a sampled worst-5 % patch, not the average. **Method note (review 2, G11).** The medians above and the worst-5 % validation in HERO-012 are different statistics of the same pixels (008: line 1 median 3.05 vs worst 2.7; 029: line 3 median 3.2 vs worst 1.35). Counts "below 4.5:1 at the median" are therefore a lower bound on failures under the worst-5 % rule; the rules use worst-5 % only.

## 9. Principles, labelled

| Label | Principle | Evidence |
|---|---|---|
| Universal | One dominant focal mass; the headline is the largest text; CTA contrast higher than any neighbour | A4 principle 2, A2 principle 6; OBS-BM-A-HE-1 |
| Universal | Copy lane contrast 4.5:1 on the real pixels (sub, nav, micro-line included) | Section 8 |
| Universal (one dominant primary: general UX) | One dominant primary action, any secondary visibly lighter | general; Table 3 |
| Strong default (curated sample, SHOULD) | At most 2 body CTAs (0 of 28 have 3+: survivorship-limited); nav CTA mirrors the primary (11 of 17 navs) | Table 3 |
| Strong default | Two-line headline (21 of 28), size by source clamp (60-80 px ceiling at 1920, 34-56 px at 390), line height 0.9-1.05, tracking negative | Table 1, Section 1b; A5 principle 4 |
| Strong default | Peek the stage at the fold (30-45 % of vh) when the product has a legible UI | Section 5 |
| Strong default | One-line qualifier under the CTA (9 of 18 live) | Modifiers |
| Archetype | Centred stack for wide-UI SaaS; split for object/photo/reading-heavy; type-as-image for brand-led | Section 6 |
| Archetype | Input CTA when the first action is typing | 011, 031, 032, 019 |
| Reference-specific | Inline mascot/toggle/sprite in the headline (003, 007, 018, 019); keychain (015); Windows XP wallpaper (027) | records |
| Trend | Sky + glass cards + floating pill nav; 14 of 28 atmosphere-first; invented round-number data | A6 section 4 |
| Reference-specific, motion-dependent | Orbit ring of cards around the copy (016 is a pinned scroll stage; 029 a static concept) | Section 3 B, OBS-016-HE-1 |

## 10. Open questions (and what would settle them)

1. Does the nav pill help or hurt conversion versus a bar? Needs an A/B or session data; the corpus only shows prevalence (7 of 17).
2. Is the corpus "cut at the fold" a fold-test result or a screenshot-friendly habit? Capture the same live sites at 1440x900 and 1366x768 (tools/capture.py) and compare stage visibility.
3. What do these heroes do at 390 px? No mobile evidence exists; capture the 14 live sites at mobile with `tools/capture.py --viewports mobile` and extend Section 3.
4. Sticky/hide nav behaviour and scroll-linked hero motion are UNKNOWN from stills; verify from the live pages (REF-001's pinned stage especially).
5. REF-012's stage content and REF-011's real dashboard are unseen (capture voids); re-capture.
6. REF-001 dashline identity is unresolved (forensics), so its pinned-stage behaviour could not be checked at source.
7. Baseline mobile folds (780x1688) were not examined for this study.
8. Survivorship: would the same measurements on a sample that includes weak or generic shipped heroes (for example a random draw of 30 SaaS homepages) show the same 0-of-28-with-3+-buttons and 86 % centred counts? Needs a non-curated sample; until then count-based rules stay SHOULD.
9. Dockset hero motion: only CSS and markup were read; the scroll script (what sets `data-settled`) and the exact card trajectories were not.
10. Tripsy, Artec, Raycast nav and CTA dimensions were not re-read at source (Tripsy CSS was not in the fetched set).

## Corrections log (research-review-2)

Reviewer: `research/reviews/research-review-2.md`. Source data re-read: live HTML/CSS of WorkOS, Cap, Cluely, Dockset, Raycast (scratchpad `motion/h`). Tripsy and Artec hero CSS were not used. Rule IDs unchanged; HERO-019 added (split from HERO-008).

| Finding | Status | What changed |
|---|---|---|
| G1 vw scaling | fixed | Retracted in Section 1 ("Fluid type check: RETRACTED"), OBS-022-HE-1 and HERO-004. Source: WorkOS `max(36px,65.28*--design-px)` with `--design-px:min(1px,100vw/1333,max(100svh/1024,.85px))` (height-driven; 63.1 px predicted at 1853x990 vs observed ratio 0.957, predicted 0.967); Cap `clamp(34px,4.4vw,60px)` stops at 1364 px; Cluely fixed 56/80 px; Dockset `clamp(54px,6.3vw,80px)`. New Section 1b; Table 1 shows source sizes. HERO-004 now keeps a clamp only as a recommendation. |
| G3 Dockset | fixed | Source shows `.hero-scroll` 260svh, sticky 100svh stage, copy `opacity:0` at `data-settled=true`, `a.hero-skip` skip link, `display:contents` fallback. B / REF-016 marked motion-dependent (Table 1, Table 4, Section 3 B, OBS-016-HE-1, sticky-stage section); arrow causation dropped in Section 5, HERO-007; B count note. Counter-evidence to the earlier reading is cited in OBS-016-HE-1. |
| G5 Raycast h1 | fixed (engineering) | Mock rule is A11Y-008 (engineering-rules.md); hero rules point to it only via HERO-016 context. |
| G6 clamps | partial | Own clamps now use source mobile sizes: Cluely 56, Dockset 40-68 (53 at 390), WorkOS `clamp(28px,9.2vw,44px)`, Cap `clamp(34px,4.4vw,60px)`; "34-44 px" removed (HERO-018, Section 3 A and C mobile lines). Cross-domain reconciliation with TYPO-003 left to the integrator; the H1 desktop figure here is the 60-80 px source band and illustration `clamp(2.125rem,4.4vw,4.5rem)`. |
| G7 counts | fixed | Hero counts were already over 28 independent designs (verified: A 16, B 2, C 5, D 3, E 1, F 1 = 28; field counts 11+13+2+1+1 = 28). Fixed Section 6 header and refq note (29 of 33 includes duplicates 022, 020, 030, 025 and REF-026; independent 24 of 28), listed duplicates in Section 3. Concept medians recomputed without 022: size 4.95 %, width 41.5 % (unchanged). |
| G8 opinion rows, HERO-008 | fixed | Decision table has a Basis column; finance/enterprise/health and long-word rows labelled GENERAL RECOMMENDATION. HERO-008 split: HERO-008 (one dominant primary, MUST, GENERAL RECOMMENDATION) and HERO-019 (heights, fills, count ceiling, SHOULD, curated sample); nav mirroring left to NAV-002 (SHOULD). |
| G9 survivorship, machine checks | fixed | Section 0 states no generic heroes and n=2 baselines; Section 7 "Limit of this argument"; open question 8. HERO-003, 004, 005, 008, 010, 011, 012, 018, 019 validations now name DOM measurements or `report.json` fields; reviewer-judgement tests are labelled as such. HERO-010 confidence lowered to WEAK INFERENCE. Proposed capture.py fields are in engineering.md Section 5 (not implemented). |
| G4 H1 contrast threshold | partial | HERO-012 now one gate: 3:1 worst-5 % for H1 and text of 24 px or more, 4.5:1 for all else (matches COLOR-006, A11Y-002). TYPO-017 (4.5 with 3.0 floor; "Cluely passes") is outside my files and still disagrees: Cluely H1 fails 3:1 at worst-5 % (2.7 and 2.3). |
| G11 contrast methods | partial | Median versus worst-5 % stated in Section 8 and HERO-012 (medians are a lower bound on failures); no cross-file reconciliation. |
| G13 budgets | n/a here | Engineering file only. |
| Adaptability risks | fixed | HERO-004 scoped to A centred stacks; HERO-005 split into universal CTA-visible gate plus A-only warning bands; HERO-006 scoped to A with a stage that carries proof and told not to be forced on other archetypes; NAV-002 scope context, shape and colour follow the brand (Cap 10 px, Dockset 11 px, Cluely 12 px rounded rectangles; pill is one option); NAV-003 bands apply only when NAV-001 picks a pill. COMP-005 and COLOR-003 are outside my files. |
| Coverage | fixed / noted | Focus-ring (HERO-019 and engineering Section 4.9), forced colours (NAV-006, A11Y-005), mobile no-evidence statements (Section 0, HERO-018). |
| ID rename | done | `OBS-xxx-Sn` to `OBS-xxx-HE-n` in hero.md and hero-rules.md (also `OBS-BM-A-S1` to `OBS-BM-A-HE-1`). Other specialist files that cite hero IDs (typography, layout, color-surfaces, assets cite `OBS-0xx-S1` forms) still use the old form and are ambiguous with their own IDs. |
