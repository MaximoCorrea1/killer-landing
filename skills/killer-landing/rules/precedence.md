# Rule precedence, exceptions and conflicts

Rules are a decision system, not a flat list. When two rules pull in different directions, resolve with this file and record the decision in DESIGN-DIRECTION.md.

## Tiers (higher tier wins)

| Tier | What | Can it be excepted? |
|---|---|---|
| 0 | **Law and honesty**: licences for fonts and assets; no invented proof, customers, numbers or quotes presented as real; no impersonation of real brands; disclosed fidelity gaps | Never |
| 1 | **Accessibility, usability, function**: contrast (incl. text over imagery), keyboard and visible focus, readable sizes, working CTAs and navigation, content visible without JS and with reduced motion, no horizontal overflow, usable performance | Never — a decorative effect that breaks tier 1 is removed or redesigned |
| 2 | **The user's explicit instructions and the project's existing identity** (brand guidelines, established design system, licensed faces) | Only by the user; if they conflict with tier 0–1, tell the user |
| 3 | **The written direction** (DESIGN-DIRECTION.md), including recorded exceptions | By revising the direction (Stage 2), not silently during build |
| 4 | **Archetype-scoped rules** (`Scope: archetype:<name>`) for the chosen archetype | With a recorded exception |
| 5 | **Universal SHOULD rules and defaults** | With a recorded exception |
| 6 | **CONSIDER rules, reference-specific techniques, generic aesthetic preferences** | Freely, with judgment |

Within a tier: the narrower scope wins (a `context:` rule beats a universal default where its condition holds); then the more specific instruction wins; if still tied, choose the option that better serves the product truth and the conversion, and write down why.

## Deliberate exceptions

A deviation from a MUST (tiers 3–5 only) or a SHOULD is legitimate when it is recorded in DESIGN-DIRECTION.md under "Exceptions":

| Rule ID | What we do instead | Why it improves this page | How the reviewer can see it improves |
|---|---|---|---|

The reviewer rules on every exception: it either improves the composition (accepted) or hides a weakness (finding). An unrecorded deviation is a finding even if it looks good — it means nobody decided it.

## Known conflicts and their resolutions

The integration pass lists every rule pair that can collide, with the resolution. See the table appended below (generated during skill construction; extend it through evolution/improvement-protocol.md).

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
| TYPO-001, TYPO-022 vs skill:emil:apple-design "default to the platform system font" | brand type | brand typography overrides on a landing page; keep the tracking and leading rules. Exception: when the brief or environment forbids web fonts (offline, single file, privacy or legal), "default to the platform font" is legitimate as a declared, tuned system stack (TYPO-020 exception, `knowledge/typography.md` section 11) | 4 |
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
