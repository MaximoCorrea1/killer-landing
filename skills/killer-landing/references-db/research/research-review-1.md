# GATE 3 — Independent research review, part 1 (typography, layout, content, motion)

Reviewer: fresh-context `reviewer` agent (read-only), 2026-12-02. Transcribed verbatim in substance by the orchestrator; the reviewer had no write access.

## Verdicts
Typography PASS WITH FIXES · Layout PASS WITH FIXES · Content PASS WITH FIXES (strongest) · Motion PASS WITH FIXES (one central claim wrong; rules mostly survive).

**Key discovery:** the motion specialist's fetched live HTML/CSS for 6 sites (scratchpad\motion\h\) contradicts several typography and motion claims made from stills; the typography study said "no responsive evidence" without using it.

## Findings

| ID | file:line | Sev | Issue / evidence | Required fix |
|---|---|---|---|---|
| F1 | motion.md:41,110,113; MOTION-004 | HIGH | "Cluely CTA at 1.2 s, visible 1.7 s" misattributed: the 1.0 s item is a decorative `<hr>`, 1.2 s is the H2 sub-copy; the CTA (`#download-button`, inline `opacity:0;transform:translateY(16px)`) is revealed by JS at an unknown time — Cluely itself violates MOTION-001 | Rewrite the tension paragraph and anti-pattern evidence; keep CTA-by-1.5 s as general |
| F2 | typography.md:13,181; TYPO-018; layout.md:183; RESP-002 | HIGH | "VERIFIED fluid H1, fixed container" misread: WorkOS `--design-px:min(1px,100vw/1333,max(100svh/1024,.85px))`, H1 `max(36px,65.28*design-px)`, mobile `clamp(28px,9.2vw,44px)`; REF-022 viewport 990 → 990/1024 = 0.967 = the measured ratio. Height-driven, inert above 1333 px width | Retract width-scaling evidence; fix TYPO-018 and RESP-002 |
| F3 | typography.md:17-37; TYPO-004, TYPO-016 | HIGH | Stills-based weight/leading/tracking biased vs source: WorkOS H1 500 (not 600-700), leading 1.0 (not 0.94); Cap H1 400, tracking -0.03em, `clamp(34px,4.4vw,60px)`, `max-w-[15ch]` (proxy said +0.012); Cluely 500, leading 96 %, -1px | Re-derive the 6 source-readable sites from HTML; mark the rest WEAK; drop or scope the 600-700 band |
| F4 | TYPO-009 vs TYPO-017; typography.md:120,272 | HIGH | TYPO-017 (MUST) requires every H1 line ≥ 4.5:1 while TYPO-009 allows a 3:1 quiet line; REF-011 quiet line labelled VERIFIED #7a838a 3.86:1 — re-measured ≈ #9396a2, 2.95:1 (fails 3:1) | Fix colour + label; reconcile the two rules |
| F5 | SPACE-004; layout.md:9 | HIGH | Circular: ≥700 px voids excluded as artifacts then used to prove designed whitespace ≤ 630; REF-016's void is a pinned stage (motion OBS-016-S1); validation runs with --reduced-motion (removes hidden state, cannot catch unfired reveals); implementation `(scripting:enabled){.reveal{opacity:0}}` lacks arming, contradicting MOTION-001 | Cause → UNKNOWN; validate in default motion and with --no-js; reuse MOTION-001 pattern |
| F6 | LAYOUT-005 | MED | Anti-pattern (50/50, 24 px gap) is REF-015/012, which the rule cites as evidence; "52-60 %, 80 px" from REF-017/003 only | Downgrade to a REF-017-specific CONSIDER |
| F7 | cross-domain | MED | COMP-003 (≤3 same anatomy, MUST) vs SECT-002 (≤2, MUST); H1 lines at 390 ≤3 (RESP-002) vs ≤4 (TYPO-005, COPY-001); two H1 clamps (RESP-002 2.25rem+5.2vw max 88 vs TYPO-018 max 82 min 40); sections 8-12 (SECT-003) vs 8-14 (SPACE-003); RESP-002 cites REF-025 after layout.md says it is not responsive evidence | One value per quantity, cross-referenced |
| F8 | motion.md:15,16,37 | MED | T1 frame timings over-read (Tripsy delay .2/.4 + .27 settle ≥ .47 s yet f240 "full"; Cap H1 `--d:.1s` yet "crisp by f120"); frame labels are not wall-clock | State timing resolution unusable below ~300 ms; remove "finishes under 120 ms" |
| F9 | motion.md:52,260; MOTION-002 | MED | "transition: all 1 of 6" wrong: Tailwind `transition-all` in cluely (1), cap (4), workos (1); "corpus converges" ignores Cap's 59× (.4,0,.2,1), Raycast's 21× (.23,1,.32,1) | Recount; soften "converges" |
| F10 | motion.md:276-277; motion-rules.md:16 | MED | "report line JS: False" is `reducedMotionJs`, not JS disabled; the no-JS marker is the report footer | Fix instructions |
| F11 | typography.md:85,304; TYPO-020/023 | MED | REF-014 "Inter live; capture shows fallback" unproven: live capture shows h1 computed system-ui, only Inter 400 loaded | Mark UNRESOLVED; don't cite as font-load failure |
| F12 | typography.md:13; layout.md:187; TYPO-018 (MUST) | MED | Mobile numbers are WEAK yet MUST; source mobile sizes exist (WorkOS 28-44, Cluely 56, Cap 34-60); corpus is a curated premium sample (survivorship) but many rules say "universal" | Use source data; downgrade scope/priority |
| F13 | layout.md:126; COMP-007; SECT-005 | MED | "Re-entry every ~3 screens" stated as observed without a tally; COMP-006 Why contradicts its Constraints and §2.6 | Tally or mark WEAK |
| F14 | COPY-003/001, SECT-006 | MED | COPY-003 MUST on "≥ 8 of 16"; COPY-001 validation needs a brief-naive human; SECT-006 "cover the logo" subjective | Make checks agent-runnable or downgrade |
| F15 | typography.md:120,121,147,175 | LOW | #8f8f94 "over white 6.5" (it is on black; 3.22 on white); REF-010 follow-up 20 vs 17 px; "Title Case always heavy (015)" contradicts 015 at 400-500; REF-011 line 2 is 571 not 540 | Fix each |
| F16 | OBS IDs | LOW | `OBS-0xx-S1` collide across specialists | Prefix by domain (TY-, LA-, CO-, MO-…) |
| F17 | TYPO-005, TYPO-020 | LOW | "Do not use `<br>`" while the flagship H1 uses `<br/>`; recalled font-metric numbers in copy-paste code under a MUST | Note both |

## Spot checks (re-measured by the reviewer)
OK: REF-002 H1 cap 48 / width 585; REF-015 H1 1252 px; REF-010 472 px; contrast table (other values); containers REF-014 1000, REF-013 1440, REF-016 1080 + void 2004; gap medians REF-002 171, REF-014 179; REF-023 29 px proof gap; WorkOS atlas-rise values; Artec IO values; H1 medians (82 px, 16.5 ch, LH 1.0). WRONG: REF-002 leading 0.94 (→1.0) and weight 600-700 (→500); REF-011 quiet line colour; REF-004 tracking (+0.012 → -0.03 em); Cluely CTA timing.

## Coverage gaps
Mobile (no observed; source data unused); dark pages (only REF-010 + dark blocks); pricing and forms; minimum type size / text resize; contrast for buttons and body on dark; text over images, i18n/expansion, italic/weight pairing; the corpus is a curated, survivorship-biased sample — not stated; motion T1 timing over-read.

## Adaptability risks
TYPO-016 (600-700) and TYPO-004 (-0.03 em on all display type) → one heavy tight headline look; TYPO-015 (sentence case + full stops as premium default) → one voice; COMP-005 (product through the fold), COMP-002 (field flip), COMP-007, SPACE-001 (fixed ~180 px gap) written as universal — wrong for text-led pages.

## Taste
Mostly describes rather than explains; trends presented as principles: period-terminated headlines as "calm authority", the floating pill nav, "5 distinct systems that all read premium" (TYPO-001).

## Not checked
hero.md, engineering.md, free-font licence URLs, most analyst OBS citations, concept-shot contrast numbers, per-field record accuracy, layout density/grid detector re-runs, GSAP/Lenis/Rive beyond forensics.
