# Visual archetypes: choose a direction by elimination
> **Read when:** Stage 2 of a BUILD or REFINE, before any layout: shortlist three archetypes, pick one, name what you change. **Rules:** BRAND-005 (choice and departures), BRAND-006 (signature), BRAND-001 (existing identity outranks all of this), ART-001, ART-002, ANTI-001, HERO-001, TYPO-001, COLOR-003. **Evidence:** references-db/research/archetypes.md (full evidence lists per archetype), synthesis.md section b, evidence-index.md.

## Core idea
- An archetype is a direction (field, type voice, imagery medium, rhythm), not a template. Distinct pages differ on direction and one owned picture or type move, not on effects.
- 7 archetypes are measured in the corpus; 6 (8-13) are GENERAL RECOMMENDATION so that a jeweller, bank, children's brand, restaurant or API is not forced into the corpus taste. 13 and the photo-free form of 8 exist for briefs with no photography and no image generator.
- **Corpus bias.** 28 independent designs (18 live full pages, 1 live viewport, 9 concepts): curated, survivorship-biased premium software/app pages from 2024-26. 2 dark-dominant pages, 0 mobile captures, 0 non-software products, 0 generic pages. Membership is a clustering judgement made for the research (the records' `aesthetic.primary` tags are looser). A frequent look is not a fit: choosing the centred stack, the blue sky or the pill nav needs a product reason, not a corpus reason.
- Labels: VERIFIED (pixels or source CSS) / STRONG or WEAK INFERENCE / UNKNOWN / GENERAL RECOMMENDATION. Source CSS beats stills: weights and sizes are source values only where marked.
- Rule IDs are the final IDs of rule-integration.md.

## Decisions

### Selection procedure
Run top to bottom; stop when one or two archetypes remain; then run the differentiation check. Existing strong identity (BRAND-001) first: in REFINE mode the identity constrains the shortlist.

| Step | Question | Effect |
|---|---|---|
| 1 | Is there a legible product surface? | Real UI buildable with specific data: keep 1, 2, 4, 6. A real object or device: 6, 4. Only a place or mood: 3, 11, 8 when real photography exists; 13 or photo-free 8 when it does not. Copy is the product (essay, manifesto, menu, specimen): 9, 13, photo-free 8. REF-005, the essay microsite, is a member of 7 only through its pixel and sky world; an essay case with no world to build maps to 13 (or 9 if the type is a grid) |
| 2 | What can be produced or licensed? (environment, not taste) | No image generator, photographer or Blender: eliminate 3, 11, render-led 6 and photographic 8 unless the user supplies assets; say so (ART-007). Do not leave a gap: go to what code can make: 13 (printed ephemera), photo-free 8, 9, 12, HTML-UI 1 or 4, pixel or vector 7. Blender: 6 opens. User-supplied licensed image: 3, 11 and photographic 8 open |
| 3 | How does the audience decide? | Reads and compares (finance, infrastructure, enterprise, health): 1, 4 (developer), 9, 12; avoid 2, 7, 10 as primary. Decides on feeling (consumer, creator, travel, kids): 2, 3, 6, 7, 10. Decides on taste or provenance (craft, literary, food, hospitality): 8, 13, and 3 or 11 with real photos. Decides on peer proof: add the proof device before the look |
| 4 | Price and risk | High ticket or high trust (money, health, data): 1, 8, 9, 11, 12 and a calm contrast posture. Low or free: 2, 6, 7, 10 take more risk. App-store ask: device-led 6 plus an award strip (006, 013, 014) |
| 5 | Three brand adjectives | precise/calm: 1, 9 · luminous/aspirational: 2 · crafted/warm: 3, 5, 8, 13 · fast/technical: 4, 12 · witty/friendly: 7, 10 · distinctive/object-led: 6. If they split, keep the adjective the brand would least like to lose |
| 6 | Field and mode | Write a one-sentence use scene; "by category" is not a reason. Daytime, reading, broad: light. Evening, developer, media, spectacle: dark (4), tiers planned first (COLOR-008, COLOR-012) |
| 7 | Differentiation | Would three competitors plausibly look like this? Sky and glass (15 of 28 tagged) and Quiet Product Stage are the crowded corners. Keep the archetype only if you apply its "not a template" moves and own one signature — a picture, a type move, or a product-native mechanism (e.g. every number carries its citation) — that a competitor could not use unchanged (ART-002). Test against the default signature (`knowledge/anti-patterns.md`): if the draft matches it and the brief did not ask, restart at step 1 |
| 8 | Cross-archetype gates | Contrast plan at the worst decile (A11Y-002), a still state for every reveal (MOTION-001), a mobile plan (re-author, do not scale; TYPO-018), a reason for any sky, glass or pill nav (ART-004, SURF-005, NAV-001) |

**Output line (write it in DESIGN-DIRECTION.md):**
`archetype: <name> | rejected: <name> because <reason> | signature (picture, type move or product-native mechanism): <what> | field: <colour and reason> | type: <system> | proof: <devices and where> | assets: <real, built, substituted, missing>`
BRAND-005 also needs the second rejected archetype and at least two departures from the chosen archetype's defaults.

## How it changes by archetype

### Part 1: archetypes present in the corpus

#### 1. Quiet Product Stage
Neutral light field, ink type; the product UI is the proof and the picture.
- **Members (4):** REF-002 (= 022) WorkOS Atlas, 011 Appdeck, 014 Tripsy, 024 CentryAI concept. Partial: 023, 016, 018. Grade STRONG (live n=3).
- **Signature.** Field L .97-.995, C < .01; chroma 3-9 % of the page [VERIFIED]; one accent or none, action colour black. One grotesque; H1 54-65 px at weight 500-600, leading 1.0, tracking up to -0.05 em [source]; H1:H2 1.26 in both source pages. Grey cards L .95 on .99, radius 22-34, hairline, shadow selective or none. HTML-built UI with specific data. Centred 2-line stack, stage starts 0.46-0.73 of vh and the fold cuts it. One 1000-1216 column, gaps 115-200 px at 1920; ends on a dark or tinted band.
- **Fits.** Products whose screen is the differentiator; buyers who evaluate (B2B, dev, finance); mid to high price; serious tone.
- **Misleads.** No legible UI; the category already looks like this (the most generic cluster: same stack, grey cards, black pill); UI that needs invented data to look full.
- **Not a template.** One non-UI move (002's single dark trust band; 014's black end band; a product event frozen mid-state). Stage the UI on a plane, with rotation or overlap; never bare. Two-tone type only if the quiet line passes A11Y-002. One section breaks the card anatomy (COMP-003).
- **Starter tokens.** field `oklch(.98 .005 hue)`; ink `#0b0b0f`-`#111`; sub at least 4.5:1; radius card 24-32, control 8-12; H1 `clamp(34px, 4.4vw, 64px)` weight 500, leading 1.0, tracking -0.03 em (TYPO-018); section token 96-128 px (SPACE-001).
- **Risks.** Grey sub-copy under 4.5:1 (022 #727272 at 4.25); tiny UI text (011); flat H1:H2; one anatomy nine times (014).

#### 2. Sky and Glass Atmosphere
A graded blue (or blue-violet) field is the hero; white glass cards and pills float on it; the page releases to white below.
- **Members (8):** REF-007 Artec, 008 Cluely, 017 Calendly, concepts 019 (= 020, 030), 028, 029, 031, 033. Overlap: 013, 004, 009. Grade STRONG (5 of 8 are concepts).
- **Signature.** Hero 45-94 % chromatic, page 16-38 % [VERIFIED]. The durable part is the ramp, not the hue: deep and saturated at the zenith, pale toward the horizon, hue drifting 10-20 degrees toward cyan (6 of 10 ramps). Light to regular grotesque (300-600; Cluely EB Garamond H1 at 500, 80 px fixed [source]); leading 0.9-1.05 reads expensive, 1.25-1.4 reads template [STRONG]. One hue in tones, white as the accent. Glass = white alpha .14-.30 plus a 1 px rim; real backdrop blur over carried content in only 5 of 28; shadows layered and tinted (Cluely 6 layers). Climax then release, closing block echoes the hero. Word-rise on the H1, 8-20 px reveals.
- **Fits.** Aspirational consumer or prosumer apps, creator and productivity tools, products with an air, flow, travel or focus metaphor; light tone; mid to low price.
- **Misleads.** The crowded corner (019 and 031 share a headline). Without a reason (payments, compliance, B2B infrastructure) it is wallpaper. White type on pale sky fails: 9 of 11 light-text heroes under 4.5:1 at the median, 4 under 3:1.
- **Not a template.** Gate it with a reason (ART-004). Value zones: white type only where the lightest decile behind it is darker than OKLCH L .57 (3:1 up to about .67), else dark ink (12.9-18.9:1 in 021, 022, 023, 024, 032). Texture at the edges, copy lane clear (HERO-012). Real product states instead of "$3,050.00" and "10X" (COPY-007). One owned asset, not mirrored cloud banks.
- **Starter tokens.** zenith `oklch(.45-.58 .17-.22 255)`, horizon `oklch(.88-.95 .03-.06 235)`; copy-lane zone L at most .52 for white type, or ink `#0b1b33`; glass `rgb(255 255 255 / .14-.30)` + 1 px `rgb(255 255 255 / .5)` rim + opaque fallback (SURF-004, blur at most 20 px); pill nav 52-74 px, separated from the field by an edge (pill/field luminance only 1.00-1.26); H1 weight 400-500, 56-80 px, leading .96-1.05.
- **Risks.** Contrast on sky; faint grid or beam overlays under 10 % with no job (ILLUS-002); generated cloud art (mirror symmetry r 0.93 in 029); `backdrop-filter` with no fallback (3 of 14 sites ship reduced-transparency).

#### 3. Scene as Place
The image plane (painting, photograph, wallpaper, window) is the story; the UI sits in it or is replaced by it.
- **Members (5):** REF-004 Cap, 009 Portal, concepts 021 SkyWings, 027 Windows XP, 032 Railroad.ai. Overlap: 023. Grade WEAK (3 of 5 concepts).
- **Signature.** The picture supplies the palette; UI stays white or ink. 004's shell is neutral (#f2f6fa, 4 % chroma) with the scene inside the product window; 027 80 % blue pixels; 032 desaturated. Sans plus serif voice (Cap sans line 1, serif italic line 2, H1 `clamp(34px,4.4vw,60px)` weight 400 [source]; Portal 52 px serif, 600 px column). Framed or inset panel; art-directed raster with a safe text zone. Centred stack over a scene, or a split where the object breaks the panel edge (021).
- **Fits.** Mood, craft or indie brands, travel and lifestyle apps, place metaphors; only with a real licensed or commissioned image.
- **Misleads.** A code-only build cannot make the picture; without it this collapses into archetype 2's wallpaper. 027 and 032 are single images; generic copy undermines them.
- **Not a template.** Pick an image whose reason matches the promise (focus = train window, bliss = the OS wallpaper, freelance toolbox = a hill at dusk); crop for the copy lane and mobile (IMG-006); hold one treatment across assets (ART-003).
- **Starter tokens.** text-lane scrim `rgb(10 31 77 / .40)` lifts #5aaaed from 2.5 to 5.0:1 [computed]; serve WebP/AVIF, hero at most 200 KB at largest rendered size (PERF-002); container 600-1120.
- **Risks.** No image generator available; licence; heavy LCP; subject colliding with the headline; thin white headline at 2.45:1 (027).

#### 4. Night Stage
Dark field; colour only as light inside imagery and brand-faced cards.
- **Members (2 dark-dominant of 28):** REF-010 Raycast, 006 GO Club. Dark chapters inside light pages: 002, 013, 015, 014, 005. Grade WEAK (n=2).
- **Signature.** Page `oklch(.139 .005 263)` (010) or L .16 (006) [VERIFIED]; chroma 4-40 %, in red slashes, linework, tinted cards, lit device renders. 010 Inter 600, 64 px, leading 1.0, -0.02 em [source]; white lead sentence plus grey follow-up as the heading unit. Raise by lightness (nav L .160, cards .16-.17, sidebar about .21, 1 px edge `#29272a`) plus top inner highlight `inset 0 1px rgb(255 255 255 / .10)`. 006 stacks about 17 hero elements (overload).
- **Fits.** Developer, power-user, entertainment-adjacent products; evening use; brands selling speed, precision or spectacle.
- **Misleads.** Dark is not credibility on its own (2 of 28 is a gallery fact). Raycast's card shadows (alpha .4-.5) are inert on near-black: not a depth recipe (SURF-006).
- **Not a template.** A second register (010's blueprint grid and mono for developers), one imagery system, a text tier plan: `#fff` / `#9a9a9c` (7.09:1) / `#6c6d6f` (3.85:1, large text only).
- **Starter tokens.** page `oklch(.14 .005 hue)`; surface steps +.02-.04 L (or +.07-.11 for a dark tier); hairline `rgb(255 255 255 / .06-.13)`; chroma only in images; decide the light-scheme fallback (COLOR-012).
- **Risks.** Grey follow-up at 20 px/500 fails 4.5:1 (010 at 3.85); dark button and body contrast never measured; forced colours (COLOR-013); least implementation evidence.

#### 5. Flat Slab and Paper
Closed palette of flat saturated fields on cream or grid paper; photography and real work carry content.
- **Members (2):** REF-012 Rayon, 023 ContextCon. Secondary: 001. Grade WEAK (n=2).
- **Signature.** Cream L .97 C .007 H 97 in hero and toolbox zones only; chroma 24 % (012) with 4 hue slabs each carrying one meaning; slab radius 28-40; heavy neo-grotesque about 88 px [stills, WEAK]; page-as-canvas: 25 px grid paper with 12 px corner handles; 1376 container with an 852 inner grid; irregular gaps 30-443.
- **Fits.** Craft, design, architecture and studio tools; visually literate users; media-rich portfolios.
- **Misleads.** Needs real photography and project work (012's hero panel was empty in the capture); 13 CTA labels with "Learn more" six times; a plain black footer is the weakest ending.
- **Not a template.** Echo the action colour in the hero visual; assign each slab colour one meaning at constant lightness and chroma (COLOR-011).
- **Starter tokens.** cream `#f6f5f0`, ink `#111`, action `#fc3e0c` [computed: white on it 3.60:1, so large or bold text only; `#111` on it 5.25:1; 3.30:1 as text on cream]; radii 12 / 28 / 40; grid 25 px at about 4 % ink.
- **Risks.** Nav pill 1.06:1 against the page; hero depending on video; four hues drifting into confetti.

#### 6. Object Stage on Neutral
A grey or white shell where one rendered object, device, glass form or orbit of widgets is the only loud thing.
- **Members (4):** REF-015 Butter, 001 dashline, 013 Bevel, 016 Dockset. Grade STRONG (live n=4).
- **Signature.** Chroma 1-14 %, all from assets [VERIFIED]; headline 80-131 px, weight 400-500 (015 131 px; 016 Newsreader 80 px [source]); hero object crossing the nav or the fold (015 overlaps the nav pill); dark stage panels on a light page (015); gutters 7-25 px; containers 1080 (016) to 1906 (001). 013 flips a 25 % dark chapter; 015 closes on a wordmark with no CTA.
- **Fits.** Tools sold on one memorable idea or object, creative tools, device-led apps, narrow feature sets.
- **Misleads.** Needs a real owned render (Blender or commissioned); 015 has 17,000 px with no CTA after the hero; 001 has no hero CTA; wide edge-to-edge layouts are an art decision, not a default.
- **Not a template.** One medium and one light across assets (015: chrome speculars, one soft top light; 016: the product's own widgets rotated 3-12 degrees). Break the frame once (COMP-004).
- **Starter tokens.** field `#f9f9f9`-`#fefefe`; dark stage `#0a0a0a`-`#111`; selective depth; H1 15-25 characters per line or one 1250 px line; object crosses fold or nav by 40-100 px.
- **Risks.** A hero entirely above the fold reads closed (both baselines); a dark ellipse under a phone on a flat page reads as an accident (013, SHADOW-001); the motion-dependent orbit (016) needs a stacked reduced-motion layout and skip link (MOTION-001, MOTION-012).

#### 7. Playful World
A named world with its own medium: pixel, mascot, cloud 3D, rounded type, lowercase voice.
- **Members (3):** REF-018 dusk bot, 003 Vovy, 005 "conversation design". Grade WEAK to STRONG (n=3).
- **Signature.** Chroma 18 % (003, 018) to 89 % (005); rounded or heavy sans; H1 100-190 px, lowercase or sentence case, weight 500-800 [WEAK except 018]; full-bleed pixel scenes 227-432 px tall about every 1500 px (018) with constant gaps (CV 0.11) that still read varied; rotated tape as the only diagonal; sign-off inside the world (moon, sailboat band).
- **Fits.** Consumer apps, indie tools, mascot products, free or low-price offers, communities.
- **Misleads.** The baseline's playful brief (BM-C) went to cream paper, flat SVG plant and pastel discs: playful is a world with rules, not decoration (ILLUS-002). The voice must carry.
- **Not a template.** Build the world from a grid and a palette (ILLUS-003): pixel scenes, a sprite cast as bullets, avatars, inline headline glyphs (TYPO-024). Keep a calm base so one grid break reads as an event.
- **Starter tokens.** container 1152-1160; radius 20-30; 16-bit palette; H1 lowercase 100-108 px weight 500 (018); H2 56 px; chips and bullets from one sprite sheet.
- **Risks.** 005: no nav, no CTA, 38 % blank; its "1.41:1" copy is a pre-reveal state, not a contrast (MOTION-001 gives the still-state fix); 003's below-hero fallback font (cause UNKNOWN); copy walls repeating the visuals.

### Part 2: archetypes absent from the corpus (GENERAL RECOMMENDATION)
Design reasoning, not measurement; verify each against the build's own contrast and QA gates. Claims about specific faces are general knowledge, unchecked.

#### 8. Editorial Luxury
- **Signature.** Warm or cool neutral field, deep ink, one restrained metal or jewel accent; high-contrast text serif or refined grotesque at 56-96 px, leading 1.05-1.15, quiet sans for UI; large photographic plates with deliberate crops; asymmetric 12-column layout, wide margins; 8-10 viewports; slow sparse motion.
- **Fits.** Premium goods, hospitality, high-ticket services, fashion, objects: priced on taste. **Misleads** for dense, tool-like or comparison pages.
- **Not a template.** One lens and one grade; a distinct typographic gesture (drop cap, big numeral); captions and credits as texture. **Risks.** Low-contrast grey on cream; heavy image payloads; "luxury = thin weight = illegible". The unguided baseline's warm paper + Fraunces + eyebrow anatomy is a cheap imitation: it keeps the costume and drops the photography and asymmetry.
- **Starter ranges.** Field L .96-.98, C .008-.02 warm; ink L at most .2; accent chroma at most .12; H1 serif weight 300-500; container 1100-1280 with plates to full bleed; gaps 160-320 px.
- **Photo-free form (no photographer, generator or licensed image).** Keep the asymmetric 12-column grid, wide margins and 8-10 viewports. Replace each photographic plate with a typographic plate: one oversized numeral or letter (160-320 px, ink or an L .85-.9 tint), a set specimen line, or a flat field of the one accent with a caption row (plate number, title, year, credit slot). One owned type gesture (drop cap, big numeral, running caption column) carries the signature. Never fake a plate with a gradient or generated art (ANTI-003, ANTI-006); keep a labelled `data-placeholder` slot where a real photograph will go (ART-007). Without plates only the baseline's costume is left, so test the draft against the default signature: if it matches and the asymmetry and type scale are missing, take 13 or 9 instead.

#### 9. Swiss / Typographic Grid
- **Signature.** A visible grid; one or two sizes of one grotesque at extreme contrast (14 px labels against 120-240 px headlines); flush left; hairline rules; numbered indices; black/white plus one signal colour; almost no imagery or shadow.
- **Fits.** Agencies, studios, publishers, dev-facing and data-dense products. **Misleads** for consumer apps needing warmth, or pages with nothing to set. Corpus bridges: 005, 015 (type as image), 001 (mosaic), 010 (mono voice).
- **Not a template.** Let the grid break once; a typeface with character; a real idea for the big words. **Risks.** Cold monotony; tiny labels (A11Y-009); "brutalist" cosplay without content.
- **Starter ranges.** 12 columns, 8 px baseline, display:label ratio at least 6:1, display tracking -0.04 em, hairline 1 px at 12-20 % ink.

#### 10. Playful Maximalist
- **Signature.** Saturated multi-hue palette at fixed lightness and chroma, big rounded shapes, stickers, hand-drawn marks, mixed sizes, rotated elements, bouncy motion, characters; density is the point.
- **Fits.** Children, education, games, social and creator products. **Misleads** for trust-led or high-risk purchases. Bridges: 018, 003, 012.
- **Not a template.** One system (shapes from one grid, one outline weight, limited palette) and a calm reading lane. **Risks.** Confetti (BM-C had six hue families); text contrast on saturated fields; motion overload.
- **Starter ranges.** 4-6 hues at the same OKLCH L (.80-.88) and C (.10-.16), ink L at most .25; radius 24-56; hard offset shadow only if the brief earns it; bounce .1-.3 only here.

#### 11. Documentary Photographic
- **Signature.** Full-bleed honest photography (people, places, process) with captions, minimal chrome, text on scrim or beside the image, quiet grotesque or humanist serif, long narrative scroll, real names and numbers.
- **Fits.** Nonprofits, healthcare and local services, food, travel, B2B services with human proof. **Misleads** when no real photography exists: stock faces destroy it and inventing people is forbidden (COPY-007).
- **Not a template.** One grade and one lens; crops planned for mobile; captions that carry facts. **Risks.** LCP weight (AVIF/WebP, `fetchpriority`), text over busy photographs (worst-decile method), licensing (IMG-004).
- **Starter ranges.** Hero image at most 250 KB at 1600 px WebP (provisional); text lane L at most .18 behind white type, or ink on a pale area; 3:1 large text at the worst decile.

#### 12. Technical Blueprint
- **Signature.** Dark or pale-blue engineering ground, hairline grid, mono labels and callouts, schematic linework in one signal colour, code and diagram as hero, tabular numerals, draw-on line motion.
- **Fits.** APIs, infrastructure, hardware, security, data products with expert buyers. **Misleads** for consumer storytelling. Bridges: 010's developer section, 012's grid paper, 018's mono meta.
- **Not a template.** Draw the real system; real code and numbers; give the grid a job (aligning callouts). **Risks.** 11 px labels; low-contrast hairlines on dark; decorative grids (ILLUS-002).
- **Starter ranges.** Hairline 1 px at 8-14 % white on L .14; mono 12-14 px, tracking +.06-.1 em; signal chroma .15-.2 at one hue; `font-variant-numeric: tabular-nums`.

#### 13. Typeset / Printed Ephemera
- **Signature.** The page is built from type, rules, ornament, SVG and CSS that borrow the logic of one printed format chosen from the brief: essay or broadsheet page, menu card, label, receipt, ticket, specimen sheet, riso print, stamp, poster. The format dictates structure (menu: item, dotted leader, price; receipt: mono columns, totals, serial number; label: bordered fields, batch and date; specimen: one face at stepped sizes with metrics; riso: two spot inks overprinting, 1-3 px misregistration on shapes only). Paper field plus one or two spot inks; real rules (1-2 px solid, double, dotted); ornaments at most 24 px; stamps and tags rotated 2-8 degrees; static grain only.
- **Fits.** Craft, literary, food, hospitality, events, independent publishers and makers, essay or portfolio pages, local services with no photography. Also works beside photos. **Misleads** for dense app UI, comparison or enterprise pages, and children's brands (use 10). Vintage costume (sepia paper, typewriter face) on a product with no printed-matter logic is pastiche.
- **Not a template.** Take the format from the product's real artefact (its menu, label, receipt) and fill it with real data: items, prices, hours, batch numbers, dates; any sample figure is labelled (COPY-007, ANTI-006). One type voice with character plus one workhorse (TYPO-001, TYPO-002); break the grid once (a stamp or tear crossing the column edge, COMP-004). Do not default to warm cream plus Fraunces plus eyebrow anatomy (ANTI-001, TYPO-012).
- **Starter ranges (GENERAL).** Paper L .93-.98, C .005-.03; ink L at most .22; spot ink chroma .12-.22 at one or two hues, text only if it passes 4.5:1 (A11Y-002), else fill or rule; rules 1-2 px; body 17-20 px, 55-70 characters (TYPO-008), leading 1.5-1.6 for reading and 1.1-1.3 for tabular lines; container 560-720 for essay, menu, receipt, ticket, 960-1200 for specimen or label sheets; section gaps 64-128 px; grain opacity at most .08; `font-variant-numeric: tabular-nums` on prices and totals.
- **Mobile, degrade, access.** Narrow-column formats are mobile-native: column = viewport, specimen grids stack to one column with `clamp()` sizes (TYPO-018, RESP-003). Draw leaders in CSS (flex plus dotted `border-bottom`), never repeated "." characters; mark menu and receipt rows up as `<dl>` or `<table>`; ornaments and stamps `aria-hidden`; all text is real text, not images or SVG outlines. `mix-blend-mode: multiply` overprint falls back to flat fills with a visible edge; grain and SVG filters are optional and the page reads the same without them; spot ink never carries meaning alone; under forced colours rules stay real borders (COLOR-013). Stamp or type-on motion has a still state (MOTION-001). Add `@media print` when the format is printable (menu, ticket, order slip).
- **Risks.** Costume without function (ILLUS-002); faded spot ink under 4.5:1; texture payload (keep grain and SVG filters under 20 KB, PERF-002); gimmick display faces; leaders and columns breaking at 390 px (RESP-006); invented receipts and prices read as fake capability (ANTI-006).

## Find the members
Run from the skill root. Archetype names are not record tags and `aesthetic.primary` is looser than the clustering used here (`find aesthetic~bold-color-block|warm-paper` returns 8 refs, 6 of them not members of 5), so match by id. Each query below was run and returns exactly the members listed above. `find aesthetic~x` matches primary and secondary tags; regex alternation works.

```
python scripts/refq.py find "id~^REF-0(02|11|14|22|24)$"                   # 1 Quiet Product Stage: 002 011 014 022 024
python scripts/refq.py find "id~^REF-0(07|08|17|19|20|28|29|30|31|33)$"    # 2 Sky and Glass: 007 008 017 019 020 028 029 030 031 033
python scripts/refq.py find "id~^REF-0(04|09|21|27|32)$"                   # 3 Scene as Place: 004 009 021 027 032
python scripts/refq.py find "id~^REF-0(06|10)$"                            # 4 Night Stage: 006 010
python scripts/refq.py find "id~^REF-0(12|23)$"                            # 5 Flat Slab and Paper: 012 023
python scripts/refq.py find "id~^REF-0(01|13|15|16)$"                      # 6 Object Stage: 001 013 015 016
python scripts/refq.py find "id~^REF-0(03|05|18)$"                         # 7 Playful World: 003 005 018
python scripts/refq.py find identity.category~editorial-essay              # the essay member of 7: 005
python scripts/refq.py find "id~^REF-0(01|05|10|15)$"                      # 9 bridges only (type-led refs, not members): 001 005 010 015
```
8, 10, 11, 12, 13: none in corpus.

## Recipes
None. Per-archetype tokens above are starting values (kind: observed on the named REF or general recommendation), not recipes; recipes live in the domain files.

## Failure modes
| Failure | Fix |
|---|---|
| Archetype picked because most corpus pages look like it | Step 7: state the product reason or restart; BRAND-005 |
| Archetype 3, 11 or photographic 8 chosen with no producible image | Step 2; disclose the gap (ART-007), switch to 13 or photo-free 8, keep a labelled slot for the real image |
| Photo-free 8 or 13 collapses into the unguided default (warm paper, Fraunces, eyebrow anatomy) | Name the printed format or the type gesture, apply its "not a template" moves, or restart (ANTI-001) |
| Archetype used as the genre template | Apply its "not a template" moves; record at least two departures |
| Draft matches the unguided default (warm paper, Fraunces, eyebrow anatomy) | Restart at step 1 (ANTI-001) |
| Existing strong identity ignored in REFINE mode | BRAND-001: keep its logo, hue, faces; elevate around it |

## Checks
- DESIGN-DIRECTION.md holds the output line, two rejected archetypes with reasons, two or more departures, a one-sentence use scene (BRAND-005, BRAND-006, COLOR-003).
- A centred stack, atmospheric sky, glass or pill nav carries a product reason in the direction (HERO-001, ART-004, SURF-005, NAV-001).
- The capture shows at least two departures and one owned non-UI picture or type move (ART-002); the default-signature table is complete (ANTI-001).
