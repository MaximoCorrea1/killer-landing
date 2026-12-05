# GATE 3 — Independent research review, part 2 (hero, color-surfaces, assets, engineering)

Reviewer: fresh-context `reviewer` agent (read-only), 2026-12-02; hit its turn limit and reported on what it had verified (partial, with a NOT CHECKED list). Transcribed by the orchestrator.

## Verdicts
Hero PASS WITH FIXES · Color-surfaces PASS WITH FIXES · Assets PASS WITH FIXES · Engineering PASS WITH FIXES. Overall: fix first.

## Findings (files under research/specialists/)

| ID | Location | Sev | Issue / evidence | Required fix |
|---|---|---|---|---|
| G1 | hero.md:60,147; HERO-004 Why | HIGH | "Type scales with viewport (3.56 % vs 3.59 %)" repeats review 1's misread: WorkOS H1 = max(36px, 65.28·design-px), design-px = min(1px, 100vw/1333, max(100svh/1024, .85px)) — height-driven, inert above 1333 px width; Cap clamp(34px,4.4vw,60px) stops at 1364 px; Cluely H1 fixed `text-[80px]` at lg | Retract the evidence; keep a clamp only as a recommendation |
| G2 | color-surfaces.md:172,244; SURF-006, COLOR-008 | HIGH | Raycast "0 30px 50px /.40 black drop" is not hero-object framing: it sits inline on 11 extension-store cards with brand radial gradients and tinted glows — the shipped dark page uses card shadows at alpha .4-.5, breaking SURF-006's own anti-pattern/validation ("no card drop shadow above .10 on dark") | Reattribute; re-derive the rule |
| G3 | hero.md:142,195-209; HERO-007 | HIGH | Dockset is a pinned scroll stage (.hero-scroll 260svh, sticky 100svh stage, particles settle, then .hero-copy opacity 0 via data-settled); "fits one screen; arrow because nothing crosses the fold" and the "orbit" pattern are stills inferences | Mark B/016 motion-dependent; drop the arrow causation |
| G4 | cross-file | HIGH | H1 contrast threshold conflicts: HERO-012 and TYPO-017 say 4.5 (3.0 floor); COLOR-006, ART-005, A11Y-002 say 3:1 large text. TYPO-017 says Cluely H1 "passes" — measured 2.96 (line 1) / 2.50 (line 2): fails 3:1 | One value; correct TYPO-017 |
| G5 | engineering.md:11,79; A11Y-001; IMPL-008 | MED | Raycast's second h1 ("Meeting notes") sits inside the HTML-built product editor demo — a semantics conflict between IMG-002 (build mocks as semantic DOM) and the h1Count==1 gate; raw HTML does have 2 h1, contrary to the doc | Mocks use div role=img or demoted headings |
| G6 | HERO-004 vs HERO-018, TYPO-003 | MED | Three H1 clamps disagree (390 px: 40 vs ~37 px; 1440: 62 vs ~69 px); source mobile sizes exist (Cluely 56, Dockset 40-68, WorkOS 28-44) unused; HERO-018 "34-44 px" unsupported | Reconcile from source |
| G7 | color, assets, ART-004 | MED | "of 33" counts triple-count Gabrun (019/020/030) and double-count 024/025 and 002/022; hero uses 28 independent designs; sky "17 of 33" vs "14 of 28"; SHADOW-001 regimes (10 of 33, all sky) inflated | Recount over independent designs |
| G8 | hero.md:317-326; HERO-008 | MED | Decision-table rows for finance/enterprise/health and long-word languages have no corpus evidence; HERO-008 MUST bundles "nav CTA mirrors" (11/17) and "0 of 28 have 3+" from a curated sample | Downgrade to SHOULD or label GENERAL |
| G9 | HERO-003, HERO-010 | MED | Subjective validations (squint test, "reviewer cannot confuse"); bbox ratio ±15 %; memorable-vs-generic argument compares n=2 baselines with hand-picked best heroes (survivorship; no generic heroes in corpus) | State it; add machine checks |
| G10 | COLOR-001/002 | MED | Thresholds calibrated on all pixels incl. product screenshots; validation says "outside screenshots" | Recalibrate or note |
| G11 | contrast figures | LOW | Same text, different methods: REF-027 2.99 median vs 2.35 worst-5 %; REF-007 4.23 vs 4.59; REF-029 4.16/4.49/4.45; rules mix medians with worst-percentile validation | Report both; one method in rules |
| G12 | assets.md:116-122; IMG-007 | LOW | "Measured weights" (27 KB, 8 KB) are smooth synthetic content — not a budget basis. Licences verified: unDraw AI-training ban, Poly Haven CC0, Spline watermark-free is paid; Unsplash/Pexels pages returned 401/403 — unverified by reviewer | Caveat weights; keep licence claims cited |
| G13 | PERF-001; IMPL-006; IMPL-005 | LOW | Budgets (1500 KB, 250 KB script, 60 requests) uncalibrated — even WorkOS (lightest) has 99 requests, 326 KB script; BM-C overflow reproduced as scrollWidth only; IMPL-005 uses an unpinned CDN import | Calibrate/label budgets; pin versions |
| G14 | SHADOW-002 | LOW | "All x offsets 0" validation would flag Dockset inset highlights and Cluely keycaps | Scope to drop shadows |

## Spot checks (16)
OK: REF-002 H1 width 583; REF-015 1250; REF-004 902; REF-010 471 (top 377); REF-008 bbox + contrast 2.96/2.50; REF-017 contrast 5.6/5.5; REF-007 and REF-033 sky ramp hex values exact; contrast arithmetic (5 values); T1 chromatic % and modal fields; WorkOS glass CSS; Cluely 6-layer shadow; engineering transfer totals and cache contamination; raw HTML image/video/h1 counts; REF-029 mirror correlation 0.93; focus-visible rules 6/6. WRONG: WorkOS H1 69 px (source 65.28 px; cap/0.70 inference 5.7 % high). Note: Cluely's live CTA is now a black gradient button while the capture shows blue — live source ≠ capture.

## Coverage gaps
Mobile heroes; dark pages beyond Raycast and GO Club; pricing/forms surfaces; photography-led and non-software pages; AI-generated image licensing; dark-mode colour (Dockset 8 rules and Cap 4 rules ship `prefers-color-scheme: dark` — ignored); focus-ring values not extracted (WorkOS connect button #0003 would fail 3:1); forced-colors (3 of 6 sites) barely covered.

## Adaptability risks
HERO-004/005/006 + NAV-002/003 + COMP-005 push every page to a centred 2-line H1, a stage cropped at the fold and a near-black pill CTA; HERO-008/NAV-002 imply 999 px pills while Dockset (11 px), Cluely (12 px), Cap (10 px) use rounded rectangles; COLOR-003 penalizes warm paper from n=2 baselines; COLOR-007 and SHADOW-001 tie systemic depth to sky.

## Taste
Explains why in the colour physics, sky ramp and contrast sections; only describes in the "memorable" list and the nav pill.

## Not checked
Mobile claims; Tripsy, Artec, Cap, Raycast nav/CTA dimensions at source; shadow Gaussian fits (T6); radii (T8); asset fidelity grades and the Blender render; Spline export limits; rule-by-rule A11Y/IMPL/ILLUS text beyond citations; most analyst OBS citations; content/motion/layout rules beyond G4/G6 excerpts.
