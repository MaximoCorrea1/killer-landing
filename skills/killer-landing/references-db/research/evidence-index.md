# Evidence index: principle to evidence

Traceability for `research/synthesis.md` (principles P1-P28, trend ledger, contradictions) and `research/archetypes.md` (archetypes 1-12). Every OBS ID below was checked to exist in `research/analysts/*.md` or `research/specialists/*.md` (335 OBS references across the three deliverables checked, 0 missing; 87 distinct rule IDs checked against `*-rules.md`, 0 missing; scripted check in this pass). Specialist observations use domain suffixes (OBS-xxx-HE, -TY, -LA, -CS, -AS, -MO, -EN, -CO). Rule IDs (HERO-, TYPO-, COLOR- ...) are cited, not read in full, from `research/specialists/*-rules.md`.

**Evidence kinds.** C = corpus still or record (REF, OBS); S = source CSS/HTML (live-site forensics or specialist source reads); M = measurement by a specialist (capture.py, pixel); K = installed skill or skill audit; B = benchmark (RED baseline R1-R12); R = review correction (review 1 F-, review 2 G-); G = general reasoning with no corpus evidence. Grades: V verified, SI strong inference, WI weak inference, U unknown, GR general recommendation.

## 1. Principles

| P | Principle (short) | Grade | Corpus (REF / OBS) | Studies (section) | Source / forensics | Skills | Benchmark | Reviews | Rules |
|---|---|---|---|---|---|---|---|---|---|
| P1 | Direction first, five art-direction fields, name the rejected default | SI | REF-018, 015, 001, 016, 012, 004 as hold-one-lever pages | assets 3; color 9; typography 10; hero 7; layout 2.6 | forensics cross-site 4 (identity differs per brand) | installed-skills-survey (impeccable concept-seed, "Persuade" mode) | R1, R2, R3, R10 | review 2 G9 (n=2 limit) | ART-001, HERO-001, TYPO-001, COLOR-003 |
| P2 | One owned non-UI picture or type move, echoed at the end | SI (presence V, cause U) | OBS-004-037, OBS-015-005, OBS-009-017, OBS-009-030, OBS-013-002, OBS-018-023, OBS-016-007, OBS-003-003, OBS-005-003; counter REF-022, 023, 024 (A6) | assets 0, 3; hero 7 | - | - | R10 | review 2 G7 (28 of 28 recount), G9 (survivorship) | ART-002, HERO-010, ART-006 |
| P3 | One dominant focal mass; H1 largest | SI | OBS-006-010, OBS-014-034, OBS-033-003; REF-004 (H1:H2 1.11) | hero 7, 9; A4 principle 2; A2 principle 6; typography 4.2; layout 2.4 | typography 1b (Cap 60 vs 54 px) | - | hero.md OBS-BM-A-HE-1 | review 2 G9 | HERO-003, COMP-001 |
| P4 | Per-block contrast on real pixels, 3:1 large / 4.5:1 other, worst decile | V method, SI counts | OBS-019-004, OBS-027-005, OBS-033-003, OBS-028-013, OBS-029-004, OBS-029-EN-1, OBS-021-008, OBS-022-005, OBS-023-004, OBS-024-003 | color T5, 3.5, 8; hero 8; engineering 3.4; assets 4.2 | - | installed-skills-survey (impeccable craft floor 4.5 / 3) | BM contrast fine (color 9) | review 1 F4; review 2 G4, G11 | COLOR-006, COLOR-007, HERO-012, A11Y-002, ART-005, TYPO-017 (conflict, section d C1) |
| P5 | Chroma budget: neutral shell, one hue family, peak then release | V counts, SI reading | OBS-012-040, OBS-016-034, OBS-006-037, OBS-005-039, OBS-002-033, OBS-007-033, OBS-009-035, OBS-010-036, OBS-013-034; multi-hue OBS-004-015, OBS-004-020 | color 0, T1-T3, 3.1-3.3; A1 principle 1; A3 P1; A5 principle 1 | - | impeccable colour strategies | R2 (one field for two briefs), color 9 (BM-C six hues) | review 2 G7, G10 | COLOR-001, -002, -005, -011 |
| P6 | Tight, short display type with authored breaks | V (source n=7), SI otherwise | OBS-002-004, OBS-011-002, OBS-029-003; breaks 002, 011, 016, 010, 013 | typography 1b, 4.1, 4.2, 5; hero T1, 1b | forensics (WorkOS 500, Cap 400, Cluely 500; Dockset, Artec) | apple-design typography (tracking -0.02 em, leading 1.05) | - | review 1 F2, F3; review 2 G1, G6 | TYPO-003, -004, -005, -006, -016, HERO-004 |
| P7 | Type system: workhorse plus at most one voice, carried | V fonts, SI principle | OBS-008-037, OBS-004-008, OBS-004-038, OBS-017-031, OBS-016-035, OBS-015-TY-1 | typography 3, 4.4, 4.5, 10 | forensics cross-site 4, 5 (serif and mono voices; rounded sans for friendly) | impeccable font blacklist (Fraunces, Inter-as-display, Instrument Sans...) | R1, R3, R8 | review 1 adaptability (TYPO-015) | TYPO-001, -002, -010, -011, -012 |
| P8 | H1 concrete, sub carries mechanism, H2 chain tells story | SI | OBS-033-CO-1, OBS-006-CO-1; claim-style H2 chains 002, 004, 011, 017; template copy 019, 031, 033 | content 1, 2, 13, 14 | live H1 in forensics (011 current H1 differs) | marketing-skills:copywriting (ai-tells) | R12 (specific copy), content T10 | review 1 F14 | COPY-001, -002, -009, SECT-001 |
| P9 | Real, specific product output, staged and cropped | SI | OBS-002-024, OBS-011-008 (illegible UI); OBS-004-012, OBS-014-010, OBS-003-009, OBS-008-009 (fold cut); OBS-016-007; invented data 019, 024, 028, 033 | assets 5; hero 5; layout 2.4; A2 principle 1 | - | - | R10 | review 2 G12 | IMG-001, -002, -003, COMP-005, HERO-006 |
| P10 | Proof near the CTA, scaled to what exists, never fabricated | SI | OBS-024-005, OBS-023-007, OBS-019-011, OBS-006-008, OBS-006-010, OBS-016-027, OBS-009-029, OBS-009-030 | content 1, 5, 12, 13 | - | marketing-skills:cro | R9 | review 1 F14 | HERO-009, COPY-005, -006, -007, IMG-008, SECT-007 |
| P11 | Vary section form and field; at most 3 same anatomy; 1-3 flips | SI (density V, attention WI) | OBS-004-LA-1, OBS-004-LA-2, OBS-014-LA-2, OBS-013-LA-1, OBS-018-LA-1, OBS-018-LA-2; flips 002, 005, 006, 012, 013 | layout 2.4, 2.5, 2.6, 6; color 3.4; A3 P4, P12 | - | impeccable refuse list ("same-size cards of icon plus heading plus text") | R3, R4, R5, R6 | review 1 F7, F13 | COMP-002, -003, -006, -007, SECT-002, COLOR-004 |
| P12 | One container, gutter, radius ladder, grid unit | V | OBS-016-033, OBS-012-041, OBS-013-035, OBS-008-035, OBS-011-LA-1 | color T8; layout 2.1, 2.3; A3 P5 | forensics (Dockset radii ladder in CSS; WorkOS 4/6/12/pill) | better-ui surfaces | - | review 2 G7 | LAYOUT-001, -003, SURF-001, -002 |
| P13 | Asset unity: one medium, one light | SI | OBS-031-006 (mixed medium); REF-014, 019, 017 failures | assets 3 | - | - | R10 | review 2 G7 | ART-003, ILLUS-001..003 |
| P14 | End differently from the body; echo the hero | SI | OBS-002-028, OBS-007-030, OBS-018-032, OBS-011-033, OBS-009-033, OBS-010-031, OBS-013-029, OBS-016-030, OBS-006-034, OBS-005-037, OBS-001-022, OBS-017-023, OBS-012-037, OBS-015-031 | content 6, 12; A1 principle 8; A3 P7; A5 principle 9 | - | - | R6 | review 1 F14 (COPY-003 downgrade) | SECT-006, -008, COPY-003, -014, ART-006 |
| P15 | Complete still, no-JS and reduced-motion states; no voids | V mechanisms, U causes | OBS-005-009, OBS-005-042, OBS-016-012, OBS-012-008, OBS-012-030, OBS-011-015, OBS-011-017, OBS-016-MO-1 | motion 1.3, 10; layout 2.4, 6; engineering 3.3 | forensics (reduced motion 12 of 14; Cluely inline opacity 0; Dockset display:contents) | emil/apple reduced motion | R11 | review 1 F1, F5, F10 | MOTION-001, -010, -012, SPACE-004, HERO-017 |
| P16 | One depth regime; top-lit, layered, tinted shadows | V | OBS-013-025 (mixed regime) | color T6, T7, T9, 5 | forensics and color T7 (WorkOS 5 layers, Cluely 6, Raycast 4, Dockset 3) | apple-design (bigger surface, deeper shadow); better-ui | color 9 (BM shadows) | review 2 G2, G14 | SHADOW-001..005, SURF-002..004 |
| P17 | Every graphic and texture has a job | SI | OBS-019-009, OBS-030-008, OBS-030-009, OBS-031-007; counter OBS-012-009, OBS-012-018, OBS-010-028 | assets 12; color 4, 10 | - | - | R7 | - | ILLUS-002, -004, SURF-007 |
| P18 | Small, short, authored, safe motion | V params (6 sites), U feel | OBS-008-MO-1, OBS-016-MO-1 (specialist) | motion 1.2, 2, 4, 10 | forensics verified motion values (WorkOS 18 px, Cluely 1.25em, Tripsy spring 400/30, Dockset drift, Artec IO) | emil-design-eng, apple-design (reference audit C1-C3), emil choreograph | - | review 1 F8, F9 | MOTION-002..005, -008, -012, -013, INTERACT-001 |
| P19 | Whitespace frames one thing; spacing follows density | V tokens, WI perception | OBS-014-LA-1, OBS-004-LA-1, OBS-018-LA-1, OBS-010-LA-1, OBS-008-LA-1 | layout 2.2, 2.4; A2 principle 12 | source tokens (Cap py-20/lg:py-32; Cluely gap-12/24/32; Artec 68/96/128; Dockset clamp 80-120) | - | layout 2.6 (BM gaps CV 0.04-0.10) | review 1 F5 | SPACE-001, -002, -003, LAYOUT-002 |
| P20 | One deliberate grid break on a calm base | SI | OBS-018-021, OBS-018-023, OBS-007-005, OBS-007-030, OBS-021-004, OBS-015-005, OBS-018-LA-2, OBS-007-LA-1 | A1 principle 7; hero 7 | - | - | R10, R11 | - | HERO-011, COMP-004, IMPL-006 |
| P21 | One dominant primary action; label repeated | SI counts WI | OBS-014-008, OBS-001-007, OBS-005-038, OBS-017-033, OBS-012 CTA grid | hero T3; content 4; A4 principle 13; A2 principle 7 | - | marketing-skills:copywriting (bans "Get Started"; survey conflict) | - | review 2 G8, G9 | HERO-005, -008, -009, -019, NAV-002, COPY-003, -004, A11Y-007 |
| P22 | Atmosphere with a reason and value zones | SI | OBS-029-010, OBS-029-014, OBS-027-010, OBS-032-010, OBS-032-011, OBS-021-004, OBS-029-AS-1 | color 3.5; assets 4.1, 4.2; A6 section 4; hero 8 | - | - | - | review 2 G7 (15 of 28) | ART-004, COLOR-007, HERO-013, SHADOW-005 |
| P23 | Re-author for mobile | GR (declared CSS only) | REF-025 (zoomed desktop) | typography 6; hero 1b; layout 5; engineering | forensics (WorkOS clamp(28,9.2vw,44), Cap, Dockset, Cluely 56, Artec) | - | R11 | review 1 F12; review 2 gap | RESP-001..006, HERO-018, TYPO-018, NAV-007 |
| P24 | Accessibility and performance as gates | V measurements | - | engineering 1, 3, 4.9; color 14 | engineering 1.1-1.5 (WorkOS 909 KB, 99 requests, 326 KB script); focus ring 4.9 | emil, apple (reduced motion, hover gating) | R11 | review 2 G5, G13 | A11Y-001..008, PERF-001..006, IMPL-001, -002, -006, -007 |
| P25 | Light or dark from a use scene; dark tiers | WI (n=2) | OBS-010-003, OBS-010-035, OBS-010-036, OBS-006-003 | color 3.6, 13; typography 4.3 | color T5 Raycast ramp; Dockset 8 and Cap 4 dark rules | impeccable (use scene sentence, "light or dark by category" refused) | - | review 2 G2 | COLOR-008, -012, SURF-006 |
| P26 | Nav as persistent task container; pill is optional | V counts, U effect | OBS-019-007, OBS-023-002, OBS-024-002, OBS-028-003, OBS-029-002, OBS-032-004, OBS-033-002 | hero 4, 10 | - | apple-design (glass nav blur 20 px) vs emil (blur under 20) | - | review 2 adaptability | NAV-001..007 |
| P27 | Pricing and FAQ as short ordered decisions | SI (n=6) | OBS-011-028, OBS-007-027, OBS-018-026, OBS-004-030 | content 6, 11 | - | marketing-skills:pricing, cro | R6 | - | COPY-010, -011, SECT-003, -004 |
| P28 | Honest asset substitution with a slot for the real one | V environment | - | assets 0, 7, 8, 10 | - | installed-skills-survey section 3 (no working image generator) | R10, R12 | review 2 G12 | ART-007, IMG-004, -005, -008 |

## 2. Archetypes

| # | Archetype | Members | Grade | Key evidence |
|---|---|---|---|---|
| 1 | Quiet Product Stage | 002, 011, 014, 024 | SI | OBS-002-024, -026, -028, -030; OBS-011-005, -010, -028; OBS-014-007, -028, -032, -034; OBS-024-005, -014; typography 1b; color T1; layout OBS-014-LA-1, -2 |
| 2 | Sky and Glass Atmosphere | 007, 008, 017, 019, 028, 029, 031, 033 | SI | A6 section 4; color T2-T5, 3.5; hero 8; assets 4.1-4.2; OBS-019-004, -023, -024; OBS-029-004, -005, -010; OBS-008-006, -037; OBS-017-003, -030; OBS-007-013, -033 |
| 3 | Scene as Place | 004, 009, 021, 027, 032 | WI | OBS-004-037, -038; OBS-009-017, -030, -035; OBS-021-004; OBS-027-002, -008, -010; OBS-032-001, -002, -010, -011; assets 3, 4 |
| 4 | Night Stage | 006, 010 | WI | OBS-010-003, -010, -035, -036, -038; OBS-006-003, -008, -010, -025, -037; color 3.6, 13; typography 4.3 |
| 5 | Flat Slab and Paper | 012, 023 | WI | OBS-012-001, -005, -006, -009, -018, -037, -039, -040, -041; OBS-023-006, -007, -008; layout OBS-012-LA-1; contrast computed in this pass (white on #fc3e0c 3.60:1; #111 5.25:1) |
| 6 | Object Stage on Neutral | 001, 013, 015, 016 | SI | OBS-015-005, -009, -011, -014, -029, -031, -032; OBS-001-006, -012, -022, -024; OBS-013-002, -019, -025; OBS-016-007, -008, -030, -033; OBS-016-HE-1, OBS-016-MO-1; assets 3 |
| 7 | Playful World | 003, 005, 018 | WI-SI | OBS-018-004, -021, -023, -031, -037; OBS-003-003, -032, -033; OBS-005-003, -009, -020, -034, -037; layout OBS-018-LA-1, -2 |
| 8-12 | Editorial Luxury, Swiss/Typographic Grid, Playful Maximalist, Documentary Photographic, Technical Blueprint | none | GR | No corpus evidence. Bridges only: 005, 015, 001, 010 (type and mono), 018, 003, 012 (maximalist), 010 and 012 grid (blueprint); baseline warm-paper + eyebrow default (R1-R3) compared with Editorial Luxury |
| - | Selection procedure | - | GR | RED R1-R3, R10; ART-004, ART-007, SURF-005, NAV-001, HERO-001, TYPO-001, COLOR-003; impeccable use-scene rule (installed-skills-survey 2); ADR-001 authority |

## 3. Trend ledger rows to principle

| Trend | Principle | Evidence |
|---|---|---|
| Atmospheric sky | P22 | A6 section 4; color T4, 3.5; assets 4.1; hero 8 |
| Glass cards | P16, P22 | color 4 (alpha .14-.30, blur in 5 of 28); SURF-004, SURF-005 |
| Floating UI widgets | P9 | assets 5; OBS-016-007; OBS-029-005; REF-016 |
| Centred stack | P6, P9 | hero 3, 6; refq tags (centre 29 incl. duplicates; 24 of 28 independent) |
| Two-tone headlines | P6, P8 | typography 4.3; OBS-011-003, OBS-010-010; TYPO-009 |
| Pill nav | P26 | hero 4; review 2 adaptability |
| Product in macOS window | P9 | OBS-003-007, OBS-008-007, OBS-004-037, OBS-018 window |
| Period-terminated headlines | P8 | typography 4.7b; content 1 (11 of 18) |
| Mono eyebrows | P7 | typography 4.5; OBS-015-TY-1; RED R3 |
| Large radii | P12 | color T8 |
| Soft-skeuomorphic blue CTA | P21 | A2 principle 8; OBS-004-010, OBS-003-006, OBS-008-006 |
| Invented round-number proof | P10 | content 13 T5; OBS-033-CO-1 |
| Serif accent | P7 | typography 4.4; forensics cross-site 4 |
| Dark chapter | P11 | OBS-013-LA-1; OBS-002-018; color 3.4 |
| Marquee logo bars | P10 | motion 1.3, 3.5; RED R9 |
| Inline glyph in headline | P8, P20 | OBS-015-009, OBS-018-012, OBS-007-005 |
| Bento grid | P12 | layout 2.3; OBS-011-LA-1 |

## 4. Contradictions to evidence

| C | Evidence used |
|---|---|
| C1 | TYPO-017 and HERO-012 rule text (re-read); color T5; hero 8; OBS-029-EN-1; review 2 G4, G11 |
| C2 | OBS-005-008, OBS-005-009, OBS-005-026; image `research/overviews/REF-005_overview.jpg` viewed in this pass |
| C3 | typography 1b and 4.1; forensics; records `typography.display.weight_est` |
| C4, C5 | hero 1b; typography 1b, 6; review 1 F2; review 2 G1, G6 |
| C7 | layout 2.4, 7; motion 1.3; OBS-011-015, OBS-011-017, OBS-016-MO-1; review 1 F5 |
| C8 | color 3.1-3.3 |
| C9 | color 0 point 5, T9 |
| C10 | hero 6, 7 |
| C11 | layout 2.2, OBS-018-LA-1 |
| C12, C13 | content-rules SECT-002, SECT-003; layout-rules COMP-003, SPACE-003 (instruction text read); content 1; layout 3 |
| C14 | installed-skills-survey conflicts table; typography 4.5, 10; RED R3 |
| C15, C16, C17, C18 | content 1; hero 3 and 6; color T9; assets G7 recount; A6 section 4 |
| C19 | motion 4; reference-skill-audit C2 |
| C20 | color 3.6; review 2 G2 |
| C21 | motion corrections log F1; review 1 F1 |
| C22, C23 | typography 11 and corrections log; live-site-forensics; review 2 note on Cluely |
| C24 | installed-skills-survey section 2 conflicts; ADR-001; reference-skill-audit C4 |

## 5. Method notes for this pass

- Counts of OBS lines by region (891 lines) and keyword families were produced by regex over `research/analysts/A*-batch.md` in this pass (scratch script, not kept); keyword tallies are upper bounds and are used only as rough emphasis indicators.
- Archetype assignment is this pass's clustering judgement over the 28 independent designs; records' own `aesthetic.primary` tags are looser (atmospheric-sky 17 on 33 records, 15 on 28 designs per the colour recount).
- Images viewed in this pass: `research/sheets/corpus-sheet-1..4.jpg` (hero folds of all 33), `research/overviews/REF-005`, `REF-010`, `REF-012`, `REF-018` overviews. No other images were opened; mid-page claims otherwise rest on the analysts' and specialists' records.
- Not re-verified in this pass: all specialist measurements other than the contrast arithmetic for #fc3e0c; source CSS values (taken from the specialists' source reads); WCAG thresholds (general knowledge).
