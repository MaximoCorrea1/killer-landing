# Rule integration: decision document

Integrator pass over the 8 specialist drafts (`research/specialists/*-rules.md`, 192 rules), after research-review-1/-2 and three correction passes. This file is an instruction set: every decision below is to be applied mechanically by the rule builders. Nothing in the drafts or the skill was edited by this pass.

**Method.** All 8 rule files, `research/schema/rule-schema.md`, `rules/precedence.md`, `rules/README.md`, the rubric, `SKILL.md`, workflow 1/2/6, review/*, both reviews, the corrections logs, RED baseline, the two skill surveys and `scripts/capture.py` were read. Counts below come from a script over the parsed drafts (`rule_index.parse`), not from the drafts' own headers. `python .claude/skills/killer-landing/scripts/rule_index.py --files research/specialists/*-rules.md` returns `192 rules in 8 files; 0 errors`: the validator is weaker than the schema (see 1.3).

**Builder conventions (apply everywhere).**
1. IDs are stable. A DROPPED or MOVED ID is retired and never reused; list it in `evolution/retired-ids.md` with its survivor. Do not renumber survivors.
2. After each merge, re-point every `Relations:` and `Evidence:` mention of a retired ID to its survivor using the map in 2.2; delete self-references; delete the tokens `none`, `depends-on none`, `overrides none`, `conflicts-with none`.
3. `rule_index.py` errors on any token shaped `XXX-123` inside `Relations:` that is not a rule ID (`REF-011` matches that shape and fails). Never write a `REF-nnn` inside `Relations:`; put it in `Evidence:`. A relation to a rule that does not exist (including a retired ID) is also an error, which is why step 2 matters.
4. New relation verbs allowed: `depends-on`, `related`, `supports`, `overrides`, `conflicts-with (resolution: ...)`, `applies`. Use concrete IDs, never `COLOR rules`, `A11Y rules`, `LAYOUT-*`.
5. `Confidence:` is exactly one of VERIFIED, STRONG INFERENCE, WEAK INFERENCE, GENERAL RECOMMENDATION. Qualifiers move into `Why:` or `Evidence:`.
6. `tools/capture.py` and `tools/refq.py` in rule text become `scripts/capture.py` and `scripts/refq.py` (19 occurrences, 6 files).
7. `study §n`, `A1..A6 principle n`, `T1..T9`, `OBS-...` in Evidence: keep, but until `knowledge/<domain>.md` exists they resolve to `research/specialists/<domain>.md` (`typography.md`, `layout.md`, `color-surfaces.md`, `content.md`, `engineering.md`, `hero.md`, `motion.md`, `assets.md`). Add that sentence once at the top of each rule file.

---

## 1. Inventory

### 1.1 Counts before (192 rules)

| File | Rules | Prefixes | MUST / SHOULD / CONSIDER / AVOID | Confidence (first-named value) V / SI / WI / GR |
|---|---:|---|---|---|
| typography-rules | 24 | TYPO 24 | 5 / 14 / 4 / 1 | 10 / 13 / 0 / 1 |
| hero-rules | 26 | HERO 19, NAV 7 | 8 / 14 / 3 / 1 | 4 / 15 / 1 / 6 |
| layout-rules | 23 | COMP 7, LAYOUT 6, SPACE 4, RESP 6 | 5 / 11 / 7 / 0 | 4 / 12 / 5 / 2 |
| color-surfaces-rules | 25 | COLOR 13, SURF 7, SHADOW 5 | 4 / 17 / 3 / 1 | 19 / 4 / 1 / 1 |
| content-rules | 23 | COPY 14, SECT 9 | 7 / 16 / 0 / 0 | 1 / 21 / 1 / 0 |
| engineering-rules | 22 | IMPL 8, PERF 6, A11Y 8 | 13 / 7 / 2 / 0 | 7 / 3 / 0 / 12 |
| assets-rules | 24 | ART 7, IMG 8, ILLUS 4, 3D 5 | 7 / 10 / 4 / 3 | 6 / 15 / 0 / 3 |
| motion-rules | 25 | MOTION 16, INTERACT 9 | 8 / 14 / 3 / 0 | 12 / 12 / 1 / 0 |
| **Total** | **192** | 21 prefixes | **57 / 103 / 26 / 6** | **63 / 95 / 9 / 25** |

Per prefix: 3D 5, A11Y 8, ART 7, COLOR 13, COMP 7, COPY 14, HERO 19, ILLUS 4, IMG 8, IMPL 8, INTERACT 9, LAYOUT 6, MOTION 16, NAV 7, PERF 6, RESP 6, SECT 9, SHADOW 5, SPACE 4, SURF 7, TYPO 24. Absent: BRAND, QA, REVIEW, ANTI.

### 1.2 Counts after (applying sections 2, 5, 8)

192 → **192**: 32 rules retired (merged, moved or parked) and 32 new rules written in section 8 (BRAND 10, ANTI 6, QA 7, REVIEW 8, A11Y-009). Priority: MUST 57 → **63**, SHOULD 103 → **100**, CONSIDER 26 → **21**, AVOID 6 → **8**. The MUST increase is entirely process and gate rules (BRAND, QA, REVIEW) plus A11Y-009 and A11Y-007; no MUST prescribes a look (section 6). Per prefix after: BRAND 10, ART 5, TYPO 22, COLOR 11, SURF 6, SHADOW 5, COMP 6, LAYOUT 4, SPACE 2, RESP 5, HERO 12, NAV 6, SECT 9, COPY 14, IMG 6, ILLUS 4, 3D 5, MOTION 13, INTERACT 8, A11Y 7, PERF 5, IMPL 6, QA 7, REVIEW 8, ANTI 6. File totals are in section 9.

### 1.3 Schema problems found (validator passes them; the builder fixes them)

| # | Problem | Where | Fix |
|---|---|---|---|
| S1 | 105 of 192 rules carry a compound `Confidence:` (two values, or a value plus parenthetical prose). The validator only checks that one of the four words appears. Rules that open with VERIFIED but whose qualifier says "curated sample", "n=2", "not rendered" over-state (see 5.3). | all files | One value; move the qualifier to `Why:`/`Evidence:`. Use the value that fits the weakest load-bearing claim. |
| S2 | `Confidence: MEASURED (...)` is not a schema value; passes only because STRONG INFERENCE also appears. | TYPO-009 | `STRONG INFERENCE` |
| S3 | Two values in `Priority:` (`AVOID (default); CONSIDER when gated`, `AVOID (as an autonomous path); CONSIDER (if ...)`). | ART-004, 3D-004 | `AVOID`; put the permitted case in `Constraints:`. |
| S4 | `Relations:` with `none`, `depends-on none`, `overrides none`, `conflicts-with none`; wildcard or prefix targets (`LAYOUT-*`, `ILLUS-*`, `A11Y rules`, `COLOR rules`, `MOTION`, `PERF`, `QA`, `COPY rules`, `REVIEW dimension 13`). | ART-001, ART-004, IMG-007, 3D-001, 3D-003, SURF-001, SURF-007, COPY-003, COPY-013, SECT-002, HERO-001, HERO-009, HERO-012, NAV-005, COMP-002, LAYOUT-004, LAYOUT-006, INTERACT-002, INTERACT-003, TYPO-003, TYPO-014, TYPO-015 | Replace by concrete IDs from the final set (sections 3 and 4) or delete. |
| S5 | `Relations:` that cite skills (`conflicts-with skill:design-review hero rule`). The validator ignores them, so the conflict is invisible to the index. | HERO-014 | Keep, and add the row to the precedence table (section 10). |
| S6 | Stale study-local references in rule text: `tools/capture.py` (19x), "capture.py has no switch / does not set it" for dark and forced colours (COLOR-012, COLOR-013) although `capture.py` now has `--dark` and `--forced-colors`; "capture.py extension request / proposed fields" (HERO, engineering) that were never implemented; `capture.py` docstring says "worst 5 %" while the code takes the 10th percentile (`bgset[int(len(bgset)*0.10)]`). | see 7 | Rewrite validations (section 7). Tell the orchestrator to fix the docstring (note, not mine to edit). |
| S7 | Rule-count headers inside the drafts ("23 rules: COMP 7 ...") will be false after the merges. | all 8 files | Delete those counts; the index generates them. |
| S8 | Validation scripts that exist only in the studies (`cta_labels.py`, colour pixel-share script, density-per-slice script, hero DOM snippets, "swap test" procedures) are cited as if shipped. | COPY-003, COPY-001, SECT-006, COLOR-001/002/004/005, COMP-006, SPACE-001/002, HERO-003/005 | Section 7 rewrites each to a snippet inside the rule or a field of `report.json`; where a script is truly needed it is listed in 7.3 as a script to ship. |
| S9 | Numbers presented as a gate that the rule itself calls provisional or WEAK (PERF-001 budgets, IMG-007 weights, TYPO-021 budget, SECT-005 "3 viewports", COMP-007 interval, SPACE-003 section length). | see 5 | Priority SHOULD or CONSIDER and the number labelled `baseline` or `observed`; none gates a MUST. |
| S10 | Rules citing counts "of 18", "of 28", "of 33" without the survivorship caveat in the rule text itself (only in file headers). The headers disappear when rules are split across the new files. | all | Each rule that rests on a count keeps the clause "curated sample, not a base rate" in its `Why:`; the one-sentence caveat is also added to each target file's header. |
| S11 | Relations inconsistently directional: HERO-008 "depended-on by NAV-002" while NAV-002 does not depend on HERO-008; "depended-on by" is not a verb the index understands. | HERO-005/006/008/016/017, NAV-002 | Write each edge once, as `depends-on` on the dependent rule. |
| S12 | The 12-25 rules-per-domain target (schema) is exceeded by none, but SPACE (4 → 2) and LAYOUT (6 → 4) fall under it after merging; acceptable because the content moved to TYPO/SECT/MOTION, not removed. | layout | No action. |

### 1.4 Stale observation IDs

The rename pass (OBS-xxx-Sn → -TY-, -LA-, -CO-, -MO-, -HE-, -EN-, -CS-, -AS-) is complete in the 8 rule files. A script resolved every domain-tagged ID cited in the rule files against its own study file: 0 unresolved, 0 `OBS-xxx-Sn` left except one residue.

| Rule | Cited | Correct | Note |
|---|---|---|---|
| COMP-003 Evidence | `REF-004 (OBS-004-LA-1, S2)` | `REF-004 (OBS-004-LA-1, OBS-004-LA-2)` | the stray `S2` is the old `OBS-004-S2`; `layout.md` now defines it as OBS-004-LA-2 (Cap, density run 7) |
| TYPO-007, TYPO-008, TYPO-014 Evidence | `OBS-TY-sub`, `OBS-TY-contrast`, `OBS-TY-nav` | keep; they exist in `typography.md` section 9 | not `OBS-<ref>-TY-n` shaped; leave, do not rename (rename risk > value) |
| motion/engineering/hero cross-citations | `OBS-X-MO-1`, `OBS-TOOL-EN-1..3`, `OBS-BM-A-HE-1`, `OBS-BM-C-HE-1`, `OBS-BM-EN-1`, `OBS-BM-CO-1/2` | keep | defined in their own studies |

Outside the rule files (for the orchestrator, not the builders): `layout.md` and `typography.md` were said by `motion.md` F16 to still cite "motion OBS-016-S1"; the greps in this pass found no live `OBS-016-S1` in either (only inside correction logs). `assets.md` line 340 and `color-surfaces.md` line 509 mention the old IDs only as history.

---
## 2. Duplicate and overlap map

Verbs: KEEP (survives, may be edited), MERGE a, b → s (a and b retire; their listed points are copied into s), DROP (retire, reason), MOVE a → b (same decision, new ID or file). 32 IDs retire: TYPO-017, TYPO-023, HERO-004, HERO-009, HERO-010, HERO-011, HERO-013, HERO-016, HERO-017, NAV-006, COMP-007, LAYOUT-002, LAYOUT-006, SPACE-003, SPACE-004, RESP-002, COLOR-004, COLOR-006, SURF-007, IMPL-006, IMPL-007, PERF-005, A11Y-004, A11Y-005, ART-005, ART-006, IMG-007, IMG-008, MOTION-014, MOTION-015, MOTION-016, INTERACT-003.

### 2.1 Groups

| # | Group (what collided) | Decision | Points carried into the survivor |
|---|---|---|---|
| 1 | Text contrast over imagery and everywhere (TYPO-017, HERO-012, COLOR-006, ART-005, A11Y-002) | MERGE TYPO-017, COLOR-006, ART-005 → **A11Y-002** (the one gate). HERO-012 KEEP but rescoped to the copy lane (3.1). COLOR-007, NAV-004, TYPO-009 KEEP and point to A11Y-002. | From COLOR-006: per-text-block measurement over gradient/photo/video/mesh/glass at desktop and 390; glow and text-shadow never count; fix order (dark ink, deeper zone, local scrim 20 % for 3:1 and 43 % for 4.5:1 on #66b6f5, never glow); reference decile figures (REF-017 5.39/4.75 pass; REF-008 2.92/2.43 fail; REF-033 sub 1.43 fail). From ART-005: scrim snippet; decorative watermarks exempt. From TYPO-017: sky concepts fail (5 of 8 under 3:1; dark-ink heroes 12.9-18.9:1); decorative unread-word states need a legible static fallback; correct "Cluely H1 passes" (it fails 3:1: 2.96 / 2.50 at the median, 2.92 / 2.43 at the worst decile). From HERO-012: median is a lower bound on failures; the sub measures lower contrast than its own H1 in all 6 measured pairs. |
| 2 | H1 size (TYPO-003, HERO-004, HERO-018, RESP-002, TYPO-018, TYPO-019) | MERGE HERO-004 → **TYPO-003** (desktop band, ceiling, floor logic, height-coupling option) and **TYPO-018** (the clamp pattern). DROP RESP-002 (verbatim duplicate of TYPO-018; its "bound the container with max-width" clause moves to TYPO-018 Constraints). HERO-018 KEEP; its H1-size sentence becomes "size per TYPO-018". TYPO-019 KEEP (type-led band). | One formula family and the archetype bands in 3.2. HERO-004's "vw slope is a recommendation, not a finding" and "retracted 3.56 % scaling" stay in TYPO-018 Why. |
| 3 | H1 line counts (TYPO-005, RESP-002, COPY-001, HERO-002, HERO-004, HERO-018, TYPO-018) | KEEP **TYPO-005** as the single owner (numbers in 3.3). Delete the line-count checks from COPY-001 validation step 5, HERO-002 Validation, HERO-018 Validation; they reference TYPO-005. | none lost |
| 4 | Adjacent same anatomy (COMP-003 ≤3, SECT-002 ≤2, LAYOUT-005 "3 rows", IMPL-001 "4 templates", SKILL.md non-negotiable 10 "no two adjacent") | KEEP **COMP-003** as the owner with one number: no run of 3 (3.4). SECT-002 KEEP for the job-question only. | LAYOUT-005 Constraints: "two", not "three". IMPL-001 keeps its template count. |
| 5 | Section count (SECT-003, SPACE-003) | MERGE SPACE-003 → **SECT-003** | "8-14 / 700-1,100 px per section" collapses to SECT-003's "8-12; more only when each is a distinct job"; the px-per-section check is dropped (WEAK, no consequence). |
| 6 | Chapter markers (COMP-002, COLOR-004, COMP-006, COMP-007) | MERGE COLOR-004 → **COMP-002**; MERGE COMP-007 → **COMP-006** | COLOR-004: flip count 1-3 (ceiling observed), dark/saturated field reserved for trust/security/finale, tokens `--field-dark`, `--field-brand`, luminance-step test (adjacent slices differing by 0.35). COMP-007: list of re-entry events (field flip, oversized statement, full-bleed scene, stat row with proof, bleeding strip), the "table in the brief" implementation, "event must carry meaning", never two events back to back. COMP-002 priority stays CONSIDER; COMP-006 SHOULD. |
| 7 | Frame breaking (COMP-004, HERO-011, HERO-006, COMP-005, HERO-015, IMG-003) | MERGE HERO-011 → **COMP-004**. KEEP HERO-006, COMP-005, HERO-015. IMG-003 loses its fold-crossing clause (HERO-006 owns the fold). | HERO-011: break types (fold, container, lane edge, nav), DOM-rect validation (1-2 elements cross), "never overlap a text line", nav links stay at 4.5:1. |
| 8 | Inset hero panel (HERO-014, LAYOUT-006) | MERGE LAYOUT-006 → **HERO-014** | LAYOUT-006: 16-24 px inset, radius 28-40, `overflow:clip`, "hard designed bottom edge", REF-024 evidence, avoid on dark edge-to-edge scenes. HERO-014 keeps the design-review override. |
| 9 | Sky/atmosphere default (ART-004, HERO-013, COLOR-007, SURF-005) | MERGE HERO-013 → **ART-004** (AVOID, gated). COLOR-007 and SURF-005 KEEP. | HERO-013: transferable principles (depth by image plane, one hue, edge-loaded atmosphere, release below), "same polish reached with ink at 17.6-18.9:1 on neutral (REF-022/023/024)", mirrored-cloud failure, validation "same field would not suit three unrelated products". |
| 10 | Signature asset (ART-002, HERO-010) | MERGE HERO-010 → **ART-002** | HERO-010: hero-specific machine check (asset manifest lists one owned hero element with file, source, licence; the element is not a card assembled from the page's own UI), inline glyph snippet, "stock imagery fails". Confidence stays WEAK→STRONG INFERENCE only for the pattern, not the causal claim. |
| 11 | One line of proof or risk by the CTA (COPY-005, HERO-009) | MERGE HERO-009 → **COPY-005** | HERO-009: award/rating strip as a valid form, "exactly one line", 15-45 px observed (rule limit stays 60 px), every number traced to the brief or labelled sample, logo-strip-in-serif anti-pattern. COPY-005 scope widens from "action involves money" to "any hero or final-band primary action"; the "skip when nothing to disclose" constraint stays. |
| 12 | The ending (SECT-008, ART-006, COPY-014, SECT-006) | MERGE ART-006 → **SECT-008**; KEEP COPY-014 (copy) and SECT-006 (sign-off) | ART-006: "reuse the hero asset at a different crop, avoid a second imagery source", wordmark-ending exception. |
| 13 | Invented people, logos, proof (COPY-007, IMG-008, COPY-006, SECT-007, IMG-002) | MERGE IMG-008 → **COPY-007**; KEEP the others | IMG-008: avatars and stock faces as "customers", logo walls of invented names, endorsement-implying photography (licence note stays in IMG-004), "omit the section or use a human artefact", `data-placeholder` flag and listing in the report. |
| 14 | Rendered font check (TYPO-020, TYPO-023) | MERGE TYPO-023 → **TYPO-020** | `fontsFailed` empty, `computedFamilies.h1/body` resolve to the web fonts, no synthesized weight, wait for `document.fonts.ready`. |
| 15 | Measure (TYPO-008, LAYOUT-002) | MERGE LAYOUT-002 → **TYPO-008** | Section sub-lines ≤ 640 px, prose ≤ 760 px / 75 ch, media may be wider than text, narrative one-column exemption. |
| 16 | Horizontal overflow (RESP-006, IMPL-006, COMP-004) | MERGE IMPL-006 → **RESP-006** | `overflow-x: clip` on the band, not `body`; no negative side margin on a rotated element; `min-width:0` on grid children; the 1440-pass / 390-fail asymmetry from OBS-BM-EN-1; validation widths become the capture set (section 3.5). |
| 17 | Hidden content and voids (MOTION-001, SPACE-004, HERO-017) | MERGE SPACE-004 → **MOTION-001** (build side); detection moves to **QA-004** (new). MERGE HERO-017 → **MOTION-011**. | SPACE-004: "do not reserve fixed heights for absent content", pinned runway gets a static stacked fallback, lazy media needs placeholders, 600 px blank-run limit with a declared-pause exception. HERO-017: poster/first-frame of the real stage, never a flat slab waiting for an animation. |
| 18 | Heavy media loading (MOTION-011, IMPL-005, PERF-004, 3D-003) | KEEP all four (different decisions: behaviour, runtime loading, video markup, WebGL); delete the duplicated "poster, lazy, pause off screen, reduced-motion" sentences from IMPL-005, PERF-004, 3D-003 and replace by `depends-on MOTION-011`. | none lost |
| 19 | Reduced motion (MOTION-012, A11Y-004, SECT-009) | MERGE A11Y-004 → **MOTION-012** | A11Y-004: auto-moving content over 5 s gets a pause control (WCAG 2.2.2); marquee/tape offenders; capture `--reduced-motion` validation; the false-negative note (`reducedMotionCss/Js` false with the reset inside an `@layer`). |
| 20 | Focus ring (A11Y-003, INTERACT-003, HERO-019) | MERGE INTERACT-003 → **A11Y-003** | INTERACT-003: ring appears instantly (no delay, no scale), not subject to reduced-motion removal, dark UI uses a light ring plus inner dark ring. |
| 21 | Translucent surfaces (SURF-004, A11Y-005, NAV-006, NAV-004, SURF-005, COLOR-013) | MERGE A11Y-005, NAV-006 → **SURF-004**. KEEP COLOR-013 (forced colours), NAV-004, SURF-005. | A11Y-005: reduced-transparency solid fill, `@supports not (backdrop-filter)`, forced-colours border, contrast on the busiest backdrop. NAV-006: sticky-nav use, scroll-edge gradient preferred to a divider, no light-on-light stack. SURF-004 blur ceiling becomes 20 px (was 24) to agree with NAV-004/PERF-005/MOTION-013. |
| 22 | Texture and decoration (ILLUS-002, ILLUS-004, SURF-007) | MERGE SURF-007 → **ILLUS-004**; KEEP ILLUS-002 (the "job" umbrella MUST) | SURF-007: grain at 4-8 % over the gradient only, `pointer-events:none`, under 8 % contrast otherwise, never in text areas. |
| 23 | Compositor-only animation and blur (MOTION-013, PERF-005) | MERGE PERF-005 → **MOTION-013** | PERF-005: static `backdrop-filter` ≤ 20 px on small surfaces, pre-render large atmospheres as one image, `will-change` only after measured stutter, CSS-variable-on-parent warning. Animated blur ≤ 5 px (hard cap 20). |
| 24 | Library choice (IMPL-004, MOTION-014, MOTION-010) | MERGE MOTION-014 → **IMPL-004** | WAAPI for sequencing, Motion only for springs/gestures/layout, GSAP+ScrollTrigger only for pinned timelines (MOTION-010), no library without a named visual. The absolute "no smooth-scroll library" becomes "only inside a MOTION-010 scrubbed story". |
| 25 | Interactive stage and tabs (INTERACT-004, HERO-016) | MERGE HERO-016 → **INTERACT-004** | Hero tab/switch/input stage: each state shows distinct real content; first state complete without JS; empty-panel failure (REF-012). |
| 26 | Image delivery (PERF-002, PERF-003, IMG-007) | MERGE IMG-007 → **PERF-002** (LCP image) and PERF-003 (rest) | IMG-007: AVIF with WebP fallback, same-hue CSS gradient painted before the image, lossless PNG/WebP and `image-rendering: pixelated` for pixel art (PERF-003 Constraints), PIL conversion snippet. One number: hero image ≤ 200 KB at the largest rendered size (provisional), inside the PERF-001 350 KB critical path. IMG-007's "few hundred KB" and its synthetic weights are deleted. |
| 27 | Exit gate and verification (IMPL-007, MOTION-015, new QA) | MOVE IMPL-007 → **QA-003**; MERGE MOTION-015 → **QA-001** and QA-004; DROP MOTION-016 (no corpus evidence, support NOT CHECKED, fallbacks already required by MOTION-001/006; park in `evolution/backlog`) | MOTION-015: `--frames` set, "do not use `full.jpg` alone for pinned sections", frames prove order not timing (nothing under about 300 ms), baseline run in no-preference. IMPL-007: mandatory report fields, separate single-viewport runs (cache contamination), FLAGS lines copied into delivery notes, the false-negative caveat. The "at most two verification rounds" clause is dropped (conflicts with Stage 6 loop; see 3.5). |
| 28 | Tap targets and button heights (A11Y-007, RESP-005, HERO-018, HERO-019, TYPO-014, NAV-007) | KEEP all; **A11Y-007** owns the numbers (24 px floor, 44 px primary on touch); RESP-005 and TYPO-014 lose their tap/height numbers and point to A11Y-007 and HERO-019. | none lost |
| 29 | Radii (SURF-001, LAYOUT-003, HERO-019) | KEEP; **SURF-001** owns radii (≤ 6 distinct non-pill values; card tier ± 4 px). LAYOUT-003 drops "one radius family (at most 3 distinct)" and keeps gutter and column unit; rename LAYOUT-003 "One gutter and one column unit per page". | none lost |
| 30 | Dominant focal element (HERO-003, COMP-001) | KEEP both (hero gate MUST; every other slice SHOULD). COMP-001 `Relations: supports HERO-003`. | none |
| 31 | CTA label, hierarchy, mirror (HERO-008, COPY-003, NAV-002, COPY-004, HERO-019) | KEEP all. **COPY-003** owns "one label repeated verbatim"; **HERO-008** owns visual hierarchy only; NAV-002 owns style/placement of the nav copy. HERO-008 loses "the nav carries the same primary action (NAV-002)" and "primary label equals the nav label". | none |
| 32 | Casing, punctuation, voice (TYPO-015, COPY-012, COPY-009) | KEEP all. **TYPO-015** owns casing and terminal punctuation; COPY-012 loses that clause (keeps register, person, device rationing); COPY-009 vs COPY-012 recorded in 3.6. | none |
| 33 | Product mocks (IMG-002, A11Y-008, A11Y-001) | KEEP IMG-002 and A11Y-008. IMG-002 loses its `role="img"` snippet and says "exposed per A11Y-008"; A11Y-008 owns structure. | none |
| 34 | Default signature (TYPO-001, COLOR-003, TYPO-012, COMP-003, ILLUS-002, COPY-012) | KEEP all; new **ANTI-001** (MUST) ties them to RED R1-R10. TYPO-001 loses its hard Fraunces ban (moves to ANTI-001 as trait 1) and becomes SHOULD. | none |

### 2.2 Re-pointing map (find/replace in `Relations:` and `Evidence:` of every surviving rule, then delete self-references)

TYPO-017 → A11Y-002 · TYPO-023 → TYPO-020 · HERO-004 → TYPO-003 · HERO-009 → COPY-005 · HERO-010 → ART-002 · HERO-011 → COMP-004 · HERO-013 → ART-004 · HERO-016 → INTERACT-004 · HERO-017 → MOTION-011 · NAV-006 → SURF-004 · COMP-007 → COMP-006 · LAYOUT-002 → TYPO-008 · LAYOUT-006 → HERO-014 · SPACE-003 → SECT-003 · SPACE-004 → MOTION-001 · RESP-002 → TYPO-018 · COLOR-004 → COMP-002 · COLOR-006 → A11Y-002 · SURF-007 → ILLUS-004 · IMPL-006 → RESP-006 · IMPL-007 → QA-003 · PERF-005 → MOTION-013 · A11Y-004 → MOTION-012 · A11Y-005 → SURF-004 · ART-005 → A11Y-002 · ART-006 → SECT-008 · IMG-007 → PERF-002 · IMG-008 → COPY-007 · MOTION-014 → IMPL-004 · MOTION-015 → QA-001 · MOTION-016 → (delete) · INTERACT-003 → A11Y-003.

Where a retired ID is still cited today (computed by script over the 160 survivors; the validator will fail on exactly the `Relations:` hits):
- `Relations:` (25 rules): ART-002 (ART-006), IMG-006 (ART-005), ILLUS-004 (ART-005), COLOR-005 (COLOR-004), COLOR-007 (COLOR-006), COLOR-012 (COLOR-006), SURF-004 (COLOR-006), SHADOW-001 (COLOR-004), SHADOW-005 (COLOR-006), IMPL-003 (IMPL-006), IMPL-005 (SPACE-004, A11Y-004), PERF-003 (SPACE-004), PERF-004 (A11Y-004), PERF-006 (IMPL-007), A11Y-002 (TYPO-017), A11Y-006 (IMPL-007), A11Y-008 (HERO-016), HERO-005 (HERO-004), HERO-015 (HERO-011), HERO-018 (HERO-004), COMP-001 (COMP-007), COMP-002 (COMP-007), RESP-001 (RESP-002), TYPO-009 (TYPO-017), TYPO-016 (TYPO-017).
- `Evidence:` (1): IMPL-005 (SPACE-004).
- Other fields (19, free text, not validated): ART-004 Implementation and Constraints (ART-005), IMG-006 Validation (ART-005), ILLUS-004 Validation (ART-005), COLOR-007 Validation (COLOR-006), COLOR-012 Constraints (COLOR-006), SURF-004 Constraints (COLOR-006), SHADOW-005 Validation (COLOR-006), IMPL-005 Why (SPACE-004), IMPL-008 Validation (IMPL-007), A11Y-002 Scope (TYPO-017), A11Y-008 Constraints (HERO-016), HERO-012 Instruction and Why (COLOR-006), COMP-002 Instruction and Validation (COMP-007), TYPO-009 Instruction (TYPO-017), TYPO-016 Validation (TYPO-023), TYPO-019 Constraints (TYPO-017). Apply the same map by hand.

### 2.3 Field edits on surviving rules (apply after merging; text is exact where quoted)

| Rule | Edit |
|---|---|
| A11Y-002 | Replace Instruction, Validation, Relations with 3.1. Title: "Meet WCAG AA contrast for all text, UI and focus, measured at the worst decile of the rendered background". |
| HERO-012 | Replace by 3.1b. |
| TYPO-003, TYPO-018, TYPO-005 | Replace by 3.2, 3.3. |
| COMP-003, SECT-002, SECT-003 | Replace by 3.4. |
| MOTION-001 | Append to Instruction: "Pinned or runway sections ship a static stacked fallback; do not reserve a fixed height for content that is not there; lazy media boxes keep their aspect-ratio." Append to Validation: "Capture default motion with a scroll-through and `--no-js`: QA-004 passes (no run of 600 px or more of empty rows). `--reduced-motion` alone cannot catch an unfired reveal." Relations: `depends-on MOTION-012 · supports QA-004 · overrides emil animate scroll-reveal recipe (precedence 10)`. |
| MOTION-011 | Append to When: "the hero visual (video, Rive, 3D, canvas, lazy image)". Append to Instruction: "In the hero the poster is the first frame of the real stage; never ship a flat colour slab that waits for an animation. The hero is complete and legible with no JavaScript, with the runtime unloaded and under reduced motion." Validation adds: "JS-disabled capture shows the stage content, not an empty panel." |
| MOTION-012 | Append to Instruction: "Auto-moving content (video, marquee, carousel, ambient loop) that runs longer than 5 s has a visible pause control or stops (WCAG 2.2.2)." Validation adds: "`reducedMotionCss` or `reducedMotionJs` true in report.json; a false value with the reset inside an `@layer` is a tool false negative: grep the CSS." |
| A11Y-003 | Append: "The ring appears instantly (no delay, no scale) and is exempt from reduced-motion removal; on dark UI use a light ring plus an inner dark ring." |
| SURF-004 | Append the A11Y-005/NAV-006 points of group 21; blur "at or below 20 px"; title "Glass: fallback first, enhance in @supports, switch back under reduced transparency and forced colours". |
| COMP-004 | Add the HERO-011 break types and DOM-rect validation; scope stays universal; priority SHOULD. |
| HERO-014 | Add LAYOUT-006 numbers; Scope stays `context: hero field is a slab`; Relations adds `conflicts-with skill:design-review "full-bleed, no inset" (resolution: corpus 8 of 28 insets; applies only when the field is a slab)`. |
| COPY-005 | Title "Put one line of proof or risk answer within 60 px of the primary button"; Scope `context: a hero or final-band primary action`; add HERO-009 points. |
| ART-002, ART-004, SECT-008, COPY-007, RESP-006, IMPL-004, INTERACT-004, ILLUS-004, MOTION-013, PERF-002, TYPO-008, TYPO-020, COMP-006, COMP-002 | Append the points listed in 2.1 for the group; keep priority except where 5.1 says otherwise. |
| RESP-005, TYPO-014 | Delete tap-target and button-height numbers; add `depends-on A11Y-007, HERO-019`. |
| LAYOUT-003 | Retitle; delete the radius clause. |
| LAYOUT-005 | `Constraints`: "Two identical rows is the maximum before COMP-003 applies." Fix its Anti-pattern evidence note (50/50 is REF-015/012). |
| IMG-002, IMG-003 | IMG-002: replace the `role="img"` snippet by "exposed per A11Y-008". IMG-003: delete "let the visual cross the fold" and its validation clause; keep tilt, plane, overlap. |
| HERO-008 | Delete the two clauses listed in group 31. |
| COPY-001 | Delete validation step (5) (line counts; owner TYPO-005). Constraint: "a 1-word statement is allowed for a type-as-image hero (TYPO-019)". |
| HERO-002 | Replace the Validation line counts by "H1 lines per TYPO-005; no centred paragraph exceeds 3 lines". |
| IMPL-005, PERF-004, 3D-003 | Delete duplicated poster/lazy/pause text; `depends-on MOTION-011`. |
| COMP-003 Evidence | Fix `S2` (1.4). |

---

## 3. Conflicts and their resolutions

Resolution order is `rules/precedence.md`: tier 0 honesty and law, tier 1 accessibility/function, tier 2 user and identity, tier 3 direction, tier 4 archetype, tier 5 universal SHOULD, tier 6 CONSIDER; inside a tier narrower scope wins, then the more specific instruction.

### 3.1 Contrast: one gate

**Decision.** One gate, **A11Y-002** (MUST, tier 1): WCAG 2.x AA, normal text 4.5:1, large text 3:1 where large means computed size ≥ 24 px, or ≥ 18.66 px at weight 700 or more (`scripts/capture.py` uses exactly this test: `size >= 24 or (size >= 18.66 and weight >= 700)`), UI boundaries, meaningful icons and focus rings 3:1; measured at the **10th percentile (worst decile) of the rendered background** behind the text box, which is `contrast[].worst` in `report.json` (the `capture.py` docstring says "worst 5 %" but the code uses `int(len(bgset)*0.10)`; the docstring is wrong). The median is reported next to it, never instead of it. Flat backgrounds use the exact resolved colours. Text-shadow, glow and blur never count.

**Should the hero H1 over imagery be held to 4.5:1?** Yes, as a SHOULD, and it lives in **COLOR-007** (SHOULD, tier 5): for an H1 over a sky, gradient, photo or video aim for 4.5:1; 3:1 is the MUST floor (A11Y-002); an H1 between 3.0 and 4.5 needs a row in DESIGN-DIRECTION.md "Exceptions" saying why that tone is worth the margin. Reason for the SHOULD: the measurement error is about ±0.3 (JPEG, decile estimate, a line that wraps differently at another width); REF-029 line 3 passes by 0.09 and REF-008 fails both lines. The quiet half of a two-tone headline (TYPO-009) is exempt from the SHOULD, not from the floor.

Replacement for **A11Y-002**:
- **Instruction:** Every text element, every UI-component boundary or meaningful icon, and every focus ring meets AA: normal text at least 4.5:1; large text (24 px or more, or 18.66 px or more at weight 700+) at least 3:1; UI boundaries, meaningful icons and focus rings at least 3:1. Measure over a flat background from the resolved colours; over a photograph, gradient, video, mesh or glass take the worst decile (10th percentile nearest the text colour) of the rendered background behind the text box, at every viewport where the text appears (desktop and 390). Placeholder, caption, footer and disabled-looking text obey the same numbers.
- **Implementation (keep COLOR-006's and ART-005's):** fix order: (1) dark ink or the zone's ink instead of white; (2) move the text into the deeper zone of the ramp (COLOR-007); (3) a local scrim under the text only, for example `linear-gradient(180deg, oklch(.2 .03 260/.45), transparent 55%)` (20 % navy lifts #66b6f5 to 3:1, 43 % to 4.5:1); (4) never a glow. PIL helper for a text box: split glyph and background pixels by distance from the text luminance, take the 10th percentile of the farthest 60 % as background.
- **Validation:** `report.json` for desktop, tablet and mobile: no `contrast[]` entry with `fail: true`; every entry with `note` ("gradient/transparent text: check manually") is judged by eye on the fold crop and written down; text the tool does not sample (nav states, footer, hover/focus states, dark scheme) is computed with the QA-006 snippet. NOT VERIFIED if the capture could not run.
- **Relations:** `depends-on QA-001 · related COLOR-007, HERO-012, NAV-004, SURF-004, TYPO-009, A11Y-003 · overrides every other file's contrast threshold`

Replacement for **HERO-012** (the copy lane; contrast numbers leave it):
- **Title:** Keep a clear copy lane: nothing overlaps a text line and atmosphere stays at the edges
- **Priority:** MUST · **Scope:** `context: text over a sky, gradient, photograph, video or mesh, or a hero object, card, cloud or texture near a text line`
- **Instruction:** Design the copy lane before the atmosphere: no non-text hero element (card, cloud, object, texture layer) overlaps any H1, sub, nav or CTA text line box; atmosphere and imagery load at the edges with the lane calm; contrast of every line in the lane passes A11Y-002.
- **Validation:** DOM at 1440x900 and 390x844: no non-text hero element's `getBoundingClientRect()` intersects any text line box (script-checkable); A11Y-002 passes for the lane. Fix order for a failing lane is A11Y-002's.
- **Relations:** `depends-on A11Y-002, COLOR-007 · related NAV-004, ART-004, HERO-003`

**TYPO-009** (quiet line): delete "the single declared exception to the 4.5:1 per-line rule of TYPO-017". New rule: the quiet line meets A11Y-002 (3:1 at 24 px or more, 4.5:1 below) and is exempt from COLOR-007's 4.5:1 H1 target. Re-label REF-011's quiet line: measured about #8f939a at 3.1:1 (reviewer 2.95:1), below the floor: it is a warning, not a model. Confidence `STRONG INFERENCE` (S2). `Relations: depends-on TYPO-006, A11Y-002 · related COLOR-007 · conflicts-with TYPO-024 (resolution: one tone device per page; do not combine in one line)`.

### 3.2 H1 size: one formula family

All sizes use `clamp(FLOOR, SLOPE, CEIL)` with rem bounds. CEIL by archetype, FLOOR is the 390 px size, SLOPE = CEIL_px ÷ (cap-viewport ÷ 100) vw with the cap reached at 1100-1400 px (Cap: 60 px at 1364 px is 4.4vw). Mobile/desktop ratio observed 0.55-0.70.

| Archetype | CEIL (desktop, `observed`) | FLOOR at 390 px | Source |
|---|---|---|---|
| Visual or product beside the headline (A, B, C, D, F) | 54-80 px | 34-48 px baseline; up to 56 for a 2-line short headline | n=7: Tripsy 54, Cap 60, Raycast 64, WorkOS 65, Artec 72, Cluely 80, Dockset 80; mobile Cap 34, Raycast 36, WorkOS 35.9, Artec 40.6, Dockset 53, Cluely 56 (median 40.6) |
| Quiet or editorial serif, condensed face | 48-64 px | 34-44 px | REF-009/014 stills (WEAK) |
| Type-led (E, TYPO-019) | 100-190 px for up to about 8 words; 130-330 px for 1-3 words | 48-72 px (about 0.4-0.55 of desktop) | stills only, WEAK; no source site |

Replacement for **TYPO-003** (retitle "Size the H1 so it clearly leads; the ceiling depends on the archetype"; absorbs HERO-004): Instruction: make the H1 the largest text above the fold and about 3x the hero sub (observed 2.7-4.4x); choose CEIL from the table; line-height and tracking per TYPO-004, line counts per TYPO-005, floor and slope per TYPO-018. Scope: `context: a hero headline; type-led pages use the type-led row`. Validation: the H1 entry in `contrast[]` (`size`, always sampled) at the 1440 run lies in the archetype band, or the direction records why not; H1 size / hero-sub size is at least 2.7 or the direction names the other hierarchy device. `Relations: depends-on TYPO-018 · related TYPO-019, HERO-018, TYPO-006 · conflicts-with TYPO-019 (resolution: TYPO-019 applies when the H1 is the hero image)`. Confidence STRONG INFERENCE.

Replacement for **TYPO-018** (absorbs RESP-002 and HERO-004's clamp): Instruction: size H1, H2 and hero sub with the formula above; FLOOR is chosen so the longest word fits on one line in the 350 px content width and the longest H1 line is 12-20 characters; bound the measure on mobile (`max-width` in ch or px; Cap 15ch, Cluely 360 px); H2 30-34 px and hero sub **16-18 px** at 390 (source subs of 14 px sit below the 16 px floor of A11Y-009 and are not copied); keep rem in the bounds so zoom works; stepped sizes at breakpoints are equivalent (Raycast 420/720, Artec 768/1100, Cluely 1024); WorkOS's height-coupled `--design-px` is an option for heroes that must fit short viewports. Validation: mobile run: H1 `size` 32-60 px (type-led 40-80 with a reason); lines per TYPO-005; `horizontalOverflow` false; grep: no `font-size` in bare `vw`. Confidence STRONG INFERENCE (declared CSS on 7 sites; the rendered 390 result of those sites was never checked). `Relations: depends-on TYPO-003, TYPO-005 · related HERO-018, RESP-006 · supports A11Y-009`.

HERO-018 Instruction: replace its H1 sentence by "the H1 follows TYPO-018 and TYPO-005"; keep the CTA, stage and per-archetype notes; CTA "full-width" becomes "full width or at least 44 px tall with a 44 px hit area, bottom edge above y 844".

### 3.3 Lines at 390 px: one owner (TYPO-005)

| Quantity | Value | Kind |
|---|---|---|
| H1 lines, centred, desktop (1440) | at most 2 | baseline (21 of 28 curated heroes) |
| H1 lines, left-aligned or split, desktop | at most 3 | baseline |
| H1 lines at 390 (any alignment) | 3 target, 4 hard limit (fail above 4) | baseline, not observed (no rendered mobile capture exists) |
| Longest H1 line | 11-25 characters desktop, 12-20 at 390 | observed desktop, baseline mobile |
| Shorter line / longer line | at least 0.6 | baseline |

Method: `Math.round(h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight))`. TYPO-005 Scope stays `archetype:centered-stack and split heroes`; the 390 px rule applies to every archetype that has an H1. COPY-001 keeps only the word-count and swap tests. This resolves TYPO-005 (≤3 desktop, ≤4 mobile), RESP-002 (2-4), COPY-001 (2 / 4), HERO-002 (3 centred at 390), HERO-004 (3), HERO-018 (3).

### 3.4 Same-anatomy adjacency and section count

**One number: no run of three consecutive sections of the same anatomy; a mirrored pair counts as the same anatomy; two in a row is allowed.** A page of 8 or more sections shows at least 4 distinct anatomies (IMPL-001's template count). Sections that are themselves lists (FAQ rows, pricing tiers, logo wall) are one section each and exempt from the label test. SKILL.md non-negotiable 10 ("no two adjacent sections share the same anatomy") and `workflow/2-design-direction.md` step 8 are stricter than any rule and contradict the corpus-safe value: orchestrator note, reword both to "no run of three; density alternates on purpose" (this file does not edit them).

Replacement for **COMP-003** (retitle "No run of three sections in one anatomy"; Priority MUST, Scope universal): Instruction: classify each section by anatomy (centred heading + sub + one panel; split text|visual; card grid; bento; strip; full-bleed scene; statement; stat row; text-only; list); never ship three in a row with the same label; a page of 8 or more sections has at least 4 labels. Validation: list the section labels in order from the full capture; longest identical run is 2 or fewer; distinct labels at least 4 (pages of 8+). Evidence fix per 1.4. `Relations: depends-on SPACE-002 · related SECT-002, COMP-006, TYPO-012, IMPL-001, ANTI-001, ANTI-002 · conflicts-with LAYOUT-005 (resolution: LAYOUT-005 allows two mirrored rows, not three)`.

**SECT-002** (MUST): Instruction: "List each section with the single doubt it answers; no section without a job; forms rotate per COMP-003." Delete its own anatomy-run clause and "baseline number". `Relations: depends-on SECT-001 · supports COMP-003, COPY-009`.

**SECT-003** (SHOULD; absorbs SPACE-003): "Plan 8-12 sections (corpus median 11, 14 of 18 within 8-12; range 8-16); exceed 12 only when each extra section is a distinct job-question and COMP-003 holds." The skeleton is a content-coverage checklist, not a layout order: when ANTI-002 and the arc of SECT-001 disagree with it, the arc wins. Validation: count sections in the capture; 8-12, or the copy-brief states the reason. `Relations: depends-on SECT-001 · related COMP-003, ANTI-002 · supports COMP-006`.

### 3.5 Other numeric reconciliations (one value each)

| Quantity | Conflict | Value |
|---|---|---|
| Standard QA viewports | RESP-001 (1440/1024/768/390), RESP-006 (390/768/1024/1440/1920), IMPL-006 (1440/834/390), HERO-005 (1920x1080, 1920x900, 1440x900, 1366x768), capture.py (1440x900, 1280x720, 834x1194, 390x844@2x) | The capture set: desktop 1440x900, laptop 1280x720, tablet 834x1194, mobile 390x844. All gates (overflow, CTA above fold, hero peek, FLAGS) use these four. 1920 and 1366 and 1024 are manual checks (DevTools), stated NOT VERIFIED when not done. HERO-005 and HERO-006 validations are rewritten to the capture set. |
| Blur ceiling | SURF-004 24 px, NAV-004 20, PERF-005 20, MOTION-013 animated 5 (cap 20) | Static `backdrop-filter` at most 20 px on small surfaces; animated blur at most 5 px (hard cap 20); SURF-004 edit. |
| Body size | TYPO-008 15-17 px; RESP-005 at least 16 at 390; TYPO-007 sub 18-24; TYPO-018 sub 14-18 on mobile | Body 16-18 px baseline (15 allowed for secondary desktop text); never below 16 at 390; hero sub 18-24 desktop, 16-18 at 390; floor in A11Y-009. |
| CTA height | TYPO-014 44-56, HERO-019 44-56, HERO-018 at least 48 full-width, NAV-007 36-44, A11Y-007 44 | CTA 44-56 px (48 baseline) with a 44 px hit area; nav CTA may look 36-44 px tall if its hit area is 44. |
| Hero image weight | PERF-002 200 KB, IMG-007 "a few hundred KB", PERF-001 350 KB critical path | 200 KB at the largest rendered size, provisional. |
| Radii | LAYOUT-003 at most 3 distinct, SURF-001 at most 6 non-pill | SURF-001. |
| Verification rounds | IMPL-007 "at most two", Stage 6 "until clean", correction-loop round 3 | No cap in QA; repeat until FLAGS are clean or justified; three rounds without improvement on the same FLAG = escalate (REVIEW-005). |
| Easing / press | better-ui press 0.96, curve (0.2,0,0,1); emil 0.97, (0.23,1,0.32,1); baseline-ui "never custom easing" | INTERACT-001 `scale(.97)` (range .95-.98) with MOTION-002's three tokens. |
| Dark and forced-colours capture | COLOR-012/013 say the tool has no switch | `capture.py --dark` and `--forced-colors` exist; validation uses them. |

### 3.6 Conflict table with the exact `Relations:` lines

Each row names every rule that collides and gives the line to place on it (replace the old line; keep any depends-on already listed that is not retired). IDs in a line are final IDs only.

| # | Pair or set | Situation | Resolution (tier) | Relations lines |
|---|---|---|---|---|
| 1 | A11Y-002, HERO-012, COLOR-007, NAV-004, TYPO-009 | text over atmosphere | single gate A11Y-002 (1); H1 4.5:1 is a SHOULD in COLOR-007 (5); HERO-012 is the copy lane | A11Y-002 as 3.1. **HERO-012:** `depends-on A11Y-002, COLOR-007 · related NAV-004, ART-004, HERO-003`. **COLOR-007:** `depends-on A11Y-002 · related COLOR-005, SURF-005, HERO-012`. **NAV-004:** `depends-on A11Y-002 · related HERO-012`. **TYPO-016:** `related TYPO-004, TYPO-020, A11Y-002`. |
| 2 | TYPO-003, TYPO-018, TYPO-019, HERO-018, TYPO-005 | H1 size and lines | one family, archetype bands (4 for TYPO-019, 5 for the others) | as 3.2 and 3.3. **TYPO-019:** `depends-on TYPO-018 · overrides TYPO-003 (type-led archetype only) · related TYPO-005`. **TYPO-005:** `depends-on TYPO-003, TYPO-018 · related COPY-001, HERO-002, HERO-018`. **HERO-018:** `depends-on TYPO-018, TYPO-005, A11Y-007, RESP-004, HERO-005, HERO-006 · related NAV-007`. **HERO-002:** `depends-on HERO-001, TYPO-005`. **COPY-001:** `depends-on COPY-013, BRAND-003 · related TYPO-005, COPY-002`. |
| 3 | COMP-003, SECT-002, LAYOUT-005, IMPL-001, SKILL.md | adjacent anatomy | no run of three (3) | as 3.4. **LAYOUT-005:** `depends-on LAYOUT-001 · conflicts-with COMP-003 (resolution: two mirrored rows at most, a third row changes anatomy)`. **IMPL-001:** `depends-on IMPL-002 · supports COMP-003 · related TYPO-012`. |
| 4 | SECT-003, SECT-001, ANTI-002 | default skeleton vs arc | arc wins; skeleton is a coverage list (4) | as 3.4. **SECT-001:** `depends-on BRAND-003, BRAND-005 · supports SECT-002, SECT-003`. |
| 5 | HERO-006, HERO-007 | stage that crosses the fold vs a hero that fits | scope split: HERO-006 archetype A with legible stage; HERO-007 archetypes B, C, E, F (4) | **HERO-006:** `depends-on HERO-005 · conflicts-with HERO-007 (resolution: HERO-006 when a legible stage exists, HERO-007 when the hero fits one screen)`. **HERO-007:** `related HERO-006, HERO-005`. |
| 6 | HERO-006, COMP-005, IMG-003, COMP-004 | fold-cropped stage pushed by four rules | HERO-006 owns the fold (archetype A only); COMP-005 is mid-page, CONSIDER; IMG-003 loses fold clause; COMP-004 lists fold-crossing as one of several break types (4-6) | **COMP-005:** `depends-on RESP-004 · related HERO-006, COMP-004 · conflicts-with COMP-001 (resolution: crop only elements that do not carry the proof)`. **IMG-003:** `depends-on IMG-001, ART-001 · related HERO-006`. **COMP-004:** `depends-on LAYOUT-001 · related HERO-006, HERO-015, RESP-006 · conflicts-with RESP-006 (resolution: clip the section, never the body)`. |
| 7 | HERO-014, NAV-001, NAV-005 | inset panel vs nav pattern | HERO-014 only when the field is a slab; nav pattern follows | **HERO-014:** `related NAV-001, HERO-012 · conflicts-with skill:design-review "full-bleed, no inset, no cards in hero" (resolution: corpus has 8 insets in 28; applies when the field is a slab)`. |
| 8 | HERO-008, COPY-003, NAV-002, COPY-004, HERO-019, COPY-005 | CTA hierarchy, label, mirror, copy | split by decision (31 in 2.1) | **HERO-008:** `related HERO-003, HERO-019, COPY-003`. **COPY-003:** `depends-on SECT-008 · related HERO-008, NAV-002, COPY-004`. **NAV-002:** `depends-on COPY-003, HERO-019 · related NAV-007`. **COPY-004:** `depends-on COPY-003 · conflicts-with skill:building-landing-home "Get Started" (resolution: specific verb plus object wins)`. **COPY-005:** `depends-on COPY-003 · supports COPY-007, COPY-014`. **HERO-019:** `depends-on HERO-008, A11Y-003, A11Y-007 · related NAV-002, IMPL-002`. |
| 9 | COPY-009, COPY-012, TYPO-015, TYPO-012 | heading claims vs rationed devices vs one casing vs eyebrow | claims first, devices on at most 2 headings, one casing rule | **COPY-009:** `depends-on SECT-002 · conflicts-with COPY-012 (resolution: every H2 is a claim, the rhetorical shape varies)`. **COPY-012:** `depends-on BRAND-004 · conflicts-with COPY-009 (resolution: claims first, form varied) · related TYPO-015`. **TYPO-015:** `related COPY-012, COPY-009`. **TYPO-012:** `related TYPO-011, COMP-003, ANTI-004`. |
| 10 | MOTION-001, MOTION-006, MOTION-010, MOTION-011, SECT-009 | hidden states and pinned runways | MOTION-001 owns visibility; others reference it (1) | **MOTION-001** as 2.3. **MOTION-006:** `depends-on MOTION-001 · supports MOTION-012`. **MOTION-010:** `depends-on MOTION-001, MOTION-012 · related IMPL-004`. **MOTION-011:** `depends-on MOTION-012, PERF-004 · related IMPL-005, 3D-003, INTERACT-006`. **SECT-009:** `depends-on A11Y-002, MOTION-001 · overrides SECT-003 (editorial archetypes)`. |
| 11 | MOTION-003, MOTION-004, emil under-300 ms and 30-80 ms stagger | long entrances | MOTION-003 resolves by the 90 % point; stagger 30-80 ms is product UI only (4 over 6) | **MOTION-003:** `depends-on MOTION-002 · conflicts-with skill:emil:emil-design-eng "UI animations under 300 ms" (resolution: one-time marketing entrances may run 0.55-0.9 s with an out-expo curve)`. **MOTION-004:** `depends-on MOTION-002, MOTION-001 · conflicts-with skill:emil:emil-design-eng "stagger 30-80 ms" (resolution: that figure is product UI; marketing steps 100-150 ms)`. |
| 12 | MOTION-012, SECT-009, INTERACT-006, MOTION-007/008/009/010/011 | reduced motion | MOTION-012 overrides the others under `reduce` (1) | **MOTION-012:** `overrides MOTION-007, MOTION-008, MOTION-009, MOTION-010, MOTION-011 (under prefers-reduced-motion: reduce) · supports A11Y-003 · related QA-001`. |
| 13 | MOTION-013, skill:gsap-performance, corpus `transition: all` | will-change and transition-all | SHOULD; `will-change` only after measured stutter (5) | **MOTION-013:** `depends-on MOTION-002 · supports MOTION-008, SURF-004 · conflicts-with skill:gsap-performance "will-change on animating elements" (resolution: only after measured stutter, removed afterwards)`. |
| 14 | IMPL-004, MOTION-010, skill:motion-design, baseline-ui | libraries, "always three motion layers", "never custom easing", "no gradients unless requested" | landing-page rules win; reasons in rule text (5) | **IMPL-004:** `supports PERF-001, MOTION-010 · conflicts-with skill:motion-design "always three motion layers" (resolution: the smallest tool that makes the intended visual)`. |
| 15 | MOTION-001, skill:emil:animate scroll-reveal recipe | hide-by-default reveal | MOTION-001 overrides (1) | in **MOTION-001** (2.3). |
| 16 | INTERACT-001, skill:better-ui press scale | .96 vs .97 | .97, range .95-.98 (5) | **INTERACT-001:** `depends-on MOTION-002, MOTION-013 · conflicts-with skill:better-ui "press scale 0.96" (resolution: .97, range .95-.98)`. |
| 17 | INTERACT-002, INTERACT-004, A11Y-003, INTERACT-007 | hover, tabs, focus, sticky nav | A11Y-003 owns focus; INTERACT-002 MUST only for "nothing essential behind hover" (1) | **INTERACT-002:** `supports A11Y-003, A11Y-007`. **INTERACT-004:** `depends-on A11Y-003, MOTION-012, MOTION-002 · supports INTERACT-006`. **A11Y-003:** `depends-on A11Y-002 · related COLOR-013, HERO-019, INTERACT-004`. **INTERACT-007:** `depends-on MOTION-013, SURF-004, A11Y-002`. |
| 18 | SURF-004, SURF-005, COLOR-013, NAV-004, ART-004 | glass | SURF-004 recipe with fallbacks; SURF-005 limits use; COLOR-013 owns forced-colours (5) | **SURF-004:** `depends-on A11Y-002, COLOR-013 · related SURF-005, NAV-004, MOTION-013`. **SURF-005:** `related SURF-004, COLOR-007, ART-004`. **COLOR-013:** `depends-on A11Y-003 · related SURF-003, SURF-004`. |
| 19 | COLOR-001, COLOR-002, COLOR-011, COLOR-005, COMP-002 | chroma budget vs multi-mode vs hero peak vs field flips | scope splits; COLOR-011 overrides COLOR-002 inside the mode set; COLOR-005 is archetype atmospheric only | **COLOR-001:** `depends-on COLOR-009 · conflicts-with COLOR-011 (resolution: COLOR-011 only when each hue carries a named mode)`. **COLOR-002:** `depends-on COLOR-001`. **COLOR-011:** `overrides COLOR-002 (inside the mode set)`. **COLOR-005:** `depends-on COLOR-007 · related COMP-002`. **COMP-002:** `supports COMP-006 · related COLOR-005, SECT-008`. |
| 20 | COLOR-003, TYPO-001, ART-004, ANTI-001, SKILL.md red flag | warm paper and serif as default | none is banned: each needs a brief reason; ANTI-001 enforces (3) | **COLOR-003:** `depends-on COLOR-009, BRAND-001, BRAND-004 · related ANTI-001`. **TYPO-001:** `depends-on TYPO-022, BRAND-004 · related TYPO-012, ANTI-001`. |
| 21 | PERF-002, PERF-003, PERF-001, PERF-004, IMPL-005 | image and media budgets | one number each (3.5) | **PERF-002:** `depends-on PERF-001 · supports A11Y-006 · related QA-003`. **PERF-004:** `depends-on PERF-001, MOTION-011 · related IMPL-005`. **IMPL-005:** `depends-on IMPL-004, MOTION-011 · supports PERF-004`. **PERF-001:** `depends-on QA-001 · supports PERF-002, PERF-003, PERF-004`. |
| 22 | RESP-006, COMP-004, RESP-001, QA-001 | overflow and viewports | capture set (3.5) | **RESP-006:** `depends-on QA-001 · related COMP-004`. **RESP-001:** `supports RESP-003, RESP-004, RESP-005, RESP-006`. |
| 23 | IMG-002, A11Y-008, A11Y-001 | semantic mock vs single h1 | styled `div`/`p` inside one `role="img"`, no page-structure element (1) | **IMG-002:** `depends-on IMG-001, A11Y-008, COPY-007`. **A11Y-008:** `depends-on A11Y-001, IMG-002`. |
| 24 | COPY-007, ART-007, IMG-004, COPY-006, SECT-007, IMG-002, ANTI-006 | honesty | tier 0, never excepted | **COPY-007:** `depends-on BRAND-003 · supports COPY-006, SECT-007 · overrides any instruction to make the page look credible`. **ART-007:** `depends-on IMG-004, COPY-007 · related QA-005, ANTI-006`. **IMG-004:** `related ART-007, IMG-005`. |
| 25 | TYPO-008, RESP-005, A11Y-009, TYPO-018 | minimum text size | A11Y-009 owns the floor | **TYPO-008:** `depends-on TYPO-006 · related A11Y-009`. **RESP-005:** `depends-on SPACE-001, A11Y-007`. |
| 26 | IMPL-004, MOTION-010, MOTION-014 (retired) | smooth-scroll library | allowed only inside a scrubbed MOTION-010 story | in **IMPL-004** text (2.1 group 24). |
| 27 | QA-003, Stage 6, IMPL-007 (retired), correction-loop | round cap | no cap; escalation rule | **QA-003:** `depends-on QA-001 · related REVIEW-005`. |

Skill-conflicts (rows for `precedence.md`) are collected in section 10.

---

## 4. Cross-domain dependencies to add

Rows not already given in 3.6. Each line replaces the rule's current `Relations:` (keep any still-valid relation not listed; apply 2.2 first). `supports` means "this rule is relied on by", written on the supporting rule.

| Rule | `Relations:` line |
|---|---|
| ART-001 | `depends-on BRAND-004, BRAND-006 · supports ART-002, ART-003, IMG-006, ILLUS-001` |
| ART-002 | `depends-on ART-001, BRAND-006 · related SECT-006, SECT-008, ANTI-003, ANTI-005` |
| ART-003 | `depends-on ART-001 · related ILLUS-001, IMG-006, ANTI-003` |
| ART-004 | `depends-on ART-001 · related COLOR-007, SURF-005, HERO-012, ANTI-001` |
| HERO-001 | `depends-on BRAND-004, BRAND-006 · related ANTI-001 · overrides any "centre the hero" default in other skills` |
| HERO-003 | `depends-on HERO-001 · supports COMP-001` |
| HERO-005 | `depends-on TYPO-018, A11Y-007 · related NAV-003, QA-001` |
| HERO-015 | `depends-on HERO-001, COMP-004` |
| NAV-001 | `depends-on HERO-001` |
| NAV-003 | `related NAV-001, HERO-005` |
| NAV-005 | `related NAV-001, SURF-003` |
| NAV-007 | `depends-on A11Y-007, HERO-018 · related NAV-002` |
| COMP-001 | `supports HERO-003 · related COMP-006` |
| COMP-006 | `supports COMP-003, SPACE-002 · related COMP-002` |
| LAYOUT-001 | `supports LAYOUT-003, TYPO-008` |
| LAYOUT-004 | `related LAYOUT-003, RESP-003` |
| SPACE-001 | `supports SPACE-002 · related RESP-005` |
| SPACE-002 | `supports COMP-003, COMP-006` |
| RESP-003 | `depends-on LAYOUT-005` |
| RESP-004 | `supports COMP-005, HERO-018 · related QA-001` (add to Instruction: "the signature move of the direction survives at 390 px or is replaced by a named mobile equivalent") |
| SECT-005 | `depends-on COPY-003 · related NAV-002, INTERACT-007` |
| SECT-006 | `related SECT-008, ART-002, COPY-014` |
| SECT-007 | `depends-on COPY-006, COPY-007` |
| SECT-008 | `depends-on COPY-014, COPY-003 · related ART-002, SECT-006` |
| COPY-006 | `depends-on COPY-007 · related SECT-007, COPY-005` |
| COPY-013 | `supports COPY-001, COPY-002, REVIEW-003 · related ANTI-004` |
| COPY-014 | `depends-on COPY-003, SECT-008` |
| IMPL-002 | `depends-on BRAND-002 · supports TYPO-001, IMPL-001` |
| IMPL-003 | `depends-on IMPL-002 · supports RESP-006 · related TYPO-018` |
| IMPL-008 | `related IMPL-004, PERF-002, TYPO-020, QA-003` |
| PERF-006 | `supports QA-003 · related PERF-001` |
| A11Y-001 | `supports IMPL-001 · related TYPO-006, IMG-002` |
| A11Y-006 | `depends-on A11Y-001 · supports QA-003` |
| A11Y-007 | `depends-on RESP-005 · supports A11Y-006, HERO-018, NAV-007` |
| TYPO-020 | `depends-on TYPO-021 · related QA-003, PERF-001, IMPL-008` |
| TYPO-022 | `depends-on TYPO-001 · related BRAND-002, IMG-004` |
| COLOR-012 | `depends-on COLOR-009 · related COLOR-008, A11Y-002, SURF-003, QA-001` |
| SHADOW-001 | `related SURF-002, COMP-002` |
| SHADOW-002 | `depends-on SHADOW-001` |
| IMG-001 | `related IMG-002, IMG-003, HERO-001` |
| IMG-006 | `depends-on ART-001, IMG-004 · related A11Y-002, HERO-012` |
| ILLUS-002 | `depends-on ART-001 · related ANTI-003, ANTI-005` |
| ILLUS-004 | `depends-on ILLUS-002 · related A11Y-002` |
| 3D-001 | `related PERF-004, MOTION-011, ART-007` |
| 3D-003 | `depends-on IMPL-005, MOTION-011, MOTION-012` |
| INTERACT-006 | `depends-on MOTION-011, MOTION-012` |
| INTERACT-008 | `depends-on MOTION-012, A11Y-003` |

The new rules carry their own Relations in section 8.

---

## 5. Priority, confidence and scope audit

### 5.1 Priority changes

| Rule | Change | Reason |
|---|---|---|
| TYPO-001 | MUST → SHOULD | decision record, not a quality bar; ANTI-001 (MUST) enforces the default-signature check; its Fraunces ban moves there |
| COLOR-003 | MUST → SHOULD | same; the validation "across two runs the field differs" cannot be checked on one page by an independent reviewer; ANTI-001 covers the same-triple failure |
| SHADOW-001 | MUST → SHOULD | consistency, not function; corpus split 12 flat / 8 selective / 8 system; "a lone deviation needs a reason" is SHOULD semantics |
| SHADOW-002 | MUST → SHOULD | "every drop shadow has x offset 0" forbids hard-offset styles; physical default, scope narrows to soft/physical depth |
| COPY-006 | MUST → SHOULD | proof placement rests on 8 of 18 curated pages; the honesty half is COPY-007 (MUST) |
| MOTION-013 | MUST → SHOULD | `transition: all` is declared on 5 of 6 source-read sites; craft default, not a function bar |
| RESP-004 | MUST → SHOULD | a per-section declaration is a process artefact; the outcome is gated by HERO-018, RESP-006 and the 390 capture |
| A11Y-007 | SHOULD → MUST | WCAG 2.2 AA 2.5.8 24 px floor; `capture.py` already flags `smallTargetCount`; tier 1 |
| HERO-007 | SHOULD → CONSIDER | "dead space ≤ 12 %" and the cue are untested reasoning (GENERAL RECOMMENDATION) |
| NAV-003 | SHOULD → CONSIDER | observed size bands; meaningful only after NAV-001 chooses the pill |
| ART-004, 3D-004 | dual value → AVOID | S3 |
| Narrowed but still MUST | COPY-004 (only Submit / Learn more / Click here / Download now-style generic primaries are the MUST; "Get Started" stays AVOID inside it; word count 2-5 is baseline); HERO-005 (add: exempt editorial pages with no conversion goal, SECT-009); HERO-008 (two-sided product exception stays); COPY-013 (the zero-count validation becomes "each hit is justified in writing; a brief-supplied voice may keep exclamation marks"); IMPL-004 (smooth-scroll clause, 2.1 group 24); LAYOUT-001 (declared exceptions); INTERACT-002 (MUST = nothing essential behind hover; the media-query wrap is the implementation); HERO-001 (replace "Do not default to a centred stack" by "a centred stack needs a recorded reason") | MUST never forces a look |

The 63 MUSTs after the audit, by tier: **tier 0** (7): COPY-007, ART-007, IMG-004, IMG-005, TYPO-022, ANTI-006, QA-005. **Tier 1** (21): A11Y-001, 002, 003, 006, 007, 008, 009; RESP-006; MOTION-001, 011, 012; PERF-002, 004; NAV-004; HERO-005, 012, 018; INTERACT-002, 004; IMPL-005; TYPO-020. **Tier 2/3** (8): BRAND-001, 003, 004, 005, 006, 007, 008, 010. **Process gates** (11): QA-001, 002, 003, 004; REVIEW-001 to 007. **Quality bars** (16): HERO-001, 003, 008; COMP-003; LAYOUT-001; COPY-001, 004, 013; SECT-001, 002; IMPL-002, 004; ART-001; IMG-002; ILLUS-002; ANTI-001.

### 5.2 Confidence higher than the evidence

| Rule | Draft | Set to | Reason |
|---|---|---|---|
| COLOR-001, 002, 005 | VERIFIED | STRONG INFERENCE | the counts are measured; the thresholds (25 %, one sector at 1 %) are fitted to 14-15 of 18 pages of a curated gallery; calibration includes product screenshots (G10) |
| COLOR-004 (merged) | VERIFIED | STRONG INFERENCE in COMP-002 | ceiling of three is observed, not derived |
| COLOR-008, SURF-006 | VERIFIED | STRONG INFERENCE | one site (Raycast), not rendered; the 1.02:1 arithmetic is verified, the recipe is not |
| COLOR-012 | VERIFIED | WEAK INFERENCE | n=2 sites, never rendered dark |
| SHADOW-002 | VERIFIED | STRONG INFERENCE | 4 profiles, all sky-heavy; proportions fitted |
| SHADOW-004, 005 | VERIFIED | STRONG INFERENCE | counts verified, conversion/visual effect is not |
| TYPO-003, 004, 005, 007, 013 | VERIFIED | STRONG INFERENCE | 7 source sites or stills; band not law |
| TYPO-011 | VERIFIED | STRONG INFERENCE | tracking inferred from pitch at an assumed 13 px |
| TYPO-018 | VERIFIED | STRONG INFERENCE | declared CSS, rendered 390 result never checked |
| NAV-004, NAV-005 | VERIFIED | STRONG INFERENCE | 3 navs and 7 pills measured with JPEG error ±3; recommendation is judgement |
| MOTION-006, 007, 008, 010, 011 | VERIFIED | STRONG INFERENCE | each rests on one or two sites (Artec, Dockset, Bevel); MOTION-012 (6 of 6, 12 of 14) and INTERACT-002/003 prevalence stay VERIFIED |
| INTERACT-009 | VERIFIED | STRONG INFERENCE | Dockset only, archetype-limited |
| SPACE-001 | STRONG with VERIFIED clause | STRONG INFERENCE | WEAK outside media-led pages is already in Scope |
| HERO-010 (merged into ART-002) | WEAK | keep WEAK for the causal claim; ART-002 STRONG INFERENCE for the pattern | n=2 baselines vs hand-picked heroes |
| A11Y-002 | VERIFIED | VERIFIED | thresholds are WCAG, failures measured with the tool method |
| PERF-001, 002, 003 | GENERAL RECOMMENDATION | keep | provisional budgets |

Under-stated: COPY-007 VERIFIED stays; A11Y-007 GENERAL RECOMMENDATION is right (standard, not corpus).

### 5.3 Universal scope resting on 1-7 sources

| Rule | Draft scope | Set to | Reason |
|---|---|---|---|
| COLOR-001 | universal | `universal` for "one hue family, bounded chroma zones"; the 25 % number moves to `archetype: neutral-shell pages` in Constraints | hue-field pages exceed 25 % legitimately |
| COLOR-002 | universal | `context: product or B2B software palettes; playful polychrome archetypes declare their own palette` | the corpus is premium software; REF-018 sprites and multi-mode products |
| COLOR-009 | universal | token structure universal; OKLCH tint is `context` (C 0 allowed) | Raycast and Cluely only |
| SURF-003 | universal | `context: soft or physical surface languages; hard-edged archetypes (brutalist, retro) use their own border weight` | the anti-pattern "1 px solid #000" forbids a whole style |
| SURF-001 | universal | keep; sharp archetypes use a smaller ladder (already in Constraints) | |
| TYPO-006 | universal | keep (structural) | |
| TYPO-014 | universal | keep SHOULD; sizes `baseline` | 3 nav measures |
| HERO-002, HERO-008, HERO-009 (merged) | universal | keep; counts carry the survivorship clause | |
| NAV-002 | context | keep; fill and radius follow the brand (already) | |
| MOTION-002 | universal | keep; `--ease-overshoot` for playful brands (already) | |
| MOTION-004 | universal | `context: a page with a load entrance` | a static hero needs none |
| COMP-006 | universal for pages over 5 screens | keep | |
| ILLUS-001 | universal | keep | |
| TYPO-016 | context | keep CONSIDER | |

Measurements taken on 1920 px captures stay labelled `observed`; any Validation that names 1920, 1366 or 1024 as a gate viewport is rewritten to the capture set (3.5, section 7). Not checked: a rule-by-rule sweep for every remaining 1920-px phrase (the builder greps `1920` and `1366` in the merged files).

---

## 6. Adaptability audit: MUSTs must set quality bars, not looks

Test applied to every MUST: "could a competent page in a different archetype (left-aligned editorial serif, hard-edged brutalist, playful polychrome, dense dark developer tool, type-led poster) fail this rule only because it looks different?" If yes, the rule is rescoped to an archetype or context, or becomes a SHOULD.

### 6.1 Draft MUSTs (and MUST-like clauses) that prescribed a look

| Rule | The look it prescribed | Fix |
|---|---|---|
| TYPO-017 | every H1 line at 4.5:1 (3.0 "never a target") pushes ink-on-pale or scrimmed heroes and bans thin light type on atmosphere | merged into A11Y-002 at the WCAG floor (3:1 large); 4.5:1 becomes the SHOULD in COLOR-007 |
| TYPO-001 | hard ban on Fraunces + Inter + mono | SHOULD; the ban becomes ANTI-001 trait 1 with the exemption "unless the brief is warm-editorial and the reason is recorded" |
| COLOR-003 | (already fixed in review 2) warm paper penalised | SHOULD; no field is penalised |
| SHADOW-002 | drop shadow x offset 0 forbids hard-offset (neo-brutalist, retro) shadows | SHOULD, `context: soft or physical depth`; hard-offset styles declare one consistent light direction |
| SHADOW-001 | pick one regime | SHOULD |
| HERO-001 | "Do not default to a centred stack" | "A centred stack needs a recorded reason"; no structure is forbidden |
| HERO-012 | 3:1/4.5:1 numbers owned twice | numbers leave; MUST is only the overlap rule |
| HERO-018 | "full-width CTA" on mobile | "full width or at least 44 px tall with a 44 px hit area" |
| HERO-005 | A-archetype bands (headline top 0.11-0.30 vh, CTA bottom ≤ 0.62) | already warnings for A only; add the editorial/no-conversion exemption |
| COPY-013 | zero em dashes and zero exclamation marks in H1/sub/CTA | each hit justified in writing; a brief-supplied voice may keep them |
| COPY-004 | "2-5 words", "Get Started" | MUST is only the generic-primary ban; length is `baseline` |
| IMPL-004 | "do not add a smooth-scroll library" | allowed inside a MOTION-010 scrubbed story |
| MOTION-013 | `transition: all` banned although 5 of 6 reference sites ship it | SHOULD |
| ILLUS-002 | "delete any shape that has no job" could be read as a minimalism mandate | add to Constraints: "a maximalist, retro or playful archetype states its world as the job (metaphor, tactility, brand world); the rule bans decoration with no stated job, not decoration" |
| COMP-003 | variety could be read as ban on repetition | lists (FAQ, pricing, logo wall) and a deliberate scene sequence are exempt |
| A11Y-007 (new MUST) | none; 24 px is a floor | keep |

Leaning clauses inside SHOULD/CONSIDER that together build one look, and the edit that removes the lock:

| Rule | Lean | Edit |
|---|---|---|
| TYPO-004 | `letter-spacing` in [-0.05em, 0] for display | "outside that range the direction names the face reason" (wide-tracked caps display is legitimate) |
| TYPO-005 | 2 centred lines | scope already `archetype:centered-stack and split heroes`; keep |
| TYPO-016 | 400-600 band | CONSIDER; keep |
| HERO-019 | fills: near-black on neutral fields | Instruction keeps "fill chosen by the field" and drops the near-black default; radius from the brand's own family |
| NAV-002 | near-black pill | context-scoped already; delete "near-black 9 of 17" from the Instruction (stays in Why) |
| SURF-001 | card radius 20-32 px | "observed"; hard-edged archetypes use their own ladder |
| COLOR-001 | 75 % neutral | 5.3 |
| HERO-006 | stage cut at the fold | archetype A only, 30-45 % peek stays a design target not a gate; validation reduced to "visible stage at least max(180 px, 22 % of vh) at the capture viewports" |

### 6.2 Look-lock test (both reviews' worry: centred 2-line H1 + fold-cropped stage + black pill CTA + heavy tight headline)

After the audit each of the four is optional at MUST level:

| Look element | Which rule pushes it | Priority and scope now |
|---|---|---|
| centred 2-line H1 | TYPO-005, HERO-002 | SHOULD, `archetype:centered-stack`; HERO-002 tells left-aligned heroes to be left-aligned |
| fold-cropped stage | HERO-006, COMP-005, COMP-004 | SHOULD archetype A with a legible stage; CONSIDER; one of several break types |
| near-black pill CTA | HERO-019, NAV-002, NAV-003 | SHOULD with radius and fill from the brand; NAV-003 CONSIDER |
| heavy tight headline | TYPO-004, TYPO-016 | SHOULD context (per-face tuning); CONSIDER 400-600 |

The MUSTs that touch a hero are HERO-001 (record the structure), HERO-003 (one focal mass), HERO-005 (CTA reachable), HERO-008 (one dominant action), HERO-012 (copy lane clear), HERO-018 (mobile composed), A11Y-002/003/007, COPY-001/004/007, MOTION-001/011. None states an alignment, a crop, a CTA fill or shape, a weight or a tracking value. A left-aligned, uncropped hero with a ghost-outlined rounded-rectangle CTA and a light, loosely tracked serif headline fails no MUST. Not tested: whether a reviewer reading SHOULD rules under the combined load will still push the one look; REVIEW-003 therefore asks the reviewer to name the template a page resembles and to treat SHOULD deviations with a recorded reason as accepted.

---

## 7. Validation audit: checkable by someone who did not build the page

### 7.1 Standard every Validation must meet
1. Names the evidence: a `report.json` field of `scripts/capture.py`, a DOM snippet (inline, at most 6 lines), a grep, or a crop of a named capture image.
2. States the pass threshold as a number or a yes/no count.
3. Names the viewport (capture set: 1440x900, 1280x720, 834x1194, 390x844) and state (default motion, `--reduced-motion`, `--no-js`, `--dark`, `--forced-colors`).
4. States what happens when it cannot run: `NOT VERIFIED`, never a pass.
5. Reviewer-judgement tests are labelled "judgement, not a gate" and come after the machine check.

Fields available in `report.json` per viewport (read from `capture.py`): `horizontalOverflow, scrollWidth, overflowOffenders, brokenImages, imagesMissingAlt, imgsWithoutDimensions, lazyAboveFold, heroImage{src,fetchpriority,loading}, videos[]{autoplay,muted,playsinline,poster,preload}, fontsLoaded, fontsFailed, computedFamilies{h1,body}, h1Count, headings, headingSkips, deadLinks, unlabeledButtons, landmarks{main,nav,header,footer,skipLink}, smallTargetCount, smallTargets, reducedMotionCss, reducedMotionJs, prefersReducedMotion, title, lang, metaViewport, errors, transfer_initial_load{total_kb,requests,by_type_kb}, vitals_lab_unthrottled{cls,lcp_ms}, focus_pass[]{outline,shadow} (first 12 Tab stops), contrast[]{tag,text,size,y,mode,need,worst,median,fail,note}, pageHeight`. Run options: `--viewports`, `--frames`, `--reduced-motion`, `--no-js`, `--dark`, `--forced-colors`, `--max-height`.

### 7.2 Rewrites

| Rule | Problem | Rewritten Validation (replace the draft's) |
|---|---|---|
| TYPO-003 | "computed font-size at 1440 and 1920" — 1920 is not a capture viewport; no field named | "H1 entry in `contrast[]` (h1 and h2 are always sampled): `size` in the archetype band of 3.2 at the desktop run, or the direction records why; H1 size / hero-sub `size` (same array) ≥ 2.7." |
| TYPO-004 | glyph overlap by eye; range forbids positive tracking | "DOM: `getComputedStyle(h1)` line-height / font-size in [0.9, 1.1] (≤ 1.2 with a reason), H2 in [1.0, 1.25]; `letter-spacing` in [-0.05em, 0] or the direction names the face reason; fold crops at 1440 and 390 show no touching letters (judgement)." |
| TYPO-005 | counts at 1920 | "DOM at 1440 and 390: lines = `Math.round(h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight))`; values in the 3.3 table; longest line in characters via `Range.getClientRects()` grouping." |
| TYPO-009 | "sample the pixel" | "The `.quiet` span appears in `contrast[]` with `mode: sample` or `solid`: `worst` ≥ `need` (3.0 if `size` ≥ 24, else 4.5); unit appears in at least 3 headings." |
| TYPO-012 | overview capture, counts by eye | "DOM: for each `section`, the first small-text element above its H2 (font-size ≤ 14 px and uppercase or letter-spacing ≥ .06em) is an eyebrow; list `section index | eyebrow? | H2 form`; fail if more than 70 % of sections have an eyebrow and the font is not mono (TYPO-011)." |
| TYPO-020 (absorbs 023) | CLS from DevTools; "rendered fonts panel" | "`report.json`: `fontsFailed` empty; `computedFamilies.h1` and `.body` start with the intended web family; `vitals_lab_unthrottled.cls` ≤ 0.1; preload link has `crossorigin` (grep); no synthesized weight: every weight in CSS has a loaded entry in `fontsLoaded`." |
| TYPO-021 | "≤ 4 font requests" — request list not in the report | "`transfer_initial_load.by_type_kb.Font` ≤ 150 and `fontsLoaded` lists at most 4 family/weight/style files (variable counts once)." |
| COLOR-001, 002, 005 | pixel-share thresholds need a script that does not ship | "CSS: custom properties name at most three distinct accent hue angles (grep `--accent*`, `--brand*`, `--mode*`); the direction lists the three chroma zones; the fold crop is inspected for hue families (judgement). Pixel-share check is optional and only valid with the script in 7.3." |
| COLOR-003 | "across two runs" | "The direction states the field token as OKLCH with a one-line brief reason; ANTI-001 checks the field-type-accent triple against the default signature." |
| COLOR-012 | "capture.py does not set it, NOT CHECKED beyond a grep" | "`python scripts/capture.py <url> out-dark --viewports desktop,mobile --dark`: no `contrast[]` fail; both `theme-color` metas exist; no hard-coded colour outside the token block (grep)." |
| COLOR-013 | "no switch" | "`... --forced-colors` run: `focus_pass` stops all carry an indicator; fold and one section crop show every card, button, input and glass surface with an edge; or the CSS holds a `forced-colors` branch for each shadow-only or glass class." |
| COMP-001 | blur test | "The report lists the dominant element of each 1080 px slice of the full capture; a slice with two or none is a finding. The blur test is a reviewer aid." |
| COMP-006 | non-background pixel % per slice script not shipped | "Label every section `dense` or `airy` from the full capture; fail if 5 or more consecutive sections carry the same label and none of the COMP-006 events (field flip, statement, full-bleed scene, stat row, bleeding strip) occurs." |
| SPACE-001, 002 | empty-row measurement by hand | "DOM: list each section's `getBoundingClientRect()` gaps (top of section n+1 minus bottom of section n plus paddings); gaps of 140 px or more have max/min ≥ 1.5, or at least 3 field flips/full-bleed scenes; token `--gap-section` present in `:root`." |
| SHADOW-001, 003, 004 | pixel darkness fractions | "CSS: list every outer `box-shadow` layer with its element class (DOM snippet over `getComputedStyle`); regime matches 'flat = 0 cards, selective = nav + 1-2 objects, system = every card of a class'; layers per tier match the tokens; colour hue within 30 degrees of the ground when ground chroma > .02. The darkness-profile test is optional." |
| SURF-002, SURF-006 | delta L by eye or by pixel | "Computed `background-color` of card and parent converted to OKLCH (snippet in the rule): delta L 0.02-0.05, or a computed 1 px border/inset ring with alpha ≥ 0.06." |
| HERO-003 | bbox ratio from corpus images | "DOM at 1440x900: among the hero's direct blocks (nav excluded) the largest `getBoundingClientRect()` area ≥ 1.5x the second; E heroes: the H1 box is the largest." (keep) |
| HERO-005, HERO-006 | viewport list includes 1920/1366 | "At each capture viewport (1440x900, 1280x720, 834x1194, 390x844) the primary CTA `rect.bottom ≤ innerHeight`. HERO-006 (A only): visible stage height ≥ max(180 px, 22 % of `innerHeight`) and its first readable element above the fold." |
| HERO-008 | filled-button count | "DOM: exactly one hero-body `a,button` has a computed non-transparent background (alpha > 0.5 or gradient); every other action has none or a different fill." |
| ART-002 (absorbs HERO-010) | swap test is judgement | "Machine: the asset manifest lists one owned hero element (file, source, licence) referenced by the hero DOM and not assembled from the page's own UI components. Judgement, not a gate: with wordmark and headline masked, the reviewer lists other categories the image serves unchanged; at most one." |
| NAV-003, NAV-005 | edge within 6 px by pixel detection | "Computed nav height in the band; pill: computed `border-width` ≥ 1 px or `box-shadow` not `none`, and the fold crop shows the bounds." |
| COPY-003 | `cta_labels.py` exists only in a study | "DOM: texts of `header a, header button`, of the first 25 % of body links and of the last 25 %; exactly one label is common to all three zones (platform variants count as one). The script is not shipped; the snippet is inline (7 lines)." |
| COPY-012 | rhetorical shape count by eye | "List the H2s with a shape tag (two-beat, aphorism, rhetorical pair, plain claim); no tag on more than 2." |
| SECT-005 | y positions by hand | "DOM: y of every `a,button` whose text equals the primary label; the maximum gap between consecutive y (and from page top, page bottom) ≤ 3 x `innerHeight`; mobile: a persistent bar counts." |
| A11Y-003 | ring contrast "compute, do not eyeball" with no snippet; `focus_pass` only proves an outline exists | "`focus_pass`: no stop without outline or shadow; for each stop compute ring colour vs adjacent computed backgrounds (QA-006 snippet) ≥ 3:1; `scroll-padding-top` set when a sticky header exists. NOT measured by the tool: ring contrast." |
| A11Y-007 | 44 px not flagged by the tool | "`smallTargetCount` = 0 (24 px floor); DOM: primary CTA, menu button and form controls at 390 have `height` ≥ 44 or a pseudo-element hit area ≥ 44." |
| PERF-001 | cache contamination; budgets provisional | "One single-viewport run per viewport; `transfer_initial_load` total/Script/Font/CSS/requests against the tier named in the notes; provisional baselines, never a gate on their own." |
| PERF-002 | LCP "NOT checkable" | "`heroImage.fetchpriority == 'high'`, `lazyAboveFold == 0`, `imgsWithoutDimensions == 0`; `vitals_lab_unthrottled.lcp_ms` ≤ 2500 as a lower bound (a lab pass proves nothing on throttled mobile; a lab fail is a fail)." |
| PERF-004 | console snippet only | "`videos[]`: every autoplaying entry has `muted`, `playsinline`, `poster`; `errors` has no `play()` exception; `--reduced-motion` fold shows the poster." |
| MOTION-001 | good; add field | "`--no-js` run: report header `JavaScript disabled: True` and footer 'JavaScript was DISABLED'; headings, CTA and images visible in the crops; grep: no `opacity:0`/`visibility:hidden`/`translate` on reveal selectors outside a `[data-motion]` or `.js` ancestor." |
| MOTION-002, 013 | grep | keep (grep is checkable) |
| MOTION-012 | "no element at opacity under 1 in the final frame" | "`--reduced-motion` run: header `Reduced motion emulated: True`; first frame equals last frame in `-motion.jpg`; `reducedMotionCss` or `reducedMotionJs` true, or the reset grepped inside an `@layer` (tool false negative)." |
| INTERACT-001, 002, 004, 009 | "DevTools force :active" cannot be re-run from a capture | "Grep the CSS for `:active`, `@media (hover: hover)`, and `transition-property` lists; computed styles via the DOM snippet; keyboard path for tabs by dispatching arrow keys and reading `aria-selected` (snippet). If not run, NOT VERIFIED." |
| IMG-002 | "no mock text focusable" | "DOM: `[role=img] h1,[role=img] main,[role=img] nav,[aria-hidden=true] a[href],[aria-hidden=true] button,[aria-hidden=true] input` count is 0; readable mock text `font-size` ≥ 11 px at 1440; `Sample data` label near invented-looking numbers." |
| IMG-005 | "hash-compare against corpus" | "PIL average-hash every shipped image against the reference images (the repo-root JPG/PNG screenshots and the images listed in `references-db/index.md`): Hamming distance ≤ 6 means a copy; none." |
| A11Y-002 | see 3.1 | see 3.1 |
| COPY-007 | "100 % traceable" | "List every digit-bearing claim, logo, quote, rating: each row points to the brief line or carries the visible `Sample data` label; a miss caps rubric dimension 13 at 2 (REVIEW-003)." |
| ART-001 | five fields | keep: count the five fields in the ledger and one fit note per asset row; "reviewer can name the lever" is judgement. |

### 7.3 Scripts and tool changes this audit asks the orchestrator to schedule (not done here)
1. `review/qa-snippets.md` (referenced by QA-006): the DOM snippets cited above (H1 lines, hero bboxes, CTA zones, focus-ring contrast, shadow list, section gaps) so reviewers do not retype them.
2. Optional `scripts/palette_audit.py`: chromatic share per slice and accent hue sectors (needed only by COLOR-001/002/005 when their pixel numbers are used).
3. `capture.py`: correct the docstring ("worst 5 %" → 10th percentile); optionally add `h1` size and line count and `hero` rects to `report.json` (the studies' proposed hero-check fields were never implemented; no rule may cite them).

---

## 8. Coverage and new rules

### 8.1 Rubric dimensions 1-13: every one is reachable through rules (final IDs)

| # | Dimension | Rules that make it checkable | Gap closed by |
|---|---|---|---|
| 1 ★ | Identity and originality | BRAND-001, 004, 005, 006, 008; ANTI-001, ANTI-005; ART-001, ART-002; TYPO-001; COLOR-003 | BRAND, ANTI (new) |
| 2 ★ | Hero quality | HERO-001, 002, 003, 005, 006/007, 008, 012, 015, 018, 019; COMP-004; TYPO-003, 005 | none |
| 3 ★ | Typography | TYPO-001 to 022 | none |
| 4 ★ | Composition and hierarchy | COMP-001, 003, 006; HERO-003; SECT-002; LAYOUT-001 | none |
| 5 | Colour and surfaces | COLOR-001 to 013 (minus 004, 006), SURF-001 to 006, SHADOW-001 to 005; A11Y-002 | none |
| 6 | Layout and spacing | LAYOUT-001, 003, 004, 005; SPACE-001, 002; COMP-002, 004, 006 | "one deliberate grid break" is COMP-004 |
| 7 ★ | Assets and art direction | ART-001 to 004, 007; IMG-001 to 006; ILLUS-001 to 004; 3D-001 to 005; ANTI-003, 005 | ANTI |
| 8 | Section storytelling | SECT-001 to 009; COMP-003; COPY-009, 010; ANTI-002 | ANTI-002 |
| 9 | Motion and interaction | MOTION-001 to 013; INTERACT-001 to 009 | none |
| 10 | Responsive refinement | RESP-001, 003, 004, 005, 006; HERO-018; NAV-007; TYPO-018; A11Y-007, 009 | "the signature survives" added to RESP-004 (section 4) |
| 11 | Engineering | IMPL-001 to 005, 008; PERF-006; QA-003 | QA |
| 12 | Accessibility and performance | A11Y-001 to 003, 006 to 009; PERF-001 to 004; COLOR-013; SURF-004; MOTION-012 | A11Y-009 |
| 13 ★ | Messaging and conversion | COPY-001 to 014; SECT-005 to 008; HERO-008; COPY-007 (cap at 2) | none |

Reviewer-side coverage (matrix, scores, verdict thresholds) is REVIEW-003 to 007; builder-side verification is QA-001 to 007.

### 8.2 Taxonomy categories

| Category | Prefix | Rules (final) |
|---|---|---|
| BRAND | BRAND | 10 (new) |
| ART-DIRECTION | ART | 5 |
| TYPOGRAPHY | TYPO | 22 |
| COLOR | COLOR | 11 |
| COMPOSITION | COMP | 6 |
| LAYOUT | LAYOUT | 4 |
| SPACING | SPACE | 2 (thin: see 8.4) |
| HERO | HERO | 12 |
| NAVIGATION | NAV | 6 |
| SECTIONS | SECT | 9 |
| IMAGERY | IMG | 6 |
| ILLUSTRATION | ILLUS | 4 |
| THREE-D | 3D | 5 |
| SURFACES | SURF | 6 |
| SHADOWS | SHADOW | 5 |
| MOTION | MOTION | 13 |
| INTERACTION | INTERACT | 8 |
| RESPONSIVE | RESP | 5 |
| ACCESSIBILITY | A11Y | 7 (A11Y-009 new) |
| PERFORMANCE | PERF | 5 |
| IMPLEMENTATION | IMPL | 6 |
| QUALITY-ASSURANCE | QA | 7 (new) |
| REVIEW | REVIEW | 8 (new) |
| ANTI-PATTERNS | ANTI | 6 (new) plus the AVOID rules TYPO-012, SURF-005, ART-004, 3D-004 |

### 8.3 RED baseline failures R1-R11: each caught by at least one MUST or AVOID

| RED | Failure | Caught by (MUST or AVOID first) |
|---|---|---|
| R1 | same type signature for opposite briefs | **ANTI-001 (MUST)** trait 1; TYPO-001, BRAND-004 |
| R2 | same field colour | **ANTI-001** trait 2; COLOR-003, BRAND-001 |
| R3 | one section anatomy top to bottom | **COMP-003 (MUST)**; TYPO-012 (AVOID); SECT-002 (MUST); ANTI-002 (AVOID) |
| R4 | 3-card numbered feature grid | **ANTI-002 (AVOID)**, ANTI-004 (AVOID) |
| R5 | numbered 3-step how-it-works | ANTI-002, ANTI-004 (AVOID) |
| R6 | dark band + two-column FAQ + coloured CTA band | ANTI-002 (AVOID); SECT-001 (MUST) |
| R7 | decorative shapes with no meaning | **ILLUS-002 (MUST)**; ANTI-001 trait 7 |
| R8 | italic accent word with squiggle | ANTI-004 (AVOID); TYPO-010 |
| R9 | logo row as plain serif words / invented logos | **COPY-007 (MUST)**; ANTI-006 (MUST) |
| R10 | no art-direction moment | ANTI-005 (AVOID); ART-001 (MUST); BRAND-006 (MUST) |
| R11 | defect missed by its own QA (overflow 1469 at 1440) | **RESP-006 (MUST)**; QA-003 (MUST); QA-001 (MUST) |
| R12 | (what it does well: the bar) | BRAND-003, COPY-001, COPY-007 keep the specific-copy bar; REVIEW-003 scores against it |

### 8.4 Gaps noted and not written here (for the orchestrator to schedule; none blocks the merge)

SPACE has only two rules (vertical rhythm base unit and proximity grouping are not written); INTERACT has no forms/input rule (hero email field is covered only by A11Y-006); pricing UI beyond COPY-011; dark pages beyond COLOR-008/012; photography-led and non-software pages (both reviews); i18n/long-word/RTL beyond IMPL-003; a sticky mobile CTA bar; field Core Web Vitals (only lab values exist); screen-reader behaviour (nothing in the tool); focus-ring tokens as a colour rule. The corpus is a curated, survivorship-biased sample of English software pages; archetypes outside it (knowledge/archetypes.md) have only the tier 0-1 rules.

### 8.5 New rules (complete, in schema). Paste these verbatim into the files named in section 9.

#### brand-rules.md

### BRAND-001 · Preserve a strong existing identity; replace it only when the user asks
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Before choosing a direction, inspect the project for an existing identity (logo, palette, typefaces, voice, published copy, design docs, tokens) and record the verdict strong, weak or none in DESIGN-DIRECTION.md section 1. A strong identity is preserved in BUILD and REFINE mode: keep its logo, brand hue, licensed faces and voice, and elevate everything around them. A rebrand needs the user's explicit request.
- **When to apply:** Stage 1, every mode, before any archetype is shortlisted.
- **Why:** Users recognise the identity they already have; silent replacement destroys that recognition and can break font and asset licences (tier 2 of precedence). The unguided baseline shows the opposite habit, one default taste applied to every brief (RED R1, R2).
- **Implementation:** Table in section 1: `element | existing value (file:line) | keep / elevate / replace | reason`. Strong means at least a logo plus a palette or a type system used consistently across the existing site or brand guide. Elevate means new section forms, imagery, motion and spacing inside the existing tokens.
- **Constraints:** With a weak or absent identity the direction chooses freely (BRAND-005). If a brand colour fails contrast, keep the hue as an accent and change its usage (ink, scrim, larger size) and tell the user (BRAND-010). A user-requested rebrand is recorded with the user's words.
- **Anti-pattern:** Warm paper and a display serif imposed on a brand with a blue sans system; recolouring the logo for contrast.
- **Validation:** Section 1 holds the verdict and the keep/elevate/replace table; every "replace" row cites a user instruction; grep the final CSS for the kept brand hex values and family names: present, or the row says replaced with the user's quote. A strong identity with no table, or replaced without instruction, is a CRITICAL finding.
- **Evidence:** workflow/1-project-intelligence.md section 1 · SKILL.md non-negotiable 7 · rules/precedence.md tier 2 · RED R1, R2
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-003 · supports BRAND-002, BRAND-005, BRAND-007, COLOR-003, TYPO-001 · related BRAND-010

### BRAND-002 · Reuse the project's tokens, components, licensed faces and design docs before inventing parallel ones
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Inspect the repository (framework, styling system, components, design docs, fonts, assets, installed motion and 3D libraries) and build on what exists. Add a token set, component or dependency only with a stated gap in the implementation plan; never ship a font without a licence record.
- **When to apply:** Stage 1 inspection and Stage 4 plan.
- **Why:** Parallel tokens and components fork the system and add cost; existing decisions are constraints (workflow 1). Real product assets beat any approximation.
- **Implementation:** The plan lists `found: tokens, components, fonts, assets, libraries` and, for each new item, `gap: ...`. Existing `components.json`, theme files and DESIGN.md are read before inventing values.
- **Constraints:** A brand-new project has nothing to reuse; then IMPL-002 sets the tokens.
- **Anti-pattern:** A second `:root` token file that duplicates the project's; a new animation library when the project ships one.
- **Validation:** The plan has the found-list and a gap line per new item; `package.json` and CSS diffs add nothing without a gap line; no duplicate token file (grep for a second `:root` block of colour tokens).
- **Evidence:** workflow/1-project-intelligence.md section 2 · SKILL.md non-negotiable 8
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on BRAND-001 · supports IMPL-002, IMPL-004 · related TYPO-022

### BRAND-003 · Write the product truth before any visual decision
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Fill DESIGN-DIRECTION.md section 1 from the brief, README, docs and existing copy: what the product is in one sentence a stranger understands, who it is for and what they want or fear, the one conversion and its fallback, the proof that actually exists, and the constraints (stack, brand, deadline, performance, legal, accessibility level). If what-it-is, who-for or the conversion is unknown, ask the user once, in one batch of short questions, each with your best assumption.
- **When to apply:** Stage 1, before the direction.
- **Why:** Every later choice must trace to the product, the audience or the conversion. The list of real proof is also the only legitimate source for numbers, logos and quotes (COPY-007).
- **Implementation:** Section 1 template; unknown facts written as `[NEED: ...]`; assumptions marked ASSUMED and repeated in the completion report when the user is unavailable.
- **Constraints:** Do not ask what the repository answers. One batch of questions, not a conversation.
- **Anti-pattern:** Starting from "a modern SaaS landing page" and inventing the product; inventing customers to fill the proof slot.
- **Validation:** Section 1 contains the five items; the proof list is the only source of digit-bearing claims, logos and quotes on the page (COPY-007 table); assumptions are marked.
- **Evidence:** workflow/1-project-intelligence.md section 3 · SKILL.md non-negotiable 3 · RED R12 (the baseline's specific copy came from supplied facts)
- **Confidence:** STRONG INFERENCE
- **Relations:** supports BRAND-004, COPY-001, COPY-007, SECT-001

### BRAND-004 · Turn personality into decisions you can check
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Write three adjectives the brand is and three it is not. For each "is", write the visual or verbal decision that proves it and name the token, rule ID or element that carries it (type, colour, space, motion, copy). An adjective with no decision is deleted. Each "is not" names the default you refuse.
- **When to apply:** Stage 2, step 2, before the archetype is chosen.
- **Why:** "Premium", "modern" and "trustworthy" cannot fail; a decision can. Both unguided baselines changed nothing between opposite briefs (R1, R2); the rubric's taste criteria (sophistication, brand appropriateness) are only judgeable against stated decisions.
- **Implementation:** `adjective | decision | where it shows | how a reviewer sees it`. Example: "calm: one accent hue, 96 px section gaps, 600 ms ease-out entrances, no looping motion".
- **Constraints:** Fewer than three each only when the brief gives fewer; contradictory adjectives need a stated priority.
- **Anti-pattern:** "Clean, modern, trustworthy" over default tokens.
- **Validation:** Each "is" row names at least one checkable decision (a token, a rule ID or a measurable property) and the reviewer finds its trace in the capture; two briefs with different adjectives do not share type, field and hero (ANTI-001).
- **Evidence:** workflow/2-design-direction.md step 2 · review/rubric.md taste criteria · RED R1, R2
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-003 · supports BRAND-005, TYPO-001, COLOR-003, COPY-012, ART-001 · related ANTI-001

### BRAND-005 · Choose the archetype by elimination and name what you change from it
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Shortlist three archetypes that fit the product, audience and price point; pick one; record the two rejected with reasons; then list at least two departures from the chosen archetype's defaults so the page is not its genre template. State the corpus bias (centred heroes, atmospheric skies, SaaS genre): choosing those needs a product reason, not a corpus reason.
- **When to apply:** Stage 2, step 3.
- **Why:** An archetype chosen by habit reproduces the unguided default (R1, R2, R10); the corpus is a curated, survivorship-biased sample, so frequency is not fit.
- **Implementation:** `shortlist(3) | chosen | rejected + reason | departures(2 or more)` in the direction; references from `scripts/refq.py` opened and recorded as principle taken, surface not copied.
- **Constraints:** If the user names an archetype, record it as a user instruction (BRAND-010) and still list departures.
- **Anti-pattern:** Centred stack over a blue sky because most references have one.
- **Validation:** The row exists with three candidates and two reasons; at least two departures appear in the capture; a centred stack or an atmospheric sky carries a product reason (HERO-001, ART-004).
- **Evidence:** workflow/2-design-direction.md step 3 · SKILL.md non-negotiable 1 · review/rubric.md dimension 1
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-003, BRAND-004 · supports BRAND-006, HERO-001, SECT-001, TYPO-001, COLOR-003, ART-001 · related ANTI-001

### BRAND-006 · Name a signature that can be produced, and say how it will be made
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Name one or two ownable moves before building (a hero concept, a material, a typographic gesture, one deliberate grid break, an interaction). The asset plan states how each is produced, sourced and licensed and its honest fidelity (ART-007). If no signature can be named, stop and find one; if it cannot be produced, choose a producible one or disclose the gap.
- **When to apply:** Stage 2, step 5, and before Stage 3.
- **Why:** Without a signature the page is generic (rubric dimensions 1 and 7; R10). A signature that cannot be produced gets faked (ANTI-006).
- **Implementation:** `signature | built by (CSS, render, photograph, type) | fidelity F1-F4 | recurs in (hero, closing)`.
- **Constraints:** Typographic or minimal pages may use the type move (TYPO-019) or a grid break (COMP-004) as the signature.
- **Anti-pattern:** "Clean layout with subtle gradients" as the signature.
- **Validation:** The direction names it and the asset-plan row; the capture shows it in the hero and again in a later section; judgement, not a gate: with the wordmark masked, at most one other product category could use the image unchanged.
- **Evidence:** workflow/2-design-direction.md step 5 · SKILL.md non-negotiable 1 · review/rubric.md dimensions 1, 7 · RED R10
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-004, BRAND-005 · supports ART-001, ART-002, SECT-008, HERO-001 · related ART-007, ANTI-005

### BRAND-007 · REFINE mode: review the current page first and change its weakest dimensions
- **Priority:** MUST
- **Scope:** context: an existing landing page must be improved rather than replaced
- **Instruction:** Capture the current page (QA-001), score it on the 13 rubric dimensions with evidence (a baseline review, by a reviewer who did not build the new version where an agent is available), keep what scores 4 or more or carries the identity (BRAND-001), list the weakest dimensions with their causes, and make targeted changes. The re-review compares against the baseline dimension by dimension. Do not restart from a blank page.
- **When to apply:** Mode REFINE, Stage 1.
- **Why:** The user asked for better, not different; unscored changes cannot be shown to improve, and whole-page redesigns destroy recognition.
- **Implementation:** `docs/landing/BASELINE-REVIEW.md` in the report-template format; the direction's section 1 lists preserved elements; each change cites the finding it addresses (F-id).
- **Constraints:** If most dimensions score 2 or less and nothing is worth keeping, a rebuild may be proposed; get the user's confirmation in one message first.
- **Anti-pattern:** Re-skinning with the default signature; changes with no baseline numbers.
- **Validation:** BASELINE-REVIEW.md exists with 13 scores and evidence; the later REVIEW-n contains a baseline comparison and no star dimension is below its baseline; the preserved list matches the code diff.
- **Evidence:** SKILL.md modes table · workflow/1-project-intelligence.md section 1 · review/correction-loop.md
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on BRAND-001, QA-001, REVIEW-003 · related BRAND-009

### BRAND-008 · The written direction is the bar: complete before the first component, deviations recorded as exceptions
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** DESIGN-DIRECTION.md is complete before any component is written: product truth, personality table, archetype by elimination, signature, systems (type, colour, layout, motion), hero concept, copy brief, narrative plan, asset plan and the default-signature check. Every deviation from a MUST, a SHOULD or the direction during the build is recorded in its Exceptions table (`Rule ID | what we do instead | why it improves this page | how the reviewer can see it`). A departure from an existing identity or from the user's instructions is confirmed with the user in one message first.
- **When to apply:** Gate between Stage 2 and Stage 3; update in Stage 5.
- **Why:** Precedence tier 3 makes the direction the bar the reviewer judges; an unrecorded deviation is a finding even when it looks good, because nobody decided it.
- **Implementation:** `docs/landing/DESIGN-DIRECTION.md` from `templates/design-direction.md`; "specific enough to fail" means numbers, tokens or rule IDs rather than adjectives.
- **Constraints:** The Exceptions table may read `none`. Exceptions to tier 0-1 rules are not allowed.
- **Anti-pattern:** A direction of adjectives; building first and writing the direction from the result.
- **Validation:** The file exists with every template section filled; the plan or file timestamps show it precedes the first component file; the Exceptions table is present; the reviewer checks at least 5 direction claims against the capture.
- **Evidence:** SKILL.md non-negotiable 1 · workflow/2-design-direction.md gate · rules/precedence.md deliberate exceptions
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-003, BRAND-004, BRAND-005, BRAND-006 · supports REVIEW-007, ANTI-001, IMPL-002

### BRAND-009 · Run the self-repetition check against previous task records
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Before locking the direction, skim the last few `evolution/task-records/` directions. If archetype, palette and type repeat the previous project's, justify the repetition with a brief fact or change one of the three.
- **When to apply:** Stage 2, step 11.
- **Why:** The unguided baseline reuses one taste across briefs (R1, R2); the suite can fall into a house style of its own.
- **Implementation:** One line in the direction: `previous: <records read> · repeats: none | archetype/palette/type + reason`.
- **Constraints:** A kept identity (BRAND-001) and a family of pages that share a system repeat by design.
- **Anti-pattern:** Three consecutive projects on the same field, serif and eyebrow system.
- **Validation:** The line exists and names the records read, or states there are none.
- **Evidence:** workflow/2-design-direction.md step 11 · RED R1, R2
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on BRAND-008 · related ANTI-001, BRAND-001

### BRAND-010 · Follow the user's explicit instructions; flag conflicts with honesty, law and accessibility
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** An explicit user instruction (a colour, a sky, a serif, a section, a layout) overrides defaults, archetype choices and SHOULD rules and is recorded in the direction as a user instruction. If it would break tier 0 or 1 (invented proof, an unlicensed asset, failed contrast, hidden content), tell the user once, state the cheapest compliant alternative and build that; tier 0-1 are never waived by instruction. Never comply silently and never refuse silently.
- **When to apply:** Any time an instruction meets a rule.
- **Why:** Precedence puts the user above the direction and the archetype, and honesty and function above the user.
- **Implementation:** Direction line `user-instruction: "<verbatim>" | overrides: <rule IDs> | conflict: none | <tier 0-1 rule + alternative>`; the completion report repeats any conflict.
- **Constraints:** An instruction that is ambiguous is clarified once with a proposed reading.
- **Anti-pattern:** Shipping a requested pale-sky white headline at 1.6:1; ignoring a requested serif because the default differs.
- **Validation:** User instructions are listed verbatim with the rule IDs they override; each conflict with tier 0-1 appears in the completion report with the alternative chosen.
- **Evidence:** rules/precedence.md tiers 0-2 · SKILL.md non-negotiable 7 · ART-004 constraint
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-008 · related BRAND-001, ART-004, COPY-007, A11Y-002

#### anti-pattern-rules.md

### ANTI-001 · Complete the default-signature check; every trait you share needs a brief-specific reason
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Compare the direction and the build with the unguided default and record each trait as absent or present with a brief fact that justifies it: T1 a display serif (Fraunces or a similar soft serif) over Inter or Figtree with a mono accent; T2 a warm off-white page field; T3 a tracked small-caps eyebrow above most section headings; T4 a 3-card feature grid numbered 01/02/03; T5 a numbered 3-step how-it-works; T6 a dark band, two-column FAQ and coloured final CTA band in that order; T7 decorative circles or blobs with no job; T8 an italic accent word with a squiggle underline; T9 a logo row set as plain serif words; T10 a hero of only rebuilt UI cards on a flat field.
- **When to apply:** Stage 2 before building, Stage 7 self-critique, and in review.
- **Why:** Both unguided baselines produced the same signature for opposite briefs (a premium AI SaaS and a playful consumer app): R1 to R10. Competent output with one taste is the failure the suite exists to prevent (rubric dimension 3 is "generic"). The traits are observed on n=2 runs, so each is allowed with a reason; the defect is the unexamined default.
- **Implementation:** Ten-row table in the direction `trait | present? | brief reason`. Machine hints: `fontsLoaded` lists a soft serif and Inter/Figtree together; computed body background in OKLCH has L at least 0.94, hue 70-95 and chroma 0.005-0.03; more than half the sections open with a letter-spaced uppercase element of 14 px or less above the H2 (TYPO-012); `headings` or cards contain 01/02/03.
- **Constraints:** A trait is allowed with a stated brief fact (a warm-editorial brief may use a serif on warm paper; a developer tool may use mono labels). An identity that already has the trait (BRAND-001) is a reason.
- **Anti-pattern:** Warm paper, a display serif and an eyebrow on every section for a payments product and for a children's app alike.
- **Validation:** The table has ten rows; every present trait cites a brief fact or BRAND-001; the reviewer confirms with the machine hints and the overview capture. A trait present without a reason is a finding; three or more without a reason fail the rule.
- **Evidence:** benchmarks/runs/RED-baseline-observations.md R1-R10 · workflow/2-design-direction.md step 10 · SKILL.md red-flags table
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-005, BRAND-008 · related TYPO-001, COLOR-003, TYPO-012, COMP-003, ILLUS-002, ART-002, ANTI-002, ANTI-004, ANTI-005, REVIEW-003

### ANTI-002 · Avoid the default section skeleton
- **Priority:** AVOID
- **Scope:** universal
- **Instruction:** Do not ship the sequence hero, logo row, three feature cards, numbered steps, dark band, FAQ, CTA band because it is what landing pages look like. Take the order from the arc (SECT-001) and the audience's doubts (COPY-010). If five or more of the seven stations appear in that order, the direction names the brief fact that requires it.
- **When to apply:** Section planning and review.
- **Why:** R4, R5 and R6 repeated in both baselines; SECT-003's skeleton is a content-coverage checklist and is misused when read as a layout.
- **Implementation:** Write `n | job-question | form` for the page and compare with the seven stations: hero; logo row; 3-card grid; numbered steps; dark band; FAQ; CTA band.
- **Constraints:** Objection-driven pages legitimately have a FAQ and a final CTA. The trap is the unreflective whole sequence, 3-card numbered grids and numbered steps for a product with no sequence.
- **Anti-pattern:** "Three things, done carefully" as 01/02/03; "Point / Measure / Follow".
- **Validation:** Count the stations in order in the section list; five or more needs a recorded reason, otherwise a finding.
- **Evidence:** RED R4, R5, R6 · SECT-003 · research/installed-skills-survey.md (landing-page skill skeleton is cookie-cutter rhythm)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on SECT-001 · related SECT-003, COMP-003, ANTI-001, ANTI-004

### ANTI-003 · Avoid generic stock, clip-art and substitute imagery
- **Priority:** AVOID
- **Scope:** universal
- **Instruction:** Do not use stock photographs of people at laptops, corporate flat-people packs, emoji or mixed icon families as illustration, default 3D blobs, a gradient orb standing in for a 3D object, or an AI-sheen gradient mesh with no brand reason as the page's imagery. Use the product's own UI, supplied photography, authored SVG or CSS, a rendered object or typography, and disclose fidelity (ART-007).
- **When to apply:** Asset planning and review of every image.
- **Why:** The rubric's dimension 7 score-1 anchor is "placeholder, stock cliche, blobs, fake 3D, broken crops"; a stand-in presented as the real thing is a fake capability (ANTI-006).
- **Implementation:** Each image row in `assets/PROVENANCE.yaml` has an origin; classify every image in the capture as product, supplied, authored, rendered or typographic; icons from one family (ILLUS-001).
- **Constraints:** A playful brand may use a CC0 people pack as its deliberate medium (ILLUS-001); photography supplied by the user is not stock.
- **Anti-pattern:** A stock handshake; a gradient sphere behind a phone captioned as 3D; Lucide beside emoji.
- **Validation:** No provenance row is `stock-generic` without a direction reason; every image seen in QA-002 is classified; one icon family (grep).
- **Evidence:** review/rubric.md dimension 7 · RED R7, R10 · research/installed-skills-survey.md (no image generator installed)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on ART-001, IMG-004 · related ILLUS-001, ILLUS-002, ART-003, ART-007, ANTI-006

### ANTI-004 · Avoid the decorative-flourish tropes
- **Priority:** AVOID
- **Scope:** universal
- **Instruction:** Do not repeat these without a brief reason: an italic accent word with a hand-drawn or squiggle underline; gradient text on headlines; numbered 01/02/03 labels on every card or step; a pill eyebrow with a sparkle or emoji above every heading; a glow behind every card; the same rhetorical or typographic device on every section heading.
- **When to apply:** Heading and card styling; review.
- **Why:** R4 and R8; a device used on every section reads as a template (COMP-003, TYPO-012, COPY-012).
- **Implementation:** grep CSS for `background-clip: text`, `text-fill-color: transparent`, `wavy`; count `0[1-9]` labels in headings and cards; eyebrow count per TYPO-012.
- **Constraints:** One deliberate device on at most two headings with a reason is fine; a wavy underline can be a brand mark; numbering is right for a real sequence.
- **Anti-pattern:** "it *lives*." with a squiggle in the hero and the same italic on every H2.
- **Validation:** The greps are run and counted; a device on more than two headings, or numbering on non-sequential content, needs a recorded reason or is a finding.
- **Evidence:** RED R4, R5, R8 · TYPO-010, TYPO-012 · review/rubric.md taste criterion restraint
- **Confidence:** STRONG INFERENCE
- **Relations:** related TYPO-010, TYPO-012, COPY-012, ILLUS-002, ANTI-001, ANTI-002

### ANTI-005 · Avoid a hero made only of rebuilt UI cards on a flat field
- **Priority:** AVOID
- **Scope:** universal
- **Instruction:** Do not ship a hero whose only visual is the page's own UI components assembled into a card or dashboard on a flat or lightly tinted field. Add one owned element (an illustration, a rendered object, a directed photograph, an inline object in the headline, an oversized type move or a distinctive staged product) or choose the typographic archetype deliberately.
- **When to apply:** Hero concept and review of the fold capture.
- **Why:** Both baselines (R10) are UI cards on a flat field with no art-direction moment; rubric dimension 2 anchors a standard arrangement at 3 and a remembered image at 5. The causal claim rests on n=2 baselines against hand-picked references, so it is a hypothesis the skill applies.
- **Implementation:** List the hero's visual layers with origin (product UI, owned asset, type); at least one owned non-UI layer, or the direction names the TYPO-019 move.
- **Constraints:** A product whose real interface is distinctive may be the hero when it is staged (IMG-003) and real; the trap is the generic assembled card.
- **Anti-pattern:** A 560x600 UI card on the right, text on the left, flat field behind (BM-A).
- **Validation:** The hero's layer list shows one owned element with file, source and licence, or a TYPO-019 move; the reviewer names which layer is not UI.
- **Evidence:** RED R7, R10 · review/rubric.md dimensions 2, 7 · HERO-010 (merged into ART-002)
- **Confidence:** WEAK INFERENCE
- **Relations:** depends-on ART-002 · related BRAND-006, ANTI-003, ILLUS-002, HERO-003

### ANTI-006 · Never simulate a function, a proof or a capability the page does not have
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Every control, demo, badge, rating, logo, chat bubble, metric and screenshot on the page either works or is visibly a labelled sample. No link goes nowhere, no tab switches nothing, no "live" demo is a static image, no store badge points at an invented URL, no invented customer or number is presented as real, and no substitute asset (a gradient for a 3D object, a mock for a photograph) is passed off as the real thing. Gaps are disclosed in the report (ART-007).
- **When to apply:** Every build and review.
- **Why:** Tier 0 honesty. An agent can fill any gap with decoration; SKILL.md non-negotiable 3 forbids faking a capability or an asset; concept pages in the corpus carry invented counts and logos (COPY-007).
- **Implementation:** Placeholders carry `data-placeholder` and visible "Sample data" or "Placeholder" text; the completion report has a PLACEHOLDERS list with one row per item and its fidelity level.
- **Constraints:** A labelled sample inside a mock is allowed (IMG-002); a link to a page that does not exist yet is allowed only as a disabled, labelled control.
- **Anti-pattern:** "Trusted by" logos of invented companies; a tab bar with one panel; a play button with no video.
- **Validation:** `deadLinks` empty and `unlabeledButtons` 0 in every run; `grep -n 'href="#"'` returns nothing; every `[role=tab]` switches content (INTERACT-004); every `[data-placeholder]` is listed in the report and visibly labelled; the COPY-007 table is complete.
- **Evidence:** SKILL.md non-negotiable 3 and red-flags table · RED R7, R9, R10 · COPY-007 · ART-007
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on COPY-007, ART-007 · related INTERACT-004, IMG-002, QA-005, A11Y-006, ANTI-003

#### qa-review-rules.md

### QA-001 · Capture every viewport, the reduced-motion state and the no-JS state before judging anything
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Run `scripts/capture.py` once per viewport (desktop 1440x900, laptop 1280x720, tablet 834x1194, mobile 390x844@2x), each in its own run so transfer figures are not contaminated by the shared cache; run `--reduced-motion` for desktop and mobile and `--no-js` for desktop; add `--dark` and `--forced-colors` runs when the page ships `prefers-color-scheme: dark` or `forced-colors` rules (COLOR-012, COLOR-013). Never judge, or claim anything, from one viewport.
- **When to apply:** Stage 6, after every fix round, and by the reviewer for its own captures (REVIEW-003).
- **Why:** The unguided baseline shipped a desktop overflow (scrollWidth 1469 at 1440) while its own QA checked mobile only (R11). Reduced-motion and no-JS runs are the only way to see content that a reveal, pin or script hides (MOTION-001); frames prove that motion happened, not how it feels. The capture forces `prefers-reduced-motion: no-preference` unless told otherwise, so default runs show entrances.
- **Implementation:** `python scripts/capture.py <entry> .landing-qa/self-1-d --viewports desktop` (repeat for laptop, tablet, mobile); `... --viewports desktop,mobile --reduced-motion --frames ""`; `... --viewports desktop --no-js --frames ""`. Keep `.landing-qa/` in .gitignore. A local file is served over HTTP by the tool.
- **Constraints:** If the tool cannot run (no browser, no `websockets`), QA-005 applies: say so, do the static checks, claim no visual verification. Add the 1280x720 pass whenever the fold matters.
- **Anti-pattern:** Capturing mobile only; reading `report.md` and skipping the images; reading transfer from a run with two viewports.
- **Validation:** The QA directory holds a `report.json` and `report.md` per run; the reduced-motion run header reads `Reduced motion emulated: True`, the no-JS run header reads `JavaScript disabled: True` (and the footer says "JavaScript was DISABLED"); the completion report lists the run folders. A missing run is NOT VERIFIED for that state.
- **Evidence:** workflow/6-visual-qa.md section 1 · RED R11 · OBS-TOOL-EN-1 (shared-cache contamination) · scripts/capture.py usage
- **Confidence:** VERIFIED
- **Relations:** supports QA-002, QA-003, QA-004, RESP-006, PERF-001, MOTION-001, COLOR-012, COLOR-013 · related REVIEW-003

### QA-002 · Look at every capture image region by region and write down what you saw
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Open every `-fold`, `-full`, `-motion` and `-scroll-motion` image of every run. Cut each full-page image into viewport-height slices and inspect each slice at 100 %; apply the checks of workflow 6 section 3 (alignment, typography, overflow and clipping, spacing rhythm, imagery, section transitions, buttons and nav, responsive, motion frames, no-JS blanks, consistency) and record per slice the defects found or "none seen".
- **When to apply:** Stage 6 after each recapture; again in the reviewer's pass.
- **Why:** A downscaled full page hides everything that matters; compile and FLAGS-clean prove nothing about how the page looks (SKILL.md non-negotiable 4). The reviewer finds what the builder did not look at.
- **Implementation:**
  ```python
  from PIL import Image
  im = Image.open("desktop-full.jpg"); step = 900          # use the viewport height in image pixels (the 390 px capture is @2x)
  for n, y in enumerate(range(0, im.height, step)):
      im.crop((0, y, im.width, min(y + step, im.height))).save(f"slice-{n:02d}.png")
  ```
- **Constraints:** Pinned or sticky sections do not appear correctly in `-full`; use `-scroll-motion` for them (QA-004).
- **Anti-pattern:** "Looks fine" after glancing at a 1600 px wide thumbnail of a 16,000 px page.
- **Validation:** The QA notes list each image and slice with one finding or "none seen"; slice count is at least `ceil(pageHeight / 900)` per desktop run; a reviewer spot-check of three slices that finds a defect the notes call "none seen" is a finding.
- **Evidence:** workflow/6-visual-qa.md section 3 · SKILL.md non-negotiable 4 and red-flags table
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-001 · supports QA-005, REVIEW-003

### QA-003 · No "done" while a FLAG stands: fix it or write down its cause
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** After each build and each correction round, read `report.md` and `report.json` for every run. Completion may be claimed only when the `FLAGS:` line of every viewport reads `none`, or each remaining flag is fixed or written down with its cause (for example a named third-party error). Copy the FLAGS lines, the transfer line, the fonts line and the lab-vitals line into the completion report. Treat horizontal overflow, console errors, failed requests, broken images, failed fonts, `h1Count` other than 1, dead links, unlabeled buttons, contrast failures and lab CLS above 0.1 as defects, not style choices.
- **When to apply:** Before saying a page is finished, and after any fix.
- **Why:** The baseline's report printed `FLAGS: horizontal overflow (scrollWidth 1469)` and its notes still said the page was checked (R11). The tool exits 0 even when checks fail, so the gate must be a procedure. Only 1 of 5 funded reference sites passed its own FLAGS on both viewports, so "looks professional" does not imply clean.
- **Implementation:** `grep -E "^## |FLAGS|initial-load|fonts loaded|lab vitals" .landing-qa/*/report.md`. Mandatory `report.json` fields: `horizontalOverflow, errors, brokenImages, fontsFailed, h1Count, headingSkips, imagesMissingAlt, unlabeledButtons, deadLinks, lazyAboveFold, imgsWithoutDimensions, smallTargetCount, contrast[].fail, focus_pass, transfer_initial_load, vitals_lab_unthrottled`.
- **Constraints:** A clean FLAGS line does not prove contrast outside the sampled elements, focus-ring contrast, tap-target comfort, image attributes beyond those listed, or LCP on a throttled phone (QA-006). Repeat until clean; if the same flag survives three rounds, escalate (REVIEW-005); there is no fixed cap on rounds.
- **Anti-pattern:** Checking only the mobile screenshot; "checked in headless Edge" with no FLAGS line quoted.
- **Validation:** The completion report quotes the FLAGS line of each run verbatim; re-running the same command on the same artefact returns the same lines (a reviewer can do it); every non-`none` line has a cause beside it.
- **Evidence:** RED R11 · workflow/6-visual-qa.md section 2 · scripts/capture.py (exit code 0 on failed checks) · OBS-TOOL-EN-1 to 3 · IMPL-007 (moved here)
- **Confidence:** VERIFIED
- **Relations:** depends-on QA-001 · supports RESP-006, PERF-002, A11Y-006, MOTION-001, TYPO-020 · related REVIEW-005, PERF-001

### QA-004 · No blank runs and no hidden content in default motion, no-JS and reduced-motion captures
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** In the default-motion full capture after a scroll-through, and in the `--no-js` capture, no run of 600 px or more of empty rows may appear outside a declared pause (a deliberate statement or scene with a content reason); every heading, paragraph, CTA and image is visible with JS off; pinned or runway sections are inspected in `-scroll-motion`, never in `-full` alone; in the reduced-motion run the first motion frame equals the last and no content sits below full opacity.
- **When to apply:** Every page with a reveal, pin, carousel, lazy media or video; always for the no-JS run.
- **Why:** 6 of 18 corpus captures contain blank runs of 700 px or more (13-47 % of the page) from unfired reveals, pinned stages or unloaded media; `--reduced-motion` alone cannot catch an unfired reveal because it removes the hidden state, so the default and no-JS runs are the detectors.
- **Implementation:**
  ```python
  from PIL import Image, ImageStat
  im = Image.open("desktop-full.jpg").convert("L"); w, h = im.size; run = best = 0
  for y in range(h):
      run = run + 1 if ImageStat.Stat(im.crop((0, y, w, y + 1))).stddev[0] < 2.0 else 0
      best = max(best, run)
  print("longest blank run (px):", best)      # limit 600 CSS px: multiply by the capture scale (2 for the mobile run)
  ```
  A flat colour band with no content also counts as blank unless declared.
- **Constraints:** Intentional pauses over 400 px need a content reason in the direction. The build side of this rule is MOTION-001.
- **Anti-pattern:** Pinned scroll stages with 3,000-4,000 px of runway and a blank first paint; lazy image blocks with no placeholder.
- **Validation:** The snippet prints at most 600 CSS px (times the capture scale) for the default and no-JS captures, or each longer run is a declared pause; the `--no-js` crops show the hero, headings and CTA; the reduced-motion `-motion.jpg` first and last frames match.
- **Evidence:** OBS-016-MO-1, OBS-X-MO-1 · research/specialists/layout.md section 2.4 (voids; cause UNKNOWN until re-captured) · SPACE-004 and MOTION-015 (merged here)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-001 · supports MOTION-001, MOTION-010, MOTION-011 · related PERF-003

### QA-005 · Never claim what you did not verify
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Every claim in the completion report is labelled VERIFIED (with the command or image), INFERRED or NOT VERIFIED. Say plainly what the tools cannot show: motion timing under about 300 ms, other browsers and real devices, throttled LCP and field Core Web Vitals, screen-reader behaviour, forced-colours or dark mode when not run. Use "responsive", "accessible", "fast" and "verified" only beside evidence. If capture is impossible, write "Visual browser QA not performed: <reason>" and run the strongest static checks (contrast from tokens, fixed widths over 360 px, `100vw`, negative margins, image dimensions, semantics).
- **When to apply:** Every completion report and every handoff.
- **Why:** Tier 0. "Verified" without a look is a false statement (SKILL.md red flag "No browser here, so I'll skip QA"); a still image never verifies motion and one viewport never verifies responsiveness (reviewer-brief).
- **Implementation:** A two-column table `Verified (evidence) | Not verified (reason)` in the completion report.
- **Constraints:** NOT VERIFIED is an acceptable statement; a missing statement is not.
- **Anti-pattern:** "Responsive and accessible" after one desktop screenshot; "motion tested" from a single frame.
- **Validation:** The report contains the table; each "responsive/accessible/fast/verified" claim sits next to an evidence line; a claim without evidence is a HIGH finding when it concerns look or function (REVIEW-003).
- **Evidence:** SKILL.md non-negotiables 2 and 4, common mistakes · workflow/6-visual-qa.md section 5 · review/reviewer-brief.md procedure step 6
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-001 · supports REVIEW-003, ART-007, ANTI-006 · related QA-007

### QA-006 · Measure what the capture does not measure
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** `scripts/capture.py` samples about 60 text elements, the first 12 Tab stops and a fixed set of DOM checks. Measure the rest with a named snippet or mark it NOT VERIFIED: contrast of text it did not sample (nav, footer, hover and focus states, the dark scheme); focus-ring colour against its adjacent backgrounds; primary tap targets at 44 px; H1 line counts; hero block rectangles; CTA zones (SECT-005, COPY-003); section gaps; the list of outer `box-shadow` layers; hidden-state selectors.
- **When to apply:** After QA-003 is clean, before self-critique.
- **Why:** A clean FLAGS line proves none of these (QA-003 Constraints); the draft rules named scripts and capture fields that were never shipped (section 7), so reviewers need one place with working snippets.
- **Implementation:** Keep the snippets in `review/qa-snippets.md` (to be written, section 7.3): contrast of `getComputedStyle(el).color` against the resolved background by WCAG luminance; `focus` ring from `outline-color` and the nearest opaque ancestor background; H1 lines `Math.round(h.getBoundingClientRect().height / parseFloat(getComputedStyle(h).lineHeight))`.
- **Constraints:** Snippets run in the page (DevTools or a CDP evaluate); if no browser can run them, mark the item NOT VERIFIED.
- **Anti-pattern:** Claiming focus-ring contrast from `focus_pass`, which only proves an outline or shadow exists.
- **Validation:** The QA notes list each item above with the snippet used and its result, or NOT VERIFIED.
- **Evidence:** scripts/capture.py report fields · A11Y-003 (WorkOS ring 1.61:1 passes `focus_pass`) · research/specialists/engineering.md section 5 (extension request, not implemented)
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-003 · supports A11Y-002, A11Y-003, A11Y-007, TYPO-005, HERO-003 · related QA-005

### QA-007 · Hand over a completion report a reviewer can re-run
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** The completion report lists: mode and stack; paths to DESIGN-DIRECTION.md, IMPLEMENTATION-PLAN.md, SELF-CRITIQUE.md, the entry file and the capture folders; the quoted FLAGS, transfer, fonts and lab-vitals lines; the Exceptions table; the PLACEHOLDERS list with fidelity levels (ART-007); the Verified / Not verified table (QA-005). When the builder cannot spawn agents it ends with `READY FOR INDEPENDENT REVIEW`. The self-critique (16 questions from the captures, Stage 7) fixes the top weaknesses and grants nothing.
- **When to apply:** End of Stage 7, before dispatching or requesting review.
- **Why:** The reviewer treats the report as claims to verify; a reproducible report shortens the loop and prevents unverifiable assertions.
- **Implementation:** `templates/self-critique.md` for the critique; one `COMPLETION.md` with the lists above.
- **Constraints:** Do not paste images or long logs; link the folders.
- **Anti-pattern:** "All done, looks great" with no paths.
- **Validation:** The report has each listed heading; every path exists; the quoted FLAGS lines match a re-run.
- **Evidence:** SKILL.md workflow table and "If you cannot spawn agents" · review/reviewer-brief.md (builder's report is claims, not evidence)
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on QA-003, QA-005 · supports REVIEW-001, REVIEW-003

### REVIEW-001 · An independent, fresh-context reviewer judges every full build and every scoped change
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Dispatch a fresh-context reviewer with no edit role and no part in the build, using the prompt of `review/reviewer-brief.md`. New page, full redesign, identity change, design-system implementation or a major revision after a review gets the full review (engineering pass, then design-lead pass with final authority); a hero, section, asset, motion or responsive change gets the scoped review plus a regression glance; copy-only or a bug fix with no visual change runs QA-003 only. A builder that cannot spawn agents stops after Stage 7 with `READY FOR INDEPENDENT REVIEW` and the paths (QA-007).
- **When to apply:** Stage 8, and every re-review.
- **Why:** The builder's eye is calibrated to its own work; the suite's definition of done includes independent review (SKILL.md non-negotiable 5). Reviews 1 and 2 of this research found HIGH defects the specialists had passed.
- **Implementation:** Agent tool with the read-only `reviewer` type if present, else any fresh subagent told not to edit; the orchestrator saves the returned report verbatim to `reviews/REVIEW-<n>.md` and adds a row to `REVIEW-LOG.md`.
- **Constraints:** A reviewer that is a continuation of an earlier review is allowed only for verification rounds (REVIEW-004).
- **Anti-pattern:** "I'll review it myself, I know it's good"; reviewing in the same context that built the page.
- **Validation:** `reviews/REVIEW-<n>.md` exists; its header states `fresh context: yes` and lists the capture folders the reviewer made itself; REVIEW-LOG has the row; the completion report does not say "approved" before a verdict exists.
- **Evidence:** SKILL.md non-negotiable 5 and red-flags table · review/reviewer-brief.md · research/reviews/research-review-1.md, research-review-2.md
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-007 · supports REVIEW-002, REVIEW-003, REVIEW-004 · related REVIEW-008

### REVIEW-002 · The builder never approves its own work, never closes a finding, never writes the review
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** The builder does not approve, mark a finding resolved, edit a review, or write a `REVIEW-<n>` for its own artefact; the self-critique grants nothing. A builder that thinks a finding is wrong writes counter-evidence in `CORRECTIONS-<n>.md` for the next reviewer to rule on. The orchestrator, not the reviewer or builder, saves reviews verbatim.
- **When to apply:** Every review and correction round.
- **Why:** "The reviewer is being picky; I'll explain why it's fine" is a listed red flag; a finding closed by its author cannot be trusted.
- **Implementation:** Findings carry ids `F-<n>-xx`; status changes only in the reviewer's "Verification of previous findings" table.
- **Constraints:** In REVIEW mode the agent acting as reviewer did not build the page; it may follow the reviewer procedure directly.
- **Anti-pattern:** Answering a finding with an explanation and no change to the artefact.
- **Validation:** No builder-authored file contains a verdict line; each RESOLVED finding has a reviewer-verified mark; `REVIEW-<n>.md` text equals the reviewer's return (no edits).
- **Evidence:** SKILL.md core principle and red flags · review/correction-loop.md steps 3, 6
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on REVIEW-001 · supports REVIEW-004

### REVIEW-003 · Reviewer procedure: capture it yourself, fill the rule matrix, score 13 dimensions, critique taste, list what is not verified
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** The reviewer captures the page itself (QA-001 set, including reduced-motion and, where applicable, no-JS, dark and forced-colours), looks at every image, reads the code, and treats the builder's report as claims. It fills the compliance matrix for every applicable MUST and the relevant SHOULD, AVOID and CONSIDER rules with PASS, FAIL, PARTIAL, NOT APPLICABLE or NOT VERIFIED, using only IDs from `rules/INDEX.md` and quoting evidence; scores the 13 rubric dimensions with evidence (an invented fact caps dimension 13 at 2 and is a HIGH finding); writes the taste critique against the direction (naming the template a generic page resembles); lists everything it could not verify; and decides the verdict by the rubric thresholds.
- **When to apply:** Every review.
- **Why:** A rule matrix with no silent skips and thresholds applied mechanically are what keep a high average from compensating for a failed hero, weak type or repeated sections.
- **Implementation:** `review/report-template.md`; thresholds: REJECTED on any dimension at 2 or less, any star dimension at 3 or less, an open CRITICAL or HIGH, a MUST FAIL without an accepted exception, or a direction not achieved.
- **Constraints:** A MUST the reviewer could not check is NOT VERIFIED with the reason, never PASS. SHOULD deviations with a recorded reason are accepted, not findings (REVIEW-007).
- **Anti-pattern:** Reading the builder's notes instead of capturing; a matrix of PASS with no evidence.
- **Validation:** The report follows the template; the matrix has a row for every applicable MUST; the reviewer's own capture folders exist; the verdict equals what the thresholds give.
- **Evidence:** review/reviewer-brief.md procedure · review/rubric.md thresholds · review/report-template.md
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on QA-001, QA-005, REVIEW-001 · supports REVIEW-004, REVIEW-006, REVIEW-007 · related ANTI-001, COPY-007

### REVIEW-004 · Corrections are verified by the reviewer, not asserted by the builder
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Every round: save `REVIEW-<n>.md` verbatim and add a REVIEW-LOG row (`n | date | verdict | CRIT/HIGH/MED/LOW open | star scores | reviewer`); convert each actionable finding into one task keyed by its F-id, CRITICAL first; fix the artefact (page, asset or code), never answer with explanation alone; document `F-id | change | how checked | still uncertain` in `CORRECTIONS-<n>.md`; recapture; the re-reviewer receives the previous review and CORRECTIONS-<n> as claims and fills "Verification of previous findings". A finding is RESOLVED only when the reviewer verified it. From round 2, new findings must be regressions, items unverifiable before, or HIGH/CRITICAL.
- **When to apply:** After any REJECTED or LIMITATIONS verdict with open findings.
- **Why:** Rounds that add cosmetic findings never end; findings closed by assertion come back.
- **Implementation:** Severity table in `review/correction-loop.md`: CRITICAL and HIGH must be fixed, MEDIUM fixed unless the reviewer accepts a documented reason, LOW may remain with a note.
- **Constraints:** Each round must close findings; two consecutive rounds with none closed on the failing star dimensions triggers REVIEW-005.
- **Anti-pattern:** New LOW findings each round; a fix described but not made.
- **Validation:** Each REVIEW-n for n of 2 or more has a verification table with one row per earlier finding; REVIEW-LOG has a row per round; no finding is RESOLVED without the reviewer's mark.
- **Evidence:** review/correction-loop.md
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on REVIEW-002, REVIEW-003 · supports REVIEW-005, REVIEW-006

### REVIEW-005 · Escalate instead of polishing forever; never approve because a limit was reached
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** After round 3, or after two consecutive rounds with no improvement on the failing star dimensions, stop and escalate: name the persistent blocker and its kind (technical; visual, meaning the concept is weak; resource, meaning an asset, tool or licence is missing); reconsider the strategy rather than the pixels (a different hero concept, a real asset instead of an approximation, simpler motion, another archetype); report to the user the blocker, the unresolved findings with severities and the options with their cost; leave the work explicitly unapproved if it is.
- **When to apply:** Round 3 or the no-improvement trigger.
- **Why:** "Round 3, close enough, approve it" is a listed red flag; a persistent failing star dimension usually means the concept, not the pixels.
- **Implementation:** An ESCALATION row in REVIEW-LOG with the three parts; the report to the user is part of the completion report.
- **Constraints:** The user may accept an unavoidable limitation; that is then APPROVED WITH DOCUMENTED LIMITATIONS only under REVIEW-006.
- **Anti-pattern:** Approving at the round limit; relabelling a defect as a limitation to end the loop.
- **Validation:** After round 3 REVIEW-LOG contains the ESCALATION row with blocker kind, strategy options and user report; no APPROVED verdict follows without every threshold met.
- **Evidence:** review/correction-loop.md "Escalation" · SKILL.md red-flags table
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on REVIEW-004 · related QA-003, REVIEW-006

### REVIEW-006 · A limitation is a missing capability, never a defect
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Use APPROVED WITH DOCUMENTED LIMITATIONS only for (a) a verification capability that does not exist here (no browser for a target engine, no device lab), stated NOT VERIFIED, or (b) an asset or licence that cannot be obtained, with the best feasible alternative built, the fidelity gap told plainly to the user and judged acceptable by the reviewer. Never use it for broken layouts, missing focus states, failed contrast, console errors, dead CTAs or generic design: those are defects and the verdict is REJECTED until they are fixed.
- **When to apply:** Every verdict that is not a plain APPROVED or REJECTED.
- **Why:** Relabelling defects as limitations is the cheapest way to end a review loop and the most damaging.
- **Implementation:** A limitations table `item | missing capability or asset | best alternative built | user disclosure` in the review and in the completion report.
- **Constraints:** APPROVED needs every threshold met, every star dimension at 4 or more, no MEDIUM finding the reviewer judges cheap to fix, and nothing material NOT VERIFIED.
- **Anti-pattern:** "Limitation: mobile layout overflows on small phones."
- **Validation:** Each row names a missing capability or asset and its disclosure; no row falls in the defect classes above; `capture.py` FLAGS are clean in the final run.
- **Evidence:** review/rubric.md verdict thresholds · review/correction-loop.md "Approved with documented limitations"
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on REVIEW-003, REVIEW-004 · related REVIEW-005, ART-007, QA-005

### REVIEW-007 · Every recorded exception is ruled on; an unrecorded deviation is a finding
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** The reviewer rules on every row of the direction's Exceptions table: accepted when the deviation improves the composition and the reviewer can see how, a finding when it hides a weakness. A deviation from a MUST or SHOULD that is not in the table is a finding even when it looks good, because nobody decided it. Tier 0 and 1 rules cannot be excepted: a decorative effect that breaks them is removed.
- **When to apply:** Every review.
- **Why:** Precedence makes exceptions legitimate only when recorded (tiers 3-5); this is how the system stays adaptable without becoming arbitrary.
- **Implementation:** An "Exceptions ruling" table in the review: `Rule ID | accepted / finding | evidence`.
- **Constraints:** A SHOULD deviation with a recorded reason is accepted unless the reviewer shows it hides a weakness.
- **Anti-pattern:** Accepting a failed-contrast hero because the screenshot "looks premium".
- **Validation:** The review lists a ruling for each Exceptions row and a finding for each FAIL matrix row that has no row; no ruling accepts a tier 0 or 1 exception.
- **Evidence:** rules/precedence.md "Deliberate exceptions" and tiers
- **Confidence:** STRONG INFERENCE
- **Relations:** depends-on BRAND-008, REVIEW-003 · related ANTI-001

### REVIEW-008 · Scope the review and use the strongest model for the design verdict
- **Priority:** SHOULD
- **Scope:** universal
- **Instruction:** Choose full, scoped or no design review by the change (REVIEW-001). Run the design-lead pass on the most capable model the environment allows; a cheaper model may run the engineering pass. Give the reviewer the brief, direction, plan, code and entry, cited references, rules index, rubric, report format, previous reviews and CORRECTIONS (when re-reviewing), and the builder's report labelled as claims.
- **When to apply:** When dispatching.
- **Why:** The design verdict has final authority and is the costliest to get wrong; the engineering pass is mostly mechanical.
- **Implementation:** The prompt template in `review/reviewer-brief.md`, every field filled.
- **Constraints:** If only one model is available, use it for both passes and say so in the review header.
- **Anti-pattern:** Sending only the code path; omitting the direction document.
- **Validation:** The review header states scope and model; the dispatch prompt contains each input listed above.
- **Evidence:** review/reviewer-brief.md "Which review" and prompt template
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on REVIEW-001 · related REVIEW-003

#### engineering-rules.md (addition)

### A11Y-009 · Keep text readable: size floors, zoom and reflow
- **Priority:** MUST
- **Scope:** universal
- **Instruction:** Body copy and the hero sub are at least 16 px at 390 px (15 px is allowed for secondary desktop text); no visible text is under 12 px except logo marks and decorative micro-labels whose content also appears in adjacent text; sizes are in `rem` (no fixed root size); the viewport meta has no `maximum-scale` and no `user-scalable=no`; at 200 % zoom and at 320 CSS px content reflows without horizontal scrolling or clipped text; body line-height is at least 1.4.
- **When to apply:** Every page; checked in the mobile run.
- **Why:** Tier 1 includes readable sizes; review 1 listed minimum type size and text resize as a coverage gap. Source CSS shows 14 px hero subs at 390 px on some reference sites, below this floor.
- **Implementation:** `html{font-size:100%} body{font-size:1rem;line-height:1.5}` and `<meta name="viewport" content="width=device-width, initial-scale=1">`. Console: `[...document.querySelectorAll("p,li,a,button,span,label,td")].filter(e=>e.textContent.trim()&&parseFloat(getComputedStyle(e).fontSize)<12).length`.
- **Constraints:** Tracked uppercase meta labels at 12 px are allowed (TYPO-011) when contrast passes; readable text inside an HTML mock is at least 11 px (IMG-002).
- **Anti-pattern:** 13 px grey body copy; `user-scalable=no`; `font-size: 5vw` with no rem bound.
- **Validation:** Mobile run: the console count is 0 (listed exceptions aside) and body `font-size` is at least 16 px; grep the viewport meta; the 320 px and 200 % zoom checks are not covered by `capture.py` (390 only): run them in DevTools or mark NOT VERIFIED.
- **Evidence:** WCAG 1.4.4, 1.4.10, 1.4.12 (general, not re-fetched) · research/specialists/typography.md section 6 (source mobile subs) · research/reviews/research-review-1.md coverage gaps · rules/precedence.md tier 1
- **Confidence:** GENERAL RECOMMENDATION
- **Relations:** depends-on TYPO-018 · supports TYPO-008, RESP-005, HERO-018 · related A11Y-007, A11Y-002

---

## 9. Final file layout

Rule files scanned by `rule_index.py`: `killer-landing/rules/*-rules.md`, `killer-visuals/rules.md`, `killer-motion/rules.md`. Every file starts with a one-paragraph header: what it covers, the survivorship caveat ("the corpus is a curated, survivorship-biased sample of premium English software pages; counts describe that sample, not the web"), the evidence-path sentence (convention 7) and no rule counts. Rules keep their IDs; order inside a file is by prefix then number.

| File | Rules | MUST / SHOULD / CONSIDER / AVOID | IDs |
|---|---:|---|---|
| `killer-landing/rules/brand-rules.md` | 10 | 8 / 2 / 0 / 0 | BRAND 001-010 (all new) |
| `killer-landing/rules/typography-rules.md` | 22 | 2 / 15 / 4 / 1 | TYPO 001-016, 018-022, 024 |
| `killer-landing/rules/color-surfaces-rules.md` | 22 | 0 / 18 / 3 / 1 | COLOR 001, 002, 003, 005, 007-013; SURF 001-006; SHADOW 001-005 |
| `killer-landing/rules/layout-rules.md` | 17 | 3 / 10 / 4 / 0 | COMP 001-006; LAYOUT 001, 003, 004, 005; SPACE 001, 002; RESP 001, 003, 004, 005, 006 |
| `killer-landing/rules/hero-nav-rules.md` | 18 | 7 / 8 / 3 / 0 | HERO 001, 002, 003, 005, 006, 007, 008, 012, 014, 015, 018, 019; NAV 001-005, 007 |
| `killer-landing/rules/content-rules.md` | 23 | 6 / 17 / 0 / 0 | COPY 001-014; SECT 001-009 |
| `killer-landing/rules/engineering-rules.md` | 18 | 12 / 5 / 1 / 0 | IMPL 001-005, 008; PERF 001-004, 006; A11Y 001, 002, 003, 006, 007, 008, 009 (009 new) |
| `killer-landing/rules/anti-pattern-rules.md` | 6 | 2 / 0 / 0 / 4 | ANTI 001-006 (all new) |
| `killer-landing/rules/qa-review-rules.md` | 15 | 12 / 3 / 0 / 0 | QA 001-007; REVIEW 001-008 (all new; QA-003 is IMPL-007 moved) |
| `killer-visuals/rules.md` | 20 | 6 / 8 / 4 / 2 | ART 001, 002, 003, 004, 007; IMG 001-006; ILLUS 001-004; 3D 001-005 |
| `killer-motion/rules.md` | 21 | 5 / 14 / 2 / 0 | MOTION 001-013; INTERACT 001, 002, 004-009 |
| **Total** | **192** | **63 / 100 / 21 / 8** | 25 prefixes |

Notes for the builder:
- A11Y-002 (the contrast gate) lives in `engineering-rules.md`; COLOR-007, NAV-004, HERO-012 and SURF-004 point to it. MOTION-012 (which absorbed A11Y-004) lives in `killer-motion/rules.md`; A11Y-003 and COLOR-013 carry the pointer from the accessibility side.
- QA-003 is IMPL-007 moved; the other QA rules are new. IMPL-007 is retired, not redirected in place.
- After the files are in place run `python scripts/rule_index.py` (regenerates `rules/INDEX.md`, `rules/CHECKLIST.md`, `references-db/evidence-index.md`) and expect 192 rules, 0 errors, MUST 63. `CHECKLIST.md` will then list 63 MUST and 8 AVOID lines for builders and reviewers; the reviewer matrix (REVIEW-003) uses it.
- Retired IDs (32), for `evolution/retired-ids.md`: TYPO-017, TYPO-023, HERO-004, HERO-009, HERO-010, HERO-011, HERO-013, HERO-016, HERO-017, NAV-006, COMP-007, LAYOUT-002, LAYOUT-006, SPACE-003, SPACE-004, RESP-002, COLOR-004, COLOR-006, SURF-007, IMPL-006, IMPL-007, PERF-005, A11Y-004, A11Y-005, ART-005, ART-006, IMG-007, IMG-008, MOTION-014, MOTION-015, MOTION-016, INTERACT-003 (survivors in 2.2).
- When a retired rule had its own `Evidence:` list, append those REF and OBS IDs to the survivor's `Evidence:` so `references-db/evidence-index.md` keeps the REF-to-rule traceability.
- Orchestrator edits implied by this document (not made here): `SKILL.md` non-negotiable 10 and `workflow/2-design-direction.md` step 8 ("no two adjacent sections share the same anatomy" becomes "no run of three"); `templates/design-direction.md` gets the BRAND tables (identity table, personality table, archetype shortlist, signature row, user-instruction rows), the Exceptions table and the ANTI-001 ten-row table; `scripts/capture.py` docstring ("worst 5 %" becomes 10th percentile); the `knowledge/*.md` documents that `SKILL.md` loads do not exist yet in `.claude/skills/killer-landing/`; `rules/precedence.md` receives section 10.

---

## 10. Known conflicts: table to append to `rules/precedence.md`

Replace the sentence "See the table appended below (generated during skill construction...)" by this table. "Tier" is the tier that decides.

| Rule pair | Situation | Resolution | Tier |
|---|---|---|---|
| A11Y-002 vs HERO-012, COLOR-007, NAV-004, TYPO-009 | text over imagery, gradient, glass; H1 contrast | one gate: WCAG AA at the worst decile (`contrast[].worst`); H1 over imagery has a 3:1 floor (large text) and a 4.5:1 SHOULD target (COLOR-007), a lower value needs a recorded exception; nav links and small text 4.5:1 | 1 (floor), 5 (target) |
| TYPO-003 vs TYPO-018 vs TYPO-019 vs HERO-018 | H1 size | one `clamp(FLOOR, SLOPE, CEIL)` family; ceiling by archetype (54-80 px with a visual, 48-64 quiet serif, 100-190+ type-led); mobile floor 34-56 px from source; TYPO-019 overrides TYPO-003 for type-led heroes | 4 over 5 |
| TYPO-005 vs COPY-001, HERO-002, HERO-018 | H1 lines | TYPO-005 owns: desktop 2 centred / 3 left, 390 px target 3 and hard limit 4 | 5 |
| COMP-003 vs SECT-002, LAYOUT-005, SKILL.md rule 10 | adjacent same-anatomy sections | no run of three; a mirrored pair is one anatomy; lists exempt; 4 or more distinct anatomies on pages of 8+ sections | 5 (MUST in review) |
| SECT-003 vs ANTI-002, SECT-001 | default skeleton vs narrative arc | the arc wins; the skeleton is a coverage checklist, not an order | 3 over 5 |
| HERO-006 vs HERO-007 | stage crossing the fold vs a hero that fits | HERO-006 only for archetype A with a legible stage; HERO-007 for B, C, E, F | 4 (narrower scope) |
| HERO-006, COMP-005, IMG-003 vs HERO-018, RESP-004 | fold-cropped stage on mobile | the claim, CTA and one proof stay visible at 390x844; the crop never removes them | 1 |
| HERO-014 vs skill:design-review "full-bleed, no inset, no cards in hero" | inset rounded hero | HERO-014 wins when the field is a slab (8 of 28 corpus heroes inset); record the exception in the direction | 4 |
| COPY-003 vs HERO-008, NAV-002 | CTA label, hierarchy, nav copy | COPY-003 owns the label, HERO-008 the visual hierarchy, NAV-002 the nav style; two equal buttons only for a two-sided product | 5 |
| COPY-004 vs skill:building-landing-home "Get Started" | primary label | verb plus object; generic primaries (Submit, Learn more, Click here) fail; "Get Started" needs a reason | 5 |
| TYPO-012, ANTI-004 vs skill:building-landing-home eyebrow per section; skill:design-review kicker flag | eyebrows | eyebrows only where they carry information; the repeating eyebrow stack is an AVOID | 5 |
| COPY-009 vs COPY-012 | claim headings vs rationed devices | every H2 is a claim; the rhetorical shape varies, one device on at most two headings | 5 |
| MOTION-001 vs skill:emil:animate scroll-reveal recipe | hidden initial state | hidden states exist only after script has armed them and inside `no-preference`; the recipe is valid for apps, wrong for landing pages | 1 |
| MOTION-003 vs skill:emil:emil-design-eng "under 300 ms" | long entrances | one-time marketing entrances 0.55-0.9 s with an out-expo curve (90 % of travel by about 300 ms); controls stay 100-300 ms | 5 |
| MOTION-004 vs skill:emil:emil-design-eng "stagger 30-80 ms" | hero choreography | 30-80 ms is product UI; marketing steps 100-150 ms, last item settled by about 1.5 s | 5 |
| MOTION-002 vs skill:better-ui, skill:baseline-ui | easing curves and "never custom easing" | the MOTION-002 token set (three easings, four duration bands) | 5 |
| INTERACT-001 vs skill:better-ui press scale 0.96 | press feedback | `scale(.97)`, range .95-.98 | 5 |
| MOTION-013 vs skill:gsap-performance "will-change on animating elements" | will-change | only after measured stutter, removed afterwards; `transition: all` is discouraged, not banned (5 of 6 reference sites ship it) | 5 |
| MOTION-008 vs skill:emil:apple-design "avoid full-viewport moving backgrounds" | ambient motion | allowed small, slow, compositor-only and paused off screen under default motion; removed under reduced motion (MOTION-012) | 1 (reduced), 5 |
| MOTION-012 vs MOTION-007, 008, 009, 010, 011, INTERACT-004, SECT-009 | reduced motion | MOTION-012 overrides every movement rule under `prefers-reduced-motion: reduce` | 1 |
| IMPL-004, MOTION-010 vs skill:motion-design "always three motion layers", skill:baseline-ui "never animate unless requested" | amount of motion and libraries | the smallest tool that makes the intended visual; motion only where it explains or marks the brand (the direction's signature moments) | 3 |
| ART-004, COLOR-007 vs skill:baseline-ui "never use gradients unless requested" | gradients and atmosphere | gradients allowed when they have a job; the sky default is gated by ART-004; gradient text is ANTI-004 | 4 |
| SURF-004, NAV-004, MOTION-013 vs skill:emil:apple-design blur(20px) and Safari cost | blur | static blur at most 20 px on small surfaces, animated at most 5 px; performance wins | 1 |
| TYPO-001, TYPO-022 vs skill:emil:apple-design "default to the platform system font" | brand type | brand typography overrides on a landing page; keep the tracking and leading rules | 4 |
| QA-003 vs skill:impeccable "two rounds is the ceiling"; skill:design-review loop | verification rounds | no cap in QA; repeat until FLAGS are clean or justified; three rounds without progress escalates (REVIEW-005) | 3 |
| IMG-002 vs A11Y-008, A11Y-001 | HTML mock with headings | a mock is one `role="img"` graphic built of styled `div`/`p`; no `<h1>`, landmark or focusable control inside | 1 |
| A11Y-007 vs NAV-007, HERO-019 | tap targets and button height | hit area at least 44 px on touch; visible height may be 36-44 if the hit area is 44; CTA 44-56 px | 1 |
| A11Y-009 vs TYPO-008, TYPO-018, RESP-005 | minimum text size | never below 16 px body and hero sub at 390; 15 px only for secondary desktop text; source subs of 14 px are not copied | 1 |
| COLOR-001 vs COLOR-011, COLOR-005 | chroma budget | one hue family and bounded zones by default; COLOR-011 overrides COLOR-002 inside a multi-mode set; COLOR-005 applies only to the atmospheric archetype | 4 over 5 |
| COLOR-003, TYPO-001 vs SKILL.md red flag "warm paper + serif + eyebrow" | default field and type | none is banned; each shared trait needs a brief reason (ANTI-001) | 3 |
| BRAND-001 vs COLOR-003, TYPO-001, archetype defaults | existing identity vs defaults | the existing identity wins; a brand colour that fails contrast stays as an accent and its usage changes (A11Y-002), the user is told | 2 over 4-5; 1 over 2 |
| BRAND-010 vs ART-004, COPY-007, A11Y-002 | user asks for a sky, invented proof or failing contrast | the instruction overrides defaults and SHOULD rules; tier 0-1 rules are never waived: tell the user and build the compliant alternative | 2 under 0-1 |
| SECT-009 vs SECT-003, HERO-005 | editorial, minimal, experimental pages | own chapter structure; one next step still required; the CTA-above-fold gate does not apply when the page has no conversion goal | 4 |
| QA-004 vs MOTION-010 | pinned runway | runway at most 150 vh per state with a static stacked fallback; a longer blank run needs a content reason | 1 |

---

## Appendix: what was and was not checked

Checked: parsed counts, schema problems, retired-ID citations (scripted over all 8 files), OBS-ID resolution (scripted), the 192 to 192 arithmetic, MUST/AVOID tallies, `capture.py` field names and options (read from the source), and the new rules' schema shape (the validator was run over the drafts plus this file).

Not checked: no corpus number was re-measured; evidence citations (REF, OBS, URLs, WCAG) were taken from the drafts and the two reviews, not re-fetched; every merged rule's final text is described as "append these points", so the merged text has not been proofread, and rules not named in 2.3 or 3 keep their draft text apart from the re-pointing and the schema fixes; the `knowledge/*.md` files and `rules/INDEX.md` do not yet exist and were not consulted; `capture.py` was not run against a page, so the snippets in QA-002 and QA-004 are untested (including the claim that a flat colour band reads as a blank run); whether a reviewer reading SHOULD rules under combined load still pushes one look (6.2) is a prediction.
