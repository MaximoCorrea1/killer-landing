# Evidence index

Rule → evidence (generated). Reverse index REF → rules below.

| Rule | Confidence | Evidence |
|---|---|---|
| 3D-001 | STRONG INFERENCE | ../killer-landing/references-db/live-site-forensics.md (Artec, Bevel, Rayon); REF-001, 015; study s.6 · Confidence note: verified media on 3 sites; delivery on REF-001 and REF-015 is UNKNOWN. |
| 3D-002 | STRONG INFERENCE | REF-001 (OBS-001-AS-1), 019, 030, 032; study s.7 experiment `glass3d.html`; A6 glass dissection · Confidence note: own render verified; reference methods inferred. |
| 3D-003 | GENERAL RECOMMENDATION | study s.7 (sky-webgl); three.js and R3F LICENSE (MIT); live-site-forensics (no verified three.js on inspected sites) · Confidence note: practices are general; the licence and the experiment run are verified. |
| 3D-004 | VERIFIED | https://docs.spline.design/basics/community-platform; https://www.spline.design/pricing; https://docs.spline.design/basics/faq.md; REF-005 hypothesis · Confidence note: pages read 2026-12-02 and re-confirmed by the reviewer; the corpus use of Spline is only a WEAK INFERENCE (REF-005). |
| 3D-005 | VERIFIED | study s.7 (`blend\glass.py`, `glass.png`); REF-001, 015; ambientCG and Poly Haven licences (study s.8) · Confidence note: the render ran in this environment; parity with the reference methods is a WEAK INFERENCE. |
| A11Y-001 | GENERAL RECOMMENDATION | OBS-010-EN-1, OBS-010-EN-2 (Raycast h1 = 2, second inside a mock) · study §1.3, §5 Q4, Q7, Q16 · general (WCAG 1.3.1, 2.4.1, 2.4.2, 3.1.1) |
| A11Y-002 | VERIFIED | REF-019 (030 is its re-crop), 027, 028, 029, 031, 033 (OBS-019-004, OBS-027-005, OBS-028-013, OBS-029-004, OBS-030-014, OBS-031-009, OBS-033-003) · REF-005 (OBS-005-008, OBS-005-026) · REF-011 (OBS-011-035) · REF-012 (OBS-012-001) · REF-021, 022, 023, 024 ink heroes (OBS-021-008, OBS-022-005, OBS-023-004, OBS-024-003) · colour study T5, recomputed with one method (OBS-029-CS-2, OBS-033-CS-1, OBS-0 |
| A11Y-003 | GENERAL RECOMMENDATION | study §4.9 (CSS of six sites) · OBS-002-EN-2 (WorkOS #0003) · OBS-010-EN-3 (Raycast box-shadow rings) · motion.md six-site counts (focus-visible 6 of 6) · live-site:rayon (2 in raw HTML, OBS-012-EN-2) · skill:better-layout (scroll-padding) · general (WCAG 2.4.7, 2.4.11, 1.4.11) · live-site:dockset, cluely, cap, workos, raycast, artec (focus-visible counts 6 of 6; Dockset `outline:2px solid var(--f |
| A11Y-006 | GENERAL RECOMMENDATION | OBS-010-EN-1 · OBS-012-EN-2 · OBS-013-EN-1 · OBS-002-EN-1 · OBS-012-EN-1 · REF-011 (OBS-011-005) · general (WCAG 1.1.1, 2.4.4, 4.1.2, 3.3.2) |
| A11Y-007 | GENERAL RECOMMENDATION | RESP-005 · TYPO-014 · general (WCAG 2.5.8, 2.5.5; Apple HIG) |
| A11Y-008 | GENERAL RECOMMENDATION | OBS-010-EN-2 (Raycast fetched HTML) · IMG-002 · general (WCAG 1.3.1, 4.1.2; aria-hidden content must not be focusable) |
| A11Y-009 | GENERAL RECOMMENDATION | WCAG 1.4.4, 1.4.10, 1.4.12 (general, not re-fetched) · references-db/research/typography.md section 6 (source mobile subs) · references-db/research/research-review-1.md coverage gaps · rules/precedence.md tier 1 |
| ANTI-001 | STRONG INFERENCE | references-db/research/RED-baseline-observations.md R1-R10 · workflow/2-design-direction.md step 10 · SKILL.md red-flags table |
| ANTI-002 | STRONG INFERENCE | RED R4, R5, R6 · SECT-003 · references-db/research/installed-skills-survey.md (landing-page skill skeleton is cookie-cutter rhythm) |
| ANTI-003 | STRONG INFERENCE | review/rubric.md dimension 7 · RED R7, R10 · references-db/research/installed-skills-survey.md (no image generator installed) |
| ANTI-004 | STRONG INFERENCE | RED R4, R5, R8 · TYPO-010, TYPO-012 · review/rubric.md taste criterion restraint |
| ANTI-005 | WEAK INFERENCE | RED R7, R10 · review/rubric.md dimensions 2, 7 · HERO-010 (merged into ART-002) |
| ANTI-006 | STRONG INFERENCE | SKILL.md non-negotiable 3 and red-flags table · RED R7, R9, R10 · COPY-007 · ART-007 |
| ART-001 | STRONG INFERENCE | REF-018 (OBS-018-AS-1), REF-015 (OBS-015-AS-1), REF-001 (OBS-001-AS-1), study s.3; RED R1, R2, R10 · Confidence note: pattern across 7 art-directed pages; the written-field mechanism is a recommendation. |
| ART-002 | STRONG INFERENCE | REF-015, 001, 018, 016, 012, 005; RED R7, R10 · RED R7, R10 · signature moves in REF-003, 004, 009, 013, 015, 018 (records) · A1 principle 15 (absorbed from HERO-010) · Confidence note: pattern only; the causal claim is WEAK INFERENCE. |
| ART-003 | STRONG INFERENCE | REF-018 (OBS-018-AS-1), REF-031 (OBS-031-006), REF-014, REF-017, REF-019 (A6 sky dissection). |
| ART-004 | STRONG INFERENCE | REF-019, 028, 029, 031, 033 vs REF-022, 023, 024; A6 batch section 4; tag count `python ../killer-landing/scripts/refq.py tags` · A6 section 4 (trend list) · REF-022, 023, 024 counter-examples · Table 4 field counts (absorbed from HERO-013) · Confidence note: corpus counts describe a curated gallery; the rule rests on the missing job and on trend judgement. |
| ART-007 | GENERAL RECOMMENDATION | RED R7, R10; `../killer-landing/references-db/research/installed-skills-survey.md` section "Image generation: NO working generator found"; study s.10 · Confidence note: honesty requirement, backed by baseline observations. |
| BRAND-001 | STRONG INFERENCE | workflow/1-project-intelligence.md section 1 · SKILL.md non-negotiable 7 · rules/precedence.md tier 2 · RED R1, R2 |
| BRAND-002 | GENERAL RECOMMENDATION | workflow/1-project-intelligence.md section 2 · SKILL.md non-negotiable 8 |
| BRAND-003 | STRONG INFERENCE | workflow/1-project-intelligence.md section 3 · SKILL.md non-negotiable 3 · RED R12 (the baseline's specific copy came from supplied facts) |
| BRAND-004 | STRONG INFERENCE | workflow/2-design-direction.md step 2 · review/rubric.md taste criteria · RED R1, R2 |
| BRAND-005 | STRONG INFERENCE | workflow/2-design-direction.md step 3 · SKILL.md non-negotiable 1 · review/rubric.md dimension 1 |
| BRAND-006 | STRONG INFERENCE | workflow/2-design-direction.md step 5 · SKILL.md non-negotiable 1 · review/rubric.md dimensions 1, 7 · RED R10 |
| BRAND-007 | GENERAL RECOMMENDATION | SKILL.md modes table · workflow/1-project-intelligence.md section 1 · review/correction-loop.md |
| BRAND-008 | STRONG INFERENCE | SKILL.md non-negotiable 1 · workflow/2-design-direction.md gate · rules/precedence.md deliberate exceptions |
| BRAND-009 | GENERAL RECOMMENDATION | workflow/2-design-direction.md step 11 · RED R1, R2 |
| BRAND-010 | STRONG INFERENCE | rules/precedence.md tiers 0-2 · SKILL.md non-negotiable 7 · ART-004 constraint |
| COLOR-001 | STRONG INFERENCE | REF-001..018 (study T1: chromatic % median 13, 14 of 18 at or below 25 %, top-two-slice concentration 63-89 % on 10 pages) · OBS-010-036, OBS-016-034, OBS-012-040, OBS-006-037 · A1/A3/A4/A5 candidate principles 1 |
| COLOR-002 | STRONG INFERENCE | study T1 (accent sectors 8 / 7 / 3 pages with 0 / 1 / 2 at 1 %) · OBS-007-022 · BM-C `styles.css` custom properties (benchmarks/runs/BM-C-baseline) · RED R7 |
| COLOR-003 | STRONG INFERENCE | study T1 modal fields; study s.9 (n=2 baselines) · references-db/research/RED-baseline-observations.md R1, R2 · BM-A/BM-C `css/styles.css` tokens |
| COLOR-005 | STRONG INFERENCE | study T3 · OBS-019-023, OBS-028-014, OBS-033-001 (A6 principle 5) · OBS-007-030, OBS-017-021 |
| COLOR-007 | STRONG INFERENCE | study T2, T4, T5, 3.5 · REF-007 (OBS-007-CS-3), REF-029, REF-031, REF-033, REF-017 (5.4-5.6:1 at L .42-.57) · A6 sky dissection |
| COLOR-008 | STRONG INFERENCE | REF-010 (OBS-010-003, -036, OBS-010-CS-1/2/3/4; source: `pFn2Lq_card` inline styles, `.PWOhDG_windowItemInner`) · REF-006 (OBS-006-009) · REF-002 (OBS-002-019) |
| COLOR-009 | STRONG INFERENCE | study T1, 7.1 · OBS-010-CS-1 (oklch(.139 .005 263)) · source: Cluely oklch scale (apparently Tailwind v4 greys) · general |
| COLOR-010 | STRONG INFERENCE | study 3.7 · OBS-010-036, OBS-016-034, OBS-012-005/006, OBS-006-007, OBS-015-011, OBS-004-016 · A3 P14, A5 principle 1 |
| COLOR-011 | STRONG INFERENCE | REF-004 (OBS-004-015, -020, -023, OBS-004-CS-2) · REF-017 chip colours (OBS-017-030) · A2 principle 4 |
| COLOR-012 | WEAK INFERENCE | study 13 · OBS-016-CS-1, OBS-004-CS-3 · WCAG thresholds (general) |
| COLOR-013 | GENERAL RECOMMENDATION | study 14 (Artec `._displayBlue_hsugr_138`, Cluely `outline-hidden`, Dockset `.license-option input`) · forced-colors behaviour GENERAL |
| COMP-001 | STRONG INFERENCE | REF-013 (OBS-013-LA-1) · REF-012 (OBS-012-LA-1) · REF-018 (OBS-018-LA-1) · A4 principle 2 · A3 OBS-006-010 |
| COMP-002 | STRONG INFERENCE | REF-013 (OBS-013-LA-1) · REF-006 · REF-012 · REF-005 · A3 P4 · A1 candidate 10 · study T1 / 3.4 · REF-002 (OBS-002-018, -030), REF-007, REF-014, REF-015, REF-017, REF-005 (OBS-005-034) · A1 principle 10 |
| COMP-003 | STRONG INFERENCE | REF-014 (OBS-014-LA-2) · REF-004 (OBS-004-LA-1, OBS-004-LA-2) · RED-baseline R3-R6 · A2 principle 3 · A4 principle 5 |
| COMP-004 | STRONG INFERENCE | REF-018 (OBS-018-LA-2, A1 OBS-018-021, -023) · REF-007 (OBS-007-LA-1) · A1 candidate 7 · also (retired HERO-011): OBS-015-HE-1, OBS-021-HE-1, OBS-005-HE-1, OBS-BM-A-HE-1 |
| COMP-005 | STRONG INFERENCE | REF-015 · REF-012 · REF-006 · REF-013 · A2 principle 1 · A4 principle 10 · A5 candidate 2 |
| COMP-006 | STRONG INFERENCE | references-db/research/layout.md table 1 (rows 004, 014, 015, 017) · OBS-004-LA-2 · OBS-014-LA-2 · A3 P12 · A2 principle 3 · also (retired COMP-007): REF-013, REF-012, REF-018, REF-008 |
| COPY-001 | STRONG INFERENCE | REF-002, 003, 004, 014, 016, 017 (specific) vs REF-001, 019, 031, 033 (generic); OBS-031-010, OBS-033-CO-1; study §2; skill:marketing-skills:copywriting SKILL L113 (swap test) |
| COPY-002 | STRONG INFERENCE | REF-002, 016, 024 (strong) vs REF-001, 007, 010, 012, 032 (vague); OBS-032-CO-1; study §3; skill:marketing-skills:copywriting ai-tells (trailing pile-on) · the classification of the 17 subs is the author's; the REF IDs are listed so it can be re-judged |
| COPY-003 | STRONG INFERENCE | REF-002 (OBS-002-028), 007 (OBS-007-002), 008 (OBS-008-034), 009 (OBS-009-031), 010 (OBS-010-031); weakness notes REF-004, 012, 017; study §4; skill:marketing-skills:cro SKILL L62-74 |
| COPY-004 | STRONG INFERENCE | REF-003, 004, 008, 010, 011, 016 (specific); REF-012 (13 labels), 015 (generic); skill:marketing-skills:copywriting SKILL L192-211 |
| COPY-005 | STRONG INFERENCE | REF-024 (OBS-024-005), REF-023 (OBS-023-CO-1), REF-016 (OBS-016-006), REF-013 (OBS-013-005); BM-A NOTES; skill:marketing-skills:cro SKILL L83-103 · hero.md Table 3 modifiers · OBS-013-HE-1 · OBS-023-HE-1 · A6 principle 5 · RED R9, R12 |
| COPY-006 | STRONG INFERENCE | REF-004, 006, 007, 011, 013, 014, 016, 018 (hero proof); REF-009, 016, 018 (human artefact); A4 principle 7; A5 principle 10; A6 principle 5; study §5 |
| COPY-007 | VERIFIED | REF-019, 030, 033 (invented), REF-018 footer (OBS-018-033), BM-A NOTES; skill:marketing-skills:copywriting SKILL L61-70 ("Claims Must Be Supportable") · assets.md s.1 (essential counts) · A5 principle 10 · Pexels licence (assets.md s.8) · A6 trend 3 |
| COPY-008 | STRONG INFERENCE | REF-002, 003, 004, 011, 014, 017, 026; study §9 |
| COPY-009 | STRONG INFERENCE | REF-002, 004, 011, 017 (claims) vs REF-006 (labels); RED R3, R4; A1 principle 2; study §13 T9 |
| COPY-010 | STRONG INFERENCE | REF-003 (FAQ "Do I need to know how to code?"), 004, 014, 016, 009; BM-A FAQ ("How do I know a number is right?"); study §10; skill:marketing-skills:cro SKILL L94-103 |
| COPY-011 | STRONG INFERENCE | REF-003 (OBS-003-021/022), 004 (OBS-004-030), 007 (OBS-007-027), 009 (OBS-009-029), 011 (OBS-011-028), 018 (OBS-018-025); study §11; A1 principle 11 |
| COPY-012 | STRONG INFERENCE | REF-003, 005, 009, 010, 015, 016, 018; RED R3, R4, R12; OBS-BM-CO-1, OBS-BM-CO-2; study §8, §13 T10 |
| COPY-013 | STRONG INFERENCE | REF-019, 031, 032, 033 (OBS-032-CO-1, OBS-033-CO-1), REF-006 (OBS-006-CO-1), RED R3-R4; skill:marketing-skills:copywriting SKILL L96-117 and references/ai-tells.md |
| COPY-014 | STRONG INFERENCE | REF-001, 002, 003, 004, 007, 008, 009, 010, 011, 013, 014, 016, 018; OBS-011-033 (2:1 weakness); study §12 |
| HERO-001 | STRONG INFERENCE | REF corpus counts (references-db/research/hero.md Section 3, Table 3) · OBS-BM-A-HE-1, OBS-BM-C-HE-1 · RED-baseline R1-R3 · A6 section 4 (trend) |
| HERO-002 | STRONG INFERENCE | Table 1 (lines: 1 line x4, 2 lines x21, 3 lines x3) · REF-009 (OBS-009-HE-1) · REF-006, REF-021 · A1 principle 3 · general (reading measure) |
| HERO-003 | STRONG INFERENCE | OBS-BM-A-HE-1 · A4 candidate principle 2 · Table 4 (ratio median 1.95, range 0.4-4.8) · REF-006, REF-008, REF-015 |
| HERO-005 | GENERAL RECOMMENDATION | Table 4 stack statistics · OBS-001-HE-1 · OBS-013-HE-1 · A2 candidate principle 7 |
| HERO-006 | STRONG INFERENCE | Table 4, OBS-004-HE-1, OBS-011-HE-1, OBS-018-HE-1 · A2 candidate principle 1 · A5 principle 2 · REF-013 and REF-009 (soft cut) |
| HERO-007 | GENERAL RECOMMENDATION | OBS-015-HE-1, OBS-005-HE-1, OBS-010-HE-1 (dead space) · OBS-016-HE-1 (counter-evidence: the arrow is a skip link) · A5 principle 2 |
| HERO-008 | GENERAL RECOMMENDATION | A2 principle 7 · A4 principle 13 · Table 3 (consistent with, not proof of, the principle) · OBS-014-HE-1 · OBS-011-HE-1 |
| HERO-012 | STRONG INFERENCE | OBS-007-HE-1, OBS-008-HE-1, OBS-009-HE-1, OBS-019-HE-1, OBS-027-HE-1, OBS-028-HE-1, OBS-029-HE-1, OBS-031-HE-1, OBS-033-HE-1 · OBS-019-004, OBS-027-005, OBS-028-013, OBS-033-003 · REF-021, 022, 023, 024 (ink) · A6 candidate principle 1 · references-db/research/hero.md Section 8 |
| HERO-014 | STRONG INFERENCE | REF-004, 013, 017, 019, 021, 028, 031, 032 · OBS-004-HE-1 · skill:design-review (installed-skills-survey L144) · also (retired LAYOUT-006): REF-013, REF-017, REF-024, OBS-024-001 |
| HERO-015 | STRONG INFERENCE | OBS-006-HE-1, OBS-001-HE-1, OBS-021-HE-1, OBS-BM-A-HE-1, OBS-BM-C-HE-1 |
| HERO-018 | GENERAL RECOMMENDATION | references-db/research/hero.md Section 1b (source mobile sizes) · live-site:rayon, live-site:tripsy · dockset.css `@media (max-width:759px)` · RED R11 · general (mobile heroes) |
| HERO-019 | STRONG INFERENCE | Table 3 · OBS-006-HE-1 (70 px CTA) · references-db/research/hero.md Section 4 (CTA shape bullet, source radii) · engineering.md Section 4.9 (focus-ring values) |
| ILLUS-001 | STRONG INFERENCE | REF-002, 004, 017, 009; study s.8 licence rows (Lucide ISC/MIT, Phosphor MIT, Heroicons MIT, unDraw, Open Peeps CC0, Humaaans CC0) · Confidence note: corpus pattern; the licence readings are verified. |
| ILLUS-002 | STRONG INFERENCE | RED R7; A6 trend 6 (OBS-019-009, OBS-030-008/009, OBS-031-007); REF-012 (OBS-012-009, -018), REF-010, REF-016. |
| ILLUS-003 | STRONG INFERENCE | REF-018, 003, 016 (OBS-018-037, OBS-018-012, OBS-003-033, OBS-016-030); A1 principle 14; study s.7 experiment · Confidence note: archetype-limited. |
| ILLUS-004 | STRONG INFERENCE | REF-005 (OBS-005-AS-1), 012, 016, 019, 030; A6 trend 6 · OBS-012-039, OBS-010-028, OBS-004-024, OBS-017-003, OBS-016-030 · A6 trend 6 (OBS-019-009, OBS-030-008/009, OBS-031-007) (absorbed from SURF-007) · Confidence note: the look is corpus-observed; the opacity ceiling is a general recommendation. |
| IMG-001 | STRONG INFERENCE | study s.1 and s.5; REF-018, 010, 022, 012, 006. |
| IMG-002 | STRONG INFERENCE | REF-002, 011, 018, 026 (OBS-026-008); A1 OBS-002-024, OBS-011-008; A6 trend 3; general (A11Y) · Confidence note: mock legibility rests on the corpus; the accessibility half is general practice. |
| IMG-003 | STRONG INFERENCE | REF-016 (OBS-016-AS-1), 009, 029, 028, 004; A2 principle 1; A5 principle 7. |
| IMG-004 | STRONG INFERENCE | study s.8 (licence pages fetched 2026-12-02 by the specialist; reviewer re-confirmed unDraw, Poly Haven, Spline; Unsplash and Pexels unconfirmed); study s.8.1 (gap); general · Confidence note: licence terms as read: unDraw, Poly Haven and Spline were re-confirmed by the reviewer; Unsplash and Pexels were not independently re-verified (401/403); the process is a general recommendation. |
| IMG-005 | GENERAL RECOMMENDATION | `../killer-landing/references-db/index.md` (identities are third-party); `../killer-landing/references-db/research/installed-skills-survey.md`; general. |
| IMG-006 | STRONG INFERENCE | REF-032, 017, 013, 011 (OBS-011-AS-1), 021; A6 principle 8. |
| IMPL-001 | GENERAL RECOMMENDATION | RED-baseline R3, R4, R5 · COMP-003 · study §4.1 · general |
| IMPL-002 | GENERAL RECOMMENDATION | RED-baseline R1, R2 · emil:emil-design-eng (radius/shadow values) · study §4.2 · general |
| IMPL-003 | GENERAL RECOMMENDATION | skill:better-layout (logical properties, container queries) · skill:emil:emil-design-eng (guards ship with the animation) · study §4.3 · general |
| IMPL-004 | STRONG INFERENCE | live-site:forensics cross-site finding 2 · live-site:bevel (GSAP 3.15.0, Lenis 1.3.23, Script 769 KB: OBS-013-EN-1) · live-site:artec (IO values) · skill:emil:animate ("cheapest tool that works") · skill:gsap-skills:gsap-core · live-site:tripsy (FX Framer spring) · skill:emil:emil-design-eng L500-516 · skill:emil:apple-design L96-105 |
| IMPL-005 | STRONG INFERENCE | live-site:calendly (`.riv` in `astro-island`, WebP posters) · live-site:vovy (`vendor-rive`) · REF-010/013/011 voids · MOTION-001 · general |
| IMPL-008 | GENERAL RECOMMENDATION | live-site:forensics builders table · OBS-010-EN-1, OBS-012-EN-1/EN-2, OBS-013-EN-2, OBS-017-EN-1, OBS-002-EN-1 · general |
| INTERACT-001 | STRONG INFERENCE | live-site:cluely, cap, dockset (S) · skill:emil:apple-design L36-42; emil:emil-design-eng L199-213, L674 |
| INTERACT-002 | VERIFIED | live-site:cluely, raycast, cap, workos, dockset, artec (S: 6 of 6 gate hover) · OBS-012-030 (T3) · skill:emil:emil-design-eng L553-560 · Confidence note: prevalence on 6 of 6 source-read sites; skill-backed. |
| INTERACT-004 | STRONG INFERENCE | OBS-004-017, OBS-003-010, OBS-008-021 (T3) · T3 (9 records: 003, 004, 011, 012, 013, 015, 016, 017, 019) · skill:emil:emil-design-eng L430 (tabs via duplicated list) · general · OBS-012-HE-1, OBS-018-HE-1, OBS-017-HE-1 · REF-004 · A2 candidate principle 11 (absorbed from HERO-016) · Confidence note: usage is corpus-observed; the implementation is a general recommendation. |
| INTERACT-005 | STRONG INFERENCE | live-site:dockset (S: details-content x3, starting-style x2) · T3 (7 records) · skill:emil:emil-design-eng L329-349 |
| INTERACT-006 | STRONG INFERENCE | T1 raycast (scroll frames), artec (counter), OBS-018-010, OBS-004-028 · OBS-011-026, OBS-015-021 (T3) · skill:emil:emil-design-eng L89; emil:choreograph L121-125 |
| INTERACT-007 | STRONG INFERENCE | T1 cap (scroll strip), bevel, dockset · OBS-014-001, OBS-003-001 (nav pill) · skill:emil:apple-design L179-197 |
| INTERACT-008 | STRONG INFERENCE | live-site:raycast (FX Embla) · OBS-010-015, OBS-013-028, OBS-026-005, OBS-006-041 (T3) · skill:emil:apple-design L44-59, L153-162 · general |
| INTERACT-009 | STRONG INFERENCE | live-site:dockset (S) · skill:emil:emil-design-eng L160-195, L578-582 · skill:emil:apple-design L84-106 · Confidence note: verified on Dockset only; archetype-limited. |
| LAYOUT-001 | STRONG INFERENCE | references-db/research/layout.md table 1 · source CSS (VERIFIED as declared): WorkOS `--container-width:1200px`, Raycast `--container-width:1204px`, Cluely max-w-7xl 1280 minus 2 x 32 = 1216, Artec 1240 minus 2 x 40 = 1160, Dockset `.page-shell` 1080, Tripsy 1000 · REF-014 (OBS-014-LA-1) · REF-008 (OBS-008-LA-1) · REF-012 (OBS-012-LA-1) · A2 principle 2 · A3 P5 |
| LAYOUT-003 | STRONG INFERENCE | REF-011 (OBS-011-LA-1) · REF-003, 007, 012, 014, 016, 018 (grid.py bands) · A3 P5 · A5 candidate 3 |
| LAYOUT-004 | WEAK INFERENCE | references-db/research/layout.md section 2.3 (grid.json: REF-002, 003, 007, 008, 011, 012, 013, 017, 018) · observed |
| LAYOUT-005 | WEAK INFERENCE | REF-017 (OBS-017-LA-1) · REF-003 · REF-012 · REF-015 · A3 P9, P12 |
| MOTION-001 | VERIFIED | live-site:artec (S: `[data-motion] ... :not([data-seen])` armed in the IO callback, under no-preference) · counter-example live-site:cluely (S, `cluely.html`: `<div id="download-button" style="opacity:0;transform:translateY(16px)">` hides the primary CTA in the served HTML until script reveals it; reveal time unknown, bundle not read) · OBS-011-017, OBS-005-042, OBS-016-012, OBS-015-018 (T3) · OBS |
| MOTION-002 | STRONG INFERENCE | live-site:workos, cluely, dockset, artec, raycast, cap (S, easing recount in ../killer-landing/references-db/research/motion.md 1.2) · skill:emil:emil-design-eng L110-135 · ../killer-landing/references-db/research/motion.md 2.1-2.2 |
| MOTION-003 | STRONG INFERENCE | live-site:workos (.8 s, (.16,1,.3,1)), cluely (.55 s) (S) · ../killer-landing/references-db/research/motion.md 2.4 (calc) · skill:emil:emil-design-eng L75, L133, L135 · Confidence note: the curve calculation is exact; "feels fast" is perceptual. |
| MOTION-004 | STRONG INFERENCE | live-site:workos (S: .08/.12/.16 s), cluely (S: 0-.4 s words, divider 1.0 s and H2 sub-copy 1.2 s fade-ups; the CTA is not part of this chain, it is JS-revealed), raycast (S: 0/.2/.35/.5 s) · T1 frames of tripsy, cluely, raycast, workos (order only) · skill:emil:choreograph L26-28, L74-75 |
| MOTION-005 | STRONG INFERENCE | live-site:cluely, workos, cap, artec, raycast (S) · skill:emil:emil-design-eng L217-232 |
| MOTION-006 | STRONG INFERENCE | live-site:artec (FX + S: rootMargin/threshold, .9 s soft-out) · OBS-007-MO-1 · T3 (12 records with unfired reveals) · Confidence note: values read on Artec only. |
| MOTION-007 | STRONG INFERENCE | live-site:cluely (FX + S) · live-site:artec (S) · OBS-008-MO-1 · T1 cluely vs cluely-rm · Confidence note: 2 sites; the accessibility handling is a general recommendation. |
| MOTION-008 | STRONG INFERENCE | live-site:dockset (FX + S) · live-site:vovy (FX bloom) · live-site:cap (S: ht-cursor-drift 5 s) · OBS-016-MO-1 (T1) · skill:emil:apple-design L213 · Confidence note: verified on Dockset; the range is generic. |
| MOTION-009 | VERIFIED | live-site:cluely, cap, dockset (S) · live-site:calendly, dusk-bot (FX) · OBS-018-022, OBS-007-015 (T3) · Confidence note: 4 sites. |
| MOTION-010 | STRONG INFERENCE | live-site:bevel (FX + S: ScrollTrigger scrub, Lenis default) · OBS-011-017, OBS-005-019, OBS-001-010 (T3) · OBS-016-MO-1 · OBS-013-MO-1 (T1) · Confidence note: library presence verified on Bevel only; the runway guidance is inferred. |
| MOTION-011 | STRONG INFERENCE | live-site:artec (S) · live-site:calendly, vovy (FX Rive) · OBS-013-MO-1 (T1 AbortError) · OBS-011-026, OBS-015-021 (T3) · OBS-012-HE-1 · A1 candidate principle 13 · A3 P10 · A4 principle 12 · A5 principle 12 · live-site:rayon (`hero-video-mobile.mp4`) (absorbed from HERO-017) · Confidence note: the pattern and the AbortError were observed; the saveData gating is verified only on Artec. |
| MOTION-012 | VERIFIED | live-site:cluely (FX + S), dockset, artec, workos (S 7 rules), raycast (S 12) · T1 cluely vs cluely-rm · skill:emil:apple-design L207-224, emil:emil-design-eng L533-560, emil:choreograph L127 · live-site:forensics (reduced-motion counts per site) · OBS-TOOL-EN-2 · general (WCAG 2.2.2, 2.3.3) (absorbed from A11Y-004) · Confidence note: corpus prevalence; the rule itself is skill-backed. |
| MOTION-013 | STRONG INFERENCE | live-site:raycast (S: `transition: all` x17), cluely, cap, workos, artec (S: Tailwind `transition-property:all`), dockset (S: 0) · skill:emil:animation-performance L47-53, L158-172; emil:emil-design-eng L481-516, L674 · skill:emil:emil-design-eng (lines 482-528, 322) · skill:emil:apple-design (line 193) (absorbed from PERF-005) · Confidence note: skill-backed; the `transition: all` counts are from |
| NAV-001 | STRONG INFERENCE | Table 3, nav table in references-db/research/hero.md Section 4 · A6 candidate principle 14 (trend) · A4 contrasts |
| NAV-002 | STRONG INFERENCE | Table 3 · OBS-023-HE-1 · OBS-024-HE-1 · OBS-014-HE-1 |
| NAV-003 | STRONG INFERENCE | Nav table (references-db/research/hero.md Section 4) · OBS-003-HE-1 · OBS-015-HE-1 · OBS-013-HE-1 |
| NAV-004 | STRONG INFERENCE | OBS-007-HE-1, OBS-008-HE-1, OBS-009-HE-1 · skill:emil:apple-design L179-197, L207-224 · reference-skill-audit |
| NAV-005 | STRONG INFERENCE | OBS-003-HE-1, OBS-010-HE-1, OBS-012-HE-1, OBS-013-HE-1, OBS-014-HE-1, OBS-015-HE-1, OBS-023-HE-1, OBS-024-HE-1 |
| NAV-007 | GENERAL RECOMMENDATION | Table 3 (14 of 17 carry a CTA) · general |
| PERF-001 | GENERAL RECOMMENDATION | study §1.1, §1.7 (OBS-013-EN-1, OBS-012-EN-2, OBS-017-EN-1, OBS-010-EN-1, OBS-002-EN-1, OBS-TOOL-EN-1) · benchmarks BM-A 175 KB, BM-C 194 KB · general (Lighthouse profile, LCP threshold) |
| PERF-002 | GENERAL RECOMMENDATION | OBS-012-EN-1, OBS-013-EN-2, OBS-002-EN-1 (raw-HTML counts, study §1.5) · general (web.dev guidance, recalled, not fetched) · live-site-forensics.md media column · assets.md s.4.3, s.7 (measured weights) · PIL feature check |
| PERF-003 | GENERAL RECOMMENDATION | study §1.5, §1.7 · OBS-012-EN-1 · OBS-002-EN-1 · general |
| PERF-004 | GENERAL RECOMMENDATION | OBS-012-EN-1 (Rayon markup) · OBS-013-EN-1/EN-2 (Bevel) · live-site:artec (8 `.mp4`) · skill:emil:apple-design (full-viewport moving backgrounds, reduced-motion) · general |
| PERF-006 | GENERAL RECOMMENDATION | OBS-013-EN-1 · OBS-017-EN-1 · study §1.3 · general |
| QA-001 | VERIFIED | workflow/6-visual-qa.md section 1 · RED R11 · OBS-TOOL-EN-1 (shared-cache contamination) · scripts/capture.py usage |
| QA-002 | STRONG INFERENCE | workflow/6-visual-qa.md section 3 · SKILL.md non-negotiable 4 and red-flags table |
| QA-003 | VERIFIED | RED R11 · workflow/6-visual-qa.md section 2 · scripts/capture.py (exit code 0 on failed checks) · OBS-TOOL-EN-1 to 3 · IMPL-007 (moved here) |
| QA-004 | STRONG INFERENCE | OBS-016-MO-1, OBS-X-MO-1 · references-db/research/layout.md section 2.4 (voids; cause UNKNOWN until re-captured) · SPACE-004 and MOTION-015 (merged here) |
| QA-005 | STRONG INFERENCE | SKILL.md non-negotiables 2 and 4, common mistakes · workflow/6-visual-qa.md section 5 · review/reviewer-brief.md procedure step 6 |
| QA-006 | STRONG INFERENCE | scripts/capture.py report fields · A11Y-003 (WorkOS ring 1.61:1 passes `focus_pass`) · references-db/research/engineering.md section 5 (extension request, not implemented) |
| QA-007 | GENERAL RECOMMENDATION | SKILL.md workflow table and "If you cannot spawn agents" · review/reviewer-brief.md (builder's report is claims, not evidence) |
| RESP-001 | GENERAL RECOMMENDATION | live-site:tripsy (Framer breakpoints) · source CSS shows no shared breakpoint (Raycast 420/720, Cap 640/1024, Artec 768/1100, Cluely 768/1024, Dockset 759, Tripsy 1199) · OBS-025-LA-1 (REF-025 not mobile) · general |
| RESP-003 | GENERAL RECOMMENDATION | REF-009 · REF-005 · REF-011 (bento) · general |
| RESP-004 | GENERAL RECOMMENDATION | live-site:rayon (hero-video-mobile.mp4) · REF-014 hero · REF-016 · general |
| RESP-005 | STRONG INFERENCE | references-db/research/layout.md section 5 (source table) · general |
| RESP-006 | VERIFIED | RED-baseline R11 · OBS-BM-EN-1 (t1 fail, t2 pass) · BM-C-baseline capture/report.md line 7 · REF-018 (OBS-018-LA-2) · REF-007 (OBS-007-LA-1) · general |
| REVIEW-001 | STRONG INFERENCE | SKILL.md non-negotiable 5 and red-flags table · review/reviewer-brief.md · references-db/research/research-review-1.md, research-review-2.md |
| REVIEW-002 | STRONG INFERENCE | SKILL.md core principle and red flags · review/correction-loop.md steps 3, 6 |
| REVIEW-003 | STRONG INFERENCE | review/reviewer-brief.md procedure · review/rubric.md thresholds · review/report-template.md |
| REVIEW-004 | STRONG INFERENCE | review/correction-loop.md |
| REVIEW-005 | STRONG INFERENCE | review/correction-loop.md "Escalation" · SKILL.md red-flags table |
| REVIEW-006 | STRONG INFERENCE | review/rubric.md verdict thresholds · review/correction-loop.md "Approved with documented limitations" |
| REVIEW-007 | STRONG INFERENCE | rules/precedence.md "Deliberate exceptions" and tiers |
| REVIEW-008 | GENERAL RECOMMENDATION | review/reviewer-brief.md "Which review" and prompt template |
| SECT-001 | STRONG INFERENCE | REF-003, 005, 008, 009, 011, 013, 014, 015, 017, 018, 024-026; RED R3-R6; study §7 |
| SECT-002 | STRONG INFERENCE | REF-004 (OBS-004-036), 014 (OBS-014-032), 015, 017 (OBS-017-017); A1 principle 7; A2 principle 3; RED R3-R5; study §6 |
| SECT-003 | STRONG INFERENCE | REF-001 to 018 section data (study §6); A2, A5 cross-references; installed-skills-survey L127 (landing-page skeleton is content coverage, not layout) · layout.md table 1 (effective length median 9,620 px; the longest pages lean on repeated modules or scene breaks) |
| SECT-004 | STRONG INFERENCE | REF-003, 004, 006, 007, 008, 011, 016, 018 (study §6, §10); BM-A (6 questions: connect, change systems, training, accuracy, setup, card) |
| SECT-005 | WEAK INFERENCE | REF-009, 013, 014, 015 (weakness notes); REF-004 mid-page banner; GENERAL RECOMMENDATION for the 3-viewport number |
| SECT-006 | STRONG INFERENCE | REF-003 (OBS-003-028), 006 (OBS-006-034), 007 (OBS-007-032), 015 (OBS-015-031), 016 (OBS-016-030), 018 (OBS-018-032, -033), 009 (OBS-009-032, -033), 005 (OBS-005-037), 013 (OBS-013-029), 010 (OBS-010-031); A3 P7; A4 principle 11; study §12 |
| SECT-007 | STRONG INFERENCE | REF-004, 006, 007, 009, 010, 012, 013, 014, 016; A4 principle 7; A5 principle 10; study §5 |
| SECT-008 | STRONG INFERENCE | REF-002, 003, 007, 008, 009, 010, 011, 013, 014, 018; A1 principle 8; A2 principle 10; A5 principle 9 · A3 P7 · REF-016 (OBS-016-030), REF-006 (OBS-006-034), REF-005 (OBS-005-037) |
| SECT-009 | WEAK INFERENCE | REF-005 (OBS-005-008 to -011, -021, -038, -043), 015 (OBS-015-009), 018 (OBS-018-012), 016, 003; study §8; A3 P10 |
| SHADOW-001 | STRONG INFERENCE | study T9 (recounted over S28) · OBS-013-025, OBS-015-011, OBS-016-033, OBS-012-041 · records `surfaces.shadows` (28 independent) |
| SHADOW-002 | STRONG INFERENCE | OBS-015-CS-1, OBS-007-CS-1, OBS-004-CS-1, OBS-019-CS-1 · source: Vovy `0 18px 48px -16px`, WorkOS ladder, Dockset inset highlights, Cluely keycaps · skill:better-ui surfaces.md (general) |
| SHADOW-003 | VERIFIED | study T6, T7, 7.3 · OBS-007-CS-1, OBS-004-CS-1, OBS-015-CS-1 · source: WorkOS five layers, Cluely six, Raycast four, Dockset three |
| SHADOW-004 | STRONG INFERENCE | OBS-019-CS-1 · source T7 (6 of 7 sites with a readable drop-shadow colour tint it) · OBS-004-CS-1 (faint cool cast) |
| SHADOW-005 | STRONG INFERENCE | live-site:vovy (ht-bloom keyframes, `references-db/live-site-forensics.md`) · source T7 (Cap, Raycast) · OBS-006-007, OBS-008-010, OBS-003-013, OBS-010-031, OBS-011-034 |
| SPACE-001 | STRONG INFERENCE | references-db/research/layout.md table 1 and section 2.2 (source tokens, VERIFIED as declared) · A2 principle 12 · A3 batch numbers · observed |
| SPACE-002 | STRONG INFERENCE | references-db/research/layout.md section 2.2 (OBS-018-LA-1, OBS-010-LA-1) · RED-baseline R3 · base.py gaps · A2 principle 12 |
| SURF-001 | STRONG INFERENCE | study T8 · OBS-013-035, OBS-016-033, OBS-012-041, OBS-008-035 · source: Dockset 5/6/8/10/12, Raycast 4/6/8/10, WorkOS 4/6/12/pill · skill:better-ui surfaces.md (concentric radius, general) |
| SURF-002 | VERIFIED | REF-016 (OBS-016-033), REF-025 (OBS-025-013), REF-001 (OBS-001-026), REF-003 (OBS-003-016) · A1 shared pattern 5 |
| SURF-003 | VERIFIED | 17 of 28 designs with 1 px hairlines · OBS-010-CS-1 (#29272a on #0e0c0f) · OBS-001-026 (#dde0e5) · source T7 (Vovy, Raycast, WorkOS, Cap, Dockset) |
| SURF-004 | STRONG INFERENCE | OBS-019-CS-2, OBS-029-CS-1 · source: WorkOS `.atlas-badge`, Vovy `.glass-panel`, Dockset reduced-transparency rules · skill:emil:apple-design L179-197, L207-224 (blur 20 px, saturate 180 %, no light-on-light, reduced-transparency) · skill:emil:apple-design (plugin copy lines 207-224) · study §4.9 of engineering.md (forced-colors rules on 3 of 6 sites) · OBS-012-001 (1.06:1 nav pill) · skill:emil:e |
| SURF-005 | STRONG INFERENCE | study T9 and 4 · A6 trend list (OBS-019-007, OBS-023-002, OBS-029-002, OBS-033-002, OBS-019-025..027) · REF-005 (OBS-005-032), REF-010, REF-008 |
| SURF-006 | STRONG INFERENCE | study T7 Raycast rows · OBS-010-CS-1, OBS-010-CS-3, OBS-010-CS-4 · OBS-002-019 · OBS-015-011, OBS-015-014 · skill:better-ui surfaces.md (dark ring) |
| TYPO-001 | STRONG INFERENCE | references-db/research/RED-baseline-observations.md R1, R3, R8 · REF-002, 004, 010, 015, 016, 018 (five distinct systems) · references-db/research/typography.md section 3 |
| TYPO-002 | STRONG INFERENCE | REF-004, 010, 015, 016, 017, 018 · live-site:forensics (median 3 loaded families per page) · A4 candidate principle 4 |
| TYPO-003 | STRONG INFERENCE | references-db/research/typography.md section 1b (7 source sites: sizes, sub sizes; source CSS workos.css `max(36px,65.28*var(--design-px))`, cap.css `clamp(34px,4.4vw,60px)`, Cluely h1 `text-[56px] lg:text-[80px]`, dockset.css `clamp(54px,6.3vw,80px)`) · REF-001…018 stills (median 80, IQR 65-100, min 52, max 190; WEAK) · OBS-014-034 · OBS-019-014 · references-db/research/typography.md section 1 an |
| TYPO-004 | STRONG INFERENCE | references-db/research/typography.md section 1b (WorkOS, Cap, Cluely, Tripsy, Raycast, Dockset, Artec CSS; OBS-002-TY-2, OBS-004-TY-2, OBS-007-TY-2, OBS-008-TY-3, OBS-010-TY-2, OBS-014-TY-3, OBS-016-TY-2) · REF-001, 003, 011, 013, 017 stills (leading only; WEAK) · A6 candidate 2 |
| TYPO-005 | STRONG INFERENCE | REF-001…018 · own measure OBS-002-TY-1, OBS-011-TY-1, OBS-013-TY-1, OBS-017-TY-1 · references-db/research/typography.md section 5 (authored breaks on 4 of 7 source sites) · A6 (headline measure 30-55 % in concepts) |
| TYPO-006 | STRONG INFERENCE | references-db/research/typography.md section 1b (7 source ratios) · REF-002 (OBS-002-032) · REF-007 (OBS-007-016) · REF-011 (OBS-011-012/018) · REF-014 (OBS-014-034, partly contradicted by source) · REF-019 (OBS-019-014) · references-db/research/typography.md section 4.2 |
| TYPO-007 | STRONG INFERENCE | OBS-TY-sub (REF-002, 003, 004, 008, 011, 013, 014, 016, 017, 018, 023) · source max-widths WorkOS 25.3em, Cap 660 px, Artec 610 px, Cluely 560 px, Dockset 400-460 px (references-db/research/typography.md 4.8) · references-db/research/typography.md section 4.8 |
| TYPO-008 | STRONG INFERENCE | REF-002, 009, 010, 013, 015, 016, 017 · REF-005 · REF-014 · REF-024 (OBS-024-004) · A6 section 1 · OBS-TY-contrast (REF-015 #777 on #f9f9f9 = 4.25 fails) · general (WCAG 1.4.3) · also (retired LAYOUT-002): REF-009 |
| TYPO-009 | STRONG INFERENCE | REF-011 (OBS-011-003, OBS-011-TY-1) · REF-010 (OBS-010-010, OBS-010-TY-1, source `.byiPLG_titleContainer`) · REF-013 (OBS-013-020) · A1 candidate principle 3 |
| TYPO-010 | STRONG INFERENCE | REF-004 (OBS-004-008, -038) · REF-016 (OBS-016-035) · REF-008 (OBS-008-037) · REF-017 (OBS-017-031) · REF-009 (OBS-009-021) · RED R8 |
| TYPO-011 | STRONG INFERENCE | REF-015 (OBS-015-013, -033, OBS-015-TY-1) · REF-010 (OBS-010-019, -029, OBS-010-TY-1) · REF-018 (OBS-018-036) |
| TYPO-012 | STRONG INFERENCE | RED R3, R4 · REF-015 (OBS-015-033) · REF-010 (OBS-010-019) · REF-016 (OBS-016-025) |
| TYPO-013 | STRONG INFERENCE | REF-008 (OBS-008-025, OBS-008-TY-1) · REF-006 (OBS-006-025) · REF-025 (OBS-025-006) · REF-026 (OBS-026-003) · REF-033 (OBS-033-003) · REF-004, 018 pricing numerals 44-56 px |
| TYPO-014 | STRONG INFERENCE | REF-002, 004, 011 (OBS-TY-nav) · REF-001 (OBS-001-002) · REF-003 (OBS-003-025) · REF-007 (OBS-007-018) · REF-017 (OBS-017-023) · REF-008 (OBS-008-023) |
| TYPO-015 | STRONG INFERENCE | REF-001…018 counts · OBS-002-032 · OBS-016-035 · OBS-018-004 |
| TYPO-016 | STRONG INFERENCE | references-db/research/typography.md section 1b (7 source weights) · REF-001…018 still weight estimates (WEAK) · REF-027, 029, 031 (A6) |
| TYPO-018 | STRONG INFERENCE | references-db/research/typography.md section 1b/6 (CSS of WorkOS `clamp(28px,9.2vw,44px)` and `--design-px`, Cap `clamp(34px,4.4vw,60px)`, Cluely 56/80, Raycast 36/48/64, Artec `clamp(38px,10.4vw,44px)`/60/72, Dockset `clamp(54px,6.3vw,80px)`) · OBS-022-TY-1 / OBS-022-TY-2 (retracted reading) · general · also (retired RESP-002): OBS-025-LA-1 · also (retired HERO-004): OBS-022-HE-1 |
| TYPO-019 | STRONG INFERENCE | REF-005 (OBS-005-003) · REF-006 (OBS-006-038) · REF-015 (OBS-015-004, OBS-015-TY-2) · REF-018 (OBS-018-023, -024) · A1 candidate 15 |
| TYPO-020 | VERIFIED | REF-003 (OBS-003-030) · REF-014 (OBS-014-005; UNRESOLVED, see OBS-014-TY-3) · A2 candidate 13 · web: URLs above · also (retired TYPO-023): OBS-002-TY-1, OBS-002-TY-2 |
| TYPO-021 | GENERAL RECOMMENDATION | forensics (loaded families) · nextjs.org docs (variable fonts recommended; conservative multiple fonts) · fontsource.org pages (variable/static status) |
| TYPO-022 | VERIFIED | web URLs above · live-site:forensics cross-site finding 4 (commercial brand grotesques with free equivalents on the same sites: Inter, Geist, General Sans, Instrument Sans, Open Runde) |
| TYPO-024 | STRONG INFERENCE | REF-007 (OBS-007-005) · REF-003 (OBS-003-003) · REF-018 (OBS-018-004) · REF-019 (OBS-019-005) |

## REF → rules

| REF | Rules |
|---|---|
| REF-001 | 3D-001, 3D-002, 3D-005, ART-001, COLOR-001, COPY-001, COPY-002, COPY-014, MOTION-001, SECT-003, SURF-002, TYPO-003, TYPO-004, TYPO-005, TYPO-014, TYPO-015, TYPO-016 |
| REF-002 | COLOR-008, COMP-002, COPY-001, COPY-002, COPY-003, COPY-008, COPY-009, ILLUS-001, IMG-002, LAYOUT-004, SECT-008, TYPO-001, TYPO-006, TYPO-007, TYPO-008, TYPO-014 |
| REF-003 | ART-002, COPY-004, COPY-010, COPY-011, COPY-012, LAYOUT-003, LAYOUT-005, SECT-001, SECT-004, SECT-006, SURF-002, TYPO-014, TYPO-020, TYPO-024 |
| REF-004 | COLOR-011, COMP-003, COPY-003, COPY-006, HERO-014, INTERACT-004, SECT-002, SECT-005, SECT-007, TYPO-002, TYPO-010, TYPO-013 |
| REF-005 | 3D-004, A11Y-002, COMP-002, ILLUS-004, MOTION-001, RESP-003, SECT-008, SECT-009, SURF-005, TYPO-008, TYPO-019 |
| REF-006 | COLOR-008, COMP-002, COMP-005, COPY-009, COPY-013, HERO-002, HERO-003, SECT-008, TYPO-013, TYPO-019 |
| REF-007 | COLOR-007, COMP-002, COMP-004, RESP-006, TYPO-006, TYPO-014, TYPO-024 |
| REF-008 | COMP-006, HERO-003, LAYOUT-001, SURF-005, TYPO-010, TYPO-013, TYPO-014 |
| REF-009 | COPY-006, HERO-002, HERO-006, RESP-003, SECT-005, TYPO-008, TYPO-010 |
| REF-010 | COLOR-008, ILLUS-002, IMPL-005, SURF-005, TYPO-009, TYPO-011, TYPO-012 |
| REF-011 | A11Y-002, A11Y-006, LAYOUT-003, MOTION-001, RESP-003, TYPO-006, TYPO-009 |
| REF-012 | A11Y-002, COMP-001, COMP-002, COMP-005, COMP-006, COPY-004, ILLUS-002, LAYOUT-001, LAYOUT-005 |
| REF-013 | COMP-001, COMP-002, COMP-005, COMP-006, COPY-005, HERO-006, HERO-014, TYPO-009 |
| REF-014 | ART-003, COMP-002, COMP-003, LAYOUT-001, RESP-004, TYPO-006, TYPO-008, TYPO-020 |
| REF-015 | 3D-001, ART-001, ART-002, COMP-002, COMP-005, HERO-003, LAYOUT-005, MOTION-001, TYPO-008, TYPO-011, TYPO-012, TYPO-019 |
| REF-016 | COPY-005, ILLUS-002, IMG-003, MOTION-001, RESP-004, SECT-008, SURF-002, TYPO-010, TYPO-012 |
| REF-017 | ART-003, COLOR-007, COLOR-011, COMP-002, HERO-014, LAYOUT-005, MOTION-001, TYPO-010, TYPO-014 |
| REF-018 | ART-001, ART-003, COMP-001, COMP-004, COMP-006, COPY-007, ILLUS-003, IMG-001, RESP-006, TYPO-011, TYPO-019, TYPO-024 |
| REF-019 | A11Y-002, ART-003, ART-004, COPY-007, COPY-013, TYPO-006, TYPO-024 |
| REF-021 | A11Y-002, HERO-002, HERO-012 |
| REF-022 | ART-004 |
| REF-023 | COPY-005 |
| REF-024 | COPY-005, HERO-014, TYPO-008 |
| REF-025 | RESP-001, SURF-002, TYPO-013 |
| REF-026 | TYPO-013 |
| REF-027 | TYPO-016 |
| REF-029 | COLOR-007 |
| REF-031 | ART-003, COLOR-007 |
| REF-032 | IMG-006 |
| REF-033 | COLOR-007, TYPO-013 |
