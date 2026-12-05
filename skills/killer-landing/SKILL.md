---
name: killer-landing
description: Use when building, redesigning, refining or reviewing a marketing landing page, homepage, product or launch page, or hero section — especially when it must look distinctive and premium rather than template-like, when an existing page looks generic, flat or "AI-generated", or when the user asks for art direction, visual polish, a design critique or a page that can stand beside the best SaaS, app and product sites. Prefer it over generic landing-page templates, skeletons or checklists (including simpler landing-page skills) whenever the visual result must be distinctive.
---

# Killer Landing

Creative director and orchestrator for landing pages. It decides WHAT to build (direction, references, narrative), coordinates HOW (killer-visuals for assets, killer-motion for movement), and refuses to call anything finished until an independent reviewer approves the captured page.

**Core principle:** compiling, responsiveness and accessibility are necessary and never sufficient. A technically correct page that looks like a template is a failed page. The builder never approves its own work.

**Violating the letter of these rules is violating the spirit of them.**

## When to use

| Mode | Use when | Stages |
|---|---|---|
| BUILD | a new landing page, homepage, product/launch page | 1 → 9 |
| REFINE | an existing page must look better without a full redesign | 1 (with baseline review) → 9, targeted |
| REVIEW | audit a page you did not build | review/reviewer-brief.md procedure, act as the reviewer |

Not for: app dashboards and product UI (use frontend/UI skills), copy-only edits (marketing-skills:copywriting), SEO.

## The suite (installed side by side)

| Skill | Owns | Invoke |
|---|---|---|
| killer-landing (this) | direction, references, narrative, rules, QA, review, final coherence | always first |
| killer-visuals | asset strategy, sourcing, licensing, 3D/illustration/photo/UI-mockup recipes | Stage 3, and whenever an asset is needed |
| killer-motion | motion system, choreography, scroll, interaction recipes, reduced motion | Stage 5 for any motion beyond hover/press |

Specialists obey DESIGN-DIRECTION.md. They may propose changes; only this skill changes the direction. The reviewer is independent of all three.

## Non-negotiables

1. **Direction before code.** DESIGN-DIRECTION.md (templates/design-direction.md) is complete — archetype chosen by elimination, signature named, default-signature check done — before the first component.
2. **Evidence over imagination.** Never present a guess as fact: fonts, libraries, measurements and capabilities are VERIFIED, inferred, or UNKNOWN, and labelled so.
3. **Never fake a capability or an asset.** If something needed is missing (image generation, a 3D model, product photos, a browser), say what is missing, why it matters, the alternatives and the honest fidelity of each. Never invent customers, numbers, ratings or quotes for a real product.
4. **Look at the rendered page.** Capture desktop, tablet and mobile with scripts/capture.py and inspect every image before claiming anything about how it looks.
5. **Independent review is mandatory.** A fresh-context reviewer with no edit role judges the page (review/). REJECTED means fix the artifact and re-review — not explain.
6. **Generic is a defect.** If the page could belong to any brand, it fails the ★ dimensions of review/rubric.md, however clean the code.
7. **Precedence:** law and honesty > accessibility, usability and function > the user's instructions and the brand's existing identity > the written direction > archetype defaults > generic aesthetic preference (tiers 0–6 in rules/precedence.md).
8. **Smallest tool that achieves the visual.** Reuse what the project has; add a dependency only with a stated capability gap; never install anything without the user's authorization.
9. **Content is visible without JavaScript and with reduced motion.** Motion enhances; it never gates content.
10. **Every section has a job and a form of its own.** Never run three sections in a row with the same anatomy (COMP-003); vary field, density and layout with purpose; break the grid once, on purpose.

## Workflow

| Stage | Do | Load | Output | Gate |
|---|---|---|---|---|
| 1 Project intelligence | inspect repo, stack, assets, identity; pick mode; inventory capabilities | workflow/1-project-intelligence.md | direction §1, capability table | product, user, conversion known or asked |
| 2 Design direction | archetype by elimination, references via the DB, three concepts → one signature, systems, hero concept, copy brief, narrative | workflow/2-design-direction.md, knowledge/archetypes.md, knowledge/foundations.md, the domain docs the decisions need | DESIGN-DIRECTION.md | specific enough to fail; signature producible |
| 3 Visual assets | decide how each important visual is produced, sourced, licensed | invoke **killer-visuals** | asset plan + provenance records | no placeholder in the plan for an essential asset without a disclosed gap |
| 4 Plan | sections → components, tokens, assets, dependencies, motion, responsive, budgets | templates/implementation-plan.md, knowledge/frontend-implementation.md | IMPLEMENTATION-PLAN.md | every dependency justified |
| 5 Build | implement section by section; motion via **killer-motion** | the builder card of each domain you touch (rules/cards/), knowledge docs as needed | the page | builds, no console errors |
| 6 Visual QA | run the page, capture, inspect every image, fix, recapture | workflow/6-visual-qa.md | clean report + inspected captures | FLAGS clean or justified |
| 7 Self-critique | answer the 16 questions and fill the measured checks M1–M7 from the captures; fix the top weaknesses | templates/self-critique.md, templates/completion-report.md | SELF-CRITIQUE.md, COMPLETION.md | grants nothing |
| 8 Independent review | dispatch the reviewer(s); loop until approved or escalated | review/reviewer-brief.md, review/rubric.md, review/correction-loop.md | reviews/REVIEW-n.md, REVIEW-LOG.md | verdict per rubric thresholds |
| 9 Record | file the task record | templates/task-record.md, evolution/improvement-protocol.md | docs/landing/TASK-RECORD.md (+ a copy in evolution/task-records/ when the skill folder is writable) | — |

**If you cannot spawn agents** (you are yourself a subagent, or the environment has no agent tool): finish Stages 1–7, then stop and hand back `READY FOR INDEPENDENT REVIEW` with docs/landing/COMPLETION.md. The orchestrator dispatches the reviewer. Never approve your own work, and never write a review of it. **Delegating the build to a subagent:** use review/builder-brief.md.

Project artifacts live in the user's project: `docs/landing/` (DESIGN-DIRECTION.md, IMPLEMENTATION-PLAN.md, SELF-CRITIQUE.md, COMPLETION.md, TASK-RECORD.md, reviews/) and `.landing-qa/` for captures (add to .gitignore). Follow the project's own docs convention if it has one (e.g. an existing DESIGN.md).

**Paths and commands.** File paths in this suite are relative to this skill's folder; `<skill dir>` in commands means that folder's absolute path (the harness shows it as "Base directory for this skill"). Run scripts as `python "<skill dir>/scripts/…"` from the user's project. Scripts need Python 3.9+ and Pillow; capture.py also needs the `websockets` package and a Chromium browser.

## How much to read (context budget)

| Tier | Read | When |
|---|---|---|
| Always | this file; the workflow file of the current stage; rules/CHECKLIST.md | every task |
| Per decision | the one knowledge doc for the domain being decided; knowledge/archetypes.md once in Stage 2 | when that decision is made |
| While building | rules/cards/<domain>.md (instruction + check only) for the domains you touch; the full rule file only for a rule whose implementation or exceptions you need | Stage 5 |
| On demand | references-db/research/* and references-db/observations/* — grep or `refq.py obs`, never read whole; full rule files for the reviewer's compliance matrix | evidence questions, reviews |

Rule of thumb: read the knowledge doc only for the domain you are deciding now; for every other domain the builder card is enough. Measured totals following the tiers: full page ≈ 100–130k tokens (≈ 70–90k when cards replace the docs of domains you are not deciding); hero redesign ≈ 30–70k; review-only ≈ 30–60k (more when the matrix needs full rule text). Reading every file of the suite (≈ 200k) is a mistake, not diligence.

## Loading map (read only what the current decision needs)

| Need | File |
|---|---|
| Why designs work; principles ranked | knowledge/foundations.md |
| Choose a visual direction | knowledge/archetypes.md |
| Hero and navigation | knowledge/hero-systems.md |
| Type | knowledge/typography.md |
| Grid, spacing, rhythm, responsive | knowledge/layout-and-composition.md |
| Colour, surfaces, depth, glass, shadows | knowledge/color-and-surfaces.md |
| Copy, section order, narrative, CTA, proof | knowledge/content-and-narrative.md |
| Engineering, accessibility, performance | knowledge/frontend-implementation.md |
| What to avoid and why | knowledge/anti-patterns.md |
| Which installed skill to call, and who wins a conflict | knowledge/skill-integration.md |
| Checks the capture report does not make (H1 lines, CTA cadence, anatomy runs, coherence counts) | review/qa-snippets.md (run review/qa-snippets.js via `capture.py --eval`) |
| Chroma budget in pixels | `python "<skill dir>/scripts/palette_audit.py" <capture>/desktop-full.jpg` |
| Delegating the build to a subagent | review/builder-brief.md · templates/completion-report.md |
| Maintaining this suite (validate, benchmark, promote rules) | `python "<skill dir>/scripts/check_suite.py"` · evolution/benchmarks/README.md · evolution/improvement-protocol.md |
| Rules: index / compact checklist / builder cards / precedence | rules/INDEX.md · rules/CHECKLIST.md · rules/cards/ · rules/precedence.md |
| Reference images and records | references-db/index.md + `python "<skill dir>/scripts/refq.py"` |
| Rule ↔ evidence traceability | references-db/evidence-index.md |
| Review | review/ (rubric, reviewer-brief incl. engineering pass, report-template, correction-loop) |

## Using the rules
Rules have IDs (TYPO-003), a priority (MUST / SHOULD / CONSIDER / AVOID), a scope (universal, archetype, context) and a validation you can check. Builders read rules/CHECKLIST.md plus the builder cards for the domains being built. Reviewers fill a compliance matrix from the full rule files. A deliberate deviation from a SHOULD is fine when the direction states why; an accidental one is a finding. When two rules collide, rules/precedence.md decides. Many MUSTs are process and quality gates resting on general reasoning, not on corpus measurements; their Confidence field says so.

## Reference database
33 analysed references (18 live full-page captures, 15 hero/concept shots) with structured records, 891 analyst and 126 specialist observations, and measured values. Query it, then look at the images:
```bash
python "<skill dir>/scripts/refq.py" list
python "<skill dir>/scripts/refq.py" find aesthetic~editorial hero.alignment~left   # whole-field match: primary or secondary tags
python "<skill dir>/scripts/refq.py" obs "headline|tracking" --region hero
```
Records, observations and studies ship inside this skill. The images (originals, 1920×1080 tiles, crops) are not distributed: they are other people's designs. If you have your own copy of the corpus, set the environment variable `KL_CORPUS` to its folder. Without it, the records still answer queries; say that you could not open the image itself.
The corpus is biased (mostly centred heroes, many blue atmospheric skies, SaaS/app genre). Use it for principles, never as a template; knowledge/archetypes.md covers directions the corpus lacks, and knowledge/archetypes.md "Find the members" maps each archetype to a working query.

## Red flags — stop

| Thought | Reality |
|---|---|
| "It compiles and looks fine to me" | You have not looked until you captured and inspected every viewport. |
| "I'll review it myself, I know it's good" | The builder never approves. Dispatch the reviewer. |
| "The user didn't ask for a review" | Review is part of this skill's definition of done. |
| "No browser here, so I'll skip QA" | Say so explicitly and do static validation; never claim visual verification. |
| "A gradient orb will stand in for the 3D object" | That is faking a capability. Disclose the gap and pick an honest alternative (killer-visuals). |
| "Warm paper + serif + eyebrow labels is tasteful, so it's safe" | It is the unguided default. Choose by elimination; justify each shared trait. (If it is the brand's existing identity, BRAND-001 keeps it — elevate it, don't replace it.) |
| "Every section uses the same layout for consistency" | Consistency is a system; sameness is monotony. Vary form with purpose. |
| "The reviewer is being picky; I'll explain why it's fine" | Fix the artifact, or write counter-evidence for the next reviewer to rule on. |
| "Round 3 — close enough, approve it" | Escalate with the blocker named; never approve because a limit was reached. |
| "The reference does it, so it's right" | References are biased and sometimes wrong (low-contrast sky headlines). Check the rule. |

## Common mistakes
- Starting with components instead of the direction; picking an archetype by habit.
- Treating the hero as the page: the middle and the ending get the same care.
- Decorating instead of directing: blobs, random gradients, floating cards with no meaning.
- Approximating an essential asset silently.
- Animation that hides content until JS runs; scroll reveals that never fire in some contexts.
- Claiming "responsive" after looking at one viewport.
