# Skill integration: using the installed skills without losing the direction

> **Read when:** about to call, or tempted to follow, an installed skill (design, motion, copy, QA, browser) during a landing page. **Rules:** MOTION-001/-003/-004/-013, INTERACT-001, COPY-004, COPY-013, HERO-014, TYPO-012, QA-003, IMPL-004, A11Y-002. **Evidence:** references-db/research/installed-skills-survey.md and references-db/research/reference-skill-audit.md (factory copies; survey run 2026-12-02 on one Windows machine). Conflict table: rules/precedence.md.

## Core idea
Installed skills know components, not pages. None owns art direction, narrative, section architecture, hero composition or conversion proof. This suite owns those. Call an installed skill with one concrete question at a named stage, take its values for component-level polish, and keep the direction (DESIGN-DIRECTION.md) as the only authority. A skill's score or verdict never replaces the Stage 8 independent review.

## Decisions

### 1. Integration matrix
Use: **invoke** = Skill tool with a specific question; **ref** = read the file by path, copy no process; **ignore**. Stages are SKILL.md stages 1-9.

| Skill (invocation) | Teaches | Use | Stage | Conflict, winner |
|---|---|---|---|---|
| `emil:apple-design` | springs, press, glass material, type tracking/leading, reduced-motion triple (motion, transparency, contrast) | invoke (question only) | 5, 6 | restraint vs expressive motion: direction wins. "system font first": TYPO-001/-022 win (tier 4). blur(20px): SURF-004/NAV-004 cap it, performance wins (tier 1) |
| `emil:emil-design-eng` | frequency gate, easing, duration table, press, clip-path, stagger, perf, Before/After/Why review table | invoke (question only) | 5, 6 | "under 300 ms": MOTION-003 wins for one-time entrances (0.55-0.9 s), controls stay 100-300 ms. "stagger 30-80 ms": MOTION-004 wins for hero (100-150 ms) |
| `emil:animate`, `emil:choreograph` | one animation by gate; multi-element timing | invoke per signature moment | 5 | scroll-reveal recipe hides by default: MOTION-001 wins (tier 1) |
| `emil:find-animation-opportunities`, `:remove-animations`, `:animation-performance` | audit; subtract; jank diagnosis | invoke when the case arises | 6 | none |
| `impeccable:impeccable` | design lead: modes, craft floor, critique/polish/typeset/layout commands | invoke for craft-floor and critique only | 4-6 | direction and comp flow: this suite owns direction. "two rounds ceiling": QA-003 wins (tier 3). DESIGN.md owner: the project's own convention, else docs/landing/ |
| `frontend-design` (invocation name unverified), `landing-page` | anti-template plan; one-offer skeleton and intake questions | ref (coverage checklist) | 1, 2 | skeleton is cookie-cutter rhythm: SECT-003/COMP-003 win |
| `better-ui`, `better-layout` | exact radius, shadow, press, exit, `100dvh`, `minmax(0,1fr)`, safe-area | ref as lint pass (use if invoked) | 6 | press .96: INTERACT-001 wins (.97, range .95-.98). Easing: MOTION-002 tokens win |
| `baseline-ui` | Tailwind/motion MUST/NEVER guard | ref with care | 5 | "never custom easing", "never animate unless asked", "no gradients": MOTION-002, IMPL-004, ART-004 win |
| `marketing-skills:copywriting` | AI-tells bans, claim-support rule, 2-3 options | invoke | 2 (copy brief), 5 | "Get Started": COPY-004 AVOID. Bans are adopted by COPY-013 |
| `marketing-skills:cro` | 7-dimension diagnosis | invoke on draft copy | 6, 7 | its "remove navigation" advice yields to NAV rules and the direction |
| `design-review` | visual audit, slop grade, landing rules, 375/768/1440 shots | invoke audit phases only | 6, before 8 | "full-bleed, no inset": HERO-014 wins when the field is a slab (tier 4). Kicker flag: TYPO-012/ANTI-004 (informative eyebrows allowed) |
| `plan-design-review` | rates a plan 0-10, hard-stop scope question | ignore (body NOT CHECKED) | - | design-review plus the rubric cover it |
| `gsap-skills:*` | core, ScrollTrigger (pin, scrub, batch), react, matchMedia reduced motion | invoke only if GSAP is chosen (IMPL-004) | 4, 5 | gsap-performance "will-change always": MOTION-013 wins |
| `modern-web-guidance:modern-web-guidance` | current platform guides (scroll-driven animation, view transitions, dialogs) via npx, needs network | invoke before new CSS/JS features | 4, 5 | none |
| `browse`, `qa-only`, `agent-skills:browser-testing-with-devtools` | browser driving, QA report | `scripts/capture.py` first; browse as fallback | 6 | see section 2 |
| `design-html`, `design-shotgun`, `design-consultation`, `building-landing-home`, `lobe-ui`, `taste-skill`, `huashu-art-motion` | mockup pipelines, one component library, dial presets, video | ignore (taste-skill: ref) | - | eyebrow-per-section clashes with TYPO-012 |

### 2. Per-skill guidance: when and what to ask
A bare `emil:apple-design` or `emil:emil-design-eng` returns only a greeting. Always pass the question. Use the `emil:` plugin copies: they correct the user-level copies (Motion `bounce: 0`, not `damping: 1.0`; modal/drawer/toast duration exceptions; 250 ms enter, not 2 s; Motion 14.2+ accelerates `x`/`y`). With only user-level copies, apply these by hand.

| Moment | Call | Ask (template) |
|---|---|---|
| Stage 5, CTA and card press/hover | `emil:emil-design-eng` | "Review this CSS for the primary CTA press, hover (gated by hover:hover and pointer:fine) and focus states. Return a Before/After/Why table. Keep `scale(.97)` and tokens from MOTION-002." |
| Stage 5, glass nav or card | `emil:apple-design` | "Review this sticky nav material: alpha fill, blur radius, rim, reduced-transparency fallback, scroll-edge treatment. Cap blur at 20 px static." |
| Stage 5, signature motion | `emil:animate` or `emil:choreograph` | "Build the hero entrance for <elements>, one-time, 0.55-0.9 s, out-expo, steps 100-150 ms. Content must be visible without JS (MOTION-001)." |
| Stage 5, GSAP chosen | `gsap-skills:gsap-scrolltrigger`, `gsap-react` | "Pin section X, animate children not the pinned element, add a `gsap.matchMedia()` reduced-motion branch, refresh after fonts load." |
| Stage 5 copy | `marketing-skills:copywriting` | "Write H1, sub, primary CTA, 3 H2 claims for <product, audience, supplied facts>. Give 2-3 options each. Flag unsupported claims `[NEED: ...]`." |
| Stage 6 on draft | `marketing-skills:cro` | "Diagnose this page text: value-proposition clarity, trust near CTAs, objections. Return Quick Wins only." |
| Stage 6 after capture | `impeccable:impeccable` | "Critique the captured page against the craft floor (measure, contrast, motion). Do not redirect the direction; list defects." |
| Stage 6 after capture | `better-ui`, `better-layout` | "Lint this CSS: concentric radii, shadows, `transition: all`, `100dvh`, overflow at 320 px and 200% zoom." |
| Stage 6 after capture | `design-review` | "Audit only: scores and slop grade for these captures. Make no commits and no edits." |
| Stage 6 jank or over-animated | `emil:animation-performance` / `emil:remove-animations` | "Diagnose the dropped frames in section X" / "Remove motion that fails the purpose test." |

**Browser tooling.** `scripts/capture.py` is the QA instrument (Stage 6). Fallbacks, in order:
- headless Chrome CLI (`--headless=new --screenshot --window-size`) for one viewport; observed working with `file://` only.
- gstack `browse`: the default launch can fail on a missing Chromium build; set `GSTACK_CHROMIUM_PATH` to an installed headless shell (worked on the survey machine). Its skill preamble writes telemetry, so call the binary directly. `responsive` captures 375/768/1280. Full-page shots were capped near 2,000 px on the survey machine: verify before trusting.
- Aside (the `browse` default) is macOS only. `claude-in-chrome`: NOT CHECKED. No chrome-devtools MCP was configured.
- No image generator was available (impeccable `generate-image.mjs`, `design.exe` need a paid OpenAI key). Do not run them without the user's say-so; disclose the gap (non-negotiable 3).

### 3. Precedence between this suite and installed skills
| Situation | Winner | Basis |
|---|---|---|
| Marketing-page rule conflicts with an installed skill (motion volume, entrance timing, hero shape, CTA label, eyebrows, QA rounds) | this suite's rule | evidence from the reference corpus; listed in rules/precedence.md |
| Component-level polish (press feel, nav glass, radius, shadow, interruptibility, hover gating, perf) | the installed skill, unless the suite states a value | they specialise; the suite sets values only where it measured (INTERACT-001, MOTION-002) |
| Any tier-1 rule (accessibility, function, content without JS, reduced motion, usable performance) | the tier-1 rule, whichever side it comes from | rules/precedence.md tier 1 |
| Two installed skills disagree | `emil:apple-design` for gesture and physics, `emil:emil-design-eng` for CSS polish and performance | reference-skill-audit C4 |
| Installed skill says "add/ban X" and the direction records a deviation | the direction (tier 3) | record under Exceptions |
| Installed skill is stricter than a SHOULD (e.g. impeccable's font blacklist, eyebrow ban) | UNRESOLVED in the sources: treat as a prompt to justify the choice (ANTI-001), not a ban. A user instruction decides (BRAND-010) | would settle it: reviewer outcomes on pages that used a blacklisted face |

### 4. Absent or unauthorised skills
- Never install a skill, plugin or dependency without the user's authorization (SKILL.md non-negotiable 8). Ask once with the capability gap and the alternative.
- If a referenced skill is missing, continue with this suite's knowledge files and rules. State "skill X absent" in the direction's capability table; do not fake its output.

## How it changes by archetype
| Archetype type | Lean on | Be wary of |
|---|---|---|
| Atmospheric / 3D stage | gsap-skills, `emil:choreograph`, `emil:animation-performance` | apple-design "avoid full-viewport moving backgrounds": allowed slow, small, paused off screen (MOTION-008) |
| Editorial / type-led | `emil:apple-design` type section, `better-layout` | system-font default (TYPO-001 wins); impeccable font blacklist |
| Minimal / quiet | `emil:remove-animations`, `impeccable` craft floor | motion libraries without a stated gap (IMPL-004) |
| Product-demo / UI mock | `better-ui`, `emil:emil-design-eng` | frequency gate misapplied: a landing page is seen once; the purpose test still applies |

## Recipes
Invocation skeleton (keep under 60 words):
```
Skill: <name>. Context: <page, archetype, signature>. Scope: <file or section>.
Constraints: tokens MOTION-002; direction at docs/landing/DESIGN-DIRECTION.md; content visible without JS.
Output: <Before/After/Why table | defect list | 2-3 options>. Read-only: <yes/no>.
```
Diff each answer against its matrix row; record accepted deviations under Exceptions.

## Failure modes
| Failure | Fix |
|---|---|
| Greeting-only reply from `emil:*` | re-invoke with the concrete question |
| Followed `emil:animate` scroll-reveal literally; content hidden without JS | MOTION-001: arm hidden states with script, only under `no-preference` |
| `design-review` fix loop commits to a non-repo or dirty tree | run audit phases only; fixes are made by this workflow |
| impeccable detector reports clean | its HTML parser deps were missing on the survey machine, so findings undercount; a clean run proves nothing. Do not install deps unasked |
| impeccable or gstack tries to dispatch subagents from a subagent | use inline/degraded paths and hand back at Stage 7 |
| Two skills both write DESIGN.md | one owner: the project's convention, else docs/landing/ |
| A skill score used as approval | Stage 8 reviewer decides |
| Library chosen because a skill exists | IMPL-004: GSAP only with a stated gap |

## Checks
- Each installed-skill call has a specific question and a stage (no bare invocations).
- Every accepted deviation from an installed skill appears in Exceptions with its rule ID (MOTION-001, MOTION-003, HERO-014, COPY-004).
- Copy passes COPY-013 greps; primary label passes COPY-004.
- No dependency or skill installed without authorization (IMPL-004; capability table lists absences).
- capture.py `--no-js` and `--reduced-motion` runs still show all content (MOTION-001, MOTION-012).
- Stage 8 verdict is by the independent reviewer, not by a skill's score.
