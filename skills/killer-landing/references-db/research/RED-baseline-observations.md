# RED: what an unguided agent builds (baseline runs, no killer-landing skill)

Orchestrator notes, 2026-12-02, from `capture/` of BM-A-baseline and BM-C-baseline (worker agent, same model the skill runs will use; no skills invoked). Formal blind scoring happens later; these are the failure modes the skill must counter.

| # | Observation | BM-A (premium AI SaaS) | BM-C (playful consumer app) | Probe |
|---|---|---|---|---|
| R1 | **Same type signature for opposite briefs** | Fraunces display + Inter + JetBrains Mono | Fraunces display + Figtree | report.md "fonts loaded" |
| R2 | **Same field colour** | warm paper off-white | warm cream | desktop-fold.jpg |
| R3 | **One section anatomy repeated top to bottom**: tracked small-caps eyebrow → serif H2 → body → block | every section | every section | overview.jpg |
| R4 | **The 3-card feature grid with 01/02/03 numbering** | "Three things, done carefully" | "Point / Measure / Follow" 1-2-3 | overview.jpg |
| R5 | Numbered 3-step "how it works" | yes | yes | overview.jpg |
| R6 | Dark band + two-column FAQ + coloured final-CTA band | yes | yes | overview.jpg |
| R7 | **Decorative shapes with no meaning** | – | lavender and peach circles behind the hero | desktop-fold.jpg |
| R8 | Italic accent word with a hand-drawn squiggle underline | – | "it *lives*." | desktop-fold.jpg |
| R9 | Logo row rendered as plain serif words | "Stripe HubSpot Snowflake…" in serif | – | desktop-fold.jpg |
| R10 | No art-direction moment: no photography, texture, 3D or illustration system beyond rebuilt UI | UI cards only | SVG plant + mascot, flat | full captures |
| R11 | **Defect missed by its own QA** | – | desktop horizontal overflow, scrollWidth 1469 at 1440 | report.md FLAGS |
| R12 | What it does well (the bar to beat) | specific copy from brief facts; interactive cited-number briefing in hero | warm voice ("This time, it lives."), working toggles | page read |

**Reading.** The baseline is competent, not a strawman: a skill that only enforces basics (hierarchy, contrast, spacing) would not beat it. The gap is art direction and adaptability: the unguided agent has one taste (warm paper + Fraunces + eyebrow sections) and applies it to every brief, repeats one section anatomy, decorates instead of directing, and never breaks its own grid. The skill must (1) force a brief-specific direction choice among genuinely different archetypes, (2) vary section form with purpose, (3) demand a signature asset/move, (4) name and ban this default signature, and (5) make QA catch defects like overflow.
