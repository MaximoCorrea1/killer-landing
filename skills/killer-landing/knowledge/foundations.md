# Foundations: why landing pages work, ranked
> **Read when:** choosing a direction, planning a page's system, or judging whether a page is merely competent or exceptional. **Rules:** BRAND-005, ART-001, ART-002, A11Y-002, COMP-003, COMP-006, ANTI-001 and the IDs in the tables. **Evidence:** references-db/research/synthesis.md sections a, f, g (principles P1-P28, page as a system, foundations); references-db/research/evidence-index.md for traceability.

## Core idea
- The unguided baseline already gets hierarchy, contrast and spacing mostly right (RED R12).
- The gap to exceptional is **direction and ownership**: a brief-specific archetype, one owned non-UI picture or type move, section forms that change with purpose. STRONG INFERENCE (n=2 baselines against a hand-picked corpus; cause untestable).
- Restraint (neutral shell, bounded chroma, one container, one radius family, one primary action) is universal and cheap to copy. Identity is expensive and is what the baseline lacks.
- Gradients, glass and sky carry mood; type and an owned asset carry identity.

## Corpus limits (state them in every direction doc)
- 28 independent designs (18 live full pages, 1 live viewport, 9 concepts); curated premium software/app pages, 2024-26; centred, blue, glassy. Frequencies are not base rates.
- The corpus cannot tell: **mobile** (0 captures; declared CSS only), **dark** (2 dark pages; dark scheme never captured), **non-software** (0 pages), **what converts** (no outcome data; every "works because" is mechanism plus survivorship), motion feel, forms, text expansion.
- Stills over-state weight (by 100-200), size, blur and failure; source CSS wins; stills-only claims are WEAK.
- Grades: VERIFIED / STRONG INFERENCE / WEAK INFERENCE / UNKNOWN / GENERAL RECOMMENDATION (reasoning only).

## Decisions: the 28 ranked principles
Scope: **U** universal, **D** strong default, **A** archetype-dependent, **C** context. Counts are over 28 independent designs unless stated.

### Tier 1: direction and ownership
| # | Decision | Mechanism, evidence, scope | Rules |
|---|---|---|---|
| 1 | Before layout write archetype, field colour and why, type system, imagery medium and light, one rejected alternative | A skipped choice defaults to the model's habit; baselines gave one signature to opposite briefs; best pages hold one lever constant across assets (018, 015, 001, 016). U, STRONG INFERENCE | BRAND-005, ART-001, HERO-001, TYPO-001, COLOR-003, ANTI-001 |
| 2 | Own one picture or type move that is not interface; echo it at the end. A product-native mechanism (every number carries its citation, each row issues a serial like the printed receipt it is) or a typographic device (drop cap, big numeral, a set specimen) satisfies it; no decorative extra is required | Recall needs an anchor; a UI shot is category-generic. 28/28 carry a non-UI asset (survivorship); 002, 023, 024 polish without one. D. Presence VERIFIED, cause UNKNOWN | ART-002, BRAND-006, SECT-008, ANTI-005 |
| 3 | One dominant mass per view (largest box at least 1.5x the second); H1 the largest text | One first fixation. Failures hold two (006 about 17 elements; 014 H1 54 vs H2 43 px). Cap holds at H1:H2 1.11 by weight and space: dominance is the principle, not the ratio. U | HERO-003, COMP-001, TYPO-003 |
| 4 | Contrast per text block at the worst decile: 3:1 large (24 px, or 18.66 px at 700+), 4.5:1 other; white type only in the deep zone (lightest decile darker than about OKLCH L .57) or use dark ink | 9 of 11 light-text heroes below 4.5:1 at the median, 4 below 3:1; dark ink reaches 12.9-18.9:1. H1 over imagery aims for 4.5:1 (SHOULD), 3:1 is the floor. REF-005's 1.41:1 is a pre-reveal state. U, VERIFIED method | A11Y-002, COLOR-007, HERO-012 |
| 5 | Budget chroma: neutral shell, one hue family in bounded zones, peak in the hero, release below; at most two UI hues plus one functional | 14 of 18 live pages at 25 % or less chromatic area (median 13 %). Multi-hue works only at constant lightness and chroma with hue = meaning. D, VERIFIED | COLOR-001, COLOR-002, COLOR-005, COLOR-011 |

### Tier 2: type and hierarchy
| # | Decision | Mechanism, evidence, scope | Rules |
|---|---|---|---|
| 6 | Display type short and tight, breaks authored. Numbers observed in the centred-stack software corpus (archetypes 1, 2, 6): two balanced lines (21/28), 11-25 characters per line, ceilings 54-80 px, leading .96-1.0, tracking about -0.03 em, weight 400-600. Not pass checks: other archetypes set their own ranges (`knowledge/archetypes.md`: 8 serif 56-96 px at leading 1.05-1.15, 9 display 120-240 px, 13 reading type 17-20 px at 1.5-1.6) | One-fixation reading. Source n=7. Type-as-image breaks every number (005 190 px, 018 316 px). D for the corpus archetypes, A elsewhere | TYPO-003, TYPO-004, TYPO-005, TYPO-018, TYPO-019 |
| 7 | One workhorse plus at most one voice face, used identically in every section; never reuse the default pairing across briefs | Consistency makes a second voice a system. U that a system exists | TYPO-001, TYPO-002, TYPO-010, TYPO-011, TYPO-012 |
| 8 | H1 names a concrete thing (swap test); sub carries the mechanism (13 of 17 live subs name a feature, number or platform); H2s are claims | 11 of 18 H1s end in a period: a trend, not quality. D | COPY-001, COPY-002, COPY-009, SECT-001 |

### Tier 3: show the product honestly
| # | Decision | Mechanism, evidence, scope | Rules |
|---|---|---|---|
| 9 | Show real, specific output, staged on a plane and cropped; the fold peeks 30-45 % of the stage | Fold cut on 11 of 18 live heroes; HTML-built UI on 14 of 28; UI text under about 11 px is illegible at page scale. D | IMG-001, IMG-002, IMG-003, COMP-005, HERO-006 |
| 10 | One line of risk answer, price or count within 60 px of the primary button (observed 15-45); proof strip only if real; never invent people, logos, metrics | Doubt peaks at commitment. Micro-line under the CTA on 9 of 18. Honesty U; placement D | COPY-005, COPY-006, COPY-007, SECT-007, ANTI-006 |

### Tier 4: the page as a system
| # | Decision | Mechanism, evidence, scope | Rules |
|---|---|---|---|
| 11 | One job-question and a chosen form per section; no run of three in one anatomy; 4 or more anatomies in 8+ sections; 1-3 field flips | Identical modules habituate (GENERAL). Cap (7) and Tripsy (9) break it and still read premium: it predicts fatigue, not quality. Density STRONG, attention WEAK | COMP-002, COMP-003, COMP-006, SECT-002 |
| 12 | One container, gutter, radius ladder, equal-width card groups | 25 of 28 card radii 20-32 px; ladder control 8-12 / chip 12-16 / card 24-32 / slab 36-60 / pill 999; container 1000-1216 at 1920. U system, A values | LAYOUT-001, LAYOUT-003, SURF-001 |
| 13 | One medium and one light across all non-UI assets | Coherence signals authorship; mixed mediums read as stock assembly (031, 014, 019). U | ART-003, ILLUS-001..003 |
| 14 | End differently: change the ground, repeat the primary label, echo the hero | Final CTA on 16 of 18 at median position 0.89; label repeated on 8 of 16. 015 and 005 end with no CTA by design. U that the end differs | SECT-006, SECT-008, COPY-003, COPY-014 |
| 15 | Still, no-JS and reduced-motion states complete; no empty run of 600 px or more unless declared | 6 of 18 live captures hold runs of 700+ px (cause UNKNOWN for most). Cluely's CTA is inline `opacity:0`: a violation. U | MOTION-001, MOTION-011, MOTION-012, QA-004 |

### Tier 5: depth, restraint, motion
| # | Decision | Mechanism, evidence, scope | Rules |
|---|---|---|---|
| 16 | One depth regime (flat 12, selective 8, system 8); lightness step (delta L .02-.05) before border or shadow; top-lit, 2-6 layers, tinted | Overhead light assumed. Sky co-occurs with the system regime, cause UNKNOWN. U that a regime is chosen | SHADOW-001..005, SURF-002..004 |
| 17 | Every graphic and texture names its job or goes | Decoration adds noise. U | ILLUS-002, ILLUS-004 |
| 18 | Entrances 8-20 px, 0.4-1.0 s ease-out, stagger 100-200 ms, lead plus support within about 1.5 s; ambient drift under 8 px; controls 100-300 ms; transform and opacity only | Source of 6 sites; 5 of 6 use `transition: all`, so the corpus is not the bar. Feel UNKNOWN. D | MOTION-002..005, MOTION-008, MOTION-013, INTERACT-001 |
| 19 | Whitespace frames one thing; token 96-128 px per boundary, larger where sparse, with a chapter beat | Measured ink gap 115-270 px (median 183) is an output, not a value to type. Constant gaps work if form changes (018). D | SPACE-001, SPACE-002, TYPO-008, SECT-003 |
| 20 | One grid break per page from a calm base, built so it cannot overflow | A violation reads as an event only against regularity. Baselines break nothing and one overflowed. D | COMP-004, HERO-015, RESP-006 |

### Tier 6: gating, conversion, robustness
| # | Decision | Mechanism, evidence, scope | Rules |
|---|---|---|---|
| 21 | One dominant primary per viewport, one label repeated; at most two body CTAs, second lighter; nav CTA mirrors; 44-56 px | 001, 005, 014 have no hero CTA and still read premium. U for one dominant | HERO-005, HERO-008, HERO-019, NAV-002, COPY-003, COPY-004, A11Y-007 |
| 22 | Atmosphere only when it carries the story; a value ramp, texture at the edges, copy lane calm | 15 of 28 tagged sky: the crowded corner. A | ART-004, COLOR-007, SHADOW-005 |
| 23 | Re-author for mobile; declare per section what survives, reflows or goes | Declared H1 at 390 px 34-56 (median 40.6); no rendered mobile result exists. GENERAL RECOMMENDATION. Capture set 1440x900, 1280x720, 834x1194, 390x844 | TYPO-018, RESP-001, RESP-003..006, HERO-018, NAV-007 |
| 24 | Accessibility and performance are gates: one h1, landmarks, 3:1 focus ring (WorkOS `#0003` is 1.61:1, fails), glass fallbacks, hero as LCP, no overflow, FLAGS clear | Reduced motion on 12 of 14 sites, reduced transparency on 3. The corpus is not an engineering bar. U | A11Y-001..003, A11Y-006..009, PERF-001..004, QA-003 |
| 25 | Light or dark from a written use scene; if dark: page L .14, cards +.02-.04, text #fff / #9a9a9c (7.09:1) / #6c6d6f (3.85:1, large only) | n=2 dark pages; dark button and body contrast never measured. A, WEAK | COLOR-008, COLOR-012, COLOR-013, SURF-006 |
| 26 | Pill, transparent or full bar chosen by hero field and destination count; a pill separates by an edge | Pill 14 of 28, pill/field luminance 1.00-1.26; no conversion evidence. Shape is a trend; a persistent CTA is U | NAV-001..005, NAV-007 |
| 27 | Pricing: at most 3 tiers, one highlight (never a new hue), pricing before FAQ, FAQ before the final CTA | 6 of 18 price on-page; no pricing study. C | COPY-010, COPY-011, SECT-004 |
| 28 | If an asset cannot be produced, say so once and early, substitute honestly, keep a slot for the real one | No image generator found; code makes UI, CSS surfaces, pixel worlds, icons; not photography, painting, characters. U here | ART-007, IMG-004, IMG-005, COPY-007 |

## The page as a system
**Evidence is thin in the middle and end:** 10 of 28 designs are hero-only; 6 of 18 captures have voids. Middle rules rest on density (STRONG) and mechanism (attention WEAK).

**Rhythm.** 8-16 sections (median 11; default 8-12). Re-entry devices observed: field flip (002 black band, 013 dark chapter, 005 night finale), oversized statement (018 "free" 316 px, 006 wordmark 330 px), stat row, full-bleed scene (018 every about 1500 px), strip bleeding off both edges, mirrored split. Re-entry every 3-4 screens is a heuristic (WEAK); never two events back to back.

**Gaps.** Image-heavy 115-200 px, sparse 270-470 px; constant gaps work only if section form changes.

**Imagery with whitespace.** Atmosphere at the edges, copy lane clear (029, 008, 007). Whitespace frames an object; a void holding nothing is a bug. An image crossing the fold or a panel edge turns whitespace into direction.

**Type versus effects.** Identity is type-defined (Dockset, Cap, Butter 131 px), asset-defined (keychain, painted hill) or gradient-defined (Artec, Cluely, sky concepts). The first two survive removing logo and colour; the third is most interchangeable (019 and 031 share a headline over one blue) and most often fails contrast.

## The 12 foundations as checks
| # | Foundation | Operational check | P |
|---|---|---|---|
| 1 | Visual hierarchy | Largest hero box at least 1.5x the second (DOM rects); H1 largest text; CTA contrast at least that of any neighbour | 3 |
| 2 | Composition | Copy lane + stage + one crossing element; stage starts 0.46-0.73 of vh (product-stage archetypes 1, 6 only; others state their own); one bbox crosses a boundary | 9, 20 |
| 3 | Contrast | Per-line list at the worst decile; no `contrast[]` entry with `fail: true` | 4 |
| 4 | Negative space | Spacing from tokens; no 600 px empty run undeclared; space frames one object | 15, 19 |
| 5 | Colour relationships | Chroma share per slice; accent hues above 1 % area; at most two UI hues plus one functional | 5 |
| 6 | Typography | Computed family and weight per role; H1 lines; body 16-18 px, 55-75 characters | 6, 7 |
| 7 | Rhythm | Longest identical anatomy run 2 or fewer; 4 or more labels; density curve | 11 |
| 8 | Depth | Shadow declarations per tier; one regime; lightness step first | 16 |
| 9 | Art direction | Five written fields; manifest rows with provenance; one signature | 1, 2, 13, 28 |
| 10 | Consistency | Distinct radii (at most 6 non-pill; corpus median 4), gutters, H2 sizes, CTA labels | 12 |
| 11 | Restraint | A named job per graphic; one grid break, one tone split, one ambient motion class | 17, 18, 20 |
| 12 | Distinctiveness | Survives removing the logo? Would two opposite briefs yield this design? Compare fonts, field, anatomy with `knowledge/anti-patterns.md` | 1, 2, 7 |

## How it changes by archetype
| Archetype (`knowledge/archetypes.md`) | What flexes |
|---|---|
| Quiet Product Stage, Object Stage | 2 may be one non-UI move; 3 and 9 dominate |
| Sky and Glass, Scene as Place | 4 and 22 binding; 5 climax then release |
| Night Stage | 25 applies; 16 by lightness steps |
| Flat Slab, Playful World | 5 multi-hue by assignment; 2 is the world itself |
| Type-led (005, 015) | 6 numbers do not apply (TYPO-019); 21 may hold no CTA, at a conversion cost |
| Editorial Luxury, Typeset / Printed Ephemera (8, 13) | 2 is a type or format move, no photo needed; 6 uses the archetype's own ranges; 9 shows real items, prices and hours instead of UI; 22 not applicable |

## Failure modes
| Failure | Fix |
|---|---|
| Treating the corpus look (centred, blue, glass, pill) as the principle | Keep the durable core (image plane, value zones, one hue, crop at the fold); gate the costume by a brief reason |
| Enforcing basics only | Basics do not beat the baseline; direction (1), owned asset (2), form variety (11) do |

## Checks
- Direction doc names archetype, rejected alternative, signature, field and type reasons (BRAND-005, BRAND-006, ART-001, ANTI-001).
- `report.json`: `contrast[]` has no `fail: true` (A11Y-002); `horizontalOverflow` false in all four captures (RESP-006); FLAGS clear or explained (QA-003).
- Section tally and blank-run snippet pass (COMP-003, QA-004).

UNRESOLVED: H1 lines at 390 px (3 target, 4 limit, TYPO-005; never rendered) and the cause of the 700 px voids on 001, 005, 011, 015, 016, 017. A 390 px re-capture, and a scroll-through plus `--no-js` capture, would settle them.
