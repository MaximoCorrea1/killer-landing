# killer-visuals rules: art direction, imagery, illustration, 3D (ART, IMG, ILLUS, 3D)

Scope: decisions about every non-UI asset on a page: the art-direction ledger and signature asset (ART), product presentation, photography, sourcing and licences (IMG), icons, texture and characters (ILLUS), and 3D or glass depth (3D). Rules follow `../killer-landing/rules/README.md`; precedence in `../killer-landing/rules/precedence.md`. Evidence paths: `study s.N`, `A1..A6 principle n` and `OBS-...` ids resolve to `../killer-landing/references-db/research/assets.md` (other domains: the file of the same name in that folder); `REF-nnn` ids resolve through `../killer-landing/references-db/index.md`. Survivorship: the corpus is a curated, survivorship-biased sample of premium English software pages (centred, blue, glassy), so counts such as "15 of 28 tag sky" describe that sample, not the web, and rules built on them are SHOULD, CONSIDER or AVOID-by-default and rest on a stated missing job. Counts are over the 28 independent designs (REF-020/030 re-crop REF-019, REF-022 = REF-002, REF-025 = REF-024, REF-026 has no hero), not 33 images. Contrast gate for any text over an image: A11Y-002 (WCAG AA at the worst decile, `contrast[].worst` in `report.json`). Weights measured in the study are smooth synthetic content, not a budget basis; delivery budgets are PERF-002 and PERF-003. Licence readings: Unsplash and Pexels terms were fetched by the specialist and not re-verified by the reviewer; AI-generated image licensing was not researched. Fidelity scale: F1 indistinguishable at 1x; F2 convincing; F3 recognisable approximation; F4 placeholder.

Retired: ART-005 → A11Y-002 (one contrast gate; scrim snippet and decile figures moved there)
Retired: ART-006 → SECT-008 (the closing section reuses the hero asset; one ending owner)
Retired: IMG-007 → PERF-002, PERF-003 (image delivery belongs to the engineering rules; one 200 KB hero-image number)
Retired: IMG-008 → COPY-007 (invented people, logos and proof: one honesty owner)
Absorbed here: HERO-010 → ART-002 (signature asset); HERO-013 → ART-004 (atmosphere gate); SURF-007 → ILLUS-004 (texture)

## ART: art direction

### ART-001 · Write the five-field art direction before choosing any asset
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Before sourcing or building any non-UI asset, record one sentence each for light, material, era/medium, palette and camera, and tie every later asset to it.
- **When to apply:** Start of every page build or redesign, after the brief and before the hero.
- **Why:** The strongest references hold one lever constant across all assets (REF-018 16-bit pixel everywhere; REF-015 chrome objects on neutral grey; REF-001 ice-blue glass in soft studio light). The unguided baseline has one taste for opposite briefs (R1, R2) and no art direction (R10): a written direction is the cheapest guard against both.
- **Implementation:** Put a block at the top of the asset ledger:
  `art_direction: {light: "soft top-left, low contrast", material: "frosted glass + matte paper", era: "3D render + flat UI", palette: "ice #eef3fa, one royal blue #0a3fff", camera: "three-quarter, 20 deg"}`.
  Each provenance row (study s.9.1) carries `art_direction_fit`.
- **Constraints:** Minimal typographic pages (REF-015 type) may set material and camera to "none" but must still state light and palette.
- **Anti-pattern:** Picking a sky, then a glass card, then a mascot because each looked good alone.
- **Validation:** Count the five fields in the ledger (all five present) and one `art_direction_fit` note on every asset row (100 % of rows). Judgement, not a gate, after the count: a reviewer can name the unifying lever from the hero and one section below the fold. NOT VERIFIED if there is no ledger.
- **Evidence:** REF-018 (OBS-018-AS-1), REF-015 (OBS-015-AS-1), REF-001 (OBS-001-AS-1), study s.3; RED R1, R2, R10 · Confidence note: pattern across 7 art-directed pages; the written-field mechanism is a recommendation.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-004, BRAND-006 · supports ART-002, ART-003, IMG-006, ILLUS-001

### ART-002 · Ship one signature asset or moment that no other product could use
- **Priority:** SHOULD
- **Scope:** universal (archetype choice of what the moment is)
- **Instruction:** Choose one ownable visual moment (an illustration or painting, a 3D object, a photographed scene, an inline sprite or glyph in the headline, a material, a product-derived pattern, or oversized type) and build the hero and the closing section around it. A product-native mechanism made visible (e.g. the product's own citation, schedule or scan state, staged as the hero idea) counts; a generic arrangement of UI cards does not, and stock imagery does not count.
- **When to apply:** Every landing page; decide with ART-001.
- **Why:** Premium references are remembered for one move: 3D keychain (REF-015), glass module wall (REF-001), pixel world and bot cast (REF-018), widgets floating around the headline (REF-016), 25 px drafting grid with corner handles (REF-012), cloud finale (REF-005). The baseline has none (R10). The causal claim (a page is remembered because it owns one element) rests on n=2 baselines against hand-picked heroes with no generic pages in the corpus (survivorship): it is a hypothesis the skill applies, not a measured cause. Apply the pattern, not the claim.
- **Implementation:** Build it in code where possible: product-derived floaters (rotate cards 3-12 degrees), grid canvas, pixel scene, CSS glass wall, or a Blender render (3D-005). Name it in the ledger as `signature: <what>`. Inline object in a headline: `h1 .glyph{display:inline-block;height:.82em;vertical-align:-.08em}`.
- **Constraints:** Without a licensed or buildable moment, do not fake one with decoration; invoke ART-007 and keep the page typographic. Brand-specific objects (mascot, toggle, keychain) do not transfer; the principle does. If the asset cannot be sourced or built, say so and disclose the substitute (ART-007).
- **Anti-pattern:** Lavender and peach circles behind a centred H1 (R7).
- **Validation:** Machine check: the asset manifest lists one owned hero element (file, source, licence) referenced by the hero DOM and not assembled from the page's own UI components. Judgement, not a gate: with wordmark and headline masked in `desktop-fold.jpg`, the reviewer lists other product categories the image serves unchanged; at most one.
- **Evidence:** REF-015, 001, 018, 016, 012, 005; RED R7, R10 · RED R7, R10 · signature moves in REF-003, 004, 009, 013, 015, 018 (records) · A1 principle 15 (absorbed from HERO-010) · Confidence note: pattern only; the causal claim is WEAK INFERENCE.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on ART-001, BRAND-006 · related SECT-006, SECT-008, ANTI-003, ANTI-005

### ART-003 · Hold one medium for the image plane; mix mediums only with a shared treatment
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Use one medium for non-UI imagery (photo, 3D render, painting or pixel); if a second is needed, force a shared treatment (same grade, palette family, light direction, grain).
- **When to apply:** Whenever hero plus the next three sections contain more than one illustration-class asset.
- **Why:** Unity of medium reads as intent. REF-018 stays in pixel across scenes, sprites, avatars and the price word; breaks appear where mediums collide: anime clouds over a clean fintech UI (REF-031), glossy 3D folder beside flat pastel discs (REF-014), placeholder-looking arc art (REF-017), stock 3D avatars in a diagram (REF-019).
- **Implementation:** Apply one CSS grade to all photos (`filter: saturate(.9) hue-rotate(-4deg)` plus an overlay in the page hue) and keep icon stroke/weight identical (ILLUS-001).
- **Constraints:** UI (HTML) is exempt: it is the neutral layer. Product screenshots are exempt but must sit on the image plane or a neutral frame.
- **Anti-pattern:** Stock photo hero + 3D emoji tiles + flat vector spot illustration + pixel mascot on one page.
- **Validation:** Count distinct non-UI mediums in hero and the next three sections. Pass: at most 1, or 2 with a documented shared treatment.
- **Evidence:** REF-018 (OBS-018-AS-1), REF-031 (OBS-031-006), REF-014, REF-017, REF-019 (A6 sky dissection).
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on ART-001 · related ILLUS-001, IMG-006, ANTI-003

### ART-004 · Gate the atmospheric sky: use it only when it has a reason
- **Priority:** AVOID
- **Scope:** context: the sky/blue-cloud look
- **Instruction:** Do not default to a blue sky with white glass cards; allow it only when the brief gives it a job (travel, openness, "cloud", ease, nostalgia) and write that job in one sentence.
- **When to apply:** Any hero background decision.
- **Why:** 15 of the 28 independent designs (17 of 33 records) tag atmospheric-sky as primary, 8 of the 10 independent concepts carry the tag, and one backdrop wraps payments, productivity, travel, an OS and focus tools (A6 section 4). A choice shared by that many unrelated brands signals a style, not a position. The counts come from a curated gallery of strong pages, so they show prevalence among collected pages, not a failure rate; the rule rests on the missing job, not on the count. REF-022, 023, 024 prove the same polish without it. Reusable principles underneath (depth through an image plane, one hue, edge-loaded atmosphere, white action surfaces) can be kept without the sky. Same polish is reached on a neutral field with ink at 17.6-18.9:1 and one accent (REF-022, 023, 024).
- **Implementation:** Ask: does the sky mean something for this product? If yes, follow IMG-006, keep the copy lane clear (HERO-012) and pass A11Y-002. If no, choose from the decision tree (study s.9): gradient mesh plus grain, a paper/grid canvas, a dark glow, or a typographic hero. Principles that survive without the sky: depth through an image plane, one hue, white action surfaces on atmosphere, atmosphere loaded at the edges with a calm copy lane, the page released to near-white below (#f8fbff range).
- **Constraints:** Gated use is allowed when the brief gives the sky a job (CONSIDER-level; write the job in one sentence). A user who explicitly asks for a sky may have it; then execute it with A11Y-002 (contrast), HERO-012 (copy lane) and the honesty rule (ART-007). Generated or stock clouds with mirrored banks or smeared edges are a failure.
- **Anti-pattern:** White frosted cards with invented round numbers over blue gradient and a faint grid (A6 trend 3 and 6). Anime clouds on a payments brand; faint grid and beam overlays under 10 % contrast with no job.
- **Validation:** The ledger has a `sky_reason` sentence, or the page has no sky. Pass: reason present and not "looks modern"; the same field would not suit three unrelated products from the corpus (judgement, stated in the notes).
- **Evidence:** REF-019, 028, 029, 031, 033 vs REF-022, 023, 024; A6 batch section 4; tag count `python ../killer-landing/scripts/refq.py tags` · A6 section 4 (trend list) · REF-022, 023, 024 counter-examples · Table 4 field counts (absorbed from HERO-013) · Confidence note: corpus counts describe a curated gallery; the rule rests on the missing job and on trend judgement.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on ART-001 · related COLOR-007, SURF-005, HERO-012, ANTI-001

### ART-007 · Disclose missing or substituted assets with a stated fidelity gap
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** When a needed asset cannot be sourced or built at the intended quality, tell the user in the first report, name the substitution and its fidelity level (F1-F4) and gap, keep a labelled slot for the real asset, and list it as an open item.
- **When to apply:** Photography, painted or illustrated art, characters, 3D people, hand-in-device shots, lifestyle imagery, real logos, real testimonials, real metrics, real screenshots; also any asset built below F2.
- **Why:** With no image generator in this environment (`../killer-landing/references-db/research/installed-skills-survey.md`) the agent can silently fill gaps with decoration, which is exactly the baseline failure (R7 decorative circles, R10 no art-direction moment). Silent substitution misleads the user about what they received and blocks the upgrade path.
- **Implementation:** Report line: "Hero sky: baked WebGL cloud render, F3 (soft cumulus, directional shade; lacks photographic billow and haze). Slot `data-asset-slot="hero-sky"`, aspect 16:9, same-hue CSS fallback. To close the gap: supply a photo or approve Poly Haven/Unsplash sourcing." The slot is `<div data-asset-slot="hero-sky" style="aspect-ratio:16/9;background:#0b6fd6">`.
- **Constraints:** Do not bury the disclosure in code comments only; it belongs in the user-facing report.
- **Anti-pattern:** A decorative shape or stock-looking substitute shipped as final with no note; invented logos, customers or numbers.
- **Validation:** The final report lists every asset below F1 with a fidelity level; the code contains one `data-asset-slot` per placeholder; the provenance file has `placeholder: true` for each. Pass: counts match.
- **Evidence:** RED R7, R10; `../killer-landing/references-db/research/installed-skills-survey.md` section "Image generation: NO working generator found"; study s.10 · Confidence note: honesty requirement, backed by baseline observations.
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on IMG-004, COPY-007 · related QA-005, ANTI-006

## IMG: product presentation, photography, sourcing

### IMG-001 · Choose product presentation by what is real
- **Priority:** SHOULD
- **Scope:** universal (decision table by situation)
- **Instruction:** With no supplied screenshots, build the product visual as HTML/CSS; with real screenshots, use them framed on an image plane; use a CSS device frame only for native-app archetypes; do not use hand-held photography unless supplied.
- **When to apply:** Hero and feature sections that show the product.
- **Why:** 14 of the 28 independent designs use HTML-built UI (12 of 18 live captures), 4 use screenshots, 9 use device mockups, 1 uses hand-held imagery (REF-006). HTML is crisp at small sizes, light, animatable (REF-018 "a live demo. click around.", REF-010 typed text, REF-022 state change) and reproducible here at F1-F2.
- **Implementation:** Decision: real product + screenshots supplied -> screenshot; native app + Apple archetype -> `.phone` frame around HTML or screenshot; otherwise -> HTML components with sample data (IMG-002). Stage per IMG-003.
- **Constraints:** A product with a strong existing look (REF-012 Rayon) should show the real thing; HTML rebuild only as a supplementary panel.
- **Anti-pattern:** Abstract illustration of the product where the UI exists; a mock using invented stats as proof.
- **Validation:** The ledger states the chosen option and why; `desktop-fold.jpg` (1440x900) shows the product in the hero (the crop and fold are HERO-006's). Pass: both.
- **Evidence:** study s.1 and s.5; REF-018, 010, 022, 012, 006.
- **Confidence:** STRONG INFERENCE
- **Relations:** related IMG-002, IMG-003, HERO-001

### IMG-002 · Build HTML mock UI as real, legible, labelled DOM with sample-flagged data
- **Priority:** MUST
- **Scope:** context: any HTML-built product UI
- **Instruction:** Build the mock as semantic DOM at legible sizes, with specific plausible sample data, flagged as sample where it could be read as customer evidence, and exposed per A11Y-008.
- **When to apply:** Every HTML-built product visual.
- **Why:** HTML text stays crisp (REF-002 reads at 9-11 px), but that size is illegible at page scale (A1 OBS-002-024, OBS-011-008; REF-001 tiny dashboard text). Invented round numbers ($3,050.00, 42 %, 10X) prove nothing (A6 trend 3). Specific data (REF-011 "$5,377, 95/100") reads as real.
- **Implementation:** Expose it per A11Y-008 (one labelled graphic; no heading, landmark or focusable control inside). Minimum 11 px at 1440 for any text meant to be read (hero mock text, not decorative micro-labels); caption "Sample data" in `figcaption` when numbers could be mistaken for results.
- **Constraints:** Decorative micro-text under 11 px is allowed only if the information is also in the caption or adjacent copy.
- **Anti-pattern:** Fabricated testimonial-grade numbers presented as metrics; unlabelled mock the keyboard can tab into.
- **Validation:** DOM: the count of `[role=img] h1,[role=img] main,[role=img] nav,[aria-hidden=true] a[href],[aria-hidden=true] button,[aria-hidden=true] input` is 0; readable mock text `font-size` is at least 11 px at 1440; a `Sample data` label sits near invented-looking numbers. Pass: all three. NOT VERIFIED if the DOM was not inspected.
- **Evidence:** REF-002, 011, 018, 026 (OBS-026-008); A1 OBS-002-024, OBS-011-008; A6 trend 3; general (A11Y) · Confidence note: mock legibility rests on the corpus; the accessibility half is general practice.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on IMG-001, A11Y-008, COPY-007

### IMG-003 · Stage the product: image plane, tilt of at most 12 degrees, overlap
- **Priority:** SHOULD
- **Scope:** context: hero and showcase visuals
- **Instruction:** Place product UI on an image plane or tinted frame, tilt floating cards no more than 12 degrees, and overlap rather than tile.
- **When to apply:** Hero product visual; floating-card showcases.
- **Why:** Staged product reads as the art direction: backdrop plane (REF-004 painted wallpapers, REF-008 desktop, REF-009 painting, REF-011 mosaic bezel), tilt 3-12 degrees (REF-016), 1-4 degrees (REF-009), -6/+5 (REF-029), occlusion of headline base (REF-029).
- **Implementation:** `.card{transform:rotate(-6deg);box-shadow:0 20px 50px rgba(8,30,80,.18)} .card:nth-child(2){transform:rotate(5deg) translateY(-24px)}`.
- **Constraints:** Reduced-motion users get static positions (MOTION-012). Do not rotate text-dense cards that must be read. Where the visual sits against the fold is HERO-006's decision, not this rule's.
- **Anti-pattern:** Bare screenshot floating on white; every card the same size and angle.
- **Validation:** DOM at 1440x900: every floating card's computed rotation (angle from `getComputedStyle(el).transform`) is at most 12 degrees; the product UI sits on a plane or tinted frame whose background differs from the page background; at least two staged elements overlap. Pass: all three.
- **Evidence:** REF-016 (OBS-016-AS-1), 009, 029, 028, 004; A2 principle 1; A5 principle 7.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on IMG-001, ART-001 · related HERO-006

### IMG-004 · Record provenance and licence for every non-code asset
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Keep one provenance row per asset (template in study s.9.1) and ship no asset without a licence line; never hotlink third-party images.
- **When to apply:** Every file under the page's image, icon, 3D, animation and video folders.
- **Why:** Licences differ in ways that change what you may ship: Unsplash/Pexels/CC0 need no credit; Spline and Rive community files are CC BY and require attribution; unDraw forbids AI training and pack redistribution (https://undraw.co/license); Pexels forbids implying endorsement (https://www.pexels.com/license/); free Spline web exports carry a watermark (https://www.spline.design/pricing) (study s.8). The reviewer re-confirmed the unDraw, Poly Haven (https://polyhaven.com/license) and Spline claims; the Unsplash (https://unsplash.com/license) and Pexels pages returned 401/403 to the reviewer, so those two readings are mine alone and unconfirmed.
- **Implementation:** `assets/PROVENANCE.yaml` with the template fields; `rg -n "https?://(images\.unsplash|images\.pexels|cdn\.)" src` must return nothing (self-host).
- **Constraints:** Code-authored assets (CSS, SVG, shaders) use `origin: authored-code`, no licence needed beyond the project's. AI-generated images are a research gap (study s.8.1): record `origin: generated-external`, the generator and version, its terms URL and the retrieval date, set `licence: UNVERIFIED`, and ship only after the user confirms; the agent makes no licensing claim for generated output.
- **Anti-pattern:** Remote `<img src="https://images.unsplash.com/...">` with no record; a Rive animation with no credit.
- **Validation:** Count asset files vs provenance rows (equal); every row has licence, licence_url, attribution and weight; no third-party image origins in HTML/CSS; every `generated-external` row carries generator, terms URL and `licence: UNVERIFIED` until confirmed. Pass: all four.
- **Evidence:** study s.8 (licence pages fetched 2026-12-02 by the specialist; reviewer re-confirmed unDraw, Poly Haven, Spline; Unsplash and Pexels unconfirmed); study s.8.1 (gap); general · Confidence note: licence terms as read: unDraw, Poly Haven and Spline were re-confirmed by the reviewer; Unsplash and Pexels were not independently re-verified (401/403); the process is a general recommendation.
- **Confidence:** STRONG INFERENCE
- **Relations:** related ART-007, IMG-005

### IMG-005 · Reference images are evidence, never assets
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Do not copy, crop or trace images from the reference corpus (repo root screenshots, Dribbble/X concepts) into a deliverable; rebuild the idea with licensed or authored material.
- **When to apply:** Whenever a reference is used for inspiration, including "make it look like REF-0XX".
- **Why:** The corpus holds third-party designs, some AI-generated or stock-derived; their licence is unknown. The survey notes the repo root "holds many reference JPG/PNG files" that could be tempting as imagery (`../killer-landing/references-db/research/installed-skills-survey.md`).
- **Implementation:** Extract the principle (light, palette, composition), then build or source new; log `origin` as authored/downloaded in provenance.
- **Constraints:** Measuring colours or proportions from a reference is fine.
- **Anti-pattern:** Cropping REF-029's cloud banks into the hero.
- **Validation:** PIL average-hash every shipped image against the reference images (the repo-root JPG/PNG screenshots and the images listed in `../killer-landing/references-db/index.md`): Hamming distance of 6 or less means a copy. Pass: none. NOT VERIFIED if the hash was not run.
- **Evidence:** `../killer-landing/references-db/index.md` (identities are third-party); `../killer-landing/references-db/research/installed-skills-survey.md`; general.
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** related IMG-004

### IMG-006 · Art-direct every photograph: crop, grade, text lane, mobile crop
- **Priority:** SHOULD
- **Scope:** context: pages that use photography
- **Instruction:** Treat a sourced photo as raw material: choose the crop for the text lane, apply one shared grade, and provide a separate mobile crop.
- **When to apply:** Any photo used as background, cut-out, lifestyle shot or metaphor.
- **Why:** Photo-led references keep image and message separate: window frame leaves the central lane for text (REF-032), cut-out heads break the card edge (REF-017), a flat-lay of real objects closes REF-013, a photo turned into a mosaic bezel by a filter (REF-011, cell about 5 px, OBS-011-AS-1). Raw stock reads as stock.
- **Implementation:** Process with PIL in the build: crop to 16:9 desktop and 4:5 mobile, shift hue to the page palette, add a `linear-gradient` scrim; export AVIF+WebP at 1x and 2x. `<picture><source media="(max-width:700px)" srcset="hero-m.avif">...</picture>`.
- **Constraints:** Pexels: no implying endorsement by identifiable people; use as mood, not as "customer" (study s.8; https://www.pexels.com/license/, read by the specialist, not re-verified by the reviewer).
- **Anti-pattern:** A full-bleed stock photo with the H1 over its busiest area; the same photo on both breakpoints.
- **Validation:** Provenance lists desktop and mobile variants; A11Y-002 passes at both folds (`contrast[]` in the desktop and mobile `report.json` has no `fail: true` under the photo); all photos share the declared grade. Pass: three.
- **Evidence:** REF-032, 017, 013, 011 (OBS-011-AS-1), 021; A6 principle 8.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on ART-001, IMG-004 · related A11Y-002, HERO-012

## ILLUS: icons, illustration, characters, textures

### ILLUS-001 · One icon family, one stroke, one chip; no corporate-Memphis people packs by default
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Use a single MIT/ISC icon family at a single stroke width inside one chip style; do not add stock flat-people illustration sets unless the brand is built around them.
- **When to apply:** Feature icons, list markers, tabs.
- **Why:** Reference chips use consistent line icons (REF-002 1.5 px stroke in 40 px rounded chips, REF-004 32 px tinted chips, REF-017 rounded line icons). None of the 28 independent designs (nor of the 33 records) lists stock flat-people illustration (records contain bespoke stamps, runner, isometric figures only), so unDraw/Humaaans/Open Peeps would be outside the corpus's language.
- **Implementation:** Lucide (ISC, notice must remain), Phosphor (MIT) or Heroicons (MIT); inline SVG with `stroke="currentColor" stroke-width="1.5"`; keep the licence notice in the repo.
- **Constraints:** A playful brand may use Open Peeps/Humaaans (CC0) deliberately as its medium (ART-003).
- **Anti-pattern:** Mixing two icon families; emoji beside Lucide; a different stroke per section.
- **Validation:** One `stroke-width` value across icons (grep); one icon package in dependencies or one inlined family; licence notice file present. Pass: all three.
- **Evidence:** REF-002, 004, 017, 009; study s.8 licence rows (Lucide ISC/MIT, Phosphor MIT, Heroicons MIT, unDraw, Open Peeps CC0, Humaaans CC0) · Confidence note: corpus pattern; the licence readings are verified.
- **Confidence:** STRONG INFERENCE
- **Relations:** related ART-003, IMG-004

### ILLUS-002 · Every graphic must name its job; remove decoration
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Give each non-UI shape, glow, grid, beam or texture a job (metaphor, depth, guidance, emphasis, tactility) in the ledger and delete any that has none.
- **When to apply:** Whenever abstract shapes, gradients, grids or beams are added.
- **Why:** The baseline's circles had no meaning (R7); A6 lists faint grid and beam overlays under 10 % contrast as "decoration with no job". The references' shapes have jobs: REF-012's 25 px grid and 12 px corner squares make the page a canvas being edited; REF-010's red slashes are the only saturated mark; REF-016's tilted cards are the product.
- **Implementation:** Ledger column `job`. Test by deleting the element: if the hierarchy, depth or metaphor is unchanged, remove it.
- **Constraints:** Grain at 4-8 % may stay as tactility if declared (ILLUS-004). A maximalist, retro or playful archetype states its world as the job (metaphor, tactility, brand world); the rule bans decoration with no stated job, not decoration.
- **Anti-pattern:** Pastel circles behind the hero; beams at 5 % white.
- **Validation:** Each decorative element appears in the ledger with a job; elements with `job: none` are 0. Pass: zero.
- **Evidence:** RED R7; A6 trend 6 (OBS-019-009, OBS-030-008/009, OBS-031-007); REF-012 (OBS-012-009, -018), REF-010, REF-016.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on ART-001 · related ANTI-003, ANTI-005

### ILLUS-003 · Use a mascot or sprite cast only as a system, built from a grid
- **Priority:** CONSIDER
- **Scope:** archetype: playful consumer, retro/pixel, developer-friendly
- **Instruction:** If the brand needs characters, build a cast of at least three variants from one construction grid and reuse it as avatars, bullets and inline glyphs; otherwise omit.
- **When to apply:** Playful/retro briefs; not for enterprise or editorial briefs.
- **Why:** REF-018 replaces its icon system with 16x16 sprites in 6+ colours (headline, avatars, list bullets, FAQ cat). REF-003 uses one robot in 3 poses plus inline in the headline. REF-016 uses a single flat octopus silhouette in the CTA band. A lone mascot in one place reads as clip art; a cast reads as a world.
- **Implementation:** Pixel cast as SVG `rect` grids or a sprite map with `image-rendering: pixelated`; flat silhouette as one SVG with opacity. Pixel scenes can be generated in code (study s.7: 1280x480, 5 KB PNG at F3).
- **Constraints:** Non-pixel characters (3D robot, painted creatures) cannot be made here: supply or omit (ART-007).
- **Anti-pattern:** A single AI-looking mascot pasted beside the headline.
- **Validation:** At least three variants share one grid, palette and outline rule; used in at least two roles. Pass: both.
- **Evidence:** REF-018, 003, 016 (OBS-018-037, OBS-018-012, OBS-003-033, OBS-016-030); A1 principle 14; study s.7 experiment · Confidence note: archetype-limited.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on ART-003 · related ART-007

### ILLUS-004 · Declare textures: grain by SVG noise, grid paper by hairlines, each with a job and a ceiling
- **Priority:** SHOULD
- **Scope:** context: pages using grain or grid
- **Instruction:** Implement grain and grid in code, state their job (reduce gradient banding, carry a metaphor such as graph paper, mark a developer zone), keep grain at 4-8 % over the gradient only and every other texture under 8 % contrast, and keep texture out of text areas.
- **When to apply:** Atmosphere bands, CTA bands, canvas-metaphor pages.
- **Why:** Grain gives tactility (REF-005 flat sky measured stddev 3.08 vs 1.59 for flat CSS, OBS-005-AS-1; REF-016 CTA noise; REF-009 paper edge). The only grid with a job is REF-012 (drafting sheet, two 1 px lines about 3 % darker than the cream at 25 px pitch); grids at under 10 % with no metaphor are decoration (REF-019 135 px pitch, REF-030).
- **Implementation:** `filter:url(#grain)` with `<feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/>` layered at 4-8 % opacity; grid `background:linear-gradient(#0001 1px,transparent 1px) 0 0/25px 25px,linear-gradient(90deg,#0001 1px,transparent 1px) 0 0/25px 25px`. Grain layer `pointer-events:none`, over the gradient only (SVG `feTurbulence`, or a 256 px noise PNG at `opacity:.04-.08`); grid paper masked to its zone.
- **Constraints:** Do not stack grain on text; do not animate noise filters (cost not measured). Grain amplitude was not measurable in the JPEG captures: treat the 0.04-0.08 range as general until measured on a lossless render.
- **Anti-pattern:** A full-page grid with no connection to the product on a sky background. Grids and light beams under 10 % contrast across the hero "for atmosphere"; noise over body text.
- **Validation:** Every texture layer has a ledger job; grain opacity is 4-8 % (grep the CSS) and any other texture is under 8 % contrast against its field; text over a texture still passes A11Y-002; removing the layer changes a measured property (banding) or the page's metaphor. Pass: all three.
- **Evidence:** REF-005 (OBS-005-AS-1), 012, 016, 019, 030; A6 trend 6 · OBS-012-039, OBS-010-028, OBS-004-024, OBS-017-003, OBS-016-030 · A6 trend 6 (OBS-019-009, OBS-030-008/009, OBS-031-007) (absorbed from SURF-007) · Confidence note: the look is corpus-observed; the opacity ceiling is a general recommendation.
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on ILLUS-002 · related A11Y-002

## 3D: depth, renders, real-time

### 3D-001 · Pre-render hero objects; keep real-time WebGL for interaction that is the product
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Deliver a 3D hero object or scene as a pre-rendered image or short muted video loop; choose real-time WebGL only when the visitor must rotate, drag or scrub it.
- **When to apply:** Any 3D object, glass scene, icon tile or device render.
- **Why:** Verified delivery on inspected sites is raster and MP4: Artec 8 `.mp4` orbit clips + 91 `.webp`, Bevel hero `.mp4` with `.avif` posters, Rayon hero `<video>` (../killer-landing/references-db/live-site-forensics.md). REF-001 and REF-015 are 3D but their delivery is UNKNOWN; no inspected site shows three.js in HTML (bundles not grepped: UNKNOWN). Renders weigh 8-27 KB WebP in my tests (smooth synthetic content; not a budget basis).
- **Implementation:** Render offline (3D-005) to AVIF/WebP, or encode frames to MP4/WebM with a poster; `<video muted loop playsinline preload="metadata" poster="hero.avif">`.
- **Constraints:** Interactive configurators, globes the user spins (REF-023 candidate, WEAK) justify WebGL (3D-003).
- **Anti-pattern:** A full three.js scene for a rotating decorative cube.
- **Validation:** The ledger states `delivery: image | video | webgl` with a reason; any `webgl` row names the interaction. Pass: every WebGL row has one.
- **Evidence:** ../killer-landing/references-db/live-site-forensics.md (Artec, Bevel, Rayon); REF-001, 015; study s.6 · Confidence note: verified media on 3 sites; delivery on REF-001 and REF-015 is UNKNOWN.
- **Confidence:** STRONG INFERENCE
- **Relations:** related PERF-004, MOTION-011, ART-007

### 3D-002 · Fake glass and depth in CSS with a stated ceiling
- **Priority:** CONSIDER
- **Scope:** context: frosted surfaces, tile walls, floating cards when no render exists
- **Instruction:** Build frosted tiles or walls with `perspective`, `preserve-3d`, `backdrop-filter`, a 1 px light border and layered shadows; keep it to a small number of blurred surfaces and report the result as F3.
- **When to apply:** Glass-card UI (REF-019, 028, 030, 032) and as the fallback for a rendered glass object (REF-001).
- **Why:** Tested: a 12-tile CSS wall with a blue slab behind reads as frosted glass in perspective, flat and without thickness, refraction or caustics (study s.7); true render adds thickness and reflections (Blender test). Blur cost grows with surface area.
- **Implementation:** `.wall{transform-style:preserve-3d;transform:rotateY(-24deg) rotateX(6deg)} .t{background:linear-gradient(135deg,#fffc,#cdddf540);border:1px solid #ffffffe6;backdrop-filter:blur(8px);box-shadow:inset 0 0 18px #ffffffb3,0 14px 30px #3c5aa02e}`.
- **Constraints:** Test at 390 px and under CPU throttling; reduce or drop blur on mobile if frames drop (not measured here). Needs a visible backdrop for the blur to show.
- **Anti-pattern:** Dozens of full-screen blurred layers; glass over a flat white field with no backdrop.
- **Validation:** Capture desktop (1440) and mobile (390): `horizontalOverflow` false in `report.json`, `<vp>-motion.jpg` strip stable; the report names the fidelity (F3) and the gap. Pass: both.
- **Evidence:** REF-001 (OBS-001-AS-1), 019, 030, 032; study s.7 experiment `glass3d.html`; A6 glass dissection · Confidence note: own render verified; reference methods inferred.
- **Confidence:** STRONG INFERENCE
- **Relations:** related ILLUS-004, ART-007, PERF-001

### 3D-003 · Real-time WebGL: lazy, capped, paused, with a still fallback
- **Priority:** CONSIDER
- **Scope:** context: interaction is the point (rotate, drag, scrub, live shader)
- **Instruction:** When WebGL is justified, load and pause it per MOTION-011 (lazy, paused off screen, a static baked image under `prefers-reduced-motion`), cap the device pixel ratio, and show the same baked still when WebGL is unavailable.
- **When to apply:** three.js, React Three Fiber, or a raw shader.
- **Why:** three.js (MIT, 2010-2026) and R3F (MIT) are free to use; a 25-line raw fragment shader rendered soft cumulus in Edge with 0 console errors (study s.7) but continuous full-screen shading on mobile is an unmeasured cost. The static bake of the same shader is 27 KB (smooth procedural content; real scenes weigh more).
- **Implementation:** `const dpr=Math.min(devicePixelRatio,2); const gl=canvas.getContext('webgl2'); if(!gl) showStill();` Visibility and reduced-motion handling come from MOTION-011.
- **Constraints:** Bundle sizes of three, R3F and Spline runtimes were NOT measured; check before committing.
- **Anti-pattern:** Autoplaying full-screen shader with no pause and no fallback.
- **Validation:** Code check for the DPR cap and the no-WebGL still; `capture.py --reduced-motion` shows the still (MOTION-011). Pass: both.
- **Evidence:** study s.7 (sky-webgl); three.js and R3F LICENSE (MIT); live-site-forensics (no verified three.js on inspected sites) · Confidence note: practices are general; the licence and the experiment run are verified.
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on IMPL-005, MOTION-011, MOTION-012

### 3D-004 · Treat Spline as a human-in-the-loop tool, check plan and licence before use
- **Priority:** AVOID
- **Scope:** context: user offers a Spline file or account
- **Instruction:** Do not plan on Spline as an agent-driven asset source; if the user supplies a scene, prefer exported GLB/PNG/video over the embed, credit CC BY community files, and avoid watermarked free-plan web exports in client work.
- **When to apply:** Any mention of Spline scenes or community files.
- **Why:** Spline needs its GUI. Free plan: "Web exports with watermark"; code export only on Pro, Max, Enterprise; Hobby removes the 3D watermark (pricing page, 2026-12-02). Community files are CC BY 4.0 (docs page source; a search summary claiming CC0 was wrong). Export menu lists GLB/GLTF, PNG/JPG, MP4/WebM (FAQ); plan limits for those are not stated.
- **Implementation:** Provenance row: `licence: CC BY 4.0`, `attribution: "<title> by <author>, Spline Community, CC BY 4.0"`, `restrictions: indicate changes`.
- **Constraints:** Spline's only corpus evidence is a WEAK hypothesis (REF-005): no reference is verified to use it. Permitted when the user operates Spline: prefer exported GLB/PNG/video over the embed (CONSIDER-level).
- **Anti-pattern:** Embedding a free-plan Spline scene with the watermark on a paying client's page; omitting CC BY credit.
- **Validation:** Provenance row present with licence and attribution; no `spline.design` embed URLs on pages without a paid-plan note. Pass: both.
- **Evidence:** https://docs.spline.design/basics/community-platform; https://www.spline.design/pricing; https://docs.spline.design/basics/faq.md; REF-005 hypothesis · Confidence note: pages read 2026-12-02 and re-confirmed by the reviewer; the corpus use of Spline is only a WEAK INFERENCE (REF-005).
- **Confidence:** VERIFIED
- **Relations:** related IMG-004, ART-007

### 3D-005 · Render objects offline with Blender when it exists; state the fidelity
- **Priority:** CONSIDER
- **Scope:** context: Blender available in the environment; hero object or glass scene needed
- **Instruction:** Script a Blender scene (primitives, bevel, Principled BSDF transmission, area light), render in Cycles to PNG, convert to AVIF/WebP, and report the result as F2-F3 with its gap.
- **When to apply:** Glass wall, device, tile, icon-block or abstract object where CSS 3D is too flat.
- **Why:** Blender 2.90 is installed here and rendered a 12-tile glass scene headlessly: about 18 s Cycles time at 960x540, 40 samples + denoise; 572 KB PNG became 8 KB WebP and 7 KB AVIF (study s.7; a smooth synthetic scene, so these weights are not a budget basis). It delivers real thickness, refraction and reflection that CSS cannot. Reference scenes (REF-001 caustics, REF-015 cloth/chain physics) need more modelling skill than primitives.
- **Implementation:** `blender.exe -b -P scene.py` where `scene.py` sets `scene.render.engine='CYCLES'`, builds boxes with a `BEVEL` modifier and a `Principled BSDF` with `Transmission=0.95`, adds an `AREA` light and camera, then `bpy.ops.render.render(write_still=True)`.
- **Constraints:** Presence of Blender on a given machine is NOT guaranteed; check first. Stage the camera so nothing crops (my first test cropped a row). Textures only from CC0 sources (ambientCG, Poly Haven) with provenance.
- **Anti-pattern:** Shipping a default-primitives render as "premium 3D" without a gap note.
- **Validation:** Provenance records `origin: rendered-local`, script path and textures' licences; the report states F-level. Pass: all present.
- **Evidence:** study s.7 (`blend\glass.py`, `glass.png`); REF-001, 015; ambientCG and Poly Haven licences (study s.8) · Confidence note: the render ran in this environment; parity with the reference methods is a WEAK INFERENCE.
- **Confidence:** VERIFIED
- **Relations:** related 3D-001, 3D-002, ART-007, IMG-004
